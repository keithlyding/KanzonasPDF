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
            cv.convert(out_path, pages=convert_pages)
        finally:
            cv.close()
    finally:
        os.remove(tmp)
    return {"rebuilt": rebuilt, "unread": unread}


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
    new = out.new_page(width=page.rect.width, height=page.rect.height)
    words = np.zeros_like(ink)

    def px(r):
        return (max(0, int(r.x0 * z) - 2), max(0, int(r.y0 * z) - 2),
                min(wid, int(np.ceil(r.x1 * z)) + 2), min(hgt, int(np.ceil(r.y1 * z)) + 2))
    fonts = set()
    for rect, line in text_edit.text_lines(page):
        text = text_edit.line_text(line).strip()
        if not text:
            continue
        x0, y0, x1, y1 = px(rect)
        m = max(2, int(3 * z))
        ring = np.concatenate([gray[max(0, y0 - m):y0, x0:x1].ravel(), gray[y1:y1 + m, x0:x1].ravel(),
                               gray[y0:y1, max(0, x0 - m):x0].ravel(), gray[y0:y1, x1:x1 + m].ravel()])
        if ring.size and float(np.median(ring)) < paper - scan_text.MARK_STEP:
            continue        # (words on a colored area, as in a logo: they stay in its picture)
        span = text_edit.main_span(line)
        try:
            sc = scan_text.analyze(page, line, text)
        except Exception:
            sc = None                  # (the match failed: the text layer's own size)
        size, origin = float(span["size"]), pymupdf.Point(line["spans"][0]["origin"])
        color, name = text_edit._rgb(span["color"]), "helv"
        if sc:
            # as tall as the scanned letters; a condensed or wide typeface (Word can't write
            # one narrower) at the size that keeps the line as long, so the layout holds
            size = sc["size"] * min(1.0, sc.get("stretch", 1.0))
            origin, color = sc["origin"], sc["color"]
            cand = sc["font"]
            if cand and cand[5] is None:
                name = cand[0]
            elif cand:
                if cand[0] not in fonts:
                    new.insert_font(fontname=cand[0], **cand[5])
                    fonts.add(cand[0])
                name = cand[0]
            elif sc["bold"]:
                name = "hebo"
        if not all(scan_text._plain(c) for c in text):
            name = "china-s"            # (letters the Western fonts don't have)
        new.insert_text(origin, text, fontsize=max(1.0, size), fontname=name, color=color,
                        rotate=text_edit.line_rotation(line))
        for r in (sc["cover"] if sc and sc.get("cover") else [rect]):
            x0, y0, x1, y1 = px(pymupdf.Rect(r))
            words[y0:y1, x0:x1] = True
    rest = (ink & ~words).astype(np.uint8)
    # ruled lines (tables, forms): long thin runs of ink, across or down. Those meeting a line
    # the other way (a grid) are written as lines, which Word's tables are made of; a lone one
    # (a signature line, an underline) stays in the pictures, since Word drops a lone line
    n = max(3, int(_RULE_PT * z))
    thin = 3 * z
    found = {}
    for kernel, across in ((np.ones((1, n), np.uint8), True), (np.ones((n, 1), np.uint8), False)):
        opened = cv2.morphologyEx(rest, cv2.MORPH_OPEN, kernel)
        contours, _ = cv2.findContours(opened, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        found[across] = [b for b in (cv2.boundingRect(c) for c in contours)
                         if (b[3] if across else b[2]) <= thin]   # (not a filled area)

    def meets(a, b, slack=int(3 * z)):
        return a[0] - slack <= b[0] + b[2] and b[0] - slack <= a[0] + a[2] and \
            a[1] - slack <= b[1] + b[3] and b[1] - slack <= a[1] + a[3]
    rules = np.zeros_like(rest)
    for across in (True, False):
        for x, y, w, h in found[across]:
            if not any(meets((x, y, w, h), o) for o in found[not across]):
                continue
            shade = rgb[y:y + h, x:x + w][rest[y:y + h, x:x + w] > 0]
            col = tuple(float(v) / 255 for v in np.median(shade, axis=0)) if len(shade) else (0, 0, 0)
            if across:
                a, b = pymupdf.Point(x / z, (y + h / 2) / z), pymupdf.Point((x + w) / z, (y + h / 2) / z)
            else:
                a, b = pymupdf.Point((x + w / 2) / z, y / z), pymupdf.Point((x + w / 2) / z, (y + h) / z)
            new.draw_line(a, b, color=col, width=max(0.4, (h if across else w) / z))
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
        crop = rgb[y:y + h, x:x + w].copy()
        crop[(words | rules.astype(bool))[y:y + h, x:x + w]] = paper_rgb
        crop[~ink[y:y + h, x:x + w]] = 255        # (the paper's gray: white, as Word's page)
        part = pymupdf.Pixmap(pymupdf.csRGB, int(w), int(h), crop.tobytes(), False)
        new.insert_image(pymupdf.Rect(x / z, y / z, (x + w) / z, (y + h) / z), pixmap=part)
    if rot:
        new.set_rotation(rot)
        new.remove_rotation()             # (drawn as it's shown: see to_word)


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
