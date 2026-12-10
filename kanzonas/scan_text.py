"""Editing text on a scanned page so the result looks like the scan.

A scanned page is a picture of the paper with an invisible text layer laid over it by OCR (the
scanner's or KanzonasPDF's own). Editing that text layer alone leaves the old words showing in
the picture, so the new text would be printed over them. Instead, for a line on a scanned page:

1. find the old line's letters in the picture (its extent, the paper color around it and the
   ink color of its letters), without taking ruled lines of a form or a neighboring line;
2. find the font that reproduces them: the old words are drawn in each candidate font (the
   standard PDF fonts and common installed ones, regular and bold) at the size that gives the
   same width, and compared with the scanned letters; the closest shape wins, with its size
   and baseline;
3. replace_line() then covers the old letters with the paper color and writes the new text in
   that font, size and color on that baseline. It stays real text: search and Edit text keep
   working.

The scanned typeface can't be named from a picture, so the result is the closest of the fonts
available, not necessarily the original one.
"""

import numpy as np
import pymupdf

ZOOM = 4                 # analysis resolution: 288 dpi, about what scanners use
REF_SIZE = 40.0          # candidate fonts are drawn at this size, then scaled
MIN_CHARS = 3            # fewer letters than this can't tell fonts apart
INK_STEP = 60            # gray levels below the paper that count as a letter (for the color)
MARK_STEP = 25           # ... as something printed, faint letter edges included (extent)
FAINT_STEP = 12          # ... as a faint ruled line of a form
RULE_BRIDGE = 1          # pixels: a ruled line broken by no wider gaps is one line (pinholes)
GAMMA = 2.2              # scanners store gray gamma-encoded
SURE = 0.65              # below this match score the old words (OCR text) don't fit the letters
MIN_STRETCH, MAX_STRETCH = 0.5, 1.6   # how much narrower or wider a font may be written
BOLD_STROKE = 0.112      # letters whose strokes are this thick (share of the size) are bold:
                         # regular typefaces' stems measure 0.07-0.11, bold ones' 0.12-0.16
THIN_STROKE = 0.06       # thinner than any typeface's stems: letters printed hollow (a poor
                         # copy of a heading) or a wrong size; the weight is left to the ink
HOLLOW_GAIN = 1.6        # strokes this much thicker with their pinholes filled: letters printed
                         # hollow, outlined and hatched inside (a poor copy of bold letters)
SPECK_PT2 = 1.2          # a dot of ink this small (square points) on its own is a speck, and
SHADED = 0.02            # specks over this share of the picture around a line: a shading
                         # printed as dots (a shaded box on a form); they aren't letters
LEAN_DEG = 6             # letters leaning this far (degrees) are italic: italics lean 8-16
LEAN_MOST = 16           # (further, it's slanted strokes: a "7", a "/"),
LEAN_GAIN = 1.08         # when leaning them back lines up their stems this much better
WORD_LEAN_GAIN = 1.1     # (for one word of at least 3 letters, which has fewer stems)
FEW_LETTERS = 8          # a line this short has few strokes: a pixel's blur moves them much
                         # (bold by its strokes only when its ink says so too)
WORD_STEP = 1.35         # a line's bold words' strokes are this much thicker than its others,
WORD_MARGIN = 1.15       # and each word this far past BOLD_STROKE (thicker or thinner) to
                         # differ from its line: a short word's strokes are few, a pixel of
                         # blur moves them much

# Candidate fonts: (key, label, kind, bold, italic, how to get it). Built-in PDF fonts always
# exist; the installed ones are used when present (normalized names as in text_edit._norm).
BUILTIN = [("helv", "Helvetica", "sans", False, False), ("hebo", "Helvetica", "sans", True, False),
           ("heit", "Helvetica", "sans", False, True),
           ("tiro", "Times", "serif", False, False), ("tibo", "Times", "serif", True, False),
           ("tiit", "Times", "serif", False, True),
           ("cour", "Courier", "mono", False, False), ("cobo", "Courier", "mono", True, False)]
INSTALLED = [("Arial", "sans"), ("Calibri", "sans"), ("Segoe UI", "sans"), ("Verdana", "sans"),
             ("Tahoma", "sans"), ("Century Gothic", "sans"), ("Trebuchet MS", "sans"),
             ("Aptos", "sans"), ("Arial Narrow", "sans"), ("Franklin Gothic Book", "sans"),
             ("Times New Roman", "serif"), ("Cambria", "serif"), ("Georgia", "serif"),
             ("Garamond", "serif"), ("Book Antiqua", "serif"), ("Courier New", "mono"),
             ("Consolas", "mono")]


# ---- is this a scanned line? ------------------------------------------------------------------

def _invisible(span):
    """True for OCR text: drawn invisibly (text render mode 3)."""
    return span.get("alpha", 255) == 0


def scanned_page(page):
    """True when a picture covers most of the page and most of its text is invisible (an OCR
    layer): a scanned page. Born-digital pages with a background picture don't count."""
    try:
        area = page.rect.width * page.rect.height
        if not any(pymupdf.Rect(i["bbox"]).get_area() >= 0.5 * area
                   for i in page.get_image_info()):
            return False
        seen = hidden = 0
        flags = pymupdf.TEXTFLAGS_DICT & ~pymupdf.TEXT_PRESERVE_IMAGES
        for b in page.get_text("dict", flags=flags)["blocks"]:
            for ln in b.get("lines", []):
                for s in ln["spans"]:
                    n = len(s["text"].strip())
                    seen += n
                    hidden += n if _invisible(s) else 0
        return seen > 0 and hidden * 2 >= seen
    except Exception:
        return False


# ---- the old line in the picture --------------------------------------------------------------

def _picture_only(page):
    """A one-page copy of the page without its text and rotation: what the scan shows."""
    tmp = pymupdf.open()
    tmp.insert_pdf(page.parent, from_page=page.number, to_page=page.number, annots=False)
    tp = tmp[0]
    tp.set_rotation(0)
    tp.add_redact_annot(tp.rect, fill=False)
    tp.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_NONE,
                        graphics=pymupdf.PDF_REDACT_LINE_ART_NONE,
                        text=pymupdf.PDF_REDACT_TEXT_REMOVE)
    return tmp


def _upright(line):
    """A rotation matrix that turns the line's direction into left-to-right."""
    d = pymupdf.Point(line["dir"])
    for deg in (0, 90, 180, 270):
        m = pymupdf.Matrix(deg)
        v = d * m
        if v.x > 0.9:
            return m
    return pymupdf.Matrix(0)


class _View:
    """The picture around a line, turned so the text runs left to right, as gray / RGB arrays,
    with the mapping back to page coordinates."""

    def __init__(self, page, clip, turn):
        m = turn * pymupdf.Matrix(ZOOM, ZOOM)
        pm = page.get_pixmap(matrix=m, clip=clip, alpha=False, annots=False,
                             colorspace=pymupdf.csRGB)
        a = np.frombuffer(pm.samples, np.uint8).reshape(pm.height, pm.stride)
        self.rgb = a[:, :pm.width * 3].reshape(pm.height, pm.width, 3).astype(np.int16)
        self.gray = self.rgb.mean(axis=2)
        self._shift = pymupdf.Point(pm.x, pm.y)          # the pixmap's place in matrix space
        self._back = ~m
        self._to = m

    def to_page(self, x, y):
        return (pymupdf.Point(x, y) + self._shift) * self._back

    def rect_to_page(self, x0, y0, x1, y1):
        a, b = self.to_page(x0, y0), self.to_page(x1, y1)
        return pymupdf.Rect(min(a.x, b.x), min(a.y, b.y), max(a.x, b.x), max(a.y, b.y))

    def to_px(self, pt):
        return pymupdf.Point(pt) * self._to - self._shift


def _longest_run(row, bridge=0, solid=0.9):
    """The longest run of True in row, over gaps of no more than bridge where the runs joined
    are at least solid ink (a line a copier printed with pinholes is one run; a row of
    letters close together isn't, its gaps many)."""
    edges = np.flatnonzero(np.diff(np.r_[0, np.asarray(row, bool).view(np.int8), 0]))
    if not len(edges):
        return 0
    starts, ends = edges[::2], edges[1::2]
    lengths = ends - starts
    best, a, ink = int(lengths.max()), starts[0], 0
    for i in range(len(starts)):
        if i and starts[i] - ends[i - 1] > bridge:
            a, ink = starts[i], 0
        ink += lengths[i]
        if ink >= solid * (ends[i] - a):
            best = max(best, int(ends[i] - a))
    return best


def _short_runs(rows, longest):
    """rows (a True/False array) without its runs across longer than longest, nor the ink
    a row or two above and below them (a printed line's blurred edges, broken into bits)."""
    long = np.zeros_like(rows)
    for r, out in zip(rows, long):
        edges = np.flatnonzero(np.diff(np.r_[0, r.view(np.int8), 0]))
        for a, b in zip(edges[::2], edges[1::2]):
            if b - a > longest:
                out[a:b] = True
    if not long.any():
        return rows
    near = long.copy()
    for k in (1, 2):
        near[k:] |= long[:-k]
        near[:-k] |= long[k:]
    return rows & ~near


def _unshaded(mark):
    """mark without the dots of a shading printed as dots (see SHADED), which would be taken
    for the letters' ink and make them taller than they are; as it is when there's none."""
    if not mark.any():
        return mark
    import cv2
    _n, labels, stats, _ = cv2.connectedComponentsWithStats(mark.astype(np.uint8),
                                                            connectivity=8)
    area = stats[1:, cv2.CC_STAT_AREA]
    small = area <= SPECK_PT2 * ZOOM * ZOOM
    if area[small].sum() < SHADED * mark.size:
        return mark
    return np.r_[False, ~small][labels]


def _find_ink(view, box_px, base_y, short=False):
    """The old line's letters in the picture: (x0, y0, x1, y1) pixel box of them, the cover
    boxes (the same, minus rows a ruled line runs through), paper and ink colors (0-1 RGB),
    and the binary letter mask inside the box. None when nothing is printed there.
    base_y: the text layer's baseline (pixels), to tell the line from its neighbors.
    short: a line of a letter or two, whose body is all its inked rows (in one letter the
    rows dense with ink can be a small part of it: the top bar of a "7")."""
    gray = view.gray
    hgt, wid = gray.shape
    paper = float(np.percentile(gray, 90))
    mark = _unshaded(gray < paper - MARK_STEP)
    faint = gray < paper - FAINT_STEP
    x0 = max(0, int(box_px.x0))
    x1 = min(wid, int(np.ceil(box_px.x1)))
    y0 = max(0, int(box_px.y0))
    y1 = min(hgt, int(np.ceil(box_px.y1)))
    if x1 - x0 < 2 or y1 - y0 < 2 or not mark[y0:y1, x0:x1].any():
        return None

    # a letter's bar is never longer than the line is tall: in a line of a letter or two, a
    # run across most of it is the letter's own (the middle bar of a "6"), not a rule
    letter = 1.2 * (y1 - y0)

    def is_rule(y, a, b):                   # one unbroken faint run across most of the line
        return _longest_run(faint[y, a:b], RULE_BRIDGE) > max(0.6 * (b - a), letter)

    # The line's body (its lowercase letters, or capitals): the band of rows dense with ink
    # whose bottom is nearest the text layer's baseline. OCR boxes often reach into the
    # lines above and below, and tightly set lines have no blank row between them.
    counts = np.array([0 if is_rule(y, x0, x1) else int(mark[y, x0:x1].sum())
                       for y in range(y0, y1)])
    if not counts.any():
        return None
    # 1) the cluster of inked rows around the baseline: lines are parted by nearly empty rows
    inked = counts > 0.03 * counts.max()
    clusters, start = [], None
    for i, v in enumerate(list(inked) + [False]):
        if v and start is None:
            start = i
        elif not v and start is not None:
            clusters.append((start, i))
            start = None
    b = base_y - y0

    def dist(c):
        return 0 if c[0] <= b <= c[1] + 2 else min(abs(c[0] - b), abs(c[1] - b))
    # the line itself: the one with most ink near the baseline (a text layer written by
    # another program, or an earlier edit, may sit a little off the scan's own baseline)
    near = [c for c in clusters if dist(c) <= 0.6 * (y1 - y0)] or [min(clusters, key=dist)]
    c0, c1 = max(near, key=lambda c: int(counts[c[0]:c[1]].sum()))
    # 2) its body: from the first to the last row dense with ink (the top and bottom of the
    # lowercase letters: their curves, serifs and bars)
    sub = counts[c0:c1]
    dense = np.nonzero(sub > 0 if short else sub >= 0.4 * sub.max())[0]
    by0, by1 = y0 + c0 + int(dense[0]), y0 + c0 + int(dense[-1]) + 1
    body = max(1, by1 - by0)
    h_px = max(4.0, body / 0.52)            # about the font size: x-height is about half of it
    cols = np.nonzero(mark[by0:by1, x0:x1].any(axis=0))[0]
    x0, x1 = x0 + int(cols[0]), x0 + int(cols[-1]) + 1
    y0, y1 = by0, by1

    def text_row(y):
        return mark[y, x0:x1].any() and not is_rule(y, x0, x1)
    # ascenders and descenders: rows with ink next to the body, no further than they reach
    lo, hi = max(0, by0 - int(0.6 * body) - 1), min(hgt, by1 + int(0.55 * body) + 1)
    while y0 > lo and text_row(y0 - 1):
        y0 -= 1
    while y1 < hi and text_row(y1):
        y1 += 1
    # (stopped by a line drawn under the text, an underline: the descenders crossing it are
    # cut off, and the letters come out shorter than they are)
    ruled = any(y < hgt and mark[y, x0:x1].any() and is_rule(y, x0, x1)
                for y in (y1, y1 + 1))
    # sideways over letter and word gaps (a gap wider than half the line height ends it)
    gap = max(2, int(0.5 * h_px))
    keep = [y for y in range(y0, y1) if not is_rule(y, x0, x1)]
    # (not along a line drawn on from the text: "Name: ____" ends at the colon. Its piece in
    # the box is short, but no letter's bar is longer than the line is tall)
    cols = _short_runs(mark[keep] if keep else mark[y0:y1], letter).any(axis=0)
    while True:
        ahead = np.nonzero(cols[x1:x1 + gap])[0]
        if not len(ahead):
            break
        x1 += int(ahead[-1]) + 1
    while x0 > 0 and cols[x0 - 1]:
        x0 -= 1
    core = (x0, y0, x1, y1)
    # a small margin of paper takes the scanner's halo along, never a neighbor's ink or a rule
    for _ in range(max(1, int(0.15 * h_px))):
        if y0 > lo and not mark[y0 - 1, x0:x1].any() and not is_rule(y0 - 1, x0, x1):
            y0 -= 1
        if y1 < hi and not mark[y1, x0:x1].any() and not is_rule(y1, x0, x1):
            y1 += 1
        if x1 < wid and not mark[y0:y1, x1].any():
            x1 += 1
        if x0 > 0 and not mark[y0:y1, x0 - 1].any():
            x0 -= 1
    # cover bands: every row but those a ruled line runs through (and its neighbors)
    rule = np.array([is_rule(y, x0, x1) for y in range(y0, y1)], bool)
    if rule.any():
        rule = rule | np.r_[rule[1:], False] | np.r_[False, rule[:-1]]
    bands, start = [], None
    for i, r in enumerate(list(rule) + [True]):
        if not r and start is None:
            start = i
        elif r and start is not None:
            bands.append((x0, y0 + start, x1, y0 + i))
            start = None
    found = {"core": core, "bands": bands, "paper_level": paper, "mark": mark, "ruled": ruled,
             "paper": None, "color": None, "body": body, "h_px": h_px}
    paper_rgb = np.median(view.rgb[~mark].reshape(-1, 3), axis=0) if (~mark).any() else \
        np.array([255, 255, 255])
    found["paper"] = tuple(float(c) / 255 for c in paper_rgb)
    if not _letters(view, found, core):
        return None
    return found


def _letters(view, found, core):
    """Measure the letters inside core (pixel box): their color, their shape as a mask cut
    halfway between paper and ink, and how much ink they hold (blur spreads ink but keeps its
    amount, once the scanner's gamma-encoded gray is turned back into light). False when
    there's no ink there."""
    x0, y0, x1, y1 = core
    paper = found["paper_level"]
    g = view.gray[y0:y1, x0:x1]
    sub_ink = g < paper - INK_STEP
    letters = view.rgb[y0:y1, x0:x1][sub_ink]
    if len(letters) == 0:
        return False
    lum = letters.mean(axis=1)
    darkest = float(lum.min())
    text_rgb = np.median(letters[lum <= (darkest + paper) / 2], axis=0)
    # the letters' box where they are half dark: blur widens the faint edge on every side,
    # this box is where a crisp font's letters would end
    mask = g < (darkest + paper) / 2
    rows, cols = np.nonzero(mask.any(axis=1))[0], np.nonzero(mask.any(axis=0))[0]
    if not len(rows):
        return False
    r0, r1, k0, k1 = int(rows[0]), int(rows[-1]) + 1, int(cols[0]), int(cols[-1]) + 1
    # how much ink, over the letters' whole area (blurred halo included): blur moves ink but
    # keeps its amount. Measured this way, regular and bold scans of real documents fall
    # on the regular and bold fonts' ink shares.
    # The paper is its middle gray between the letters: grain and noise lighten and darken
    # it alike and cancel out (the paper's top gray, or leaving out what's lighter, would
    # count its grain as ink and make regular letters look bold).
    lin = (g / 255.0) ** GAMMA
    blank = g[~(g < paper - MARK_STEP)]
    lp = (float(np.median(blank)) / 255.0) ** GAMMA if blank.size else (paper / 255.0) ** GAMMA
    lf = (float(np.percentile(g, 2)) / 255.0) ** GAMMA
    found.update(core=core, fit=(x0 + k0, y0 + r0, x0 + k1, y0 + r1),
                 color=tuple(float(c) / 255 for c in text_rgb), mask=mask[r0:r1, k0:k1],
                 mass=float(np.clip((lp - lin) / max(1e-6, lp - lf), None, 1).mean()))
    return True


def _stroke(mask, hollow=False):
    """How thick the letters' strokes are (pixels): the middle length of the runs of ink
    across each row, most of which cross a stem (bars and curves along the row give a few
    long ones, which the middle leaves out). Letters a poor copier printed hollow (their
    outline, hatched inside) are measured whole: their runs would be the outline's. hollow
    True: measured whole in any case (a word of a line printed hollow: a short word may not
    show it)."""
    if not mask.size:
        return 0.0
    raw = _runs(mask)
    if not raw:
        return 0.0
    whole = _runs(_closed(mask))
    return whole if hollow or whole >= HOLLOW_GAIN * raw else raw


def _hollow(mask):
    """True when the letters in mask are printed hollow (see _stroke)."""
    raw = _runs(mask) if mask.size else 0.0
    return bool(raw) and _runs(_closed(mask)) >= HOLLOW_GAIN * raw


def _closed(mask):
    """mask with its gaps of up to 2 pixels filled (dilated, then eroded, by 3 x 3): the
    hatching inside a hollow letter becomes its ink; a solid stroke stays as thick."""
    m = mask.astype(bool)
    grow = m.copy()
    grow[1:] |= m[:-1]
    grow[:-1] |= m[1:]
    wide = grow.copy()
    wide[:, 1:] |= grow[:, :-1]
    wide[:, :-1] |= grow[:, 1:]
    shrink = wide.copy()
    shrink[1:] &= wide[:-1]
    shrink[:-1] &= wide[1:]
    out = shrink.copy()
    out[:, 1:] &= shrink[:, :-1]
    out[:, :-1] &= shrink[:, 1:]
    return out


def _runs(mask):
    """The middle length of the runs of ink across mask's rows (pixels; 0 when none)."""
    m = np.pad(mask.astype(np.int8), ((0, 0), (1, 1)))
    d = np.diff(m, axis=1)
    starts, ends = np.nonzero(d == 1), np.nonzero(d == -1)
    runs = ends[1] - starts[1]                   # (row-major: they pair up in order)
    return float(np.median(runs)) if runs.size else 0.0


def _lean(mask):
    """How far the letters lean (degrees, to the right) and how much better leaning them back
    by that lines their stems up (the ink in fewer, fuller columns) than as they stand."""
    ys, xs = np.nonzero(mask)
    if len(xs) < 20:
        return 0, 1.0
    up = (mask.shape[0] - 1 - ys).astype(float)        # height above the bottom row
    sharp = {}
    for deg in range(0, 22, 2):
        x = np.round(xs - up * np.tan(np.radians(deg))).astype(int)
        sharp[deg] = float((np.bincount(x - x.min()).astype(float) ** 2).sum())
    best = max(sharp, key=sharp.get)
    return best, sharp[best] / max(1.0, sharp[0])


def _leans(mask, gain=LEAN_GAIN):
    """True when the letters lean as italics do (see _lean)."""
    deg, better = _lean(mask)
    return LEAN_DEG <= deg <= LEAN_MOST and better >= gain


def _bold_strokes(stroke, size, hollow=False):
    """True when strokes stroke points thick make letters of that size bold, False when
    regular; None when they are too thin for that to tell (see THIN_STROKE), or when letters
    printed hollow (only bold ones are: a regular letter's strokes are too thin to outline)
    don't measure bold even whole (the hatching too sparse to fill)."""
    if size <= 0 or stroke / size < THIN_STROKE:
        return None
    if hollow and stroke / size < BOLD_STROKE:
        return None
    return stroke / size >= BOLD_STROKE


def _word_parts(mask, n, size):
    """The line's letters (size points tall) parted into n words at their n - 1 widest gaps: [(x0, x1)] columns,
    or None when those gaps aren't clearly wider than any gap left (between letters) or too
    narrow to be a space at all (a misread space, words run together)."""
    cols = np.r_[False, mask.any(axis=0), False].astype(np.int8)
    d = np.diff(cols)
    starts, ends = np.nonzero(d == 1)[0], np.nonzero(d == -1)[0]     # inked column runs
    gaps = starts[1:] - ends[:-1]
    k = n - 1
    if k < 1 or len(gaps) < k:
        return None
    order = np.argsort(-gaps, kind="stable")
    cut = np.sort(order[:k])
    if gaps[order[k - 1]] < 0.12 * size * ZOOM or \
            (len(gaps) > k and gaps[order[k - 1]] < 1.4 * gaps[order[k]]):
        return None
    edges = [int(ends[i]) for i in cut] + [mask.shape[1]]
    lefts = [0] + [int(starts[i + 1]) for i in cut]
    return list(zip(lefts, edges))


def _per_word(result, mask, words, size):
    """Put each word's weight and slant in result ("words", "word_leans"; see _word_weights
    and _word_leans) when the line parts into its words."""
    parts = _word_parts(mask, len(words), size) if size > 0 else None
    result["words"] = _word_weights(mask, parts, size)
    result["word_leans"] = _word_leans(mask, parts, words)


def _word_weights(mask, parts, size):
    """Bold or not for each of the line's words (parts: _word_parts), by its own letters'
    strokes: a line can start with a bold label ("Inspection Number:") and go on in regular.
    None for a word whose strokes don't tell clearly (it has its line's weight); None in all
    when the line's words aren't clearly of two weights."""
    if size <= 0 or not parts:
        return None
    hollow = _hollow(mask)
    strokes = [_stroke(mask[:, a:b], hollow) / ZOOM for a, b in parts]
    out = [None if _bold_strokes(t, size, hollow) is None
           else True if t / size >= BOLD_STROKE * WORD_MARGIN
           else False if t / size <= BOLD_STROKE / WORD_MARGIN else None for t in strokes]
    bold = [t for t, w in zip(strokes, out) if w]
    plain = [t for t, w in zip(strokes, out) if w is False]
    if bold and plain and np.median(bold) < WORD_STEP * np.median(plain):
        return None          # (not clearly two weights: a pixel's blur on a few short words)
    return out


def _word_leans(mask, parts, words):
    """Italic or not for each of the line's words (parts: _word_parts): True when it leans,
    False when it stands clearly upright, None when it can't tell (fewer than 3 letters,
    digits and signs: a "7" or a "#" has slanted strokes of its own)."""
    if not parts:
        return None
    out = []
    for (a, b), word in zip(parts, words):
        if sum(c.isalpha() for c in word) < 3:
            out.append(None)
            continue
        deg, _better = _lean(mask[:, a:b])
        out.append(True if _leans(mask[:, a:b], WORD_LEAN_GAIN) else False if deg == 0
                   else None)
    return out


def _trim_symbols(found, lead, trail, h_px):
    """Leave out the first `lead` and last `trail` glyphs (symbols the fonts can't draw, such
    as a checkbox the OCR read as part of a word) from the letters' box: each is the ink up
    to the next gap. Returns the trimmed (x0, x1) or None when that doesn't work out."""
    x0, y0, x1, y1 = found["core"]
    cols = found["mark"][y0:y1, x0:x1].any(axis=0)
    runs, start = [], None                        # [start, end) of inked column runs
    for i, v in enumerate(list(cols) + [False]):
        if v and start is None:
            start = i
        elif not v and start is not None:
            runs.append([start, i])
            start = None
    # glyphs touching each other count as one run: only drop runs no wider than a symbol
    if len(runs) <= lead + trail:
        return None
    if any(r[1] - r[0] > 1.6 * h_px for r in runs[:lead] + (runs[-trail:] if trail else [])):
        return None
    a = runs[lead][0]
    b = runs[len(runs) - 1 - trail][1]
    left = runs[lead - 1][1] if lead else 0            # where the symbols' ink ends / starts
    right = runs[len(runs) - trail][0] if trail else x1 - x0
    return x0 + a, x0 + b, x0 + left, x0 + right


# ---- which font -------------------------------------------------------------------------------

_CANDIDATES = None


def _all_candidates():
    """[(name, label, kind, bold, italic, source)]: source None for a built-in font, else
    {"fontfile": path}. Built once."""
    global _CANDIDATES
    if _CANDIDATES is None:
        from .text_edit import _system_fonts, _norm
        out = [(k, label, kind, bold, it, None) for k, label, kind, bold, it in BUILTIN]
        fonts = _system_fonts()
        for family, kind in INSTALLED:
            for bold in (False, True):
                key = _norm(family + (" Bold" if bold else ""))
                path = fonts.get(key)
                if path:
                    out.append(("KZM" + key[:20], family, kind, bold, False, {"fontfile": path}))
        _CANDIDATES = out
    return _CANDIDATES


def candidates():
    """The fonts a scanned line is compared with (see _all_candidates)."""
    return _all_candidates()



def _drawn(cand, text):
    """The text drawn in a candidate font at REF_SIZE: (mask cropped to its letters, ink box
    in points relative to the origin, Font) or None."""
    name, _label, _kind, _bold, _it, source = cand
    try:
        font = pymupdf.Font(fontfile=source["fontfile"]) if source else pymupdf.Font(name)
        if not all(font.has_glyph(ord(c)) for c in text if c.strip()):
            return None
        width = font.text_length(text, fontsize=REF_SIZE)
        doc = pymupdf.open()
        page = doc.new_page(width=width + 2 * REF_SIZE, height=3 * REF_SIZE)
        if source:
            page.insert_font(fontname="KZcand", **source)
            fname = "KZcand"
        else:
            fname = name
        origin = pymupdf.Point(REF_SIZE, 2 * REF_SIZE)
        page.insert_text(origin, text, fontsize=REF_SIZE, fontname=fname)
        pm = page.get_pixmap(colorspace=pymupdf.csGRAY, alpha=False)
        g = np.frombuffer(pm.samples, np.uint8).reshape(pm.height, pm.stride)[:, :pm.width]
        m = g < 128
        rows, cols = np.nonzero(m.any(axis=1))[0], np.nonzero(m.any(axis=0))[0]
        if not len(rows):
            return None
        box = pymupdf.Rect(cols[0] - origin.x, rows[0] - origin.y,
                           cols[-1] + 1 - origin.x, rows[-1] + 1 - origin.y)
        return m[rows[0]:rows[-1] + 1, cols[0]:cols[-1] + 1], box, font
    except Exception:
        return None


def _resize(mask, h, w):
    ys = (np.arange(h) * mask.shape[0] / h).astype(int)
    xs = (np.arange(w) * mask.shape[1] / w).astype(int)
    return mask[ys][:, xs]


def _grow(m):
    g = m.copy()
    g[1:] |= m[:-1]
    g[:-1] |= m[1:]
    g[:, 1:] |= m[:, :-1]
    g[:, :-1] |= m[:, 1:]
    return g


def _squeeze(mask):
    """The letters with every gap between them cut to at most a sliver: OCR often loses or
    adds the spaces between words ("GENERALNOTES"), so the candidate fonts' drawing of the
    OCR text and the scanned letters are compared, and fitted by width, without them."""
    cap = max(1, int(round(0.15 * mask.shape[0])))
    at = np.arange(mask.shape[1])
    # how far each column is from the last inked one (0 on ink): a gap keeps its first columns
    run = at - np.maximum.accumulate(np.where(mask.any(axis=0), at, -1))
    return mask[:, run <= cap]


def _score(scan, drawn, h_ratio):
    """How alike the scanned letters and a candidate's are: (shape 0-1, the candidate's ink
    share). Shape = overlap of the letters (a pixel of slack), and how tall they come out at
    the width that fits."""
    cand = _resize(drawn, *scan.shape)
    a, b = scan.sum(), cand.sum()
    if not a or not b:
        return 0.0, 0.0
    precision = (cand & _grow(scan)).sum() / b
    recall = (scan & _grow(cand)).sum() / a
    shape = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    return float(shape * h_ratio ** 2), float(cand.mean())


def _plain_size(text, ink_h, found):
    """The size of Helvetica whose letters are as tall as the scanned ones (ink_h points
    tall), for a line no candidate matched: Helvetica drawing the line's own words, so
    capitals, ascenders and descenders count as they do in the scan. Without usable words,
    from the height of the line's body (its lowercase letters, or capitals when it has none)."""
    guess = found["body"] / ZOOM / 0.52
    drawn = _drawn(BUILTIN[0] + (None,), text) if text.strip() else None
    if drawn is not None:
        size = REF_SIZE * ink_h / drawn[1].height
        # (words misread as marks only, "---" or ",,", are much shorter than the letters)
        if 0.6 < size / guess < 1.6:
            return round(size, 1)
    return round(guess, 1)


def analyze(page, line, old_text):
    """How to rewrite this line so it matches the scan, or None when the line isn't on a
    scanned page or nothing of it shows in the picture. Returns {"cover": [page rects],
    "paper", "color": RGB 0-1, "font": candidate tuple or None, "label", "kind", "bold",
    "italic", "size", "origin": baseline start Point (unrotated page coords)}."""
    if not scanned_page(page):
        return None
    spans = line["spans"]
    # A line written over the scan by an earlier edit is handled too when the old letters
    # still show in the picture under it; an edit made by this version covered them, so the
    # picture shows paper there and the line keeps its own font (None below).
    tmp = _picture_only(page)
    try:
        box = pymupdf.Rect(line["bbox"])
        turn = _upright(line)
        h = box.height if abs(line["dir"][0]) >= 0.5 else box.width   # across the text
        search = pymupdf.Rect(box.x0 - 4 * h, box.y0 - 4 * h, box.x1 + 4 * h, box.y1 + 4 * h)
        search &= tmp[0].rect
        if search.is_empty:
            return None
        view = _View(tmp[0], search, turn)
        a, b = view.to_px(box.tl), view.to_px(box.br)
        box_px = pymupdf.Rect(min(a.x, b.x), min(a.y, b.y), max(a.x, b.x), max(a.y, b.y))
        short = len([c for c in old_text if c.strip()]) < MIN_CHARS
        found = _find_ink(view, box_px, view.to_px(spans[0]["origin"]).y, short)
    finally:
        tmp.close()
    if found is None:
        return None
    x0, y0, x1, y1 = found["fit"]
    if (y1 - y0) > 3 * found["h_px"] or (x1 - x0) > box_px.width + 6 * found["h_px"]:
        return None                          # not this line's letters: leave the page alone
    cover = [view.rect_to_page(*b) for b in found["bands"]]
    ink_w, ink_h = (x1 - x0) / ZOOM, (y1 - y0) / ZOOM          # points
    first = spans[0]
    result = {"cover": cover, "paper": found["paper"], "color": found["color"], "font": None,
              "label": "Helvetica", "kind": "sans", "bold": False, "italic": False,
              "unsure": False, "stretch": 1.0, "lead": "", "trail": "", "cover_letters": None,
              "size": float(max(s["size"] for s in spans)),
              "origin": pymupdf.Point(first["origin"])}
    # the old words as the fonts can draw them (symbols such as a checkbox drawn by the
    # scanner's OCR as part of a word are left out; the size then comes from the height)
    words = " ".join(old_text.split())
    text = "".join(c for c in words if _plain(c)).strip()
    partial = text != words
    if partial and text and all(_plain(c) for c in text):
        # symbols only at the start / end (a scanned checkbox before a line): leave their
        # ink out and match the rest by width as usual
        lead = len(words) - len(words.lstrip("".join(set(c for c in words if not _plain(c)))))
        trail = len(words) - len(words.rstrip("".join(set(c for c in words if not _plain(c)))))
        inner = words[lead:len(words) - trail]
        if all(_plain(c) for c in inner):
            cut = _trim_symbols(found, lead, trail, found["h_px"])
            cy0, cy1 = found["core"][1], found["core"][3]
            if cut and _letters(view, found, (cut[0], cy0, cut[1], cy1)):
                x0, y0, x1, y1 = found["fit"]
                ink_w, ink_h = (x1 - x0) / ZOOM, (y1 - y0) / ZOOM
                text, partial = inner.strip(), False
                # when the new text keeps the symbols, the scan keeps showing them: only
                # the letters are covered and rewritten
                m = max(1, int(0.15 * found["h_px"]))
                lx0, lx1 = max(cut[2] + 1, x0 - m), min(cut[3] - 1, x1 + m)
                result.update(lead=words[:lead].strip(), trail=words[len(words) - trail:].strip(),
                              cover_letters=[view.rect_to_page(max(b[0], lx0), b[1],
                                                               min(b[2], lx1), b[3])
                                             for b in found["bands"]])
    if len([c for c in text if c.strip()]) < MIN_CHARS:
        if not all(_invisible(sp) for sp in spans):
            return None                  # too little to tell it's the scan's own words
        result["size"] = _plain_size("" if partial else text, ink_h, found)
        return result
    # 1) the typeface by the letters' shape; 2) regular, bold or italic of it by how much ink
    # the letters hold (blur thickens or thins strokes, but keeps the amount of ink)
    tried = []                         # (shape, candidate, its box, scale, ink, letter shape)
    squeezed = _squeeze(found["mask"])
    for cand in candidates():
        drawn = _drawn(cand, text)
        if drawn is None:
            continue
        mask, cbox, font = drawn
        if partial:
            scale = ink_h / cbox.height                     # REF_SIZE -> scan
            shape, ink = _score(found["mask"], mask, 1.0)
            letters = shape
        else:
            # fitted by width, the words as the OCR spaced them; or, when it lost or added
            # spaces between words, the letters without the gaps between them
            fits = []
            tight = _squeeze(mask)
            for scan, drawn_mask, w_scan, w_cand in (
                    (found["mask"], mask, ink_w, cbox.width),
                    (squeezed, tight, squeezed.shape[1] / ZOOM, tight.shape[1])):
                k = w_scan / w_cand
                h_ratio = min(cbox.height * k, ink_h) / max(cbox.height * k, ink_h)
                one, ink = _score(scan, drawn_mask, 1.0)
                fits.append((one * h_ratio ** 2, ink, k, one))
            (shape, ink, scale, letters), alt = fits
            if alt[0] > shape + 0.02:
                shape, ink, scale, letters = alt
        tried.append((shape, cand, cbox, scale, ink, letters))
    if not tried:
        return result if all(_invisible(sp) for sp in spans) else None
    def narrowing(t):       # how much wider or narrower the scan's letters are than t's
        return t[3] / (ink_h / t[2].height)

    def fits(t):
        """How well t draws the scanned letters: their shape, and how tall they come out at
        the width that fits. A condensed or wide typeface (a date stamp's narrow capitals)
        is matched by a candidate written narrower or wider, so its proportions count only
        a little when they are within reach of that."""
        k = narrowing(t)
        if partial or not MIN_STRETCH <= k <= MAX_STRETCH:
            return t[0]
        return max(t[0], t[5] * min(k, 1 / k) ** 0.25)
    # how well each typeface fits (its best candidate), and whether the letters hold as
    # much ink as bold ones: for a line matched to no typeface surely, which the page's
    # other lines may settle (Export to Word: export._rebuilt_scan)
    by_family = {}
    for t in tried:
        by_family[t[1][1]] = max(by_family.get(t[1][1], 0.0), fits(t))
    result["fits"] = by_family
    plain = [t[4] for t in tried if not t[1][3] and not t[1][4] and t[4] > 0]
    heavy = [t[4] for t in tried if t[1][3] and t[4] > 0]
    if plain and heavy and found["mass"] > 0:
        mass = np.log(found["mass"])
        result["heavy"] = bool(abs(mass - np.log(np.median(heavy))) <
                               abs(mass - np.log(np.median(plain))))
    family = max(tried, key=lambda t: fits(t) * (1.01 if t[1][5] is None else 1.0))[1][1]
    same = [t for t in tried if t[1][1] == family]
    shape0 = max(fits(t) for t in same)
    # the weight and slant: by how much ink the letters hold (blur thickens or thins strokes
    # but keeps the amount of ink) and by their shape, each counting (a clear difference in
    # shape wins, as between Times and Times Bold; a small one, as a typeface that isn't
    # among the candidates gives, leaves it to the ink)
    letters0 = max(t[5] for t in same)
    best = min(same, key=lambda t: abs(np.log(max(1e-6, found["mass"]) / max(1e-6, t[4])))
               + 2.0 * (letters0 - t[5]))
    # bold or not by how thick the strokes are, when they can be measured: the ink can't tell
    # a typeface heavier than its nearest candidate (Liberation Mono beside Courier) from
    # that candidate's bold
    stroke = _stroke(found["mask"]) / ZOOM                       # points
    hollow = _hollow(found["mask"])
    heavy = _bold_strokes(stroke, REF_SIZE * min(best[3], ink_h / best[2].height), hollow)
    if heavy and len([c for c in text if c.strip()]) < FEW_LETTERS and \
            result.get("heavy") is False and not hollow:
        heavy = False             # (hollow letters hold less ink than they would solid)
    if heavy is not None:
        result["heavy"] = heavy
    if heavy is not None and bool(best[1][3]) != heavy:
        other = [t for t in same if bool(t[1][3]) == heavy and t[1][4] == best[1][4]]
        if other:
            best = min(other, key=lambda t: abs(np.log(max(1e-6, found["mass"]) /
                                                        max(1e-6, t[4])))
                       + 2.0 * (letters0 - t[5]))
    # italic or upright by how the letters lean (a typeface's italic draws other letters too,
    # but the shapes alone leave it close)
    leans = not partial and _leans(found["mask"])
    result["leans"] = leans
    if not partial and leans != bool(best[1][4]):
        other = [t for t in same if bool(t[1][4]) == leans and t[1][3] == best[1][3]]
        if other:
            best = max(other, key=lambda t: t[5])
    cand, cbox, scale, shape = best[1], best[2], best[3], shape0
    if shape < SURE:
        if not all(_invisible(sp) for sp in spans):
            # visible text whose words aren't the letters under it (text added over the
            # scan): not a scanned line; leave the picture alone
            return None
        # the OCR text doesn't fit the letters (misread, or a typeface unlike all the
        # candidates): Helvetica with letters as tall as the scanned ones
        result.update(size=_plain_size("" if partial else text, ink_h, found), unsure=True)
        by_stroke = _bold_strokes(stroke, result["size"], hollow)
        if by_stroke and len([c for c in text if c.strip()]) < FEW_LETTERS and \
                result.get("heavy") is False and not hollow:
            by_stroke = False
        if by_stroke is not None:
            result["heavy"] = by_stroke
        if not partial:
            _per_word(result, found["mask"], text.split(), result["size"])
        return result
    # The size: the one that fits the width (measured along the whole line, the surest) when
    # the letters then come out as tall as the scanned ones, as they do in the scan's own
    # font. A typeface that isn't among the candidates has other proportions (a date stamp's
    # condensed capitals): the size that fits the letters' height, written narrower or wider
    # so the line is as long as the scanned one.
    tall = ink_h / cbox.height
    if found.get("ruled") and tall < scale:
        tall = scale        # (underlined: its letters' height is cut short, its width isn't)
    stretch = 1.0
    if not partial and abs(np.log(scale / tall)) >= 0.05:
        stretch = float(min(MAX_STRETCH, max(MIN_STRETCH, scale / tall)))
        size = REF_SIZE * tall
    else:
        size = REF_SIZE * scale
    # the baseline start: where the candidate's origin sits relative to its letters, fitted
    # to the scanned letters' box (left edge and top/bottom)
    sy = (y1 - y0) / ZOOM / cbox.height
    if found.get("ruled") and not partial:
        sy = tall                       # (underlined: fitted to the letters' top)
    ox = x0 / ZOOM - cbox.x0 * scale
    oy = y0 / ZOOM - cbox.y0 * sy
    origin = view.to_page(ox * ZOOM, oy * ZOOM)
    if partial:
        # the symbol comes first: keep the text layer's own start, on the fitted baseline
        o = view.to_px(result["origin"])
        origin = view.to_page(o.x, oy * ZOOM)
    result.update(font=cand, label=cand[1], kind=cand[2], bold=cand[3], italic=cand[4],
                  size=round(size, 1), origin=origin, score=round(shape, 3),
                  stretch=round(stretch, 2))
    if not partial:
        _per_word(result, found["mask"], text.split(), REF_SIZE * min(scale, tall))
    return result


def _plain(c):
    """A character every candidate font can draw (Western text, WinAnsi)."""
    try:
        c.encode("cp1252")
        return True
    except UnicodeEncodeError:
        return False
