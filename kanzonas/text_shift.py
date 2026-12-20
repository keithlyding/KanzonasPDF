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
import bisect

import pymupdf

from . import page_objects

MAX_BYTES = 2_000_000       # a bigger page (a CAD sheet's labels) is written again, as before
_SHOW = frozenset((b"Tj", b"TJ", b"'", b'"'))
_TOL = 0.6                  # points: an instruction's start on a piece of text's own start


def _fmt(v):
    s = ("%.4f" % v).rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


def _span_starts(page):
    """[(x, y, text, box)] where each piece of the page's text starts, as text_edit reads
    it (each piece as it was written), and the box it takes."""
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
                    starts.append((s["origin"][0], s["origin"][1], s["text"], s["bbox"]))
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


def _plan(data, to_page, moving, split=None, notes=None):
    """[(start, end, replacement bytes)] for the text-showing instructions of data whose
    text starts on a piece moving(x, y) says to move (None: unknown, the whole move given
    up), each shifted by the offset given in page space as the function's second result.
    moving(x, y) -> (True / False / None, (dx, dy) in page space).

    split(start, verdict): for an instruction that may show the text of several pieces
    (a running head and its page number in one TJ), whether each of its character codes
    moves ([True / False...], the first piece's verdict given), with what to write it in
    parts (_Split); None: can't be told (the move given up); []: as a whole.

    notes: a list to get, for each instruction moved whole, what it takes to draw it again
    elsewhere in the drawing order (_lift): its state there, and whether it can be."""
    out = []
    ctm = pymupdf.Matrix(1, 0, 0, 1, 0, 0)
    stack = []
    tm = tlm = pymupdf.Matrix(1, 0, 0, 1, 0, 0)
    size, scale, rise, lead, render = 0.0, 1.0, 0.0, 0.0, 0
    tstack = []
    in_text = False
    positioned = False          # a new start since the last instruction that drew text
    last = None                 # the last drawing instruction's verdict (moved or not)
    # (for notes: the font and spacings set, colors and transparency, a clip or marked
    # content in effect, the last instruction that drew text in this BT ... ET)
    st = page_objects._new_state()
    tf, tc, tw = None, 0.0, 0.0
    clipped, marked = False, 0
    shown = None
    nstack = []
    for op, operands, start, end in page_objects._tokens(data):
        nums = [page_objects._num(t) for t in operands]
        if notes is not None:
            if op in page_objects._NOTED:
                page_objects._note(st, op, data[start:end])
            elif op in (b"W", b"W*"):
                clipped = True
            elif op in (b"BDC", b"BMC"):
                marked += 1
            elif op == b"EMC":
                marked -= 1
            elif op == b"Tc" and nums and nums[-1] is not None:
                tc = nums[-1]
            elif op == b"Tw" and nums and nums[-1] is not None:
                tw = nums[-1]
            elif op == b"Tf" and len(operands) >= 2:
                tf = data[start:end]
            elif op == b"q":
                nstack.append((st, tf, tc, tw, clipped))
                st = {k: (dict(v) if isinstance(v, dict) else list(v)) for k, v in st.items()}
            elif op == b"Q" and nstack:
                st, tf, tc, tw, clipped = nstack.pop()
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
            shown = None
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
        if not positioned and shown is not None:
            shown["followed"] = True    # (where the one before ends, this one starts)
        if notes is not None:
            shown = {"start": start, "end": end, "followed": False, "liftable":
                     positioned and op in (b"Tj", b"TJ") and not clipped and not marked
                     and tf is not None, "ctm": ctm, "tm": tm, "tf": tf, "tc": tc, "tw": tw,
                     "scale": scale, "lead": lead, "render": render, "rise": rise,
                     "state": page_objects._state_bytes(st), "at": pymupdf.Point(0, 0) * full}
        if positioned:
            p = pymupdf.Point(0, 0) * full
            verdict, offset = moving(p.x, p.y)
            if verdict is None:
                return None
        else:
            verdict = last              # (written on from the instruction before)
        positioned = False
        parts = None
        if split is not None:
            parts = split(start, verdict)
            if parts is None:
                return None
            if parts and len(set(parts.owners)) == 1:
                verdict = parts.owners[0]
                parts = None
            elif parts:
                verdict = True
        last = verdict if parts is None else parts.owners[-1]
        if not verdict:
            continue
        if render >= 4 or size == 0 or scale == 0:
            return None                 # (clipping text; no size to shift by)
        lin = pymupdf.Matrix(full.a, full.b, full.c, full.d, 0, 0)
        if abs(lin.a * lin.d - lin.b * lin.c) < 1e-12:
            return None
        u = pymupdf.Point(offset) * ~lin    # the offset in text space
        along = -u.x * 1000.0 / (size * scale)
        if parts is not None:
            # (in parts: each part that moves shifted as below, the others as they were)
            new = []
            for moves, pre, arr in parts.pieces():
                if moves:
                    new.append(pre + b"%s Ts [%s %s %s] TJ %s Ts" % (
                        _fmt(rise + u.y).encode(), _fmt(along).encode(), arr,
                        _fmt(-along).encode(), _fmt(rise).encode()))
                else:
                    new.append(pre + b"[" + arr + b"] TJ")
            out.append((start, end, b" " + b" ".join(new)))
            if shown is not None:
                shown["liftable"] = False
            continue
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
        if shown is not None:
            shown["new"] = new
            notes.append(shown)
    if notes is not None:
        notes.append({"end_ctm": ctm, "end_depth": len(stack), "end_gs": bool(st["gs"])})
    return out


class _Split:
    """One text-showing instruction to be written in parts: owners, whether each of its
    character codes moves; pieces() -> [(moves, what goes before the text, the TJ array's
    inside)], one per run of codes that move or stay (autotag's exact split between
    characters: their positions don't change)."""
    __slots__ = ("owners", "piece", "data")

    def __init__(self, owners, piece, data):
        self.owners, self.piece, self.data = owners, piece, data

    def pieces(self):
        from . import autotag
        out = []
        for moves, b in autotag._split_show(self.piece, self.data, self.owners):
            b = b.rstrip()
            if b.endswith(b"TJ"):
                i = b.index(b"[")
                out.append((moves, b[:i], b[i + 1:b.rindex(b"]")]))
            else:                               # "<hex> Tj"
                i = b.rindex(b"<")
                out.append((moves, b[:i], b[i:b.rindex(b">") + 1]))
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
    other_boxes = []
    for x, y, _t, box in _span_starts(page):
        if (round(x, 1), round(y, 1)) not in mine:
            grid_other.setdefault((round(x), round(y)), []).append((x, y))
            other_boxes.append(pymupdf.Rect(box) + (-0.5, -0.5, 0.5, 0.5))
    mine_boxes = [pymupdf.Rect(sp["bbox"]) + (-0.5, -0.5, 0.5, 0.5)
                  for ln in lines for sp in ln["spans"] if sp["text"]]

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
        # (a start that's no piece's own: inside a piece written in several instructions.
        # The piece it's in, when only one has it: an equation's "+" lies in the box of the
        # line around it, read as another piece, starting at the space before it)
        pt = pymupdf.Point(x, y)
        in_mine = any(pt in b for b in mine_boxes)
        in_other = any(pt in b for b in other_boxes)
        if in_mine != in_other:
            return in_mine, offset
        inside = [ln for ln in lines if pymupdf.Rect(ln["bbox"]).contains((x, y))]
        return (True if inside else False), offset

    from . import pdfcoords
    count = sum(len("".join(t.split())) for _x, _y, t in want)
    notes = []
    plan = _plan(data, pdfcoords.to_page(page), moving, notes=notes)
    new = _splice(data, plan) if plan else None
    if new is None or not _checked(page, data, new, (dx, dy), count):
        # again, an instruction that shows these lines and other text split between them
        # (a running head and its page number written in one TJ: the number moved too)
        split = _splitter(page, data, near, grid_mine, grid_other)
        notes = []
        plan = _plan(data, pdfcoords.to_page(page), moving, split, notes)
        new = _splice(data, plan) if plan else None
        if new is None or not _checked(page, data, new, (dx, dy), count):
            return False
    lifted = _lift(page, data, notes, lines, (dx, dy), count)
    page_objects._set_contents(page, lifted if lifted is not None else new)
    return True


def _lift(page, data, notes, lines, offset, want):
    """The content with the moved instructions drawn last instead (each in a q ... Q of its
    own, with its matrix, font, spacings and colors) when, where they went, something the
    page draws after them would cover them and didn't where they were: a code listing's
    lines each on a shaded band, moved down, went under the next line's band and vanished.
    None when nothing covers them, or they can't be drawn elsewhere exactly (a clip or
    marked content around them, text drawn on from where they end...)."""
    if len(notes) < 2:
        return None
    end, moved = notes[-1], notes[:-1]
    if end["end_depth"] or end["end_gs"]:
        return None
    to_page = pdfcoords_to_page(page)
    dx, dy = offset
    boxes = [pymupdf.Rect(ln["bbox"]) for ln in lines]
    found = page_objects.scan(data)
    starts = [d["start"] for d in found]

    def bounds(d):
        if d.get("path"):
            return pymupdf.Rect(d["box"]).quad.transform(d["ctm"] * to_page).rect
        return pymupdf.Rect(0, 0, 1, 1).quad.transform(d["ctm"] * to_page).rect

    def covered(n):
        old = next((b for b in boxes if (b + (-1, -1, 1, 1)).contains(n["at"])), None)
        if old is None or old.is_empty:
            return False
        new = old + (dx, dy, dx, dy)
        for d in found[bisect.bisect_right(starts, n["start"]):]:
            if not (d.get("path") and d.get("fill")) and "name" not in d:
                continue
            b = bounds(d)
            if abs(b & new) > 0.25 * abs(new) and abs(b & old) < 0.05 * abs(old):
                return True
        return False
    if not any(covered(n) for n in moved):
        return None
    if any(not n["liftable"] or n["followed"] for n in moved):
        return None
    back = ~end["end_ctm"]
    blocks = []
    for n in moved:
        m = n["ctm"] * back
        blocks.append(b"\nq\n%s cm\n0 g 0 G 1 w 0 J 0 j 10 M [] 0 d %s\nBT\n%s\n"
                      b"%s Tc %s Tw %s Tz %s TL %d Tr %s Ts\n%s Tm\n%s\nET\nQ\n" % (
                          b" ".join(_fmt(v).encode() for v in m), n["state"], n["tf"],
                          _fmt(n["tc"]).encode(), _fmt(n["tw"]).encode(),
                          _fmt(n["scale"] * 100).encode(), _fmt(n["lead"]).encode(),
                          n["render"], _fmt(n["rise"]).encode(),
                          b" ".join(_fmt(v).encode() for v in n["tm"]), n["new"].strip()))
    lifted = _splice(data, [(n["start"], n["end"], b" ") for n in moved]) + b"".join(blocks)
    return lifted if _checked(page, data, lifted, offset, want) else None


def pdfcoords_to_page(page):
    from . import pdfcoords
    return pdfcoords.to_page(page)


def _splitter(page, data, near, grid_mine, grid_other):
    """_plan's split for this page: each character code's glyph (MuPDF's trace, matched to
    the codes by autotag's reader) on a piece's start switches to that piece's verdict."""
    got = {}

    def split(start, verdict):
        if "pieces" not in got:
            from . import autotag
            try:
                reader = autotag.PageReader(page, data=data).read()
                glyphs = autotag.page_glyphs(page)
            except (RuntimeError, ValueError, KeyError, IndexError):
                # (a page MuPDF or the reader can't read through: not moved this way)
                got["pieces"] = None
            else:
                got["pieces"] = None if not reader.exact or reader.glyphs != len(glyphs) \
                    else {p.start: p for p in reader.pieces if p.kind == "text"}
                got["glyphs"] = glyphs
        pieces = got["pieces"]
        if pieces is None:
            return None
        p = pieces.get(start)
        if p is None:
            return None
        if not p.codes:
            return []
        glyphs = got["glyphs"]
        owners, cur = [], bool(verdict)
        for k in range(p.codes):
            g = glyphs[p.g0 + k]
            hit_mine, hit_other = near(grid_mine, g.x, g.y), near(grid_other, g.x, g.y)
            if hit_mine and hit_other:
                return None
            if hit_mine or hit_other:
                cur = hit_mine
            owners.append(cur)
        return _Split(owners, p, data)
    return split
