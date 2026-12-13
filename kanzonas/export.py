"""Export a PDF to other formats.

Word        pdf2docx (MIT): rebuilds paragraphs, tables and images as an editable .docx.
Excel       PyMuPDF table detection -> openpyxl (MIT); one sheet per table found.
PowerPoint  python-pptx (MIT): one slide per page, its text as text boxes over a picture of
            the rest of the page, and the page's text in the speaker notes.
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
    are drawn upright first, as they're shown. A page made by a program with a drawing, a
    sign from a font of signs or a table told apart by shaded rows is made ready for pdf2docx
    first (word_native.prepare). Returns {"rebuilt": [page numbers, 1-based], "unread":
    [scanned pages without recognized text, kept as pictures]}."""
    from pdf2docx import Converter
    src = pymupdf.open(stream=pdf_bytes, filetype="pdf")
    wanted = list(_pages(src, pages))
    try:
        out, rebuilt, unread = _readable(src, wanted, progress, word=True)
        if out is not None:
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
        _tidy_word(out_path, scans=bool(rebuilt))
    except Exception:
        pass        # (laid out as pdf2docx left it: all there, if cramped)
    return {"rebuilt": rebuilt, "unread": unread}


def _readable(src, wanted, progress=None, word=False):
    """The pages wanted (indexes into src) as a document whose text shows and stands upright,
    for the exports that read a page's text where it shows (Word, PowerPoint): scanned pages
    with recognized text rebuilt (_rebuilt_scan), pages turned with Rotate pages drawn as
    they're shown, for Word (word: True) pages made by a program made ready for pdf2docx
    (word_native), the others as they are. (document, rebuilt, unread): document None when
    no page needs either (src as it is); rebuilt and unread the 1-based numbers of the
    scanned pages rebuilt and of those without recognized text (left pictures)."""
    from . import scan_text
    rebuilt = []
    scans = {i for i in wanted if scan_text.scanned_page(src[i])}
    unread = [i + 1 for i in wanted if i not in scans and _bare_scan(src[i])]
    native = set()
    if word:
        from . import word_native
        native = {i for i in wanted if i not in scans and word_native.needed(src[i])}
    if not scans and not native and not any(src[i].rotation for i in wanted):
        return None, rebuilt, unread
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
        if i in native:
            try:
                word_native.prepare(out[-1])
            except Exception:
                # (a page that can't be made ready goes in as it is: pdf2docx lays it
                # out as it would have)
                out.delete_page(-1)
                if src[i].rotation:
                    _upright(out, src, i)
                else:
                    out.insert_pdf(src, from_page=i, to_page=i)
    return out, rebuilt, unread


def _tidy_word(path, scans=False):
    """Put right what pdf2docx leaves wrong in the Word file at path (see _side_by_side,
    _tidy_table and, when it holds scanned pages rebuilt, _heading_apart); left as it is
    when it has nothing to put right."""
    from docx import Document
    from docx.oxml.ns import qn
    doc = Document(path)
    changed = _side_by_side(doc.element.body)
    if scans:
        for p in list(doc.element.body.iter(qn("w:p"))):
            changed = _heading_apart(p) or changed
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


_HEADING_STEP = 0.8          # points: a heading's line this much larger or smaller than the
                             # line after it, in one paragraph, is a paragraph of its own


def _heading_apart(p):
    """Split paragraph p (w:p) after a heading pdf2docx ran into the text under it: its first
    runs all bold or underlined, ending a line (a space), then a run neither bold nor
    underlined at another size. A rebuilt scan writes each line at one size, so a size
    changing there is a line ending, not words set apart within one (seen on Windows: "POST
    THIS CITATION" and its paragraph in one). True when split."""
    import copy
    from docx.oxml.ns import qn
    runs = [r for r in p if r.tag == qn("w:r")]

    def size(r):
        sz = r.find(qn("w:rPr") + "/" + qn("w:sz"))
        return int(sz.get(qn("w:val"))) / 2 if sz is not None else None

    def marked(r):
        rpr = r.find(qn("w:rPr"))
        if rpr is None:
            return False
        for tag in ("w:b", "w:u"):
            el = rpr.find(qn(tag))
            if el is not None and el.get(qn("w:val")) not in ("0", "false", "none"):
                return True
        return False

    def text(r):
        return "".join(t.text or "" for t in r.iter(qn("w:t")))

    def breaks(r):
        """True when run r ends a line: a line break, a tab or a space last in it."""
        return (r.find(qn("w:br")) is not None or r.find(qn("w:tab")) is not None
                or r.find(qn("w:cr")) is not None or text(r)[-1:].isspace())
    for k in range(1, len(runs)):
        before = [r for r in runs[:k] if text(r).strip()]
        if not before or not text(runs[k]).strip():
            continue
        last = runs.index(before[-1])
        # (a line's end can be in a run of its own between the two: a space, a line break)
        if not any(breaks(r) for r in runs[last:k]):
            continue
        a, b = size(before[-1]), size(runs[k])
        if a is None or b is None or abs(a - b) < _HEADING_STEP:
            continue
        if all(marked(r) for r in before) and not marked(runs[k]):
            rest = copy.deepcopy(p)
            for el in list(rest):
                if el.tag != qn("w:pPr"):
                    rest.remove(el)
            for r in runs[k:]:
                rest.append(r)              # (moved: a run is in one place only)
            p.addnext(rest)
            return True
    return False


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
_FILL_PT = 2                 # ink solid this far beside a run of ink: it's part of a filled area
_INKED_ALONG = 0.75          # a line with ink along less of its length than this (a row of a
_DOTTED_BESIDE = 0.3         # shading's dots, joined by the bridging, has about half) and
                             # ink along this much of it on both sides, near and further, is
                             # a shading's row (a copier's pinholed underline has paper under
                             # it)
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
    # a form's check boxes: written as box characters (where this computer has a font with
    # them; else they stay pictures), and painted out of the scan the lines of text are
    # measured on (a box would count as one of their letters)
    boxes = _check_boxes(ink, z)
    box_face = _box_face() if boxes else None
    plain = ink.copy() if boxes and not box_face else ink       # (the ink without the boxes)
    back = cv2.invertAffineTransform(tm) if boxes and abs(turn) >= _SKEW_DEG else None
    for x, y, w, h, _marked in boxes:
        plain[y:y + h, x:x + w] = False
        pts = [(x, y), (x + w, y), (x, y + h), (x + w, y + h)]
        if back is not None:
            pts = [(back[0, 0] * a + back[0, 1] * b + back[0, 2],
                    back[1, 0] * a + back[1, 1] * b + back[1, 2]) for a, b in pts]
        r = pymupdf.Rect(min(a for a, _b in pts), min(b for _a, b in pts),
                         max(a for a, _b in pts), max(b for _a, b in pts)) / z
        page.draw_rect(r + (-0.5, -0.5, 0.5, 0.5), color=None, fill=(1, 1, 1), width=0)
    if box_face:
        new.insert_font(fontname="kzbox", fontfile=box_face[0])
    words = np.zeros_like(ink)
    tight = np.zeros_like(ink)              # (the words' boxes without the margin px adds)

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
    read_sizes = []             # (each line's box, type size and baseline: for the check boxes)
    line_writes = []            # (which of writes each of read_sizes' lines is)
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
        turn_to = text_edit.line_rotation(line)
        at = straight(origin)
        inner = [b for b in boxes if rect.y0 * z <= b[1] + b[3] / 2 <= rect.y1 * z and
                 rect.x0 * z < b[0] + b[2] / 2 < rect.x1 * z] if turn_to % 360 == 0 else []
        pieces = (_pieces_at_boxes(parts, inner, rect, at, max(1.0, size), plain, z,
                                   lambda n: fonts.get(n) or fonts.setdefault(n, pymupdf.Font(n)))
                  if inner else None) or [(at, parts)]
        line_writes.append((len(writes), len(pieces)) if turn_to % 360 == 0 else None)
        for at, ps in pieces:
            writes.append((at, ps, max(1.0, size), color, turn_to))
        read_sizes.append((rect, max(1.0, size), pieces[0][0].y, pieces, color))
        for r in ([straight_rect(c) for c in sc["cover"]] if sc and sc.get("cover") else [rect]):
            x0, y0, x1, y1 = px(r)
            words[y0:y1, x0:x1] = True
            tight[max(0, int(r.y0 * z)):int(np.ceil(r.y1 * z)),
                  max(0, int(r.x0 * z)):int(np.ceil(r.x1 * z))] = True
    for x, y, w, h, marked in boxes:
        if not box_face:
            words[y:y + h, x:x + w] = False      # (no font with boxes: they stay pictures)
            continue
        writes.append(_box_write(box_face, (x, y, w, h, marked), z, read_sizes))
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
    # (lines are looked for in all the ink: a line of text close to a table's line takes a
    # bite out of it in rest, but no letter is that long or tall)
    tallest = max([r[0].height for r in read] or [0.0]) * z
    lone = []
    found = _ruled_lines(rest, z, under_text, ink.astype(np.uint8), tallest, lone,
                         (ink & ~tight).astype(np.uint8))
    sizes = sorted(size for _r, size, *_rest in read_sizes)
    usual = sizes[len(sizes) // 2] if sizes else 10.0

    def font_of(n):
        return fonts.get(n) or fonts.setdefault(n, pymupdf.Font(n))
    for seg in lone:
        # a line to write on beside a line of text ("Name: ____"): underscores, in that
        # line's typeface and size, on its baseline (Word keeps them on the line). One with
        # a line of text's words standing on it (a date's "__/__/__"): that line, its words
        # where they stand on it and underscores between. Another (a signature's line over
        # its label, a rule over a page's footer): underscores of the page's usual size where
        # it is. Word drops a line on its own, and lays a picture of one out with room to
        # spare around it: the page would grow
        along = _written_along(seg, z, read_sizes, plain, font_of)
        if along is not None and line_writes[along[0]] is not None:
            k, n = line_writes[along[0]]
            at, ps = along[1]
            rect, size, _base, _pieces, color = read_sizes[along[0]]
            writes[k:k + n] = [(at, ps, size, color, 0)] + [None] * (n - 1)
            read_sizes[along[0]] = (rect, size, at.y, [along[1]], color)
            for x, y, w, h in seg["boxes"]:
                rules[y:y + h, x:x + w] |= rest[y:y + h, x:x + w]
            continue
        fill = _fill_in(seg, z, read_sizes, font_of)
        if fill is None:
            # (the color of its middle: thin underscores in the color of its blurred edges
            # would look faint)
            shade = np.concatenate([rgb[y:y + h, x:x + w][rest[y:y + h, x:x + w] > 0]
                                    for x, y, w, h in seg["boxes"]])
            core = shade[shade.mean(axis=1) < paper - scan_text.INK_STEP] if len(shade) \
                else shade
            shade = core if len(core) else shade
            col = tuple(float(v) / 255 for v in np.median(shade, axis=0)) if len(shade) \
                else (0, 0, 0)
            # (the text's boxes as written, by its fonts' ascenders and descenders: a
            # heading may be written taller than its OCR box)
            fill = _underscores(seg["a"] / z, seg["b"] / z, seg["pos"] / z, usual, col,
                                [_written_box(r, size, base, pieces, font_of)
                                 for r, size, base, pieces, _c in read_sizes])
            if fill is None:
                continue                        # (no room for them: it stays a picture)
        writes.append(fill)
        for x, y, w, h in seg["boxes"]:
            rules[y:y + h, x:x + w] |= rest[y:y + h, x:x + w]
    for seg in found:
        boxes = seg["boxes"]
        shade = np.concatenate([rgb[y:y + h, x:x + w][rest[y:y + h, x:x + w] > 0]
                                for x, y, w, h in boxes])
        col = tuple(float(v) / 255 for v in np.median(shade, axis=0)) if len(shade) else (0, 0, 0)
        if seg["across"]:
            a, b = pymupdf.Point(seg["a"] / z, seg["pos"] / z), pymupdf.Point(seg["b"] / z, seg["pos"] / z)
            a.x, b.x = _underline_ends(seg, z, read_sizes, found, lambda n: fonts.get(n) or
                                       fonts.setdefault(n, pymupdf.Font(n)))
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
    for origin, parts, size, color, turn in filter(None, writes):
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


def _ruled_lines(rest, z, under_text, down=None, tallest=0.0, lone=None, outside=None):
    """The ruled lines of a scanned page's ink (rest: a 0/1 array at z pixels a point, the
    words left out), as Word's tables want them: straight across or down, one line for a
    double border, whole where a copier broke it, each end meeting the line it stops at.
    Only those in a grid (meeting a line the other way) and those under_text(line) says
    to keep. down: the ink to find the lines in (rest if None: all of it, words too, so a
    line running close under a line of text isn't cut where the text's box takes a bite out
    of it), with no letters taller than tallest (pixels). [{"across", "pos" (across it, pixels), "a", "b" (its ends,
    along it), "thick" (pixels), "boxes" [(x, y, w, h) of its ink]}]. The lines across left
    out are added to the list lone, if given. outside: the ink outside the words' own boxes
    (rest if None; rest leaves out a margin round them too), for how much of a line shows."""
    import cv2
    import numpy as np
    n = max(3, int(_RULE_PT * z))
    gap = max(2, int(_BREAK_PT * z))
    segs = []
    for across in (True, False):
        src = rest if down is None else down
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
            own = labels[y:y + h, x:x + w] == k
            if across and down is not None:
                # measured by its ink outside the words: letters standing on it (or the flat
                # feet of a row of them, "2026", blurred into one run) aren't the line
                own &= (rest if outside is None else outside)[y:y + h, x:x + w] > 0
                if own.sum() < 0.08 * area:
                    continue        # (a table's line close over its headings or under a
                                    # line of text is mostly in their boxes, but some of it
                                    # shows between them; a row of letters' feet doesn't)
                area, length = int(own.sum()), max(1, int(own.any(axis=0).sum()))
            thick = area / max(1, length)       # (by its ink: a slightly tilted scan's line
            if thick > _THIN_PT * z:            # has a wider box than it is thick)
                continue                        # (not a line: a filled area)
            if _in_fill(src, across, x, y, w, h, z):
                continue                        # (a strip of a filled shape, a logo's disc
                                                # between its letters: not a line)
            if _shading_row(src, across, x, y, w, h, z):
                continue                        # (a row of a shaded box's dots: not a line)
            ys, xs = np.nonzero(own)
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
    if lone is not None:
        lone.extend(g for g in segs if g["across"] and not any(g is k for k in kept))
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


_BOX_PT = (5.0, 16.0)        # a check box of a form is this tall and wide (points)
_BOX_FONTS = ("segoeuisymbol", "dejavusans", "freesans", "notosanssymbols2", "applesymbols",
              "arialunicodems", "msgothic", "freeserif", "unifont")
_BOX_CHARS = ("\u2610", "\u2612")          # an empty box, a box with a cross in it
_BOX_FACE = []                  # [(font file, glyph metrics)] once looked for (None: none)


def _check_boxes(ink, z):
    """The check boxes of a scanned form (ink: a True/False array at z pixels a point): small
    squares drawn as a thin outline, with ink in all four corners (a letter O or D has none
    in some), marked when there's ink inside (a cross, a tick). [(x, y, w, h, marked)] in
    pixels."""
    import cv2
    import numpy as np
    lo, hi = _BOX_PT[0] * z, _BOX_PT[1] * z
    count, labels, stats, _c = cv2.connectedComponentsWithStats(ink.astype(np.uint8), 8)
    out = []
    for k in range(1, count):
        x, y, w, h, area = stats[k]
        if not (lo <= w <= hi and lo <= h <= hi and 0.8 <= w / h <= 1.25):
            continue
        own = labels[y:y + h, x:x + w] == k
        t = max(2, int(round(0.18 * min(w, h))))

        def straight(band):
            """How much of its length the straightest line in band (rows) runs: two
            rows together, for a line a scan blurred across a pixel's edge."""
            return max(float((band[i] | band[i + 1]).mean()) for i in range(len(band) - 1))
        # each side a straight line along nearly all its length, at the box's edge (the
        # serifs of an H or an n reach its corners, but leave its sides open)
        if min(straight(own[:t]), straight(own[-t:][::-1]), straight(own[:, :t].T),
               straight(own[:, -t:].T[::-1])) < 0.85:
            continue

        def thick(rows):
            """How thick a side is (rows: across it, from the box's edge inward): its
            first run of ink, in the side's middle, where no mark inside reaches."""
            mid = rows[len(rows) * 3 // 10:len(rows) * 7 // 10, :len(rows[0]) // 2]
            runs = []
            for r in mid:
                on = np.nonzero(r)[0]
                if not len(on):
                    return 99
                off = np.nonzero(~r[on[0]:])[0]
                runs.append(off[0] if len(off) else len(r) - on[0])
            return float(np.median(runs)) if runs else 99
        # (thin, as a box is drawn: a bold n's stems are thick)
        if max(thick(own), thick(own[::-1]), thick(own.T), thick(own.T[::-1])) > \
                max(2.5, 0.16 * min(w, h)):
            continue
        c = max(1, int(round(0.15 * min(w, h))))
        if not all(own[a, b].any() for a, b in ((slice(0, c), slice(0, c)),
                                                (slice(0, c), slice(w - c, w)),
                                                (slice(h - c, h), slice(0, c)),
                                                (slice(h - c, h), slice(w - c, w)))):
            continue
        m = max(t + 1, int(round(0.25 * min(w, h))))
        inside = ink[y + m:y + h - m, x + m:x + w - m]
        if inside.size == 0:
            continue
        # (an outline: not a filled square; what's inside, the mark, may be its own ink)
        if area - own[m:h - m, m:w - m].sum() < 0.5 * (2 * (w + h) * t - 4 * t * t):
            continue
        out.append((int(x), int(y), int(w), int(h), float(inside.mean()) > 0.04))
    return out


def _in_fill(ink, across, x, y, w, h, z):
    """True when the run of ink in box x, y, w, h (pixels; across or down) lies along a solid
    filled area: on one side or the other, the ink goes on solid for _FILL_PT past it along
    most of its length (a table's line has paper beside it, or the dots a shaded row is
    printed with, or another line of a double border, which ends sooner)."""
    band = max(3, int(_FILL_PT * z))
    hgt, wid = ink.shape
    if across:
        sides = (ink[max(0, y - band - 1):max(0, y - 1), x:x + w],
                 ink[min(hgt, y + h + 1):min(hgt, y + h + 1 + band), x:x + w])
        axis = 0
    else:
        sides = (ink[y:y + h, max(0, x - band - 1):max(0, x - 1)],
                 ink[y:y + h, min(wid, x + w + 1):min(wid, x + w + 1 + band)])
        axis = 1
    for side in sides:
        if side.size and side.shape[axis] >= band and \
                ((side > 0).mean(axis=axis) >= 0.9).mean() >= 0.6:
            return True
    return False


def _shading_row(ink, across, x, y, w, h, z):
    """True when the run of ink in box x, y, w, h (pixels; across or down) is a row of a
    shading's dots joined up: ink along less than _INKED_ALONG of its length, and ink along
    at least _DOTTED_BESIDE of it on both sides, both within _FILL_PT and from there to twice
    that (a shading's dots go on all round; a copier's pinholed underline, found as a few
    thin rows, has paper under it)."""
    axis = 0 if across else 1
    if (ink[y:y + h, x:x + w] > 0).any(axis=axis).mean() >= _INKED_ALONG:
        return False
    band = max(3, int(_FILL_PT * z))           # (as far as the next row of dots)
    for near in (1, 1 + band):
        if across:
            sides = (ink[max(0, y - near - band):max(0, y - near), x:x + w],
                     ink[y + h + near:y + h + near + band, x:x + w])
        else:
            sides = (ink[y:y + h, max(0, x - near - band):max(0, x - near)],
                     ink[y:y + h, x + w + near:x + w + near + band])
        if not all(side.size and (side > 0).any(axis=axis).mean() >= _DOTTED_BESIDE
                   for side in sides):
            return False
    return True


def _underline_ends(seg, z, lines, segs, font_of):
    """Where line seg (across, one of _ruled_lines') starts and ends, in points: an underline
    (just under a line of text as written, lines: [(box, size, baseline, pieces, color)])
    is kept within the text's ends where it reaches a little past them (the scan's letters
    are a hair wider than the font's), as pdf2docx underlines text only with a line no
    longer than it; a line meeting another (a table's) keeps its ends."""
    a, b, pos = seg["a"] / z, seg["b"] / z, seg["pos"] / z
    for rect, size, base, pieces, _color in lines:
        if not base - 0.1 * size <= pos <= base + 0.5 * size:
            continue
        first = pieces[0][0].x
        at, parts = pieces[-1]
        try:
            last = at.x + sum(font_of(name).text_length(t, fontsize=size) for t, name in parts)
        except Exception:
            continue            # (a font that can't be measured: the line as found)
        slack = 0.8 * size
        if b <= first or a >= last:
            continue

        def free(end):
            return not any(not o["across"] and abs(o["pos"] / z - end) <= slack and
                           o["a"] / z - slack <= pos <= o["b"] / z + slack for o in segs)
        if first - slack <= a < first and free(a):
            a = first + 0.05
        if last < b <= last + slack and free(b):
            b = last - 0.05
        break
    return a, b


_UNDERSCORE = (0.155, 0.02)    # Helvetica's "_": its ink's middle under the baseline, its
                               # left edge before the origin (by the type size)
_LEAST_UNDERSCORE = 5.0        # underscores no smaller (points): a line on its own between
                               # lines of text closer than that stays a picture
_LIFT = 0.15                   # underscores up to this much higher than their line (by their
                               # size), to clear a line of text close under it


def _written_box(rect, size, base, pieces, font_of):
    """The box of a line of text as _rebuilt_scan writes it (rect: its OCR box; size, base:
    its type size and baseline; pieces: [(origin, [(text, font name)])]), as pdf2docx sees
    it: from its fonts' ascender to their descender (the OCR box isn't on the page written)."""
    try:
        fonts = [font_of(name) for _at, parts in pieces for _t, name in parts]
        up = max(f.ascender for f in fonts)
        down = min(f.descender for f in fonts)
    except Exception:
        up, down = 1.1, -0.3        # (a font that can't be read: generous)
    return pymupdf.Rect(rect.x0, base - up * size, rect.x1, base - down * size)


def _underscores(a, b, pos, size, color, others=()):
    """The underscores (Helvetica, size at most) that draw a line across from a to b at pos
    (points): an entry of _rebuilt_scan's writes, or None. No longer than the line (Word
    mustn't wrap them), and small enough that their box (taller than their ink: Helvetica's
    ascender and descender) stays clear of the lines of text others (rects) above and below
    (pdf2docx drops one of two lines of text over each other), up to _LIFT of their size
    higher than the line where a line of text close under it leaves no room (a signature's
    line over its label): None when even the smallest wouldn't fit."""
    rise, drop = 1.075 + _UNDERSCORE[0], 0.299 - _UNDERSCORE[0]
    top, bottom = -math.inf, math.inf           # (the room between the text above and below)
    for r in others:
        if r.x1 <= a or r.x0 >= b:
            continue
        if r.y1 <= pos:                                   # (a line of text above it)
            top = max(top, r.y1)
        elif r.y0 >= pos - _LIFT * size:                  # (below it, or just over it)
            bottom = min(bottom, r.y0)
        else:
            return None                                   # (through it)
    # as big as fits between them (at most size), at the line or as little above it as clears
    # the text below
    size = min(size, (bottom - top) / (rise + drop), (pos - top) / rise)
    if drop > _LIFT:
        size = min(size, (bottom - pos) / (drop - _LIFT))
    if not size >= _LEAST_UNDERSCORE:
        return None
    at = min(pos, bottom - drop * size)
    if at < pos - _LIFT * size - 1e-6 or at - rise * size < top - 1e-6:
        return None
    one = pymupdf.get_text_length("_", "helv", size)
    count = max(1, int((b - a) / one))
    return (pymupdf.Point(a + _UNDERSCORE[1] * size, at - _UNDERSCORE[0] * size),
            [("_" * count, "helv")], size, color, 0)


def _fill_in(seg, z, lines, font_of):
    """The underscores that write line seg (one of _ruled_lines', across) on the line of
    text it's on, before or after its words: an entry of _rebuilt_scan's writes, or None
    when it's on no line of text. lines: [(box, type size, baseline, pieces, color)];
    font_of(name): a pymupdf.Font."""
    pos, a, b = seg["pos"] / z, seg["a"] / z, seg["b"] / z
    best = None
    for rect, size, base, pieces, color in lines:
        if not rect.y0 <= pos <= rect.y1 + 0.3 * rect.height:
            continue
        after, before = a - rect.x1, rect.x0 - b
        near = after if after >= -0.5 * size else before if before >= -0.5 * size else None
        if near is None or near > 4 * size:
            continue
        if best is None or near < best[0]:
            name = pieces[-1][1][-1][1] if after >= -0.5 * size else pieces[0][1][0][1]
            best = (near, size, base, name, color)
    if best is None:
        return None
    _near, size, base, name, color = best
    try:
        one = font_of(name).text_length("_", fontsize=size)
    except Exception:
        one = 0.0       # (a font that can't be measured)
    if one <= 0:
        return None
    count = max(1, int(round((b - a) / one)))
    return (pymupdf.Point(a, base), [("_" * count, name)], size, color, 0)


def _written_along(seg, z, lines, ink, font_of):
    """A line of text whose words stand on line seg (one of _ruled_lines', across), the line
    longer than they are (a date's "__/__/__", read as "/ /"), written as one: (which of
    lines, (origin, parts)), its words where their ink is and underscores of its font for the
    rest of the line; or None. lines: [(box, type size, baseline, pieces, color)]; ink: the
    page's (0/1, z pixels a point); font_of(name): a pymupdf.Font."""
    import numpy as np
    pos, a, b = seg["pos"] / z, seg["a"] / z, seg["b"] / z
    for i, (rect, size, base, pieces, _color) in enumerate(lines):
        if not (base - 0.2 * size <= pos <= base + 0.5 * size and
                a - 0.5 * size <= rect.x0 and rect.x1 <= b + 0.5 * size and
                rect.width < 0.9 * (b - a)):
            continue
        words = [(w, name) for _at, parts in pieces for text, name in parts for w in text.split()]
        if not words:
            return None
        # where the words' ink is: above the line, in runs of columns, joined over the
        # narrowest gaps until there are as many as words
        y0 = max(0, int(rect.y0 * z))
        y1 = int((pos - 0.5 * seg["thick"] / z) * z) - 1
        x0, x1 = max(0, int(a * z)), int(np.ceil(b * z))
        if y1 <= y0:
            return None
        cols = ink[y0:y1, x0:x1].any(axis=0)
        edges = np.flatnonzero(np.diff(np.r_[0, cols.view(np.int8), 0]))
        runs = [[x0 + s, x0 + e] for s, e in zip(edges[::2], edges[1::2])]
        if len(runs) < len(words):
            return None
        while len(runs) > len(words):
            k = min(range(len(runs) - 1), key=lambda j: runs[j + 1][0] - runs[j][1])
            runs[k:k + 2] = [[runs[k][0], runs[k + 1][1]]]
        try:
            one = font_of(words[0][1]).text_length("_", fontsize=size)
            wide = [font_of(name).text_length(w, fontsize=size) for w, name in words]
        except Exception:
            return None         # (a font that can't be measured: as it was)
        if one <= 0:
            return None
        parts, at = [], a
        for (w, name), (s, _e), width in zip(words, runs, wide):
            n = max(0, int(round((s / z - at) / one)))
            parts += [("_" * n, name)] if n else []
            parts.append((w, name))
            at += n * one + width
        n = int(round((b - at) / one))
        if n > 0:
            parts.append(("_" * n, words[-1][1]))
        joined = []                                 # (runs of one font made one)
        for text, name in parts:
            if joined and joined[-1][1] == name:
                joined[-1] = (joined[-1][0] + text, name)
            else:
                joined.append((text, name))
        return i, (pymupdf.Point(a, base), joined)
    return None


def _box_write(face, box, z, lines):
    """What writes check box box (x, y, w, h, marked: pixels) in font face (_box_face): an
    entry of _rebuilt_scan's writes. On a line of text (lines: [(box, type size, baseline,
    ...)])
    at its size and on its baseline, where that keeps the box about as big (so Word puts
    them on one line); else at the size that makes it as tall as the scanned one."""
    path, (left, top, bottom) = face
    x, y, w, h, marked = box
    size = h / z / max(0.1, top - bottom)
    base = (y + h) / z - bottom * size
    cy = (y + h / 2) / z
    for rect, line_size, line_base, _pieces, _color in lines:
        if rect.y0 <= cy <= rect.y1 and 0.75 <= size / line_size <= 1.33 and \
                rect.x0 - 3 * line_size <= x / z <= rect.x1 + 3 * line_size:
            size, base = line_size, line_base
            break
    return (pymupdf.Point(x / z - left * size, base), [(_BOX_CHARS[1 if marked else 0], "kzbox")],
            size, (0, 0, 0), 0)


def _pieces_at_boxes(parts, boxes, rect, origin, size, ink, z, font_of):
    """A line of text with check boxes in it ("[ ] Good   [ ] Fair   [x] Poor", read as one
    line "Good Fair Poor") cut into the pieces between the boxes, each written where its
    ink starts (as one line its words would run together, the boxes over them): [(origin,
    parts)], or None when its words don't share out among the pieces. parts: the line's
    runs [(text, font name)]; boxes: those in it (pixels); rect, origin: the line's (points);
    ink: the page's, without the boxes; font_of(name): a pymupdf.Font."""
    import numpy as np
    y0, y1 = max(0, int(rect.y0 * z)), int(np.ceil(rect.y1 * z))
    edges = [rect.x0 * z] + [v for b in sorted(boxes) for v in (b[0], b[0] + b[2])] + \
        [rect.x1 * z]
    segs = []                               # (where its ink starts, how wide it is: points)
    for a, b in zip(edges[::2], edges[1::2]):
        a = max(0, int(a))
        cols = np.nonzero(ink[y0:y1, a:int(np.ceil(b))].any(axis=0))[0]
        if len(cols) and cols[-1] - cols[0] + 1 >= 0.3 * size * z:
            segs.append(((a + cols[0]) / z, (cols[-1] - cols[0] + 1) / z))
    words = [(w, name) for text, name in parts for w in text.split()]
    n, m = len(words), len(segs)
    if m < 2 or n < m:
        return None
    wide = [font_of(name).text_length(w, fontsize=size) for w, name in words]
    space = font_of(words[0][1]).text_length(" ", fontsize=size)
    # the words shared out in order, each piece's as long as its ink (least squares)
    cost = np.full((m + 1, n + 1), np.inf)
    cost[0, 0] = 0.0
    back = np.zeros((m + 1, n + 1), int)
    for i in range(1, m + 1):
        for j in range(i, n - (m - i) + 1):
            for k in range(i - 1, j):
                run = sum(wide[k:j]) + space * (j - k - 1)
                c = cost[i - 1, k] + (run - segs[i - 1][1]) ** 2
                if c < cost[i, j]:
                    cost[i, j], back[i, j] = c, k
    cuts, j = [n], n
    for i in range(m, 0, -1):
        j = int(back[i, j])
        cuts.append(j)
    cuts = cuts[::-1]
    out = []
    for i, (x, _w) in enumerate(segs):
        runs = []
        for w, name in words[cuts[i]:cuts[i + 1]]:
            if runs and runs[-1][1] == name:
                runs[-1][0].append(w)
            else:
                runs.append(([w], name))
        ps = [(" ".join(ws) + (" " if k < len(runs) - 1 else ""), name)
              for k, (ws, name) in enumerate(runs)]
        # (the first piece where the line starts, if no box is before it: its origin)
        start = origin.x if i == 0 and x - rect.x0 < 0.5 * size else x
        out.append((pymupdf.Point(start, origin.y), ps))
    return out


def _box_face():
    """A font on this computer with the empty and crossed boxes (Segoe UI Symbol on
    Windows, DejaVu Sans on most Linux), and where its box sits by its type size:
    (font file, (left, top, bottom: the box's ink from the origin, by the size)), or None."""
    if _BOX_FACE:
        return _BOX_FACE[0]
    from . import text_edit
    import numpy as np
    found = None
    fonts = text_edit._system_fonts()
    for key in _BOX_FONTS:
        path = fonts.get(key)
        if not path:
            continue
        try:
            font = pymupdf.Font(fontfile=path)
            if not all(font.has_glyph(ord(c)) for c in _BOX_CHARS):
                continue
            doc = pymupdf.open()
            pg = doc.new_page(width=200, height=200)
            pg.insert_font(fontname="kzbox", fontfile=path)
            pg.insert_text((50, 150), _BOX_CHARS[0], fontsize=100, fontname="kzbox")
            pix = pg.get_pixmap(colorspace=pymupdf.csGRAY, alpha=False)
            doc.close()
            dark = np.frombuffer(pix.samples, np.uint8).reshape(
                pix.height, pix.stride)[:, :pix.width] < 128
            ys, xs = np.nonzero(dark)
            if not len(xs):
                continue
            found = (path, (float(xs.min() - 50) / 100, float(150 - ys.min()) / 100,
                            float(ys.max() + 1 - 150) / 100))
            break
        except Exception:
            continue            # (a font file PyMuPDF can't read or draw: the next one)
    _BOX_FACE.append(found)
    return found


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
    or None for all; a word's None: the line's own, bold and italic). A word of signs only
    (":", "-") is in the style of the word before it: too small to measure on its own."""
    words = text.split()
    weights = weights or [None] * len(words)
    leans = leans or [None] * len(words)
    runs = []
    for word, heavy, lean in zip(words, weights, leans):
        style = (bold if heavy is None else heavy, italic if lean is None else lean)
        if runs and not any(c.isalnum() for c in word):
            style = runs[-1][1]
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


_PPT_MOST = 51206400            # EMU: PowerPoint's largest slide side (56 inches)
_EMU = 12700                    # EMU a point
# PDF's standard fonts by the names PowerPoint finds on every computer
_PPT_FONTS = {"helvetica": "Arial", "arial": "Arial", "arialmt": "Arial",
              "times": "Times New Roman", "timesroman": "Times New Roman",
              "timesnewroman": "Times New Roman", "timesnewromanpsmt": "Times New Roman",
              "courier": "Courier New", "couriernew": "Courier New",
              "couriernewpsmt": "Courier New", "symbol": "Symbol",
              "zapfdingbats": "Wingdings"}
# how high their letters reach over the baseline (by the size), where PowerPoint puts a line
# (other fonts: about as high)
_PPT_ASCENT = {"Arial": 0.905, "Times New Roman": 0.891, "Courier New": 0.833}
# fonts of about the same widths, to count the spaces a gap takes
_PPT_WIDTHS = {"Arial": "helv", "Times New Roman": "tiro", "Courier New": "cour"}
_STYLE_WORDS = re.compile(r"(bold|italic|oblique|regular|book|medium|semibold|demi|black|heavy|"
                          r"light|mt|ps)+$", re.I)


def to_powerpoint(pdf_bytes, out_path, pages=None, progress=None, dpi=200):
    """One slide per page: the page's text as PowerPoint text boxes (each line one, in its
    font, size, color, bold and italic, where it is on the page), over a picture of the
    rest of the page (drawings, pictures, markups), and the page's text in the slide's
    speaker notes. Scanned pages with recognized text are rebuilt first, as for Word
    (_readable): their text comes out as text in the fonts matched to the scan. Text that
    doesn't run across (turned, or written down a drawing) stays in the picture. Returns
    {"rebuilt": [...], "unread": [...]} as to_word does."""
    from pptx import Presentation
    from pptx.util import Emu
    import io
    src = pymupdf.open(stream=pdf_bytes, filetype="pdf")
    try:
        wanted = list(_pages(src, pages))
        out, rebuilt, unread = _readable(src, wanted, progress)
        doc = out if out is not None else src
        order = range(doc.page_count) if out is not None else wanted
        prs = Presentation()
        first = doc[order[0]].rect
        # (a sheet bigger than PowerPoint's largest slide is made smaller, all of it alike)
        k = min(1.0, _PPT_MOST / (first.width * _EMU), _PPT_MOST / (first.height * _EMU))
        prs.slide_width = Emu(int(first.width * _EMU * k))
        prs.slide_height = Emu(int(first.height * _EMU * k))
        blank = prs.slide_layouts[6]
        for n, i in enumerate(order):
            if progress and out is None:
                progress(i)
            page = doc[i]
            sw, sh = prs.slide_width, prs.slide_height
            # (pages of other sizes fit inside the slide, centered)
            scale = min(sw / (page.rect.width * _EMU), sh / (page.rect.height * _EMU))
            left = (sw - page.rect.width * _EMU * scale) / 2
            top = (sh - page.rect.height * _EMU * scale) / 2
            lines = _slide_text(page)
            picture = _without_text(doc, i, [line["rect"] for line in lines], dpi)
            slide = prs.slides.add_slide(blank)
            slide.shapes.add_picture(io.BytesIO(picture), int(left), int(top),
                                     int(page.rect.width * _EMU * scale),
                                     int(page.rect.height * _EMU * scale))
            for line in lines:
                _add_text_box(slide, line, left, top, scale)
            text = page.get_text().strip()
            if text:
                slide.notes_slide.notes_text_frame.text = text
        prs.save(out_path)
    finally:
        if out is not None:
            out.close()
        src.close()
    return {"rebuilt": rebuilt, "unread": unread}


def _ppt_font(name):
    """The font name PowerPoint is given for a PDF font: its family without the subset tag
    and style words (ABCDEF+Arial-BoldMT: Arial), PDF's standard fonts by the names every
    computer has."""
    name = name.split("+", 1)[-1]
    family = _STYLE_WORDS.sub("", name.split("-")[0].split(",")[0]) or name
    return _PPT_FONTS.get(family.lower().replace(" ", ""), family)


def _slide_text(page):
    """The lines of page's text that become text boxes: [{"base", "size", "asc",
    "rect", "spans": [(text, font, size, rgb, bold, italic)]}]. Only text that shows and runs
    across. Each line is a box of its own: a box of several lines needs its line spacing set
    exactly, and programs place the first line of such a box differently (LibreOffice a
    line's spacing less a fifth of the size under its top); one line they place alike."""
    found = []
    for block in page.get_text("dict", flags=pymupdf.TEXT_PRESERVE_WHITESPACE |
                                pymupdf.TEXT_PRESERVE_LIGATURES)["blocks"]:
        for line in block.get("lines", []):
            if abs(line["dir"][0] - 1) > 1e-3 or abs(line["dir"][1]) > 1e-3:
                continue
            spans = [s for s in line["spans"] if s.get("alpha", 255) and s["text"].strip()]
            if not spans:
                continue
            runs, end = [], None
            for s in spans:
                c = s["color"]
                font = s["font"]
                bold = bool(s["flags"] & 16) or "bold" in font.lower() or \
                    "black" in font.lower() or "heavy" in font.lower()
                italic = bool(s["flags"] & 2) or "italic" in font.lower() or \
                    "oblique" in font.lower()
                name = _ppt_font(font)
                text = s["text"]
                if end is not None:
                    # (the room between it and the run before: as many spaces as fill it, so
                    # a value set apart from its label stays apart)
                    space = pymupdf.get_text_length(" ", _PPT_WIDTHS.get(name, "helv"),
                                                    s["size"])
                    wide = s["bbox"][0] - end
                    lead = len(text) - len(text.lstrip())
                    n = max(1 if lead or runs[-1][0][-1:].isspace() else 0,
                            int(round(wide / space)) if wide > 0.6 * space else 0)
                    runs[-1] = (runs[-1][0].rstrip(),) + runs[-1][1:]
                    text = " " * n + text.lstrip()
                runs.append((text, name, s["size"], ((c >> 16) & 255, (c >> 8) & 255, c & 255),
                             bold, italic))
                end = s["bbox"][2] - (len(s["text"]) - len(s["text"].rstrip())) * \
                    pymupdf.get_text_length(" ", _PPT_WIDTHS.get(name, "helv"), s["size"])
            runs[0] = (runs[0][0].lstrip(),) + runs[0][1:]
            runs[-1] = (runs[-1][0].rstrip(),) + runs[-1][1:]
            first = spans[0]
            found.append({"base": first["origin"][1],
                          "size": max(s["size"] for s in spans),
                          "asc": _PPT_ASCENT.get(runs[0][1], 0.9),
                          "rect": pymupdf.Rect(line["bbox"]),
                          "spans": runs})
    return found


def _without_text(doc, i, rects, dpi):
    """Page i of doc drawn as a PNG without the text in rects (the text boxes over it): the
    text taken out of a copy of the page, its drawings and pictures left as they are."""
    tmp = pymupdf.open()
    try:
        tmp.insert_pdf(doc, from_page=i, to_page=i)
        page = tmp[0]
        for r in rects:
            page.add_redact_annot(r, fill=False)
        if rects:
            page.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_NONE,
                                  graphics=pymupdf.PDF_REDACT_LINE_ART_NONE,
                                  text=pymupdf.PDF_REDACT_TEXT_REMOVE)
        # (a huge sheet is drawn at no more than about 40 megapixels)
        zoom = min(dpi / 72, math.sqrt(40e6 / max(1.0, page.rect.width * page.rect.height)))
        return page.get_pixmap(matrix=pymupdf.Matrix(zoom, zoom), annots=True).tobytes("png")
    finally:
        tmp.close()


def _add_text_box(slide, line, left, top, scale):
    """Line line (one of _slide_text's) as a text box on slide, the page placed at left, top
    (EMU) at scale: no wrapping and no margins, so it stays as long and where it is; its
    baseline on the page's."""
    from pptx.util import Emu, Pt
    from pptx.dml.color import RGBColor
    from pptx.enum.text import MSO_AUTO_SIZE
    rect = line["rect"]
    k = _EMU * scale
    # (the box's top where PowerPoint puts the line's top: its font's ascender over the
    # baseline)
    y = line["base"] - line["asc"] * line["size"]
    shape = slide.shapes.add_textbox(Emu(int(left + rect.x0 * k)), Emu(int(top + y * k)),
                                     Emu(int(rect.width * k * 1.04) + 1),
                                     Emu(int((rect.y1 - y) * k) + 1))
    tf = shape.text_frame
    tf.word_wrap = False
    tf.auto_size = MSO_AUTO_SIZE.NONE
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    para = tf.paragraphs[0]
    for text, font, size, rgb, bold, italic in line["spans"]:
        run = para.add_run()
        run.text = text
        run.font.name = font
        run.font.size = Pt(max(1.0, round(size * scale, 1)))
        run.font.bold = bold
        run.font.italic = italic
        run.font.color.rgb = RGBColor(*rgb)
    shape.name = "Text"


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
