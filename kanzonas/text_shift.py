"""Moving the page's own text where it is written, in its own fonts (MrWorldAr, #217).

Edit objects moved text by taking its letters out and writing them again in a font found for
them (text_edit.move_lines). A book's math is set in fonts of its own (TeX's CMMI, CMSY,
CMEX...): written again, its symbols came out in another font, its pieces stacked on one line,
and even an apostrophe could turn into another sign. Here the text-showing instructions that
draw the lines are shifted instead, their letters untouched:

- across: a number put at the start of the instruction's TJ array moves its first letter
  (and so all of them) along the line, and the opposite number put at its end gives the line
  back where it was, so what's written after it stays where it is (no letter widths needed);
- up or down: the text rise (Ts), set for the instruction and put back right after it.

Each move is tried on a copy of the page first and kept only when exactly the letters of the
lines asked for moved, by exactly the offset, and nothing else did; otherwise the caller
writes the lines again as before (text inside a drawing group, a vertical font, clipping
text...). shift_lines is that whole step.
"""
import pymupdf

from . import page_objects

MAX_BYTES = 2_000_000       # a bigger page (a CAD sheet's labels) is written again, as before
_SHOW = frozenset((b"Tj", b"TJ", b"'", b'"'))
_TOL = 0.6                  # points: an instruction's start on a piece of text's own start


def _fmt(v):
    s = ("%.4f" % v).rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


def _span_starts(page):
    """[(x, y, text)] where each piece of the page's text starts, as text_edit reads it
    (each piece as it was written)."""
    from . import text_edit
    d = text_edit.page_text_dict(page, (pymupdf.TEXTFLAGS_DICT | pymupdf.TEXT_PRESERVE_SPANS) &
                                 ~pymupdf.TEXT_PRESERVE_IMAGES & ~pymupdf.TEXT_MEDIABOX_CLIP)
    starts = []
    for b in d["blocks"]:
        if b.get("type") != 0:
            continue
        for ln in b["lines"]:
            for s in ln["spans"]:
                if s["text"]:
                    starts.append((s["origin"][0], s["origin"][1], s["text"]))
    return starts


def _chars(page):
    """[(character, x, y)] of the page's own text, each letter where it's drawn."""
    from . import text_edit
    tp, flags = text_edit.page_textpage(page, (pymupdf.TEXTFLAGS_RAWDICT |
                                               pymupdf.TEXT_PRESERVE_SPANS) &
                                        ~pymupdf.TEXT_PRESERVE_IMAGES &
                                        ~pymupdf.TEXT_MEDIABOX_CLIP)
    d = page.get_text("rawdict", flags=flags, textpage=tp)
    out = []
    for b in d["blocks"]:
        if b.get("type") != 0:
            continue
        for ln in b["lines"]:
            for s in ln["spans"]:
                for ch in s["chars"]:
                    if ch["c"].strip():
                        out.append((ch["c"], ch["origin"][0], ch["origin"][1]))
    return out


def _wanted(lines):
    """The pieces of text these lines are made of: [(x, y, text)] at their starts."""
    out = []
    for ln in lines:
        for s in ln["spans"]:
            if s["text"]:
                out.append((s["origin"][0], s["origin"][1], s["text"]))
    return out


def _plan(data, to_page, moving):
    """[(start, end, replacement bytes)] for the text-showing instructions of data whose
    text starts on a piece moving(x, y) says to move (None: unknown, the whole move given
    up), each shifted by the offset given in page space as the function's second result.
    moving(x, y) -> (True / False / None, (dx, dy) in page space)."""
    out = []
    ctm = pymupdf.Matrix(1, 0, 0, 1, 0, 0)
    stack = []
    tm = tlm = pymupdf.Matrix(1, 0, 0, 1, 0, 0)
    size, scale, rise, lead, render = 0.0, 1.0, 0.0, 0.0, 0
    tstack = []
    in_text = False
    positioned = False          # a new start since the last instruction that drew text
    last = None                 # the last drawing instruction's verdict (moved or not)
    for op, operands, start, end in page_objects._tokens(data):
        nums = [page_objects._num(t) for t in operands]
        if op == b"q":
            stack.append(ctm)
            tstack.append((size, scale, rise, lead, render))
        elif op == b"Q":
            if stack:
                ctm = stack.pop()
                size, scale, rise, lead, render = tstack.pop()
        elif op == b"cm" and len(nums) == 6 and None not in nums:
            ctm = pymupdf.Matrix(*nums) * ctm
        elif op == b"BT":
            in_text = True
            tm = tlm = pymupdf.Matrix(1, 0, 0, 1, 0, 0)
            positioned = True
        elif op == b"ET":
            in_text = False
        elif op == b"Tf" and nums and nums[-1] is not None:
            size = nums[-1]
        elif op == b"Tz" and nums and nums[-1] is not None:
            scale = nums[-1] / 100.0
        elif op == b"Ts" and nums and nums[-1] is not None:
            rise = nums[-1]
        elif op == b"TL" and nums and nums[-1] is not None:
            lead = nums[-1]
        elif op == b"Tr" and nums and nums[-1] is not None:
            render = int(nums[-1])
        elif op in (b"Td", b"TD") and len(nums) == 2 and None not in nums:
            if op == b"TD":
                lead = -nums[1]
            tlm = pymupdf.Matrix(1, 0, 0, 1, nums[0], nums[1]) * tlm
            tm = tlm
            positioned = True
        elif op == b"Tm" and len(nums) == 6 and None not in nums:
            tlm = tm = pymupdf.Matrix(*nums)
            positioned = True
        elif op == b"T*":
            tlm = pymupdf.Matrix(1, 0, 0, 1, 0, -lead) * tlm
            tm = tlm
            positioned = True
        elif op == b"Do" and in_text:
            return None
        if op not in _SHOW:
            continue
        if not in_text:
            return None
        if op in (b"'", b'"'):
            tlm = pymupdf.Matrix(1, 0, 0, 1, 0, -lead) * tlm
            tm = tlm
            positioned = True
        full = pymupdf.Matrix(1, 0, 0, 1, 0, rise) * tm * ctm * to_page
        if positioned:
            p = pymupdf.Point(0, 0) * full
            verdict, offset = moving(p.x, p.y)
            if verdict is None:
                return None
        else:
            verdict = last              # (written on from the instruction before)
        positioned = False
        last = verdict
        if not verdict:
            continue
        if render >= 4 or size == 0 or scale == 0:
            return None                 # (clipping text; no size to shift by)
        lin = pymupdf.Matrix(full.a, full.b, full.c, full.d, 0, 0)
        if abs(lin.a * lin.d - lin.b * lin.c) < 1e-12:
            return None
        u = pymupdf.Point(offset) * ~lin    # the offset in text space
        along = -u.x * 1000.0 / (size * scale)
        raw = data[start:end]
        body = _shown(op, raw, len(op))
        if body is None:
            return None
        pre, arr = body
        # (a space first: "TD[(...)]TJ" has none before the text, and "TD-1" is no keyword)
        new = (b" " + pre + b"%s Ts [%s %s %s] TJ %s Ts" % (
            _fmt(rise + u.y).encode(), _fmt(along).encode(), arr, _fmt(-along).encode(),
            _fmt(rise).encode()))
        out.append((start, end, new))
    return out


def _shown(op, raw, oplen):
    """(what goes before the text, the TJ array's inside) of one text-showing instruction
    (raw: its operands and operator), or None."""
    body = raw[:len(raw) - oplen].rstrip()
    if op == b"TJ":
        if not (body.startswith(b"[") and body.endswith(b"]")):
            return None
        return b"", body[1:-1]
    if op == b"Tj":
        return b"", body
    if op == b"'":
        return b"T* ", body
    # aw ac string ": the spacings set, then as '
    parts = body.split(None, 2)
    if len(parts) != 3:
        return None
    return parts[0] + b" Tw " + parts[1] + b" Tc T* ", parts[2]


def _splice(data, plan):
    out, at = [], 0
    for s, e, new in sorted(plan):
        out.append(data[at:s])
        out.append(new)
        at = e
    out.append(data[at:])
    return b"".join(out)


def _checked(page, data, new, offset, want):
    """Whether, on a copy of the page, content new moves exactly the letters of want (their
    count) by offset and leaves every other letter where it was."""
    doc = page.parent
    tmp = pymupdf.open()
    try:
        tmp.insert_pdf(doc, from_page=page.number, to_page=page.number, annots=False)
        tp = tmp[0]
        page_objects._set_contents(tp, data)
        before = _chars(tmp[0])
        page_objects._set_contents(tmp[0], new)
        after = _chars(tmp[0])
    finally:
        tmp.close()
    if len(before) != len(after):
        return False
    dx, dy = offset

    def key(c, x, y):
        return (c, round(x * 4), round(y * 4))
    still = {}
    for c, x, y in after:
        still[key(c, x, y)] = still.get(key(c, x, y), 0) + 1
    moved = 0
    for c, x, y in before:
        k = key(c, x, y)
        if still.get(k):
            still[k] -= 1
            continue
        k2 = key(c, x + dx, y + dy)
        if not still.get(k2):
            for (c2, kx, ky), left in still.items():
                if left and c2 == c and abs(kx / 4 - x - dx) < 0.3 and \
                        abs(ky / 4 - y - dy) < 0.3:
                    k2 = (c2, kx, ky)
                    break
            else:
                return False
        still[k2] -= 1
        moved += 1
    return moved == want


def shift_lines(page, lines, offset):
    """Move these lines of the page's own text by offset (points, page space) where they're
    written, in their own fonts and letters. True when done; False when they can't be moved
    this way (then nothing changed, and the caller writes them again)."""
    dx, dy = offset
    if not (dx or dy) or not lines or page.rotation % 360:
        return False
    data = page_objects._contents(page)
    if not data or len(data) > MAX_BYTES:
        return False
    from . import text_styles
    if any(st.decor for st in text_styles.read_lines(page, lines)):
        return False            # (an underline or a background is a drawing: it'd stay)
    want = _wanted(lines)
    mine = {(round(x, 1), round(y, 1)) for x, y, _t in want}
    grid_mine, grid_other = {}, {}      # (by whole points: one look per instruction)
    for x, y, _t in want:
        grid_mine.setdefault((round(x), round(y)), []).append((x, y))
    for x, y, _t in _span_starts(page):
        if (round(x, 1), round(y, 1)) not in mine:
            grid_other.setdefault((round(x), round(y)), []).append((x, y))

    def near(grid, x, y):
        cx, cy = round(x), round(y)
        return any(abs(x - gx) <= _TOL and abs(y - gy) <= _TOL
                   for i in (-1, 0, 1) for j in (-1, 0, 1)
                   for gx, gy in grid.get((cx + i, cy + j), ()))

    def moving(x, y):
        hit_mine = near(grid_mine, x, y)
        hit_other = near(grid_other, x, y)
        if hit_mine and hit_other:
            return None, offset
        if hit_mine:
            return True, offset
        if hit_other:
            return False, offset
        # (a start that's no piece's own: inside a piece written in several instructions)
        inside = [ln for ln in lines if pymupdf.Rect(ln["bbox"]).contains((x, y))]
        return (True if inside else False), offset

    from . import pdfcoords
    plan = _plan(data, pdfcoords.to_page(page), moving)
    if not plan:
        return False
    new = _splice(data, plan)
    count = sum(len("".join(t.split())) for _x, _y, t in want)
    if not _checked(page, data, new, (dx, dy), count):
        return False
    page_objects._set_contents(page, new)
    return True
