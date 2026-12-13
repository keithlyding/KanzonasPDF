"""A page made by a program (not a scan) made ready for pdf2docx (Export to Word), which lays a
page out from its text, its straight lines and its filled boxes. Three things it gets wrong
are put right on a copy of the page first (prepare):

Drawings    pdf2docx takes a drawing (anything with a curve or a slanted line in it) out as a
            picture without its text, its labels left as paragraphs scattered over the page,
            and a large one it can lose altogether. It also joins drawings with what is near
            them, and while a page has one it can take a table's shading next to it for part
            of the drawing (that table then comes out as loose text). Each drawing becomes a
            picture here, with the labels written on it; where it has much text on it (a
            circle drawn around a warning), the picture is of the drawing alone and its text
            stays text.
Symbols     A sign from a symbol font (a circled number in a font of signs, Wingdings) is
            kept as the font's character code, which Word shows in another font: a letter, or
            a box. Each becomes a small picture of the sign.
Shaded rows A table whose rows are told apart only by shading (every other row gray) has no
            lines for pdf2docx to find its cells by: it comes out as text in a borderless
            grid shared with the rest of the page, its columns out of line. The edges of its
            cells are drawn in white, so pdf2docx makes a table of it.
"""

import re

import pymupdf

_DPI = 200                   # how finely a drawing is pictured
_MAX_PIXELS = 16_000_000     # ... at most (a whole large sheet is pictured more coarsely)
_NEAR_PT = 6                 # parts of a drawing this close are one drawing
_LABELS_AREA = 0.25          # a drawing whose words cover more of it than this has text on it,
                             # not labels: its text stays text
_LABELS_LEAST = 3            # ... and so has one of fewer curved or slanted shapes than this
                             # (a circle drawn around a warning)
_ROW_GAP = 1.6               # shaded rows of a table are no further apart than this many rows
_ROWS_LEAST = 3              # a table has at least this many shaded rows
_RULE_PT = 0.3               # the white edges drawn


def prepare(page):
    """Put right on page (a copy, changed in place) what pdf2docx gets wrong (see the module's
    docstring). True when something changed."""
    changed = _drawings_as_pictures(page)
    changed = _signs_as_pictures(page) or changed
    return _shaded_rows_ruled(page) or changed


def needed(page):
    """True when prepare would change something on page (it isn't changed)."""
    return bool(any(_curved(raw, page) for raw in page.get_cdrawings()) or
                _sign_spans(page) or _shaded_tables(page))


def _curved(raw, page):
    """pdf2docx's Path for the shape raw (from get_cdrawings) when pdf2docx counts it as a
    drawing (its own test: not just lines across and down and boxes) and it is on page;
    None otherwise."""
    from pdf2docx.shape.Path import Path
    try:
        path = Path(raw)
    except Exception:
        return None         # (a shape pdf2docx can't read itself: it leaves it out too)
    if path.is_iso_oriented or not path.bbox.intersects(page.rect):
        return None
    return path


def _word_boxes(page):
    """The boxes of the words on page, round their letters' ink (not their font's full
    height, which in tightly set text reaches into the lines above and below)."""
    return [pymupdf.Rect(w[:4]) for w in page.get_text(
        "words", flags=pymupdf.TEXTFLAGS_WORDS | pymupdf.TEXT_ACCURATE_BBOXES)]


# drawings ------------------------------------------------------------------------------

def _drawings(page):
    """The drawings on page: [(rect, number of curved or slanted shapes in it)], each the
    shapes pdf2docx counts as such (its own test: not just lines across and down and boxes)
    lying near one another."""
    rects = []
    for raw in page.get_cdrawings():
        path = _curved(raw, page)
        if path is not None:
            # (the box redaction goes by: the curves' control points in, and room round
            # a line for its corners, which reach out up to 10 half widths at PDF's usual
            # miter limit, and further in a drawing scaled up)
            w = 10 * (raw.get("width") or 0) + 1
            rects.append((pymupdf.Rect(raw["rect"]) | path.bbox) + (-w, -w, w, w) & page.rect)
    if not rects:
        return []
    # shapes near one another found as the parts of a mask of their boxes, grown by half
    # the distance, that touch (one pass however many shapes: a sheet has tens of thousands)
    import cv2
    import numpy as np
    scale = min(1.0, 2000 / max(page.rect.width, page.rect.height))    # pixels a point
    mask = np.zeros((int(page.rect.height * scale) + 2, int(page.rect.width * scale) + 2),
                    np.uint8)
    half = _NEAR_PT / 2
    for r in rects:
        cv2.rectangle(mask, (int((r.x0 - half) * scale), int((r.y0 - half) * scale)),
                      (int((r.x1 + half) * scale) + 1, int((r.y1 + half) * scale) + 1), 255, -1)
    _count, parts = cv2.connectedComponents(mask, connectivity=8)
    found = {}
    for r in rects:
        part = int(parts[min(mask.shape[0] - 1, max(0, int((r.y0 + r.y1) / 2 * scale))),
                         min(mask.shape[1] - 1, max(0, int((r.x0 + r.x1) / 2 * scale)))])
        box, n = found.get(part, (pymupdf.Rect(), 0))
        found[part] = (box | r, n + 1)
    # drawings whose boxes overlap (an L-shaped one round another) are one
    groups = [list(g) for g in found.values()]
    joined = True
    while joined:
        joined = False
        for i in range(len(groups)):
            for j in range(i + 1, len(groups)):
                if groups[i][0].intersects(groups[j][0]):
                    groups[i] = [groups[i][0] | groups[j][0], groups[i][1] + groups[j][1]]
                    del groups[j]
                    joined = True
                    break
            if joined:
                break
    return [(box, n) for box, n in groups if not box.is_empty]


def _drawings_as_pictures(page):
    """Each drawing on page replaced by a picture of it (_drawings), with the words lying
    mostly on it when they're its labels. True when there was one."""
    found = _drawings(page)
    if not found:
        return False
    words = _word_boxes(page)
    jobs = []
    for box, n in found:
        on = [w for w in words if w.intersects(box) and
              (w & box).get_area() > 0.5 * w.get_area()]
        labels = n >= _LABELS_LEAST and \
            sum(w.get_area() for w in on) <= _LABELS_AREA * box.get_area()
        area = pymupdf.Rect(box)
        if labels:
            for w in on:
                area |= w
        jobs.append((area, labels, on))
    pictures = []
    plain = [job for job in jobs if not job[1]]
    if plain:
        # the drawings with text on them are pictured from a copy without that text
        doc = pymupdf.open()
        doc.insert_pdf(page.parent, from_page=page.number, to_page=page.number)
        bare = doc[0]
        for _area, _labels, on in plain:
            for w in on:
                bare.add_redact_annot(w)
        bare.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_NONE,
                              graphics=pymupdf.PDF_REDACT_LINE_ART_NONE,
                              text=pymupdf.PDF_REDACT_TEXT_REMOVE)
    for area, labels, _on in jobs:
        dpi = min(_DPI, int(72 * (_MAX_PIXELS / max(1.0, area.get_area())) ** 0.5))
        pictures.append(((page if labels else bare).get_pixmap(clip=area, dpi=max(dpi, 24)),
                         area))
    if plain:
        doc.close()
    images = [pymupdf.Rect(i["bbox"]) for i in page.get_image_info()]
    whole = all(any(area.contains(i) for _p, area in pictures) or
                not any(area.intersects(i) for _p, area in pictures) for i in images)
    # the drawings' shapes (and pictures wholly on them) out, their text kept; then the labels
    # out (each a redaction of its own: one over the drawing would take letters off the text
    # beside it); both in one pass each
    for _pix, area in pictures:
        page.add_redact_annot(area)
    page.apply_redactions(
        images=pymupdf.PDF_REDACT_IMAGE_REMOVE if whole else pymupdf.PDF_REDACT_IMAGE_NONE,
        graphics=pymupdf.PDF_REDACT_LINE_ART_REMOVE_IF_COVERED,
        text=pymupdf.PDF_REDACT_TEXT_NONE)
    labelled = [w for area, labels, on in jobs if labels for w in on]
    if labelled:
        for w in labelled:
            page.add_redact_annot(w)
        page.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_NONE,
                              graphics=pymupdf.PDF_REDACT_LINE_ART_NONE,
                              text=pymupdf.PDF_REDACT_TEXT_REMOVE)
    for pix, area in pictures:
        page.insert_image(area, pixmap=pix)
    return True


# symbols -------------------------------------------------------------------------------

# a font of signs, by its family's name: EuropeanPi, UniversalPi (Pi at the end), Zapf
# Dingbats, Wingdings, Webdings, Carta, ornaments, bullets
_SIGN_FONT = re.compile(r"Pi$|(?i:dingbat|wingding|webding|carta|ornament|bullet)")


def _sign_spans(page):
    """The runs of text on page that are signs pdf2docx can't write as characters Word
    shows: [rect]. A character in Unicode's private area (a symbol font's own code, as
    Wingdings' come out) is one; and so is a run in a font of signs (_SIGN_FONT) whose codes
    stand for letters, as a font of signs without characters of its own comes out (a circled
    1 as the letter a). (Signs that come out as their own characters, a Zapf Dingbats check
    mark as \u2714, stay text.)"""
    found = []
    # (each sign's own ink, not its font's height: a picture as tall as the font's box would
    # make its line taller in Word)
    for block in page.get_text("rawdict", flags=pymupdf.TEXTFLAGS_RAWDICT |
                               pymupdf.TEXT_ACCURATE_BBOXES)["blocks"]:
        for line in block.get("lines", ()):
            for span in line["spans"]:
                chars = [ch for ch in span["chars"] if not ch["c"].isspace()]
                private = [ch for ch in chars if 0xE000 <= ord(ch["c"]) <= 0xF8FF]
                if private:
                    found.extend(pymupdf.Rect(ch["bbox"]) for ch in private)
                elif chars and _SIGN_FONT.search(span["font"].split("+")[-1].split("-")[0]) \
                        and all(ord(ch["c"]) < 0x100 for ch in chars):
                    found.append(pymupdf.Rect(chars[0]["bbox"]).include_rect(
                        pymupdf.Rect(chars[-1]["bbox"])))
    return [r for r in found if not r.is_empty]


def _signs_as_pictures(page):
    """Each sign pdf2docx can't write (_sign_spans) replaced by a picture of it. True when
    there was one."""
    found = _sign_spans(page)
    if not found:
        return False
    pictures = [(page.get_pixmap(clip=r, dpi=4 * 72), r) for r in found]
    for r in found:
        # a little inside the sign's box: the letters beside it stay
        page.add_redact_annot(r + (r.width * 0.15, r.height * 0.15,
                                   -r.width * 0.15, -r.height * 0.15))
    page.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_NONE,
                          graphics=pymupdf.PDF_REDACT_LINE_ART_NONE,
                          text=pymupdf.PDF_REDACT_TEXT_REMOVE)
    for pix, r in pictures:
        page.insert_image(r, pixmap=pix)
    return True


# tables told apart by shading -----------------------------------------------------------

def _shaded_tables(page):
    """The tables on page whose rows are told apart only by shading: [[row, ...]], each row
    [top, bottom, left, right, [the edges of its shaded boxes, left to right]], the shaded
    rows of a table stacked no further apart than _ROW_GAP rows, all as wide."""
    boxes = []
    for path in page.get_drawings():
        fill = path.get("fill")
        if "f" not in path["type"] or not fill or min(fill) >= 0.98:
            continue
        for item in path["items"]:
            if item[0] == "re":
                r = pymupdf.Rect(item[1])
                if r.width > 3 and r.height > 3:
                    boxes.append(r)
    rows = {}
    for r in boxes:
        rows.setdefault((round(r.y0, 1), round(r.y1, 1)), []).append(r)
    bands = sorted([y0, y1, round(min(r.x0 for r in rs), 1), round(max(r.x1 for r in rs), 1),
                    sorted({round(r.x0, 1) for r in rs} | {round(r.x1, 1) for r in rs})]
                   for (y0, y1), rs in rows.items())
    tables = []
    for band in bands:
        for t in tables:
            last = t[-1]
            if abs(last[2] - band[2]) < 1 and abs(last[3] - band[3]) < 1 and \
                    -0.5 <= band[0] - last[1] <= _ROW_GAP * max(band[1] - band[0],
                                                                last[1] - last[0]) + 0.5:
                t.append(band)
                break
        else:
            tables.append([band])
    return [t for t in tables if len(t) >= _ROWS_LEAST]


def _shaded_rows_ruled(page):
    """The cells of each table told apart by shading (_shaded_tables) edged in white: every
    row, shaded or not, edged above and below across the table; a shaded row's cells where
    its boxes meet, a row between two shaded ones where either has an edge, and any row where
    a short upright line already parts it; an edge a word lies across left out (cells joined
    there). True when there was one."""
    tables = _shaded_tables(page)
    if not tables:
        return False
    words = _word_boxes(page)
    uprights = []
    for path in page.get_drawings():
        r = pymupdf.Rect(path["rect"])
        if "s" in path["type"] and r.width < 1 and r.height > 3:
            uprights.append(r)
    shape = page.new_shape()
    for table in tables:
        left, right = table[0][2], table[0][3]
        rows = []
        for i, band in enumerate(table):
            if i and band[0] - table[i - 1][1] > 0.5:
                rows.append((table[i - 1][1], band[0], set(table[i - 1][4]) | set(band[4])))
            rows.append((band[0], band[1], set(band[4])))
        for top, bottom, edges in rows:
            edges = set(edges)
            for u in uprights:
                if left < u.x0 and u.x1 < right and u.y0 < bottom - 1 and u.y1 > top + 1:
                    edges.add(round((u.x0 + u.x1) / 2, 1))
            for x in sorted(edges | {left, right}):
                if left + 1 < x < right - 1 and any(
                        w.x0 < x - 0.5 and w.x1 > x + 0.5 and w.y0 < bottom - 1 and
                        w.y1 > top + 1 for w in words):
                    continue
                shape.draw_line((x, top), (x, bottom))
            shape.draw_line((left, top), (right, top))
            shape.draw_line((left, bottom), (right, bottom))
    shape.finish(color=(1, 1, 1), width=_RULE_PT)
    shape.commit()
    return True
