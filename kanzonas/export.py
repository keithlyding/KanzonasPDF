"""Export a PDF to other formats.

Word        pdf2docx (MIT): rebuilds paragraphs, tables and images as an editable .docx.
Excel       PyMuPDF table detection -> openpyxl (MIT); one sheet per table found.
PowerPoint  python-pptx (MIT): one slide per page, page as a picture (looks identical,
            not editable as text) with the page text in the speaker notes.
AutoCAD     ezdxf (MIT): vector lines, curves, rectangles and text as real DXF entities.
Images      PNG / JPEG per page. Text: plain .txt.

Every function takes the PDF as bytes (a snapshot of the open document, including
unsaved changes) so it can run in a worker thread without touching the GUI's document.
"""

import math
import os
import re
import tempfile

import pymupdf

from .i18n import tr

_UNITS_EN = {"inches": 1 / 72, "millimeters": 25.4 / 72, "PDF points (1:1)": 1.0}

_NUMBER = re.compile(r"[+-]?\d[\d,]*(\.\d+)?%?")


def csv_cell(value):
    """A value safe to put in a CSV that may be opened in Excel or another spreadsheet: text
    that starts with = + - @ (or a tab or line break) would be run as a formula there, so it
    gets a leading apostrophe and shows as the text it is. Numbers ("-5", "+12.5") stay
    numbers; anything else is unchanged."""
    if not isinstance(value, str) or not value or value[0] not in "=+-@\t\r":
        return value
    if _NUMBER.fullmatch(value):
        return value
    return "'" + value


_DXF_UNITS = {"inches": 1, "millimeters": 4, "PDF points (1:1)": 0}
# the DXF unit choices as shown (in the user's language); to_dxf takes these or the English
_UNIT_NAMES = {tr("inches"): "inches", tr("millimeters"): "millimeters",
               tr("PDF points (1:1)"): "PDF points (1:1)"}
UNITS = {shown: _UNITS_EN[en] for shown, en in _UNIT_NAMES.items()}


def _pages(doc, pages):
    return range(doc.page_count) if pages is None else pages


def to_word(pdf_bytes, out_path, pages=None, progress=None):
    """The pages as an editable Word document (pdf2docx: paragraphs, tables, pictures).

    pdf2docx reads only text that shows, so a scanned page (a picture of the paper with its
    recognized text, OCR, laid over it invisibly) came out as one picture. Such pages are
    rebuilt first (_rebuilt_scan): their recognized text written to show, in the font, size
    and color matched to the scan, the ruled lines of tables and forms as lines, and what
    else is printed (a logo, a signature) as pictures; pdf2docx then makes paragraphs and
    tables of them. pdf2docx also leaves out the text of a turned page (Rotate pages): those
    are drawn upright first, as they're shown. Returns {"rebuilt": [page numbers, 1-based], "unread": [scanned pages
    without recognized text, kept as pictures]}."""
    from pdf2docx import Converter
    src = pymupdf.open(stream=pdf_bytes, filetype="pdf")
    wanted = list(_pages(src, pages))
    rebuilt, unread = [], []
    try:
        from . import scan_text
        scans = {i for i in wanted if scan_text.scanned_page(src[i])}
        unread = [i + 1 for i in wanted if i not in scans and _bare_scan(src[i])]
        if scans or any(src[i].rotation for i in wanted):
            out = pymupdf.open()
            for i in wanted:
                if progress:
                    progress(i)
                if i in scans:
                    had = out.page_count
                    try:
                        _rebuilt_scan(src[i], out)
                        rebuilt.append(i + 1)
                        continue
                    except Exception:
                        # (a page that can't be rebuilt goes in as it is: a picture)
                        while out.page_count > had:
                            out.delete_page(-1)
                if src[i].rotation:
                    _upright(out, src, i)
                else:
                    out.insert_pdf(src, from_page=i, to_page=i)
            data, convert_pages = out.tobytes(garbage=3, deflate=True), None
            out.close()
        else:
            data, convert_pages = pdf_bytes, wanted if pages is not None else None
    finally:
        src.close()
    fd, tmp = tempfile.mkstemp(suffix=".pdf")
    os.close(fd)
    try:
        with open(tmp, "wb") as f:
            f.write(data)
        cv = Converter(tmp)
        try:
            # (a quarter of the page's margin under the text, not half: a page whose text
            # comes out a little taller in Word's fonts doesn't spill its last line over)
            cv.convert(out_path, pages=convert_pages, page_margin_factor_bottom=0.25)
        finally:
            cv.close()
    finally:
        os.remove(tmp)
    try:
        _tidy_word(out_path)
    except Exception:
        pass        # (laid out as pdf2docx left it: all there, if cramped)
    return {"rebuilt": rebuilt, "unread": unread}


def _tidy_word(path):
    """Put right what pdf2docx leaves wrong in the Word file at path (see _side_by_side and
    _tidy_table); left as it is when it has nothing to put right."""
    from docx import Document
    from docx.oxml.ns import qn
    doc = Document(path)
    changed = _side_by_side(doc.element.body)
    # a paragraph whose lines pdf2docx breaks itself (line breaks, tabs) has a right indent
    # leaving no room: a line a hair wider in Word's fonts wraps, and the page grows a line
    # (its last spills onto a page of its own). Its lines are already broken: no indent.
    for p in doc.element.body.iter(qn("w:p")):
        ind = p.find(qn("w:pPr") + "/" + qn("w:ind"))
        if ind is None or int(ind.get(qn("w:right")) or 0) <= 0:
            continue
        if p.find(".//" + qn("w:br")) is not None or p.find(".//" + qn("w:tab")) is not None:
            ind.set(qn("w:right"), "0")
            changed = True
    for tbl in list(doc.element.body.iter(qn("w:tbl"))):
        changed = _tidy_table(tbl) or changed
    if changed:
        doc.save(path)


def _side_by_side(body):
    """pdf2docx writes two blocks side by side on a page (an address beside an inspection's
    details) as a section in two columns, the second begun with a "next column" section
    break: Word shows them side by side, LibreOffice puts the second on a page of its own.
    Each such pair becomes a table of one row, two cells and no borders, which every word
    processor shows side by side. True when there was one."""
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn

    def breaks():
        """[(index, its sectPr)] of the paragraphs that end a section."""
        out = []
        for i, el in enumerate(body):
            if el.tag == qn("w:p"):
                sp = el.find(qn("w:pPr") + "/" + qn("w:sectPr"))
                if sp is not None:
                    out.append((i, sp))
        return out

    def kind(sp):
        t = sp.find(qn("w:type"))
        cols = sp.find(qn("w:cols"))
        return (t.get(qn("w:val")) if t is not None else None,
                int(cols.get(qn("w:num")) or 1) if cols is not None else 1)
    changed = False
    while True:
        marks = breaks()
        pair = None
        for k in range(len(marks) - 1):
            (i, a), (j, b) = marks[k], marks[k + 1]
            if kind(a)[1] == 2 and kind(a)[0] != "nextColumn" and kind(b) == ("nextColumn", 2):
                pair = (marks[k - 1][0] if k else -1, i, j, a)
                break
        if pair is None:
            return changed
        before, i, j, sect = pair
        kids = list(body)
        first, second = kids[before + 1:i], kids[i + 1:j]
        widths = [int(c.get(qn("w:w")) or 0) for c in sect.find(qn("w:cols")).findall(qn("w:col"))]
        if len(widths) != 2 or not all(widths):
            return changed
        tbl = OxmlElement("w:tbl")
        pr = OxmlElement("w:tblPr")
        tw = OxmlElement("w:tblW")
        tw.set(qn("w:w"), str(sum(widths)))
        tw.set(qn("w:type"), "dxa")
        lay = OxmlElement("w:tblLayout")
        lay.set(qn("w:type"), "fixed")
        mar = OxmlElement("w:tblCellMar")
        for side in ("left", "right"):
            m = OxmlElement("w:" + side)
            m.set(qn("w:w"), "0")
            m.set(qn("w:type"), "dxa")
            mar.append(m)
        pr.extend([tw, lay, mar])
        grid = OxmlElement("w:tblGrid")
        tr = OxmlElement("w:tr")
        for w, part in zip(widths, (first, second)):
            col = OxmlElement("w:gridCol")
            col.set(qn("w:w"), str(w))
            grid.append(col)
            tc = OxmlElement("w:tc")
            tcpr = OxmlElement("w:tcPr")
            tcw = OxmlElement("w:tcW")
            tcw.set(qn("w:w"), str(w))
            tcw.set(qn("w:type"), "dxa")
            tcpr.append(tcw)
            tc.append(tcpr)
            for el in part:
                tc.append(el)               # (moved out of the body)
            if not len(tc) or tc[-1].tag != qn("w:p"):
                tc.append(OxmlElement("w:p"))   # (a cell ends with a paragraph)
            tr.append(tc)
        tbl.extend([pr, grid, tr])
        kids[i].addprevious(tbl)
        body.remove(kids[i])                # (the two section breaks: one section again)
        body.remove(kids[j])
        changed = True


def _tidy_table(tbl):
    """pdf2docx gives every column of a table the same width in its grid (the widths it
    found are on the cells, which Word and LibreOffice don't all follow), and each row its
    height on the page exactly, which cuts off text that takes another line in Word's
    fonts. The grid gets the cells' widths; a row whose text doesn't fit grows. True when
    something changed."""
    from collections import Counter
    from docx.oxml.ns import qn
    changed = False
    grid = tbl.find(qn("w:tblGrid"))
    rows = []
    for tr in tbl.findall(qn("w:tr")):
        cells = []
        for tc in tr.findall(qn("w:tc")):
            pr = tc.find(qn("w:tcPr"))
            span = pr.find(qn("w:gridSpan")) if pr is not None else None
            width = pr.find(qn("w:tcW")) if pr is not None else None
            cells.append((tc, int(span.get(qn("w:val"))) if span is not None else 1,
                          int(width.get(qn("w:w"))) if width is not None else None))
        rows.append((tr, cells))
    if grid is not None:
        cols = grid.findall(qn("w:gridCol"))
        n = len(cols)
        old = [int(c.get(qn("w:w")) or 0) for c in cols]
        seen = [Counter() for _ in range(n)]
        for _tr, cells in rows:
            k = 0
            for _tc, span, width in cells:
                if span == 1 and k < n and width:
                    seen[k][width] += 1
                k += span
        widths = []
        for k in range(n):
            # the width the cells of this column give most, other than the even share
            # pdf2docx puts on a cell it has no width for
            ranked = [w for w, _c in seen[k].most_common() if w != old[k]] or \
                [w for w, _c in seen[k].most_common()]
            widths.append(ranked[0] if ranked else old[k])
        if widths != old and all(widths):
            for c, w in zip(cols, widths):
                c.set(qn("w:w"), str(w))
            for _tr, cells in rows:
                k = 0
                for tc, span, _w in cells:
                    pr = tc.find(qn("w:tcPr"))
                    width = pr.find(qn("w:tcW")) if pr is not None else None
                    if width is not None and k + span <= n:
                        width.set(qn("w:w"), str(sum(widths[k:k + span])))
                        width.set(qn("w:type"), "dxa")
                    k += span
            changed = True
    for tr, cells in rows:
        trpr = tr.find(qn("w:trPr"))
        h = trpr.find(qn("w:trHeight")) if trpr is not None else None
        if h is None or h.get(qn("w:hRule")) != "exact":
            continue
        room = int(h.get(qn("w:val")) or 0) / 20               # points
        if any(_text_height(tc, width) > room + 2 for tc, _span, width in cells if width):
            h.set(qn("w:hRule"), "atLeast")
            changed = True
    return changed


def _text_height(tc, width):
    """About how tall (points) the lines of text in a table cell width twips wide come out
    in Word: each paragraph's words wrapped as Word wraps them, in the standard font most
    like the one it names (Times, Courier, else Helvetica, wider than most), its lines at
    its line spacing. Paragraph spacing and empty paragraphs aren't counted (a row as tall
    as its lines cuts off only blank space). 0 for a cell merged with the ones below or
    above it (its text has their rows' height too)."""
    from docx.oxml.ns import qn
    if tc.find(qn("w:tcPr") + "/" + qn("w:vMerge")) is not None:
        return 0.0
    room = max(1.0, width / 20 - 2 * 5.4)            # (Word's cell margins: 0.075 in)
    total = 0.0
    for p in tc.iter(qn("w:p")):
        size, face, parts = 0.0, "", [""]
        for r in p.iter(qn("w:r")):
            pr = r.find(qn("w:rPr"))
            if pr is not None:
                sz = pr.find(qn("w:sz"))
                if sz is not None:
                    size = max(size, int(sz.get(qn("w:val")) or 0) / 2)
                fonts = pr.find(qn("w:rFonts"))
                if fonts is not None and not face:
                    face = fonts.get(qn("w:ascii")) or ""
            for el in r:
                if el.tag == qn("w:t"):
                    parts[-1] += el.text or ""
                elif el.tag == qn("w:br"):
                    parts.append("")
        if not any(t.strip() for t in parts):
            continue
        size = size or 11.0
        low = face.lower()
        font = pymupdf.Font("tiro" if any(k in low for k in ("times", "roman", "serif", "tiro"))
                            else "cour" if "courier" in low else "helv")
        sp = p.find(qn("w:pPr") + "/" + qn("w:spacing"))
        pitch = 1.15 * size
        if sp is not None and sp.get(qn("w:line")) and sp.get(qn("w:lineRule")) == "exact":
            pitch = int(sp.get(qn("w:line"))) / 20
        lines = 0
        for text in parts:
            lines += 1
            used = 0.0
            for word in text.split():
                w = font.text_length(word + " ", fontsize=size)
                if used and used + w - font.text_length(" ", fontsize=size) > room:
                    lines += 1
                    used = 0.0
                used += w
        total += lines * pitch
    return total


def _bare_scan(page):
    """True for a page that is a picture of the paper with no text at all (not yet through
    Recognize text)."""
    try:
        area = page.rect.width * page.rect.height
        return any(pymupdf.Rect(i["bbox"]).get_area() >= 0.5 * area
                   for i in page.get_image_info()) and not page.get_text("text").strip()
    except Exception:
        return False


def _upright(out, doc, i):
    """Add to out page i of doc drawn as it's shown (its rotation in its content)."""
    out.insert_pdf(doc, from_page=i, to_page=i)
    out[-1].remove_rotation()


_WORD_DPI = 200              # how finely a scanned page is looked at for its lines and pictures
_RULE_PT = 18                # a printed line at least this long (points) is a ruled line
_SPECK_PT = 4                # ink smaller than this (points) is dust, not a picture
_SKEW_DEG = 0.1              # a scan turned at least this much is straightened
_BREAK_PT = 1.5              # a ruled line broken (by a copier) by no more than this is whole
_THIN_PT = 4                 # a ruled line is no thicker (a double border); a thicker run of
                             # ink is a filled area
_DOUBLE_PT = 5               # two lines side by side this close are one (a double border)
_GAP_PT = 8                  # a line broken (a copier's dropout) by no more than this is whole
_MEET_PT = 6                 # a line's end this near a line the other way meets it
_EDGE_PT = 8                 # a strip of ink along the scan's edge no wider is its shadow
_FIT_CHARS = 6               # a line this long or longer is sized by its width when its
                             # typeface wasn't matched surely
_FIT_LEAST = 0.75            # ... down to this share of the size its letters' height gives
_CLOSE_FIT = 0.05            # a typeface fitting a line this nearly as well as another is
                             # as likely (scan_text's fit, 0-1)


def _rebuilt_scan(page, out):
    """Add to out a page made of what the scanned page shows: its recognized text written
    to show (as scan_text matches it to the letters), ruled lines as lines, the rest of
    its ink as pictures. The paper itself is left out (Word's page is the paper)."""
    import cv2
    import numpy as np
    from . import scan_text, text_edit
    rot = page.rotation
    tmp = scan_text._picture_only(page)          # the scan alone, upright
    try:
        z = _WORD_DPI / 72
        pix = tmp[0].get_pixmap(matrix=pymupdf.Matrix(z, z), colorspace=pymupdf.csRGB,
                                alpha=False)
    finally:
        tmp.close()
    rgb = np.frombuffer(pix.samples, np.uint8).reshape(
        pix.height, pix.stride)[:, :pix.width * 3].reshape(pix.height, pix.width, 3)
    gray = rgb.mean(axis=2)
    paper = float(np.percentile(gray, 90))
    ink = gray < paper - scan_text.MARK_STEP
    hgt, wid = ink.shape
    if rot:
        page.set_rotation(0)                       # (the copy export works on, not the user's)
    # a page scanned a little turned is straightened first: Word's tables are made of lines
    # straight across and down, and a turned table's lines, made straight, cut its rows. Its
    # lines of text are measured the way they run (a page stored sideways: down)
    runs = [abs(line["dir"][0]) >= 0.9 for _r, line in text_edit.text_lines(page)
            if abs(line["dir"][0]) >= 0.9 or abs(line["dir"][1]) >= 0.9]
    turn = _skew(ink, across=sum(runs) * 2 >= len(runs)) if runs else 0.0
    if abs(turn) >= _SKEW_DEG:
        tm = cv2.getRotationMatrix2D((wid / 2, hgt / 2), turn, 1.0)
        rgb = cv2.warpAffine(np.ascontiguousarray(rgb), tm, (wid, hgt), flags=cv2.INTER_LINEAR,
                             borderMode=cv2.BORDER_REPLICATE)
        gray = rgb.mean(axis=2)
        ink = gray < paper - scan_text.MARK_STEP

        def straight(pt):
            return pymupdf.Point((tm[0, 0] * pt.x * z + tm[0, 1] * pt.y * z + tm[0, 2]) / z,
                                 (tm[1, 0] * pt.x * z + tm[1, 1] * pt.y * z + tm[1, 2]) / z)
    else:
        def straight(pt):
            return pymupdf.Point(pt)

    def straight_rect(r):
        r = pymupdf.Rect(r)
        pts = [straight(q) for q in (r.tl, r.tr, r.bl, r.br)]
        return pymupdf.Rect(min(q.x for q in pts), min(q.y for q in pts),
                            max(q.x for q in pts), max(q.y for q in pts))
    new = out.new_page(width=page.rect.width, height=page.rect.height)
    words = np.zeros_like(ink)

    def px(r):
        return (max(0, int(r.x0 * z) - 2), max(0, int(r.y0 * z) - 2),
                min(wid, int(np.ceil(r.x1 * z)) + 2), min(hgt, int(np.ceil(r.y1 * z)) + 2))
    fonts = {}                  # the fonts put in the page: {name: pymupdf.Font}

    def face(c):
        """The name of candidate font c in the new page (a font file put in the first time)."""
        if c[5] is None:
            if c[0] not in fonts:
                fonts[c[0]] = pymupdf.Font(c[0])
        elif c[0] not in fonts:
            new.insert_font(fontname=c[0], **c[5])
            fonts[c[0]] = pymupdf.Font(fontfile=c[5]["fontfile"])
        return c[0]
    read = []
    for rect, line in text_edit.text_lines(page):
        text = text_edit.line_text(line).strip()
        if not text:
            continue
        rect = straight_rect(rect)
        x0, y0, x1, y1 = px(rect)
        m = max(2, int(3 * z))
        ring = np.concatenate([gray[max(0, y0 - m):y0, x0:x1].ravel(), gray[y1:y1 + m, x0:x1].ravel(),
                               gray[y0:y1, max(0, x0 - m):x0].ravel(), gray[y0:y1, x1:x1 + m].ravel()])
        if ring.size and float(np.median(ring)) < paper - scan_text.MARK_STEP:
            continue        # (words on a colored area, as in a logo: they stay in its picture)
        try:
            sc = scan_text.analyze(page, line, text)
        except Exception:
            sc = None                  # (the match failed: the text layer's own size)
        read.append((rect, line, text, sc))
    family = _page_family(read)
    writes = []                 # (the text goes on last: over the pictures, as on the scan)
    for rect, line, text, sc in read:
        span = text_edit.main_span(line)
        size, origin = float(span["size"]), pymupdf.Point(line["spans"][0]["origin"])
        color, name = text_edit._rgb(span["color"]), "helv"
        cand = None
        if sc:
            # as tall as the scanned letters; a condensed or wide typeface (Word can't write
            # one narrower) at the size that keeps the line as long, so the layout holds
            size = sc["size"] * min(1.0, sc.get("stretch", 1.0))
            origin, color = sc["origin"], sc["color"]
            cand = sc["font"]
            fit = sc.get("fits") or {}
            if cand is not None and family is not None and cand[1] != family and \
                    fit.get(family, 0.0) >= fit.get(cand[1], 0.0) - _CLOSE_FIT:
                # (a short line that fits another typeface about as well as the page's own:
                # the page's, so a paragraph or a table keeps one font)
                cand, size = None, sc["size"]
            if cand is None and family is not None:
                # a line whose letters matched no font surely (a long line on a poor copy
                # drifts from any font's widths; misread letters): the typeface the page's
                # sure lines matched, at the size that keeps it as long as the scanned one
                cand = _family_font(family, sc["bold"] or sc.get("heavy", False),
                                    sc.get("italic", False))
                target = _ink_width(sc, rect)
                try:
                    f = pymupdf.Font(fontfile=cand[5]["fontfile"]) if cand[5] else \
                        pymupdf.Font(cand[0])
                    wide = f.text_length(text, fontsize=1)
                except Exception:
                    wide = 0
                # (a short line's width says little of its size: one letter's side bearings
                # are much of it; and no line is narrowed past what a typeface can be)
                if wide > 0 and target > 0 and len(text) >= _FIT_CHARS:
                    size = min(size, max(_FIT_LEAST * size, target / wide))
            if cand is not None and sc.get("leans") and not cand[4]:
                cand = _styled_font(cand, cand[3], True)      # (letters leaning: italic)
            if cand:
                name = face(cand)
            else:
                name = _OBLIQUE["sans"][1 if sc["bold"] else 0] if sc.get("leans") else \
                    "hebo" if sc["bold"] else "helv"
        parts = [(text, name)]
        n = len(text.split())
        weights = (sc.get("words") if sc else None) or [None] * n
        leans = (sc.get("word_leans") if sc else None) or [None] * n
        if all(scan_text._plain(c) for c in text) and len(weights) == len(leans) == n and \
                ((True in weights and False in weights) or (True in leans and False in leans)):
            # a bold label and a regular value on one line ("Inspection Number: 1926666"), a
            # few words in italics: each word in its own weight and slant, of the line's
            # typeface
            heavy = bool(cand[3]) if cand else bool(sc["bold"])
            slant = bool(cand[4]) if cand else False
            parts = [(run, face(_styled_font(cand, b, i)) if cand else
                      _OBLIQUE["sans"][1 if b else 0] if i else "hebo" if b else "helv")
                     for run, b, i in _styled_runs(text, weights, leans, heavy, slant)]
        if not all(scan_text._plain(c) for c in text):
            parts = [(text, "china-s")]          # (letters the Western fonts don't have)
        writes.append((straight(origin), parts, max(1.0, size), color,
                       text_edit.line_rotation(line)))
        for r in ([straight_rect(c) for c in sc["cover"]] if sc and sc.get("cover") else [rect]):
            x0, y0, x1, y1 = px(r)
            words[y0:y1, x0:x1] = True
    rest = (ink & ~words).astype(np.uint8)
    # ruled lines (tables, forms): long thin runs of ink, across or down (_ruled_lines). Those
    # meeting a line the other way (a grid) are written as lines, which Word's tables are
    # made of, and so is one right under a line of text (an underline: Word underlines the
    # text); another lone one (a signature line) stays in the pictures, since Word drops a
    # lone line
    def under_text(seg):
        """True for a line across just under a line of text, as long as a good part of it."""
        mid = seg["pos"] / z
        for rect, _line, _text, _sc in read:
            tall = rect.height
            over = min(rect.x1, seg["b"] / z) - max(rect.x0, seg["a"] / z)
            if rect.y0 + 0.6 * tall <= mid <= rect.y1 + 0.4 * tall and \
                    over >= 0.5 * (seg["b"] - seg["a"]) / z:
                return True
        return False
    rules = np.zeros_like(rest)
    # (lines down are looked for in all the ink: a line of text close to a table's side
    # takes a bite out of it in rest, but letters are never that tall)
    tallest = max([r[0].height for r in read] or [0.0]) * z
    for seg in _ruled_lines(rest, z, under_text, ink.astype(np.uint8), tallest):
        boxes = seg["boxes"]
        shade = np.concatenate([rgb[y:y + h, x:x + w][rest[y:y + h, x:x + w] > 0]
                                for x, y, w, h in boxes])
        col = tuple(float(v) / 255 for v in np.median(shade, axis=0)) if len(shade) else (0, 0, 0)
        if seg["across"]:
            a, b = pymupdf.Point(seg["a"] / z, seg["pos"] / z), pymupdf.Point(seg["b"] / z, seg["pos"] / z)
        else:
            a, b = pymupdf.Point(seg["pos"] / z, seg["a"] / z), pymupdf.Point(seg["pos"] / z, seg["b"] / z)
        new.draw_line(a, b, color=col, width=max(0.4, seg["thick"] / z))
        for x, y, w, h in boxes:
            rules[y:y + h, x:x + w] |= rest[y:y + h, x:x + w]
    # the rest of the ink: pictures (a logo, a signature, a stamp's border), each cut from
    # the scan with the words and ruled lines in it painted over with the paper
    rest &= ~cv2.dilate(rules, np.ones((3, 3), np.uint8))
    near = max(3, int(6 * z))
    grown = cv2.dilate(rest, np.ones((near, near), np.uint8))
    count, _labels, stats, _c = cv2.connectedComponentsWithStats(grown)
    speck = _SPECK_PT * z
    paper_rgb = np.array([255, 255, 255], np.uint8)
    for k in range(1, count):
        x, y, w, h, _area = stats[k]
        if max(w, h) < speck or rest[y:y + h, x:x + w].sum() < speck * speck / 2:
            continue
        if min(w, h) <= _EDGE_PT * z and (x <= 1 or y <= 1 or x + w >= wid - 1 or
                                           y + h >= hgt - 1):
            continue            # (the shadow of the paper's edge, a strip along the scan's)
        tone = _shaded_area(rest[y:y + h, x:x + w], gray[y:y + h, x:x + w],
                            (words | rules.astype(bool))[y:y + h, x:x + w], z)
        if tone is not None:
            # a shaded area (printed as fine dots): a box of its shade, under the text
            new.draw_rect(pymupdf.Rect(x / z, y / z, (x + w) / z, (y + h) / z), color=None,
                          fill=(tone, tone, tone), width=0)
            continue
        crop = rgb[y:y + h, x:x + w].copy()
        crop[(words | rules.astype(bool))[y:y + h, x:x + w]] = paper_rgb
        crop[~ink[y:y + h, x:x + w]] = 255        # (the paper's gray: white, as Word's page)
        part = pymupdf.Pixmap(pymupdf.csRGB, int(w), int(h), crop.tobytes(), False)
        new.insert_image(pymupdf.Rect(x / z, y / z, (x + w) / z, (y + h) / z), pixmap=part)
    ahead = {0: (1, 0), 90: (0, -1), 180: (-1, 0), 270: (0, 1)}
    for origin, parts, size, color, turn in writes:
        at = pymupdf.Point(origin)
        for text, name in parts:
            new.insert_text(at, text, fontsize=size, fontname=name, color=color, rotate=turn)
            if len(parts) > 1:              # (the next run starts where this one ends)
                font = fonts.get(name) or fonts.setdefault(name, pymupdf.Font(name))
                dx, dy = ahead.get(turn % 360, (1, 0))
                w = font.text_length(text, fontsize=size)
                at = pymupdf.Point(at.x + dx * w, at.y + dy * w)
    if rot:
        new.set_rotation(rot)
        new.remove_rotation()             # (drawn as it's shown: see to_word)


def _ruled_lines(rest, z, under_text, down=None, tallest=0.0):
    """The ruled lines of a scanned page's ink (rest: a 0/1 array at z pixels a point, the
    words left out), as Word's tables want them: straight across or down, one line for a
    double border, whole where a copier broke it, each end meeting the line it stops at.
    Only those in a grid (meeting a line the other way) and those under_text(line) says
    to keep. down: the ink to find lines down in (rest if None), with no letters taller
    than tallest (pixels). [{"across", "pos" (across it, pixels), "a", "b" (its ends,
    along it), "thick" (pixels), "boxes" [(x, y, w, h) of its ink]}]"""
    import cv2
    import numpy as np
    n = max(3, int(_RULE_PT * z))
    gap = max(2, int(_BREAK_PT * z))
    segs = []
    for across in (True, False):
        src = rest if across or down is None else down
        long = n if across or down is None else max(n, int(1.3 * tallest))
        kernel = np.ones((1, long) if across else (long, 1), np.uint8)
        bridge = np.ones((1, gap) if across else (gap, 1), np.uint8)
        # (a copier breaks a thin line into dashes: the breaks are bridged first)
        opened = cv2.morphologyEx(cv2.morphologyEx(src, cv2.MORPH_CLOSE, bridge),
                                  cv2.MORPH_OPEN, kernel)
        count, labels, stats, _c = cv2.connectedComponentsWithStats(opened, 8)
        for k in range(1, count):
            x, y, w, h, area = stats[k]
            length = w if across else h
            thick = area / max(1, length)       # (by its ink: a slightly tilted scan's line
            if thick > _THIN_PT * z:            # has a wider box than it is thick)
                continue                        # (not a line: a filled area)
            ys, xs = np.nonzero(labels[y:y + h, x:x + w] == k)
            pos = float((ys + y).mean()) if across else float((xs + x).mean())
            segs.append({"across": across, "pos": pos, "a": float(x if across else y),
                         "b": float(x + w if across else y + h), "thick": float(thick),
                         "boxes": [(int(x), int(y), int(w), int(h))]})

    def merge(near, along):
        """Join lines of one direction lying within near of each other across and overlapping
        (along < 0: by at least half the shorter) or within along of each other."""
        joined = True
        while joined:
            joined = False
            segs.sort(key=lambda g: (g["across"], g["pos"], g["a"]))
            for i in range(len(segs)):
                for j in range(i + 1, len(segs)):
                    p, q = segs[i], segs[j]
                    if p["across"] != q["across"]:
                        break
                    if q["pos"] - p["pos"] > near:
                        break
                    over = min(p["b"], q["b"]) - max(p["a"], q["a"])
                    short = min(p["b"] - p["a"], q["b"] - q["a"])
                    if (along < 0 and over >= 0.5 * short) or (along >= 0 and over >= -along):
                        lp, lq = p["b"] - p["a"], q["b"] - q["a"]
                        twin = along < 0              # (a double border: the ink of both)
                        segs[i] = {"across": p["across"],
                                   "pos": (p["pos"] * lp + q["pos"] * lq) / (lp + lq),
                                   "a": min(p["a"], q["a"]), "b": max(p["b"], q["b"]),
                                   "thick": min(_THIN_PT * z, p["thick"] + q["thick"]) if twin
                                   else max(p["thick"], q["thick"]),
                                   "boxes": p["boxes"] + q["boxes"]}
                        del segs[j]
                        joined = True
                        break
                if joined:
                    break
    merge(_DOUBLE_PT * z, -1)                   # a double border: one line
    merge(_BREAK_PT * z, _GAP_PT * z)           # a line a copier broke: whole

    slack = _MEET_PT * z

    def meets(p, q):
        """True when line p reaches line q (the other way) or comes within slack of it."""
        return q["a"] - slack <= p["pos"] <= q["b"] + slack and \
            p["a"] - slack <= q["pos"] <= p["b"] + slack
    kept = [g for g in segs if any(meets(g, o) for o in segs if o["across"] != g["across"])
            or (g["across"] and under_text(g))]
    # each end that stops short of (or runs a little past) a line the other way meets it
    for g in kept:
        for o in kept:
            if o["across"] == g["across"] or not o["a"] - slack <= g["pos"] <= o["b"] + slack:
                continue
            if abs(g["a"] - o["pos"]) <= slack:
                g["a"] = o["pos"]
            if abs(g["b"] - o["pos"]) <= slack:
                g["b"] = o["pos"]
    return kept


def _shaded_area(ink, gray, taken, z):
    """The shade (0-1 gray) of an area printed as fine dots all over (a shaded box of a
    form), or None for anything else: ink that isn't spread evenly in small dots over most
    of its box. taken: where words and ruled lines were (their dots are gone)."""
    import cv2
    import numpy as np
    h, w = ink.shape
    free = ~taken
    if min(h, w) < 6 * z or free.mean() < 0.3:
        return None
    share = float(ink[free].mean())
    if not 0.03 <= share <= 0.5:
        return None
    count, _labels, stats, _c = cv2.connectedComponentsWithStats(ink.astype(np.uint8), 8)
    if count < 30:
        return None
    sizes = np.maximum(stats[1:, cv2.CC_STAT_WIDTH], stats[1:, cv2.CC_STAT_HEIGHT])
    if float(np.mean(sizes <= 2 * z)) < 0.9:
        return None                         # (letters, a drawing: not dots)
    # spread evenly: every part of the box (outside the words) holds dots
    for i in range(4):
        for j in range(4):
            part = (slice(i * h // 4, (i + 1) * h // 4), slice(j * w // 4, (j + 1) * w // 4))
            room = free[part]
            if room.mean() >= 0.5 and ink[part][room].mean() < 0.3 * share:
                return None
    # as dark as it looks against the paper (Word's page is white)
    paper = max(1.0, float(np.percentile(gray[free], 90)))
    return round(min(1.0, float(gray[free].mean()) / paper), 3)


def _page_family(found):
    """The typeface a scanned page's lines matched surely, most of its letters: its label
    ("Times", "Arial"), or None when no line matched one surely."""
    from collections import Counter
    count = Counter()
    for _rect, _line, text, sc in found:
        if sc and sc["font"] and not sc.get("unsure"):
            count[sc["font"][1]] += len(text)
    return count.most_common(1)[0][0] if count else None


def _family_font(family, bold, italic=False):
    """The candidate font (scan_text) of that typeface, bold or not, italic or not; the
    nearest it has otherwise (upright before regular: its regular one when it has neither)."""
    from . import scan_text
    same = [c for c in scan_text.candidates() if c[1] == family]
    for want in ((bool(bold), bool(italic)), (bool(bold), False), (False, False)):
        for c in same:
            if (bool(c[3]), bool(c[4])) == want:
                return c
    return same[0] if same else scan_text.candidates()[0]


_OBLIQUE = {"sans": ("heit", "hebi", "Helvetica"), "serif": ("tiit", "tibi", "Times"),
            "mono": ("coit", "cobi", "Courier")}


def _styled_font(cand, bold, italic):
    """Candidate font cand's typeface in that weight and slant: its own italic when it has
    one, else the built-in italic of its kind (no installed typeface is matched in italic, and
    no built-in one in bold italic)."""
    from . import scan_text
    if not italic:
        return _family_font(cand[1], bold)
    for c in scan_text.candidates():
        if c[1] == cand[1] and bool(c[3]) == bool(bold) and c[4]:
            return c
    regular, heavy, label = _OBLIQUE.get(cand[2], _OBLIQUE["sans"])
    return (heavy if bold else regular, label, cand[2], bool(bold), True, None)


def _styled_runs(text, weights, leans, bold, italic):
    """The line's text in runs of words of one weight and slant: [(text, bold, italic)], each
    but the last ending in its space. weights, leans: each word's (scan_text's per-word ones,
    or None for all; a word's None: the line's own, bold and italic)."""
    words = text.split()
    weights = weights or [None] * len(words)
    leans = leans or [None] * len(words)
    runs = []
    for word, heavy, lean in zip(words, weights, leans):
        style = (bold if heavy is None else heavy, italic if lean is None else lean)
        if runs and runs[-1][1] == style:
            runs[-1][0].append(word)
        else:
            runs.append(([word], style))
    return [(" ".join(w) + (" " if k < len(runs) - 1 else ""),) + style
            for k, (w, style) in enumerate(runs)]


def _skew(ink, across=True):
    """How many degrees a scanned page's ink is turned (counterclockwise to straighten it):
    the turn that lines its rows of letters (across: True; its columns, for lines of text
    running down) and its ruled lines up best (the rows' ink totals vary most). 0 for a
    page with too little ink to tell, or where no turn lines it up clearly better."""
    import cv2
    import numpy as np
    h, w = ink.shape
    k = max(1, w // 800)
    small = cv2.resize(ink.astype(np.uint8) * 255, (w // k, h // k), interpolation=cv2.INTER_AREA)
    if small.mean() < 0.5:
        return 0.0
    sh, sw = small.shape

    def sharp(a):
        m = cv2.getRotationMatrix2D((sw / 2, sh / 2), a, 1.0)
        rows = cv2.warpAffine(small, m, (sw, sh), flags=cv2.INTER_NEAREST).sum(
            axis=1 if across else 0, dtype=np.float64)
        return float(np.sum(np.diff(rows) ** 2))
    best = max(np.arange(-3.0, 3.01, 0.25), key=sharp)
    best = max(np.arange(best - 0.25, best + 0.26, 0.05), key=sharp)
    if sharp(best) < 1.05 * sharp(0.0):
        return 0.0
    return round(float(best), 2)


def _ink_width(sc, rect):
    """How long (points) a scanned line's letters are: the bands analyze found them in, or
    the text layer's box."""
    if sc.get("cover"):
        return max(r[2] for r in sc["cover"]) - min(r[0] for r in sc["cover"])
    return rect.width


def to_excel(pdf_bytes, out_path, pages=None, progress=None):
    """Tables found on the pages -> one worksheet each. Pages without detected tables
    get a sheet with their text lines (one per row, split into cells at large gaps)."""
    from openpyxl import Workbook
    from openpyxl.utils import get_column_letter
    doc = pymupdf.open(stream=pdf_bytes, filetype="pdf")
    wb = Workbook()
    wb.remove(wb.active)
    tables_found = 0

    def append_text(ws, values):
        ws.append(values)
        for cell in ws[ws.max_row]:
            if isinstance(cell.value, str):
                cell.data_type = "s"  # PDF content is text, never a formula.
    for i in _pages(doc, pages):
        if progress:
            progress(i)
        page = doc[i]
        try:
            tabs = page.find_tables().tables
        except Exception:
            tabs = []
        for k, t in enumerate(tabs, 1):
            ws = wb.create_sheet(tr("P{page} table {n}").format(page=i + 1, n=k)[:31])
            for row in t.extract():
                append_text(ws, [("" if c is None else str(c)) for c in row])
            tables_found += 1
        if not tabs:
            ws = wb.create_sheet(tr("P{page} text").format(page=i + 1)[:31])
            for row in _text_rows(page):
                append_text(ws, row)
    for ws in wb.worksheets:
        for col in ws.columns:
            width = max((len(str(c.value)) for c in col if c.value is not None), default=8)
            ws.column_dimensions[get_column_letter(col[0].column)].width = min(60, width + 2)
    if not wb.worksheets:
        wb.create_sheet(tr("Empty"))
    wb.save(out_path)
    doc.close()
    return tables_found


def _text_rows(page):
    """Lines of words, split into cells where the horizontal gap is large."""
    words = page.get_text("words", sort=True)
    rows, cur, cur_y = [], [], None
    for w in words:
        yc = (w[1] + w[3]) / 2
        if cur_y is None or abs(yc - cur_y) > (w[3] - w[1]) * 0.6:
            if cur:
                rows.append(cur)
            cur, cur_y = [], yc
        cur.append(w)
    if cur:
        rows.append(cur)
    out = []
    for row in rows:
        row.sort(key=lambda w: w[0])
        cells, text, last_x1 = [], "", None
        for w in row:
            gap = 0 if last_x1 is None else w[0] - last_x1
            if last_x1 is not None and gap > 2.5 * (w[3] - w[1]):
                cells.append(text)
                text = w[4]
            else:
                text = (text + " " + w[4]) if text else w[4]
            last_x1 = w[2]
        cells.append(text)
        out.append(cells)
    return out


def to_powerpoint(pdf_bytes, out_path, pages=None, progress=None, dpi=200):
    from pptx import Presentation
    from pptx.util import Emu
    import io
    doc = pymupdf.open(stream=pdf_bytes, filetype="pdf")
    prs = Presentation()
    first = doc[0].rect
    emu_per_pt = 12700
    prs.slide_width = Emu(int(first.width * emu_per_pt))
    prs.slide_height = Emu(int(first.height * emu_per_pt))
    blank = prs.slide_layouts[6]
    for i in _pages(doc, pages):
        if progress:
            progress(i)
        page = doc[i]
        pm = page.get_pixmap(dpi=dpi, annots=True)
        slide = prs.slides.add_slide(blank)
        # fit the page inside the slide (pages can differ in size)
        sw, sh = prs.slide_width, prs.slide_height
        scale = min(sw / (page.rect.width * emu_per_pt), sh / (page.rect.height * emu_per_pt))
        w, h = int(page.rect.width * emu_per_pt * scale), int(page.rect.height * emu_per_pt * scale)
        slide.shapes.add_picture(io.BytesIO(pm.tobytes("png")), (sw - w) // 2, (sh - h) // 2, w, h)
        text = page.get_text().strip()
        if text:
            slide.notes_slide.notes_text_frame.text = text
    prs.save(out_path)
    doc.close()
    return out_path


def to_dxf(pdf_bytes, out_path, pages=None, units="inches", progress=None):
    """Vector content -> DXF. Each page is placed side by side (with a gap) in model space,
    as it appears on screen (page rotation applied), Y axis pointing up as CAD expects."""
    import ezdxf
    from ezdxf.enums import TextEntityAlignment
    doc = pymupdf.open(stream=pdf_bytes, filetype="pdf")
    dxf = ezdxf.new("R2010", setup=True)
    units = _UNIT_NAMES.get(units, units)
    dxf.units = _DXF_UNITS[units]
    msp = dxf.modelspace()
    k = _UNITS_EN[units]
    x_offset = 0.0
    counts = {"lines": 0, "curves": 0, "text": 0}
    for i in _pages(doc, pages):
        if progress:
            progress(i)
        page = doc[i]
        m = page.rotation_matrix
        height = page.rect.height                    # displayed height

        def P(pt):
            q = pymupdf.Point(pt) * m
            return ((q.x + x_offset) * k, (height - q.y) * k)

        layer = f"PAGE_{i + 1}"
        dxf.layers.add(layer)
        for path in page.get_drawings():
            color = path.get("color") or path.get("fill") or (0, 0, 0)
            attribs = {"layer": layer,
                       "true_color": ezdxf.rgb2int(tuple(int(c * 255) for c in color[:3]))}
            for item in path["items"]:
                op = item[0]
                if op == "l":
                    msp.add_line(P(item[1]), P(item[2]), dxfattribs=attribs)
                    counts["lines"] += 1
                elif op == "re":
                    r = item[1]
                    pts = [P(r.tl), P(r.tr), P(r.br), P(r.bl)]
                    msp.add_lwpolyline(pts, close=True, dxfattribs=attribs)
                    counts["lines"] += 1
                elif op == "qu":
                    q = item[1]
                    msp.add_lwpolyline([P(q.ul), P(q.ur), P(q.lr), P(q.ll)], close=True,
                                       dxfattribs=attribs)
                    counts["lines"] += 1
                elif op == "c":
                    # cubic Bezier -> polyline with 12 segments (exact enough for drawings)
                    p0, p1, p2, p3 = (pymupdf.Point(v) for v in item[1:5])
                    pts = []
                    for s in range(13):
                        t = s / 12
                        a = (1 - t) ** 3
                        b = 3 * (1 - t) ** 2 * t
                        c = 3 * (1 - t) * t ** 2
                        d = t ** 3
                        pts.append(P(p0 * a + p1 * b + p2 * c + p3 * d))
                    msp.add_lwpolyline(pts, dxfattribs=attribs)
                    counts["curves"] += 1
        td = page.get_text("dict", flags=pymupdf.TEXTFLAGS_DICT & ~pymupdf.TEXT_PRESERVE_IMAGES)
        for b in td["blocks"]:
            if b.get("type") != 0:
                continue
            for line in b["lines"]:
                dx, dy = line["dir"]
                for s in line["spans"]:
                    if not s["text"].strip():
                        continue
                    # direction on screen (apply page rotation), then flip y for CAD
                    v = pymupdf.Point(dx, dy) * pymupdf.Matrix(m.a, m.b, m.c, m.d, 0, 0)
                    angle = math.degrees(math.atan2(-v.y, v.x))
                    c = s["color"]
                    t = msp.add_text(s["text"], height=s["size"] * 0.72 * k, rotation=angle,
                                     dxfattribs={"layer": layer, "true_color": c})
                    t.set_placement(P(s["origin"]), align=TextEntityAlignment.LEFT)
                    counts["text"] += 1
        x_offset += page.rect.width + 36
    dxf.saveas(out_path)
    doc.close()
    return counts


def image_path(out_base, fmt, i):
    """The file to_images writes page i to: plan_p1.png, plan_p2.png..."""
    return f"{out_base}_p{i + 1}.{fmt}"


def to_images(pdf_bytes, out_base, fmt="png", dpi=200, pages=None, progress=None):
    doc = pymupdf.open(stream=pdf_bytes, filetype="pdf")
    paths = []
    for i in _pages(doc, pages):
        if progress:
            progress(i)
        pm = doc[i].get_pixmap(dpi=dpi, annots=True)
        path = image_path(out_base, fmt, i)
        if fmt in ("jpg", "jpeg"):
            pm.save(path, jpg_quality=90)
        else:
            pm.save(path)
        paths.append(path)
    doc.close()
    return paths


def to_text(pdf_bytes, out_path, pages=None, progress=None):
    doc = pymupdf.open(stream=pdf_bytes, filetype="pdf")
    with open(out_path, "w", encoding="utf-8") as f:
        for i in _pages(doc, pages):
            if progress:
                progress(i)
            f.write("===== " + tr("Page {page}").format(page=i + 1) + " =====\n")
            f.write(doc[i].get_text(sort=True))
            f.write("\n")
    doc.close()
    return out_path
