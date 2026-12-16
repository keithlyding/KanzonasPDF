"""Styled words for Edit text and Add text: each word keeps its own font, size, color, bold,
italic, underline and strikethrough through an edit and the paragraph's reflow.

Reading (read_paragraph, read_line): the page's text is read once more around the words
edited, with MuPDF noting how each letter is drawn: filled and outlined at once (render
mode 2: a bold made by thickening the letters), leaning (a sheared text matrix: an italic
made by slanting them), and the thin lines drawn near the text. Each letter gets a Style.
A thin straight line just under a run of letters, or through the middle of their x-height,
running from the run's first letter to its last (as Word's PDF export writes underlines),
is taken as that run's underline or strikethrough; anything longer than the text, thicker,
farther off or under spaces only (a table border, a title block's rule, a form's blank) is
left alone.

Writing (wrap, pieces, write_row, write_lines; text_edit's replace_paragraph,
replace_line and add_text use them): the words wrap across runs, each run in its own font,
size and color. Bold and italic keep the line's font: the same family's real bold or
italic when the PDF has it embedded or it's installed; otherwise the very same font is
thickened (render mode 2, a stroke about 3% of the size in the text's color) or slanted
(a shear of about 12 degrees). Only text the font can't write at all goes to another font,
as before. Underline and strikethrough are drawn as thin filled bars in the run's color,
one per line piece, turned with sideways text.

Text at an angle other than a quarter turn (a diagonal watermark) has no underline,
strikethrough or background drawn: a slanted bar can't be read back from the page.

A background color (Text background: the page's own text highlighted, not a Highlight
markup) is a filled box behind the run, from just above its letters to just below them,
drawn in the page right before the letters, multiplied with what's under it (as a
highlighter pen: a line it crosses stays dark). Read back, a filled box that hugs a run of
letters (starts and ends with them, about as tall as they are) is taken as that run's
background, and taken out with it when the text is written again.
"""

import difflib
import math
import re
import struct
from typing import NamedTuple

import pymupdf

from . import right_to_left as rtl_text
from . import text_edit as te
from .i18n import tr

SHEAR = 0.21                    # tan(~12 degrees): a slanted (synthetic) italic
STROKE = 0.03                   # a thickened (synthetic) bold's stroke, x font size
_FILLED, _STROKED = 16, 32      # MuPDF's letter flags (FZ_STEXT_FILLED, FZ_STEXT_STROKED)
# (not cut at the page's edges: the letters of a line running past one are its letters, as
# text_edit.text_lines reads them)
_FLAGS = ((pymupdf.TEXTFLAGS_DICT & ~pymupdf.TEXT_PRESERVE_IMAGES &
           ~pymupdf.TEXT_MEDIABOX_CLIP) |
          pymupdf.TEXT_COLLECT_STYLES | pymupdf.TEXT_COLLECT_VECTORS)
_KEEP_FLAGS = 2 | 4 | 8 | 16    # italic, serif, mono, bold (not superscript)


class Style(NamedTuple):
    """How a letter looks. font: the PDF font of the text it came from (its name, as the
    page's text gives it); family: a family picked for Add text or in Properties."""
    font: str = ""
    flags: int = 0
    size: float = 12.0
    color: int = 0                  # sRGB
    bold: bool = False
    italic: bool = False
    underline: bool = False
    strike: bool = False
    family: str = ""
    alt: int = 0                    # (1: runs its font can't write, given another one)
    alpha: int = 255                # opacity, 0..255; 0: invisible (render mode 3, or no ink)
    back: int = -1                  # the text's background color (sRGB), -1: none
    # how much wider than the font draws them the letters are (1: as the font has them; a CAD
    # program's width factor, a PDF's horizontal scaling, an OCR layer fitted to the words
    # read). size is then the letters' height, as without stretch
    stretch: float = 1.0


_BOLD_WORDS = re.compile(r"bold|black|heavy|demi|semibold", re.I)
_ITALIC_WORDS = re.compile(r"italic|oblique|slanted|kursiv", re.I)


def natural(font, flags=0):
    """(bold, italic) of the font itself, from its name (and the PDF's font flags)."""
    name = (font or "").split("+", 1)[-1]
    return (bool(flags & 16) or bool(_BOLD_WORDS.search(name)),
            bool(flags & 2) or bool(_ITALIC_WORDS.search(name)))


def span_style(span, bold=False, italic=False, stretch=1.0):
    """The Style of a span from the page's text (bold / italic: drawn so, thickened or
    slanted; stretch: its letters', _stretch: the size given is then their height)."""
    flags = int(span.get("flags", 0)) & _KEEP_FLAGS
    font = _SUBSET.sub("", span.get("font", ""))    # (two subsets of a font are one font)
    nb, ni = natural(font, flags)
    size = float(span["size"]) / (stretch ** 0.5 if stretch != 1.0 else 1.0)
    return Style(font, flags, round(size, 2),
                 int(span.get("color", 0)), nb or bold, ni or italic,
                 alpha=max(0, min(255, int(span.get("alpha", 255)))), stretch=stretch)


_SUBSET = re.compile(r"^[A-Z]{6}\+")


def _even_sizes(keys, size):
    """Sizes within 1% of the paragraph's (10.98 for 11) are its size."""
    size = round(float(size), 2)
    return [k._replace(size=size) if k.size != size and abs(k.size - size) <= 0.01 * size
            else k for k in keys]


def to_int(rgb):
    """(r, g, b) 0..1 -> sRGB integer."""
    r, g, b = (max(0, min(255, int(round(float(c) * 255))))
               for c in (tuple(rgb) + (0, 0, 0))[:3])
    return (r << 16) | (g << 8) | b


def add_style(family="", bold=False, italic=False, size=12.0, color=(0, 0, 0)):
    """The Style of new text written with Add text's settings."""
    return Style("", 0, round(float(size), 2), to_int(color), bool(bold), bool(italic),
                 False, False, family or "")


class Styled(NamedTuple):
    """Text as read from the page: its letters' styles (one per character of text), the
    boxes of the underlines and strikethrough lines drawn for it, its main style."""
    text: str
    keys: list
    decor: list
    main: Style


def runs_of(text, keys):
    """[(text, Style)] of consecutive letters in the same style."""
    out = []
    for c, k in zip(text, keys):
        if out and out[-1][1] == k:
            out[-1][0].append(c)
        else:
            out.append(([c], k))
    return [("".join(t), k) for t, k in out]


def keys_of(runs):
    """(text, one Style per character) of [(text, Style)]."""
    text = "".join(t for t, _k in runs)
    keys = [k for t, k in runs for _c in t]
    return text, keys


def main_style(text, keys, default=None):
    """The style most of the letters have (spaces don't count)."""
    count = {}
    for c, k in zip(text, keys):
        if not c.isspace():
            count[k] = count.get(k, 0) + 1
    if not count:
        return default if default is not None else (keys[0] if keys else Style())
    return max(count, key=count.get)


def restyle(old_text, old_keys, new_text, default):
    """Styles for new_text, an edit of old_text whose letters had old_keys: letters kept
    keep theirs; letters typed over others take the style of the first one typed over
    (a bold word changed stays bold); typed letters take the style of the letter before them
    (the one after, at the start); a text typed from nothing takes default."""
    if not old_keys:
        return [default] * len(new_text)
    out = [None] * len(new_text)
    sm = difflib.SequenceMatcher(None, old_text, new_text, autojunk=False)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            out[j1:j2] = old_keys[i1:i2]
        elif tag == "replace" and i2 - i1 == j2 - j1:
            out[j1:j2] = old_keys[i1:i2]          # (letters typed over, one for one)
        elif tag == "replace":
            out[j1:j2] = [old_keys[i1]] * (j2 - j1)
    for j in range(len(out)):
        if out[j] is None:
            if j > 0:
                out[j] = out[j - 1]
            else:
                nxt = next((k for k in out if k is not None), None)
                out[j] = nxt if nxt is not None else old_keys[0]
    return out


def restyled(styled, runs):
    """True when runs (what was typed, [(text, Style)]) style the words of styled (as read
    from the page) differently."""
    if runs is None:
        return False
    text, keys = keys_of(runs)
    now = [k for c, k in zip(text, keys) if not c.isspace()]
    was = [k for c, k in zip(styled.text, styled.keys) if not c.isspace()]
    return now != was


def plain(keys, main):
    """True when every letter is in the main style, as the font draws it (no letter made
    bold or italic another way, none underlined or struck through): the text can be
    written as before, in one style."""
    nb, ni = natural(main.font, main.flags)
    if main.underline or main.strike or main.bold != nb or main.italic != ni or \
            main.alpha != 255:
        return False                # (invisible or see-through text stays so: see write_row)
    return all(k == main for k in keys)


# ---- reading ------------------------------------------------------------------------
# (how far past a level or upright line the page is read along it: an underline under a run
# of text that MuPDF reads as more than one line runs on past the line, and was read cut off
# where the reading stopped)
_ALONG = 10000.0


def _area(lines):
    box = pymupdf.Rect()
    size = max(s["size"] for ln in lines for s in ln["spans"])
    for ln in lines:
        r = pymupdf.Rect(ln["bbox"]) + (-size, -size, size, size)
        dx, dy = ln["dir"]
        if abs(dy) < 1e-3:
            r.x0, r.x1 = r.x0 - _ALONG, r.x1 + _ALONG
        elif abs(dx) < 1e-3:
            r.y0, r.y1 = r.y0 - _ALONG, r.y1 + _ALONG
        box |= r
    return box


def _read_area(page, area, lines=()):
    """The letters around area as MuPDF reads them with their drawing styles, and the thin
    straight drawings nearby: ({(char, x, y, size): (row, index)} by each letter's origin, where
    row is the letters of one size on that baseline in order along it, each [char, flags,
    shear, a0, a1]; the drawings). (MuPDF splits a line where its letters' style changes:
    the letters are put in order along their baseline again.) lines: the lines to be read,
    whose letters left out of the styled reading are read again (_fill_left_out)."""
    tp, flags = te.page_textpage(page, _FLAGS, clip=area)
    rows = _rows(tp)
    found = _found(rows)
    if lines and not _all_read(found, lines):
        _fill_left_out(page, area, rows)
        found = _found(rows)
    thick = [e for row in rows.values() for e in row if e[1] & _FILLED and e[1] & _STROKED]
    if thick:
        # filled and outlined: thickened only when outlined in its own color with a real
        # stroke (not an outline effect, not a hairline)
        strokes = _strokes(page)
        for e in thick:
            got = strokes.get((e[0], round(e[6], 1), round(e[7], 1)))
            if got is None:
                e[1] &= ~_STROKED
            else:
                e.append(got)               # (stroke width, stroke color)
    d = page.get_text("dict", flags=flags, textpage=tp)
    vecs = [b for b in d["blocks"] if b.get("type") == 3 and b.get("isrect", True)
            and b.get("alpha", 255)]
    return found, vecs


def _rows(tp):
    """The letters of TextPage tp, one row for each size on each baseline: {(dx, dy, base,
    size): [[char, flags, shear, a0, a1, at, x, y]]}."""
    rows = {}
    for b in tp.this:
        if b.m_internal.type != 0:
            continue
        for ln in b:
            d = ln.m_internal.dir
            dx, dy = d.x, d.y
            for ch in ln:
                c = ch.m_internal
                q = c.quad
                vx, vy = q.ul.x - q.ll.x, q.ul.y - q.ll.y
                h = math.hypot(vx, vy) or 1.0
                a0 = q.ll.x * dx + q.ll.y * dy
                a1 = q.lr.x * dx + q.lr.y * dy
                try:
                    char = chr(c.c)
                except (ValueError, OverflowError):
                    char = "\ufffd"
                ox, oy = c.origin.x, c.origin.y
                # (by size too: other text on the same baseline, over or under this, would
                # come between its letters, and a span, which has one size, be read short)
                key = (round(dx, 2), round(dy, 2), round(oy * dx - ox * dy, 2),
                       round(c.size, 1))
                rows.setdefault(key, []).append(
                    [char, c.flags, (vx * dx + vy * dy) / h, min(a0, a1), max(a0, a1),
                     ox * dx + oy * dy, ox, oy, _stretch(c, abs(vy * dx - vx * dy))])
    return rows


def _stretch(c, height):
    """How much wider than its font draws it letter c (an fz_stext_char) is: MuPDF gives a
    letter's size as the square root of how much it's scaled across and along (a letter of
    16 points drawn half as wide again reads 19.6) and its box as high as the font's
    ascender to descender at the letter's height (height: across the text). 1.0 for a
    letter as the font has it, or one that can't be told. (Read for each letter: MuPDF's
    font handles can't be told apart from Python to keep what was read.)"""
    try:
        m = pymupdf.mupdf
        ad = m.ll_fz_font_ascender(c.font) - m.ll_fz_font_descender(c.font)
    except Exception:
        return 1.0                      # (a font MuPDF can't tell of: as drawn)
    if ad <= 0 or c.size <= 0 or height <= 0:
        return 1.0
    ratio = height / (ad * c.size)      # (the letter's height over its size)
    k = round(1.0 / (ratio * ratio), 2)
    return k if 0.2 <= k <= 5 and abs(k - 1) >= 0.02 else 1.0


def _found(rows):
    """{(char, x, y, size): (row, index)} of each letter of rows (_rows), and each row by
    its key, the rows put in order along their baseline."""
    found = {}
    for rk, row in rows.items():
        row.sort(key=lambda e: e[5])
        found[("row",) + rk] = row      # (and each row by its key: _span_entries_along)
        for i, e in enumerate(row):
            # (by size too: a copy of a line in another size starting at the same point, its
            # letters taken for this one's. Nightly battery, issue #135, seed 2026112603)
            found.setdefault((e[0], round(e[6], 1), round(e[7], 1), rk[3]), (row, i))
    return found


def _all_read(found, lines):
    """Every letter of lines is in found (_found)."""
    for ln in lines:
        for s in ln["spans"]:
            if any(e is None and not ch.isspace()
                   for ch, e in zip(s["text"], _span_entries(s, found, ln["dir"]))):
                return False
    return True


def _fill_left_out(page, area, rows):
    """Put into rows (_rows) the letters around area that MuPDF's styled reading left out:
    a letter drawn over the same letter is taken for a bold one's second stroke and dropped,
    even where the two differ in size. A line written again over a smaller copy of its
    words lost most of its dots that way, and read back not underlined (nightly battery,
    issue #135, seed 2026112801). Read again without styles, a letter is put back where its
    row has no same letter near it (a bold one's second stroke stays out)."""
    tp, _flags = te.page_textpage(page, _FLAGS & ~pymupdf.TEXT_COLLECT_STYLES &
                                  ~pymupdf.TEXT_COLLECT_VECTORS, clip=area)
    for rk, plain in _rows(tp).items():
        row = rows.setdefault(rk, [])
        near = 0.25 * rk[3]
        for e in plain:
            if not any(x[0] == e[0] and abs(x[5] - e[5]) < near for x in row):
                row.append(e)


def _strokes(page):
    """{(char, x, y): (stroke width, sRGB color)} of the letters the page outlines."""
    from contextlib import nullcontext
    from . import undo_journal
    turn = page.rotation
    # (PyMuPDF turns a rotated page upright to read it: not a change to keep)
    with undo_journal.detached(page.parent) if turn else nullcontext():
        trace = page.get_texttrace()
    out = {}
    for sp in trace:
        if sp.get("type") != 1 or not sp.get("linewidth"):
            continue
        col = tuple(sp.get("color") or (0,))
        if len(col) == 1:
            col = col * 3
        elif len(col) == 4:
            c, m, y, k = col
            col = ((1 - c) * (1 - k), (1 - m) * (1 - k), (1 - y) * (1 - k))
        for ch in sp.get("chars", ()):
            try:
                key = (chr(ch[0]), round(ch[2][0], 1), round(ch[2][1], 1))
            except (ValueError, OverflowError, TypeError, IndexError):
                continue
            out[key] = (float(sp["linewidth"]), to_int(col[:3]))
    return out


def _same_color(a, b):
    return all(abs(((a >> s) & 255) - ((b >> s) & 255)) <= 3 for s in (0, 8, 16))


def _span_entries(span, found, d=None):
    """Per character of the span: its [char, flags, shear, a0, a1, ...] as read, or None.
    d: the line's direction."""
    text = span["text"]
    out = [None] * len(text)
    if not text:
        return out
    o = span["origin"]
    size = round(span["size"], 1)
    hit = found.get((text[0], round(o[0], 1), round(o[1], 1), size))
    if hit is None and d is not None and len(text) > 1:
        return _span_entries_along(span, found, d, out)
    if hit is None:
        return out
    row, i = hit
    if len(text) > 1 and 0 < i and row[i - 1][0] == text[1] and \
            (i + 1 >= len(row) or row[i + 1][0] != text[1]):
        # (letters read right to left: the row runs the other way along the line)
        _match(text, row[::-1], len(row) - 1 - i, out)
        return out
    starts = [j for j in range(i, len(row)) if row[j][5] - row[i][5] <= 0.01]
    if len(starts) > 1 and d is not None:
        # (a copy of the line in another font lying on it, starting at the same point: its
        # letters are in the same row, and the copy whose end is the span's is this one.
        # Nightly battery, issue #213, seed 2026121301)
        end = te._along(pymupdf.Rect(span["bbox"]), {"dir": d})[1]
        best = None
        for j in starts:
            if row[j][0] != text[0]:
                continue
            got = [None] * len(text)
            _match(text, row, j, got)
            last = next((e for e in reversed(got) if e is not None), None)
            score = (-sum(e is not None for e in got), abs(last[4] - end))
            if best is None or score < best[0]:
                best = (score, got)
        if best is not None:
            out[:] = best[1]
            return out
    _match(text, row, i, out)
    return out


def _match(text, row, j, out, k0=0):
    """Fill out[k] for text's letters from k0 on with row's letters from j on, in order, as
    far as they agree. A space in row that text hasn't got is passed over: MuPDF puts one in
    a row a line of another size crosses on nearly its baseline (one 12-point line half under
    a 14.5-point one: the letters after it went unmatched, and a strikethrough over the whole
    line read back on its first word only; random battery, seed 2026120902, step 1113)."""
    for k in range(k0, len(text)):
        ch = text[k]
        while j < len(row) and row[j][0] != ch and row[j][0].isspace() and not ch.isspace():
            j += 1
        prev = out[k - 1] if k > 0 else None
        if prev is not None and j < len(row):
            # (another copy of the line in another font on the same baseline, its letters
            # in the same row between these: the letter that starts where the one before
            # ends is this line's. Nightly battery, issue #213, seed 2026121301)
            if row[j][0] != ch or abs(row[j][3] - prev[4]) > 0.01:
                tol = 0.5 * (prev[4] - prev[3])
                near = [i for i in range(j, min(len(row), j + 8))
                        if row[i][0] == ch and abs(row[i][3] - prev[4]) <= tol]
                if near:
                    j = min(near, key=lambda i: (abs(row[i][3] - prev[4]), i))
        if j >= len(row) or row[j][0] != ch:
            break
        out[k] = row[j]
        j += 1


def _span_entries_along(span, found, d, out):
    """_span_entries for a span whose first letter wasn't read: MuPDF takes a letter drawn
    where the same letter already is (a copy of the line in another size starting at the
    same point) for a bold one's second stroke and leaves it out. Its other letters are
    found on its baseline, and the first one is taken to run from where the span starts to
    the next. (Nightly battery, issue #135, seed 2026112603)"""
    text, (ox, oy), (dx, dy) = span["text"], span["origin"], d
    base, at = oy * dx - ox * dy, ox * dx + oy * dy
    row = None
    for db in (0, -0.01, 0.01):
        row = found.get(("row", round(dx, 2), round(dy, 2), round(base + db, 2),
                         round(span["size"], 1)))
        if row is not None:
            break
    if not row:
        return out
    j = next((j for j, e in enumerate(row) if e[5] >= at + 0.01), None)
    if j is None or row[j][0] != text[1]:
        return out
    _match(text, row, j, out, 1)
    if out[1] is not None and out[1][3] > at:
        out[0] = [text[0]] + list(out[1][1:3]) + [at, out[1][3]] + [at, ox, oy] + \
            list(out[1][8:9])           # (its stretch, the next letter's)
    return out


def _line_info(line, found):
    """[[char, Style, (a0, a1) or None]] for line_text(line), letter by letter."""
    out, prev = [], None
    for s in line["spans"]:
        if prev is not None:
            gap = te._along(pymupdf.Rect(s["bbox"]), line)[0] - \
                te._along(pymupdf.Rect(prev["bbox"]), line)[1]
            if gap > 0.15 * s["size"] and not (out and out[-1][0] == " ") and \
                    not s["text"].startswith(" "):
                out.append([" ", out[-1][1] if out else span_style(prev), None])
        entries = _span_entries(s, found, line["dir"]) if found else [None] * len(s["text"])
        styles = {}
        for ch, e in zip(s["text"], entries):
            sb = bool(e and e[1] & _FILLED and e[1] & _STROKED and len(e) > 9 and
                      e[9][0] >= 0.01 * s["size"] and _same_color(e[9][1], s["color"]))
            si = bool(e and e[2] > 0.08)
            k = e[8] if e and len(e) > 8 else 1.0
            st = styles.get((sb, si, k))
            if st is None:
                st = styles[(sb, si, k)] = span_style(s, sb, si, k)
            out.append([ch, st, (e[3], e[4]) if e else None])
        prev = s
    return out


def _line_geom(line, info, found=None):
    """What _bar_fit needs of line (info: _line_info), worked out once: its direction, the
    letters' extents along it, the ink's ends, its size, and where its run of letters ends
    (found: _read_area's letters); None for a line of spaces only."""
    dx, dy = line["dir"]
    nx, ny = -dy, dx                    # "down", across the text
    ox, oy = line["spans"][0]["origin"]
    size = te.main_span(line)["size"]
    ext = [(i, e[2][0], e[2][1]) for i, e in enumerate(info) if e[2] is not None]
    ink = [x for x in ext if not info[x[0]][0].isspace()]
    if not ink:
        return None
    lo, hi = min(x[1] for x in ink), max(x[2] for x in ink)
    tol = max(0.75, 0.15 * size)
    return (dx, dy, nx, ny, ox * nx + oy * ny, size, ext, lo, hi, tol) + \
        _run_ends(line, found, lo, hi, size)


def _run_ends(line, found, lo, hi, size):
    """Where the run of letters line's ink (from lo to hi along it) is part of starts and
    ends: the letters of its size on its baseline, with no gap wider than a space between.
    (MuPDF reads one run as two lines when other text lies on its baseline: a restyled line
    grown into the next column's text, its underline running on past the line read. Nightly
    battery, issue #135, seed 2026112603)"""
    row = None
    for s in line["spans"] if found else ():
        if s["text"]:
            hit = found.get((s["text"][0], round(s["origin"][0], 1), round(s["origin"][1], 1),
                             round(s["size"], 1)))
            if hit is not None:
                row = hit[0]
                break
    if row is None:
        return lo, hi
    # (only the letters before or after the line's own: a copy of the line in
    # another font lying on it has its letters in the same row, and its end isn't this
    # line's run. Nightly battery, issue #213, seed 2026121301)
    gap = 0.5 * size
    start = end = None
    at = lo
    for e in sorted((e for e in row if (e[3] + e[4]) / 2 < lo - 0.01),
                    key=lambda e: -e[4]):
        if at - e[4] > gap:
            break
        at = min(at, e[3])
        if not e[0].isspace():
            start = at
    at = hi
    for e in sorted((e for e in row if (e[3] + e[4]) / 2 > hi + 0.01),
                    key=lambda e: e[3]):
        if e[3] - at > gap:
            break
        at = max(at, e[4])
        if not e[0].isspace():
            end = at
    return min(lo, start if start is not None else lo), max(hi, end if end is not None else hi)


def _bar_fit(geom, info, v):
    """How a thin bar v (a drawing) underlines or strikes through a line (geom: _line_geom,
    info: _line_info): (kind, the letters it covers, how far its ends are from theirs), or
    None when it doesn't."""
    dx, dy, nx, ny, base, size, ext, lo, hi, tol, run_lo, run_hi = geom
    r = pymupdf.Rect(v["bbox"])
    corners = (r.tl, r.tr, r.bl, r.br)
    along = [p.x * dx + p.y * dy for p in corners]
    across = [p.x * nx + p.y * ny - base for p in corners]
    v0, v1, c0, c1 = min(along), max(along), min(across), max(across)
    thick, length = c1 - c0, v1 - v0
    if thick > 0.2 * size + 0.6 or length < max(3 * thick, 0.25 * size):
        return None                     # not a thin line along the text
    mid = (c0 + c1) / 2
    if 0.02 * size <= mid <= 0.35 * size:
        kind = "underline"
    elif -0.5 * size <= mid <= -0.12 * size:
        kind = "strike"
    else:
        return None
    if v0 < run_lo - tol or v1 > run_hi + tol:
        return None                     # longer than the text: a border or a rule
    cov = [x for x in ext if v0 - 0.01 <= (x[1] + x[2]) / 2 <= v1 + 0.01]
    if not any(not info[i][0].isspace() for i, _a, _b in cov):
        return None                     # under spaces only: a form's blank
    # (a bar running on before or after the line: it starts or ends where its run does)
    start = min(x[1] for x in cov) if v0 >= lo - tol else run_lo
    end = max(x[2] for x in cov) if v1 <= hi + tol else run_hi
    off = abs(start - v0) + abs(end - v1)
    if abs(start - v0) > tol or abs(end - v1) > tol:
        return None                     # doesn't start and end with the letters
    return kind, {i for i, _a, _b in cov}, off


def _mark(info, kind, idx):
    lo_i, hi_i = min(idx), max(idx)
    for i in range(lo_i, hi_i + 1):             # (a space put between pieces too)
        if i in idx or info[i][2] is None:
            info[i][1] = info[i][1]._replace(**{kind: True})


def _decorate(line, info, vecs, used, found=None):
    """Mark the letters of line (info: _line_info) that a thin line underlines or strikes
    through; returns the boxes of the lines taken."""
    return _decorate_lines([(line, info)], vecs, used, found)[0]


def _decorate_lines(pairs, vecs, used, found=None):
    """_decorate for several lines ([(line, info)]) read together: each thin line goes to
    the line its ends fit best, whatever the order they're read in (a label lying on a row
    of dots took the row's strikethrough as the dots', and read back not struck through:
    the nightly battery, seed 2026112503). Returns each line's boxes taken."""
    fits = []
    geoms = [_line_geom(line, info, found) for line, info in pairs]
    for vi, v in enumerate(vecs):
        if vi in used:
            continue
        for li, g in enumerate(geoms):
            f = _bar_fit(g, pairs[li][1], v) if g is not None else None
            if f is not None:
                fits.append((f[2], vi, li, f[0], f[1]))
    out = [[] for _ in pairs]
    for _off, vi, li, kind, idx in sorted(fits, key=lambda x: (x[0], x[1], x[2])):
        if vi in used:
            continue
        _mark(pairs[li][1], kind, idx)
        used.add(vi)
        out[li].append(pymupdf.Rect(vecs[vi]["bbox"]))
    return out


def _backgrounds(line, info, vecs, used):
    """Mark the letters of line (info: _line_info) that a filled box lies behind, hugging
    them (a Text background); returns the boxes taken."""
    dx, dy = line["dir"]
    nx, ny = -dy, dx
    ox, oy = line["spans"][0]["origin"]
    base = ox * nx + oy * ny
    size = te.main_span(line)["size"]
    ext = [(i, e[2][0], e[2][1]) for i, e in enumerate(info) if e[2] is not None]
    ink = [x for x in ext if not info[x[0]][0].isspace()]
    if not ink:
        return []
    tol = max(1.0, 0.2 * size)
    out = []
    for vi, v in enumerate(vecs):
        if vi in used or v.get("stroked") or v.get("color") is None:
            continue
        r = pymupdf.Rect(v["bbox"])
        corners = (r.tl, r.tr, r.bl, r.br)
        along = [p.x * dx + p.y * dy for p in corners]
        across = [p.x * nx + p.y * ny - base for p in corners]
        v0, v1, c0, c1 = min(along), max(along), min(across), max(across)
        # (from above the letters' x-height to below the baseline, not much taller)
        if not (-1.25 * size <= c0 <= -0.5 * size and 0.05 * size <= c1 <= 0.5 * size):
            continue
        cov = [x for x in ext if v0 - 0.01 <= (x[1] + x[2]) / 2 <= v1 + 0.01]
        if not any(not info[i][0].isspace() for i, _a, _b in cov):
            continue
        if abs(min(x[1] for x in cov) - v0) > tol or abs(max(x[2] for x in cov) - v1) > tol:
            continue                    # a box bigger than the words: a table cell, a bar
        idx = {i for i, _a, _b in cov}
        color = int(v["color"]) & 0xFFFFFF
        for i in range(min(idx), max(idx) + 1):
            if i in idx or info[i][2] is None:
                info[i][1] = info[i][1]._replace(back=color)
        used.add(vi)
        out.append(r)
    return out


def _strip(info):
    a, b = 0, len(info)
    while a < b and info[a][0].isspace():
        a += 1
    while b > a and info[b - 1][0].isspace():
        b -= 1
    return info[a:b]


def _joint(before, after):
    """The style of a space put between two letters: the one before's, underlined or
    struck through only when both are."""
    return before._replace(underline=before.underline and after.underline,
                           strike=before.strike and after.strike,
                           back=before.back if before.back == after.back else -1)


def _uniform(text, span):
    st = span_style(span)
    return Styled(text, [st] * len(text), [], st)


def read_paragraph(page, lines):
    """Styled(text, keys, decor, main) of a paragraph's lines (text_edit.paragraph_at), its
    text exactly paragraph_text(lines)."""
    text = te.paragraph_text(lines)
    main_span = te.paragraph_layout(lines)["span"]
    try:
        found, vecs = _read_area(page, _area(lines), lines)
        used, decor, out = set(), [], []
        infos = [_line_info(ln, found) for ln in lines]
        for got in _decorate_lines(list(zip(lines, infos)), vecs, used, found):
            decor += got
        for ln, info in zip(lines, infos):
            decor += _backgrounds(ln, info, vecs, used)
            t = _strip(info)
            if not t:
                continue
            if not out:
                out = [[c, k] for c, k, _e in t]
                continue
            if out[-1][0] == "­":
                out.pop()
            elif out[-1][0] == "-" and len(out) > 1 and out[-2][0].isalpha() and \
                    t[0][0].islower():
                if te._hyphen_joins("".join(c for c, _k in out).split(" ")[-1],
                                    "".join(c for c, _k, _e in t)):
                    out.pop()
            else:
                out.append([" ", _joint(out[-1][1], t[0][1])])
            out += [[c, k] for c, k, _e in t]
        if "".join(c for c, _k in out) != text:
            return _uniform(text, main_span)
        keys = _even_sizes([k for _c, k in out], main_span["size"])
        return Styled(text, keys, decor, main_style(text, keys, span_style(main_span)))
    except Exception:
        return _uniform(text, main_span)        # (never let reading styles stop an edit)


def read_line(page, line):
    """Styled(text, keys, decor, main) of one line, its text exactly line_text(line)."""
    text = te.line_text(line)
    try:
        found, vecs = _read_area(page, _area([line]), [line])
        info = _line_info(line, found)
        used = set()
        decor = _decorate(line, info, vecs, used, found) + \
            _backgrounds(line, info, vecs, used)
        if "".join(c for c, _k, _e in info) != text:
            return _uniform(text, te.main_span(line))
        keys = _even_sizes([k for _c, k, _e in info], te.main_span(line)["size"])
        return Styled(text, keys, decor,
                      main_style(text, keys, span_style(te.main_span(line))))
    except Exception:
        return _uniform(text, te.main_span(line))


def read_lines(page, lines):
    """[Styled] of each of lines, as read_line reads one, the page read once for them all."""
    if not lines:
        return []
    try:
        found, vecs = _read_area(page, _area(lines), lines)
    except Exception:
        return [_uniform(te.line_text(ln), te.main_span(ln)) for ln in lines]
    used, out = set(), []
    infos = []
    for ln in lines:
        try:
            infos.append(_line_info(ln, found))
        except Exception:
            infos.append(None)          # (read as one style below)
    ok = [(ln, info) for ln, info in zip(lines, infos) if info is not None]
    try:
        bars = iter(_decorate_lines(ok, vecs, used, found))
    except Exception:
        return [_uniform(te.line_text(ln), te.main_span(ln)) for ln in lines]
    for ln, info in zip(lines, infos):
        text = te.line_text(ln)
        try:
            if info is None:
                raise ValueError("unread")
            decor = next(bars) + _backgrounds(ln, info, vecs, used)
            if "".join(c for c, _k, _e in info) != text:
                out.append(_uniform(text, te.main_span(ln)))
                continue
            keys = _even_sizes([k for _c, k, _e in info], te.main_span(ln)["size"])
            out.append(Styled(text, keys, decor,
                              main_style(text, keys, span_style(te.main_span(ln)))))
        except Exception:
            out.append(_uniform(text, te.main_span(ln)))
    return out


# ---- fonts ----------------------------------------------------------------------------
class Font(NamedTuple):
    """A font a run is written in: its name on the page, the Font, how to insert it (None:
    a built-in PDF font), whether to thicken (bold) or slant (italic) it."""
    name: str
    font: object
    source: object
    bold: bool
    italic: bool


_STYLE_END = re.compile(r"(semibold|demibold|extrabold|ultrabold|bold|black|heavy)?"
                        r"(italic|oblique)?$")


def family_key(name):
    """'ABCDEF+Arial-BoldItalicMT' -> 'arial' (normalized as text_edit._norm, the style
    words at its end taken off)."""
    n = te._norm(name or "")
    fam = _STYLE_END.sub("", n)
    return fam or n


def _style_keys(fam, bold, italic):
    if bold and italic:
        return [fam + "bolditalic", fam + "boldoblique"]
    if bold:
        return [fam + "bold"]
    if italic:
        return [fam + "italic", fam + "oblique"]
    return [fam]


def _writes(font, text):
    """font has, and draws, every letter of text (see text_edit.draws_letters)."""
    return all(font.has_glyph(ord(c)) for c in text if c not in "\n\r") and \
        te.draws_letters(font, text)


def _variant(page, fontname, bold, italic, text):
    """The same family's real bold / italic / regular as asked, embedded in the PDF (this
    page first) or installed, when it has every character of text: (name, Font, source)."""
    keys = _style_keys(family_key(fontname), bold, italic)
    if te._norm(fontname) in keys:
        return None                     # (that's the font itself)
    doc = page.parent
    pages = [page.number] + [i for i in range(min(doc.page_count, 200)) if i != page.number]
    seen = set()
    for pno in pages:
        try:
            fonts = doc.get_page_fonts(pno, full=True)
        except Exception:
            continue
        for xref, ext, _type, basefont, *_ in fonts:
            if xref in seen or ext in ("n/a", "") or te._norm(basefont) not in keys:
                continue
            seen.add(xref)
            try:
                _n, _e, _t, buf = doc.extract_font(xref)
                if not buf:
                    continue
                font = pymupdf.Font(fontbuffer=buf)
                if _writes(font, text):
                    name = te._insert_font(page, "KZ%d" % xref, fontbuffer=buf)
                    return name, font, {"fontbuffer": buf}
            except Exception:
                continue
    fonts = te._system_fonts()
    for key in keys:
        path = fonts.get(key)
        if not path:
            continue
        try:
            font = pymupdf.Font(fontfile=path)
            if _writes(font, text):
                name = te._insert_font(page, "KZS" + key[:20], fontfile=path)
                return name, font, {"fontfile": path}
        except Exception:
            continue
    return None


_BASE14 = (("helv", "hebo", "heit", "hebi"), ("tiro", "tibo", "tiit", "tibi"),
           ("cour", "cobo", "coit", "cobi"))


def _base14_for(st, bold, italic):
    name = te._base14({"font": st.font, "flags": st.flags})
    for fam in _BASE14:
        if name in fam:
            return fam[(2 if italic else 0) + (1 if bold else 0)]
    return name


def _font_style(font):
    """(bold, italic) of a font picked to write with."""
    try:
        nb, ni = natural(font.name, 0)
        return nb or bool(font.is_bold), ni or bool(font.is_italic)
    except Exception:
        return False, False


def resolve(page, st, text, family=None):
    """(Font, text) to write text in style st: see the module's notes. family: a family
    picked in Properties (or Add text's), else st.family / st.font. The text may come back
    with look-alikes for symbols no font has. Raises ValueError when nothing can write it."""
    b, i = st.bold, st.italic
    fam = family or st.family
    if fam or not st.font:
        return _resolve_family(page, fam, b, i, text, st)
    span = {"font": st.font, "flags": st.flags, "size": st.size, "color": st.color}
    nb, ni = natural(st.font, st.flags)
    if (b, i) != (nb, ni):
        v = _variant(page, st.font, b, i, text)
        if v is not None:
            return Font(v[0], v[1], v[2], False, False), text
        if (nb and not b) or (ni and not i):
            # bold (italic) taken off a bold (italic) font with no regular of its family at
            # hand: the font itself can only thicken and slant, so the built-in family's own
            # style writes it (written in its own bold font, bold off read back on: nightly
            # battery, issue #139, seed 2026113002)
            if te._winansi_ok(text):
                name = _base14_for(st, b, i)
                return Font(name, pymupdf.Font(name), None, False, False), text
            return _resolve_family(page, None, b, i, text, st)
    found, text = te._font_for(page, span, text)
    if found is None:
        name = _base14_for(st, b, i)        # the built-in family's own bold / italic
        return Font(name, pymupdf.Font(name), None, False, False), text
    name, font, source = found
    # the span's own font (embedded: KZ<xref>, or its installed copy: KZS...) is as bold
    # as the text was; a font for characters it lacks (KZUni, KZB...) is as its name says
    own = name.startswith("KZ") and not name.startswith(("KZUni", "KZB", "KZF"))
    fb, fi = (nb, ni) if own else _font_style(font)
    return Font(name, font, source, b and not fb, i and not fi), text


def _resolve_family(page, fam, b, i, text, st):
    if fam:
        if b or i:
            found = te.chosen_font(page, fam, b, i, text)
            if found is not None:
                fb, fi = _font_style(found[1])
                return Font(found[0], found[1], found[2], b and not fb, i and not fi), text
        found = te.chosen_font(page, fam, False, False, text)
        if found is not None:
            return Font(found[0], found[1], found[2], b, i), text
    if te._winansi_ok(text):
        name = te._BASE14_STYLE[(bool(b), bool(i))]
        return Font(name, pymupdf.Font(name), None, False, False), text
    found = te._unicode_font(page, text) or te._broad_font(page, text)
    if found is None:
        swapped = "".join(te.LOOKALIKES.get(c, c) for c in text)
        if swapped != text:
            return _resolve_family(page, fam, b, i, swapped, st)
        raise ValueError(tr("No font on this computer can write these characters of the "
                               "new text: {names}. Remove or replace them and try again.")
                         .format(names=", ".join(f"{c} (U+{ord(c):04X})"
                                                 for c in te._unwritable(text)[:6])))
    return Font(found[0], found[1], found[2], b, i), text


def _fallback(f):
    """A font picked only for characters the text's own font lacks."""
    return f.name.startswith(("KZUni", "KZB"))


def resolve_all(page, text, keys, family=None):
    """{Style: Font} for every style in keys, and the text and keys again (look-alikes put
    in for symbols no font has). A word whose font lacks some of its characters goes to
    another font on its own (its style with alt=1): the style's other words keep theirs.
    Raises ValueError (nothing changed) when a word can't be written."""
    groups = {}
    for c, k in zip(text, keys):
        if c != "\n":
            groups.setdefault(k, []).append(c)
    fonts, swap = {}, {}
    for k, chars in list(groups.items()):
        f, t2 = resolve(page, k, "".join(chars), family)
        if _fallback(f):
            # some word has characters the font lacks: only those words go to another font
            spans, i = [], 0
            while i < len(text):
                if keys[i] != k or text[i].isspace():
                    i += 1
                    continue
                j = i
                while j < len(text) and keys[j] == k and not text[j].isspace():
                    j += 1
                spans.append((i, j))
                i = j
            bad = [(i, j) for i, j in spans
                   if _fallback(resolve(page, k, text[i:j], family)[0])]
            if len(bad) < len(spans):
                alt = k._replace(alt=1)
                keys = list(keys)
                for i, j in bad:
                    keys[i:j] = [alt] * (j - i)
                odd = "".join(text[i:j] for i, j in bad)
                fonts[alt], t3 = resolve(page, alt, odd, family)
                if t3 != odd:
                    swap[alt] = True
                chars = [c for c, kk in zip(text, keys) if kk == k and c != "\n"]
                f, t2 = resolve(page, k, "".join(chars), family)
        fonts[k] = f
        if t2 != "".join(chars):
            swap[k] = _swapper(k, t2)
    if swap:
        t, ks = [], []
        for c, k in zip(text, keys):
            r = swap[k](c) if k in swap else c
            t.append(r)
            ks += [k] * len(r)
        text, keys = "".join(t), ks
    return fonts, text, keys


def _swapper(k, written):
    """How te._font_for changed the letters of style k's text (written: what it gave back),
    one letter at a time: Wingdings' symbols under its symbol table's codes, or as the
    Unicode symbols they are; look-alikes for symbols few fonts have."""
    if any(0xF020 < ord(c) < 0xF100 for c in written) and te._dingbats({"font": k.font}):
        return lambda c: chr(0xF000 + ord(c)) if 0x20 < ord(c) < 0x100 else c
    if te._dingbats({"font": k.font}):
        return lambda c: te.LOOKALIKES.get(te.WINGDINGS.get(c, c), te.WINGDINGS.get(c, c))
    return lambda c: te.LOOKALIKES.get(c, c)


def used_name(fonts, main):
    """The font name to report for styled text written with fonts ({Style: Font}): the
    main style's; when that's a built-in PDF font but another run's font was embedded, that
    one (Save then keeps only the letters used)."""
    name = fonts[main].name
    if not name.startswith("KZ"):
        name = next((f.name for f in fonts.values() if f.name.startswith("KZ")), name)
    return name


def reinsert(page, fonts):
    """Applying the redaction drops fonts no text uses yet: add them again. Returns
    {Style: Font} with the names to write with."""
    done, out = {}, {}
    for k, f in fonts.items():
        if f.source is None:
            out[k] = f
            continue
        key = (f.name, id(f.source))
        if key not in done:
            done[key] = te._insert_font(page, f.name, **f.source)
        out[k] = f._replace(name=done[key])
    return out


# ---- underline and strikethrough metrics ------------------------------------------------
_DECO_CACHE = {}
_BASE14_DECO = {"helv": (0.1, 0.05, 0.26), "tiro": (0.1, 0.05, 0.22),
                "cour": (0.1, 0.05, 0.21)}


def _sfnt(buf):
    """(underline center below the baseline, its thickness, strikethrough center above
    the baseline) in units of the font size, from a TrueType / OpenType font's own tables
    (post, OS/2, head), or None."""
    if not buf or len(buf) < 12:
        return None
    off = 0
    if buf[:4] == b"ttcf":
        off = struct.unpack(">I", buf[12:16])[0]
    n = struct.unpack(">H", buf[off + 4:off + 6])[0]
    tables = {}
    for k in range(min(n, 200)):
        rec = off + 12 + 16 * k
        tag = bytes(buf[rec:rec + 4])
        o, ln = struct.unpack(">II", buf[rec + 8:rec + 16])
        tables[tag] = (o, ln)
    if b"head" not in tables:
        return None
    o = tables[b"head"][0]
    upem = struct.unpack(">H", buf[o + 18:o + 20])[0] or 1000
    under, thick, strike = 0.1, 0.05, 0.26
    if b"post" in tables:
        o = tables[b"post"][0]
        pos, th = struct.unpack(">hh", buf[o + 8:o + 12])
        if th > 0:
            thick = th / upem
        if pos:
            under = -pos / upem + thick / 2
    if b"OS/2" in tables:
        o, ln = tables[b"OS/2"]
        ver = struct.unpack(">H", buf[o:o + 2])[0]
        ssize, spos = struct.unpack(">hh", buf[o + 26:o + 30])
        xh = struct.unpack(">h", buf[o + 86:o + 88])[0] if ver >= 2 and ln >= 88 else 0
        if xh > 0:
            strike = xh / upem / 2
        elif spos > 0:
            strike = spos / upem - max(ssize, 0) / upem / 2
    return under, thick, strike


def deco_metrics(f):
    """(underline offset, thickness, strikethrough offset) x size for a Font."""
    key = f.name if f.source is None else (f.name, len(getattr(f.font, "buffer", b"") or b""))
    if key in _DECO_CACHE:
        return _DECO_CACHE[key]
    got = None
    if f.source is None:
        for fam in _BASE14:
            if f.name in fam:
                got = _BASE14_DECO[fam[0]]
    else:
        try:
            got = _sfnt(f.font.buffer)
        except Exception:
            got = None
    under, thick, strike = got or (0.1, 0.05, 0.26)
    got = (min(0.2, max(0.08, under)), min(0.08, max(0.045, thick)),
           min(0.4, max(0.15, strike)))
    _DECO_CACHE[key] = got
    return got


# ---- writing ----------------------------------------------------------------------------
def _rgb(color):
    return tuple(c / 255 for c in pymupdf.sRGB_to_rgb(color))


# ---- right to left (1.19): right_to_left.py ----------------------------------------------
class Laid(list):
    """pieces() of a row with right-to-left letters, laid out by MuPDF (right_to_left.py):
    the same pieces, stretched to its laid-out length, with the row and its paragraph's
    direction for write_row."""
    row = ()
    rtl = False


def _laid_out(row, fonts, rtl):
    """right_to_left.lay_out of a row ([(char, key)])."""
    runs = []
    for text, k in _groups(row):
        f = fonts[k]
        # (a font picked only for letters the text's font lacks: MuPDF's own Arabic or
        # Hebrew font writes them instead, the same on every computer, made bold or italic
        # as write_row makes a font that has no bold or italic of its own. Underlines,
        # strikethrough lines and backgrounds: write_row draws them, as it does for every
        # row, so they read back the same way)
        buf = None if _fallback(f) else getattr(f.font, "buffer", None)
        runs.append(rtl_text.Run(text, "font-size: %gpx" % k.size, int(k.color),
                                 (f.name, buf) if buf else None,
                                 bool(f.bold or (buf is None and k.bold)),
                                 bool(f.italic or (buf is None and k.italic)), k.alpha == 0))
    return rtl_text.lay_out(runs, rtl)


def direction(rotate):
    """(along, down) unit vectors in unrotated page space for an insert_text rotation."""
    a = math.radians(rotate)
    d = (round(math.cos(a), 6), round(-math.sin(a), 6))
    return d, (-d[1], d[0])


def _width(fonts, key, text):
    return fonts[key].font.text_length(text, fontsize=key.size) * key.stretch


def _stretch_along(d, k):
    """A morph matrix stretching by k along direction d (a unit vector, page space)."""
    dx, dy = d
    return pymupdf.Matrix(1 + (k - 1) * dx * dx, (k - 1) * dx * dy, (k - 1) * dx * dy,
                          1 + (k - 1) * dy * dy, 0, 0)


def _groups(chars):
    """Consecutive (char, key) pairs in the same style: [(text, key)]."""
    out = []
    for c, k in chars:
        if out and out[-1][1] == k:
            out[-1][0].append(c)
        else:
            out.append(([c], k))
    return [("".join(t), k) for t, k in out]


def _split(chars, sep):
    """chars split at sep: (parts, the separators' keys)."""
    parts, seps, cur = [], [], []
    for c, k in chars:
        if c == sep:
            parts.append(cur)
            seps.append(k)
            cur = []
        else:
            cur.append((c, k))
    parts.append(cur)
    return parts, seps


def wrap(chars, fonts, width=None, indent=0.0):
    """Greedy word wrap of styled text (chars: [(char, key)]) to width points (None: only
    at line breaks), measuring each run in its own font: [(row chars, first, last)], first
    and last of each paragraph (a "\\n" starts one); the first line indent points in."""
    rows = []
    for part in _split(chars, "\n")[0]:
        if width is None:
            rows.append((part, True, True))
            continue
        words, spaces = _split(part, " ")
        out, cur, cur_w = [], [], 0.0
        for n, w in enumerate(words):
            ww = sum(_width(fonts, k, c) for c, k in w)
            sp = spaces[n - 1] if n else None
            sw = _width(fonts, sp, " ") if sp is not None else 0.0
            room = width - indent if not out else width
            if cur and cur_w + sw + ww > room:
                out.append(cur)
                cur, cur_w = list(w), ww
            elif cur:
                cur = cur + [(" ", sp)] + list(w)
                cur_w += sw + ww
            else:
                cur, cur_w = list(w), ww
        out.append(cur)
        rows += [(r, i == 0, i == len(out) - 1) for i, r in enumerate(out)]
    return rows


def strip_row(row):
    a, b = 0, len(row)
    while a < b and row[a][0] == " ":
        a += 1
    while b > a and row[b - 1][0] == " ":
        b -= 1
    return row[a:b]


def _laid_spans(row, laid):
    """Pieces (text, key, a0, a1, True) of a row MuPDF laid out, where they're drawn: each
    run of letters in one style that sits together (a run read right to left inside a line
    read left to right can be in two places), along from the row's start, its spaces at
    the ends left out. For its underlines, strikethrough lines and backgrounds."""
    marks = [(e[0] - laid.a0, e[1] - laid.a0, i) for i, e in enumerate(laid.extents)
             if e is not None and not row[i][0].isspace()]
    marks.sort()
    out = []
    for a0, a1, i in marks:
        c, k = row[i]
        last = out[-1] if out else None
        if last is not None and last[1] == k and a0 <= last[3] + 0.6 * k.size:
            out[-1] = (last[0] + c, k, last[2], max(last[3], a1), True)
        else:
            out.append((c, k, a0, a1, True))
    return out


def pieces(row, fonts, spread=None, rtl=None):
    """[(text, key, a0, a1, written)] of a row from its start (points along the text);
    spread: the room to justify it to (its words spread to fill it). A row with
    right-to-left letters is laid out by MuPDF (Laid: not spread); rtl: its paragraph reads
    right to left (None: as the row's own first letter with a direction says)."""
    text = "".join(c for c, _k in row)
    if rtl_text.has_rtl(text):
        if rtl is None:
            rtl = rtl_text.rtl_paragraph(text)
        laid = _laid_out(row, fonts, rtl)
        if laid is not None:
            # (the pieces as measured one by one, stretched to the laid-out length: where
            # its runs lie along it isn't known, only where the row starts and ends)
            plain = _measured(row, fonts)
            total = plain[-1][3] if plain else 0.0
            k = laid.length / total if total > 0 else 1.0
            out = Laid((t, kk, a0 * k, a1 * k, w) for t, kk, a0, a1, w in plain)
            out.row, out.rtl = list(row), rtl
            return out
    return _measured(row, fonts, spread)


def _measured(row, fonts, spread=None):
    """pieces() measured in each run's own font."""
    out = []
    if spread is not None:
        words, spaces = _split(row, " ")
        if len(words) > 1:
            widths = [sum(_width(fonts, k, c) for c, k in w) for w in words]
            gap = (spread - sum(widths)) / (len(words) - 1)
            a = 0.0
            for n, w in enumerate(words):
                for text, k in _groups(w):
                    wd = _width(fonts, k, text)
                    out.append((text, k, a, a + wd, True))
                    a += wd
                if n < len(spaces):
                    out.append((" ", spaces[n], a, a + gap, False))
                    a += gap
            return out
    a = 0.0
    for text, k in _groups(row):
        wd = _width(fonts, k, text)
        out.append((text, k, a, a + wd, True))
        a += wd
    return out


def _shear(d, n):
    """The slant (synthetic italic) as an insert_text morph matrix: along the text, the
    top of each letter leans forward."""
    t = SHEAR
    return pymupdf.Matrix(1 + t * n[0] * d[0], t * n[0] * d[1], t * n[1] * d[0],
                          1 + t * n[1] * d[1], 0, 0)


def write_row(shape, origin, rotate, row_pieces, fonts):
    """Write a row's pieces from origin (its baseline's start, unrotated page space) in the
    direction of rotate (degrees; any angle: a diagonal watermark's, 1.12), with their
    underlines and strikethrough lines."""
    d, n = direction(rotate)
    quarter = abs((rotate + 45) % 90 - 45) < 0.01
    origin = pymupdf.Point(origin)

    def at(a, c=0.0):
        return pymupdf.Point(origin.x + d[0] * a + n[0] * c, origin.y + d[1] * a + n[1] * c)
    if isinstance(row_pieces, Laid):
        laid = _laid_out(row_pieces.row, fonts, row_pieces.rtl)
        if laid is not None:
            spans = _laid_spans(row_pieces.row, laid) if quarter else []
            for p in spans:
                if p[1].back >= 0:
                    _background(shape, at, [p], fonts)
            rtl_text.place(shape.page, origin, rotate, laid,
                           {fonts[k].name for _c, k in row_pieces.row})
            for p in spans:
                for kind in ("underline", "strike"):
                    if getattr(p[1], kind) and p[1].alpha > 0:
                        _bar(shape, at, kind, [p], fonts)
            return
    # backgrounds first, under the letters. (Backgrounds, underlines and strikethrough lines
    # only on level text and text turned by quarters: at another angle, a diagonal
    # watermark's, a bar is a slanted shape the page can't be read back from, and it was
    # drawn as the square around it.)
    group = []
    for p in (list(row_pieces) + [None]) if quarter else ():
        on = p is not None and p[1].back >= 0
        if group and (not on or p[1].back != group[0][1].back):
            _background(shape, at, group, fonts)
            group = []
        if on:
            group.append(p)
    for text, k, a0, _a1, written in row_pieces:
        if not written or not text:
            continue
        f = fonts[k]
        pt = at(a0)
        rgb = _rgb(k.color)
        kw = {"fontsize": k.size, "fontname": f.name, "color": rgb}
        turn = None
        if quarter:
            kw["rotate"] = int(round(rotate)) % 360
            if k.stretch != 1.0:
                turn = _stretch_along(d, k.stretch)
                kw["morph"] = (pt, turn)
        else:
            # (insert_text turns only by quarters; a stretch along the level text first)
            turn = pymupdf.Matrix(rotate)
            if k.stretch != 1.0:
                turn = pymupdf.Matrix(k.stretch, 1) * turn
            kw["morph"] = (pt, turn)
        if f.bold:
            kw.update(render_mode=2, fill=rgb, border_width=STROKE)
        if k.alpha == 0:
            # invisible letters (an OCR layer's, hidden words) stay invisible: written in
            # every color, they showed what the page hid
            kw["render_mode"] = 3
        elif k.alpha < 255:
            kw.update(fill_opacity=k.alpha / 255, stroke_opacity=k.alpha / 255)
        if f.italic:
            kw["morph"] = (pt, _shear(d, n) if turn is None else turn * _shear(d, n))
        shape.insert_text(pt, text, **kw)
    for kind in ("underline", "strike") if quarter else ():
        group = []
        for p in list(row_pieces) + [None]:
            on = p is not None and getattr(p[1], kind) and p[1].alpha > 0
            if group and (not on or p[1].color != group[0][1].color or
                          p[1].alpha != group[0][1].alpha):
                _bar(shape, at, kind, group, fonts)
                group = []
            if on:
                group.append(p)


def _bar(shape, at, kind, group, fonts):
    while group and group[-1][0].isspace() and len(group) > 1:
        group = group[:-1]              # (not under the spaces a row ends with)
    while group and group[0][0].isspace() and len(group) > 1:
        # (nor the ones it starts with: a bar from a space on isn't read back as the
        # letters', " . . . ." struck through read as not; random battery, seed 41)
        group = group[1:]
    k = group[0][1]
    size = max(p[1].size for p in group)
    under, thick, strike = deco_metrics(fonts[k])
    mid = under * size if kind == "underline" else -strike * size
    half = thick * size / 2
    a0, a1 = group[0][2], group[-1][3]
    # (a piece's own spaces at the ends left out too: the bar runs from the first letter to
    # the last, as it's read back)
    first, last = group[0], group[-1]
    lead = len(first[0]) - len(first[0].lstrip())
    if 0 < lead < len(first[0]):
        a0 += _width(fonts, first[1], first[0][:lead])
    trail = len(last[0]) - len(last[0].rstrip())
    if 0 < trail < len(last[0]):
        a1 -= _width(fonts, last[1], last[0][len(last[0]) - trail:])
    pts = [at(a0, mid - half), at(a1, mid - half), at(a0, mid + half), at(a1, mid + half)]
    r = pymupdf.Rect(min(p.x for p in pts), min(p.y for p in pts),
                     max(p.x for p in pts), max(p.y for p in pts))
    shape.draw_rect(r)
    shape.finish(color=None, fill=_rgb(k.color), width=0, fill_opacity=k.alpha / 255)


BACK_GS = "KZMul"                 # the graphics state a background is drawn with (Multiply)


def _multiply_gs(page):
    """The page's /KZMul graphics state (blend mode Multiply), added when it has none (as
    PyMuPDF adds the ones for opacity, Page._set_opacity)."""
    m = pymupdf.mupdf
    obj = pymupdf._as_pdf_page(page.this).obj()
    res = m.pdf_dict_get(obj, m.pdf_new_name("Resources"))
    if not res.m_internal:
        res = m.pdf_dict_put_dict(obj, m.pdf_new_name("Resources"), 2)
    extg = m.pdf_dict_get(res, m.pdf_new_name("ExtGState"))
    if not extg.m_internal:
        extg = m.pdf_dict_put_dict(res, m.pdf_new_name("ExtGState"), 2)
    if not m.pdf_dict_gets(extg, BACK_GS).m_internal:
        gs = m.pdf_new_dict(m.pdf_get_bound_document(obj), 2)
        m.pdf_dict_put(gs, m.pdf_new_name("BM"), m.pdf_new_name("Multiply"))
        m.pdf_dict_puts(extg, BACK_GS, gs)
    return BACK_GS


def _background(shape, at, group, fonts):
    """A run's background: a filled box behind its letters, multiplied with the page."""
    while group and group[-1][0].isspace() and len(group) > 1:
        group = group[:-1]              # (not behind the spaces a row ends with)
    while group and group[0][0].isspace() and len(group) > 1:
        group = group[1:]
    k = group[0][1]
    size = max(p[1].size for p in group)
    a0, a1 = group[0][2], group[-1][3]
    top, bottom = -0.9 * size, 0.25 * size
    pts = [at(a0, top), at(a1, top), at(a0, bottom), at(a1, bottom)]
    r = pymupdf.Rect(min(p.x for p in pts), min(p.y for p in pts),
                     max(p.x for p in pts), max(p.y for p in pts))
    shape.draw_rect(r)
    shape.draw_cont = "/%s gs\n" % _multiply_gs(shape.page) + shape.draw_cont
    shape.finish(color=None, fill=_rgb(k.back), width=0)


def fix_spaces(page, fonts):
    seen = set()
    for f in fonts.values():
        if f.source is not None and f.name not in seen:
            seen.add(f.name)
            te._fix_spaces(page, f.name, f.font)


def row_size(row, size):
    """The largest letter size in a row ([(char, key)]); size when it has no letters."""
    return max((k.size for c, k in row if not c.isspace()), default=size)


def advance(step, size, prev, cur):
    """Baseline to baseline before a row whose largest letters are cur points, after one
    whose largest are prev, in text of size points set step apart: step, or more when words
    made larger (Larger text) would run into the row above (they overlapped it: the step
    stayed the text's). (A tall row's letters rise about 0.8 of their size, the row above
    hangs about 0.22 of its size below its baseline.)"""
    need = 0.8 * cur + 0.22 * prev + 0.1 * size
    return step if need <= step else need


def directions(rows):
    """For wrap()'s rows: whether each one's paragraph reads right to left
    (right_to_left.rtl_paragraph of the whole paragraph)."""
    out, para = [], []
    for row, first, last in rows:
        para.append(row)
        if last:
            rtl = rtl_text.rtl_paragraph("".join(c for r in para for c, _k in r))
            out += [rtl] * len(para)
            para = []
    if para:
        out += [rtl_text.rtl_paragraph("".join(c for r in para for c, _k in r))] * len(para)
    return out


def write_lines(page, origin, rotate, chars, fonts, step, wrap_width=None, end=None):
    """Write styled text from origin (the first baseline's start), lines step points apart
    (farther where words in larger letters need the room), left-aligned, wrapped to
    wrap_width (None: only at line breaks); a paragraph reading right to left is
    right-aligned: to end (points along from origin), else wrap_width, else the longest
    line. Returns [(baseline offset from
    the first, first, last, length, start)] of each line written, first / last of its
    paragraph (added_text marks them), start: where along it begins."""
    d, n = direction(rotate)
    shape = page.new_shape()
    o = pymupdf.Point(origin)
    size = step / 1.2
    rows = wrap(chars, fonts, wrap_width)
    rtl = directions(rows)
    laid = []
    for k, (row, first, last) in enumerate(rows):
        row = strip_row(row) if wrap_width else row
        laid.append((row, first, last, pieces(row, fonts, rtl=rtl[k])))
    right = end if end is not None else \
        wrap_width or max((ps[-1][3] for *_r, ps in laid if ps), default=0.0)
    at, prev = 0.0, None
    out = []
    for k, (row, first, last, ps) in enumerate(laid):
        cur = row_size(row, size)
        if prev is not None:
            at += advance(step, size, prev, cur)
        prev = cur
        length = ps[-1][3] if ps else 0.0
        start = right - length if rtl[k] else 0.0
        pt = pymupdf.Point(o.x + n[0] * at + d[0] * start, o.y + n[1] * at + d[1] * start)
        write_row(shape, pt, rotate, ps, fonts)
        out.append((at, first, last, length, start))
    shape.commit(True)
    fix_spaces(page, fonts)
    return out
