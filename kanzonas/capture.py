"""Capture area: the area is kept as what it is and pasted into the page itself as that. Lines
and text stay lines and text (PDF drawing, sharp at any zoom and in print); a picture in it
keeps only its pixels in the box, at its own resolution; a scanned sheet (a picture under the
whole area) is taken as a picture of the area at the scan's resolution, with the markups on
it still drawing. A picture of the area is also put on the clipboard for other programs."""

import pymupdf

from . import pdfcoords

PICTURE_DPI = 600               # (at most: a scan's own resolution when lower)
PICTURE_PIXELS = 60_000_000


def snapshot(page, area):
    """One-page PDF (bytes) of `page` as displayed in `area` (a displayed-page rect), markups
    included, and the PDF-space box of the area on it."""
    data, box, _shown = take(page, area)
    return data, box


def take(page, area):
    """snapshot() and, when it drew one on the way (a scan with no markup in the area), a
    QImage of the area as shown, for other programs (else None: drawing the area again
    costs as much as the capture, every picture in it decoded once more)."""
    area = pymupdf.Rect(area) & page.rect
    scan = _scan_under(page, area)
    if scan is not None:
        return _on_scan(page, area, *scan)
    return _drawing(page, area) + (None,)


def _scan_under(page, area):
    """(dots per inch across and down, gray, grid) of a picture drawn under the whole area (a
    scanned sheet), or None. grid is the unrotated box of its pixels and their count across
    and down when it's drawn upright (they can be lined up with), else None."""
    want = area * page.derotation_matrix        # (get_image_info's boxes are unrotated)
    best = None
    for info in page.get_image_info():
        r = pymupdf.Rect(info["bbox"])
        if r.is_empty or not r.contains(want):
            continue
        dpi = 72 * (info["width"] * info["height"] / abs(r)) ** 0.5
        if best is None or dpi > best[0]:
            best = (dpi, info)
    if best is None:
        return None
    info = best[1]
    a, b, c, d = info["transform"][:4]
    r = pymupdf.Rect(info["bbox"])
    upright = abs(b) < 1e-6 and abs(c) < 1e-6 and a > 0 and d > 0
    across, down = info["width"] / r.width * 72, info["height"] / r.height * 72
    if page.rotation % 180:
        across, down = down, across             # (as displayed)
    gray = info.get("colorspace") == 1
    return (across, down), gray, (r, info["width"], info["height"]) if upright else None


def _on_scan(page, area, dpi, gray, grid):
    """snapshot() on a scanned sheet: the page's own content in the area as one picture at
    dpi (dots across and down; fewer when more than PICTURE_DPI or too many pixels), the
    markups over it kept as drawing. A capture taking in earlier pasted captures is the
    picture of what shows, so they don't pile up inside each other. With grid
    (_scan_under), at the scan's own resolution, the picture's edges are on the scan's pixel
    edges: its pixels come out exactly, not smoothed across two."""
    from .render_layers import sync_transparency
    sx, sy = dpi
    cap = min(PICTURE_DPI, 72 * (PICTURE_PIXELS / max(1.0, area.width * area.height)) ** 0.5)
    shot = area
    if grid is not None and max(sx, sy) <= cap:
        r, w, h = grid
        u = area * page.derotation_matrix
        kx, ky = r.width / w, r.height / h
        snap = pymupdf.Rect(r.x0 + int((u.x0 - r.x0) / kx + 1e-6) * kx,
                            r.y0 + int((u.y0 - r.y0) / ky + 1e-6) * ky,
                            r.x0 + -int(-(u.x1 - r.x0) / kx + 1e-6) * kx,
                            r.y0 + -int(-(u.y1 - r.y0) / ky + 1e-6) * ky)
        shot = (snap * page.rotation_matrix).normalize() & page.rect
    else:
        sx, sy = min(sx, cap), min(sy, cap)
    sync_transparency(page)             # (drawn as a page opened afresh: see there)
    # half a pixel more around: MuPDF rounds the clip to whole pixels, and one short would
    # leave the picture smaller than the area, stretched when pasted
    hx, hy = 36 / sx, 36 / sy
    shot = pymupdf.Rect(shot.x0 - hx, shot.y0 - hy, shot.x1 + hx, shot.y1 + hy) & page.rect
    want = area * page.derotation_matrix
    marked = any(a.rect.intersects(want) for a in page.annots())
    pix = page.get_pixmap(matrix=pymupdf.Matrix(sx / 72, sy / 72), clip=shot, annots=False,
                          alpha=False)
    shot = pymupdf.Rect(pix.irect) * pymupdf.Matrix(72 / sx, 72 / sy)   # (where its pixels are)
    picture = _jpeg(pix, gray)
    if marked:
        return _markups_over(page, area, shot, picture) + (None,)
    shown = _qimage(pix).copy(*(round(v) for v in (
        (area.x0 - shot.x0) * sx / 72, (area.y0 - shot.y0) * sy / 72,
        area.width * sx / 72, area.height * sy / 72)))
    out = pymupdf.open()
    try:
        pg = out.new_page(width=shot.width, height=shot.height)
        pg.insert_image(pg.rect, stream=picture)
        # the area on it, in PDF space (y up)
        box = [area.x0 - shot.x0, shot.y1 - area.y1, area.x1 - shot.x0, shot.y1 - area.y0]
        return out.tobytes(garbage=3, deflate=True), box, shown
    finally:
        out.close()


def _markups_over(page, area, shot, picture):
    """snapshot() of the markups in `area` as drawing over `picture` (JPEG bytes) of the page
    at `shot` (both displayed-page rects)."""
    doc = page.parent
    tmp = pymupdf.open()
    try:
        tmp.insert_pdf(doc, from_page=page.number, to_page=page.number, annots=True,
                       widgets=True)
        tp = tmp[0]
        _add_group_members(page, tp, area)
        _drop_markups_outside(tp, area)
        # the page's own content is in the picture: only its markups are kept as drawing
        empty = tmp.get_new_xref()
        tmp.update_object(empty, "<<>>")
        tmp.update_stream(empty, b"")
        tp.set_contents(empty)
        tmp.xref_set_key(tp.xref, "Resources", "<<>>")
        tmp.bake()
        tp = tmp[0]
        _upright(tp)
        tp = tmp[0]
        tp.insert_image(shot, stream=picture, overlay=False)
        _remove_outside(tp, area & tp.rect, False)
        box = (area * pdfcoords.to_pdf(tp)).normalize()
        return tmp.tobytes(garbage=3, deflate=True), list(box)
    finally:
        tmp.close()


def _jpeg(pix, gray=False):
    """pix as JPEG bytes at high quality (Qt's encoder: a third of the time of MuPDF's)."""
    from PySide6.QtCore import QBuffer, QByteArray, QIODevice
    if gray and pix.n != 1:
        pix = pymupdf.Pixmap(pymupdf.csGRAY, pix)
    if pix.alpha:
        pix = pymupdf.Pixmap(pix, 0)
    if pix.n not in (1, 3):
        pix = pymupdf.Pixmap(pymupdf.csRGB, pix)
    data = QByteArray()
    buf = QBuffer(data)
    buf.open(QIODevice.OpenModeFlag.WriteOnly)
    _qimage(pix).save(buf, "JPG", 92)
    buf.close()
    return bytes(data)


def _qimage(pix):
    """A QImage over pix's pixels (gray or RGB, no alpha): valid while pix is."""
    from PySide6.QtGui import QImage
    fmt = QImage.Format.Format_Grayscale8 if pix.n == 1 else QImage.Format.Format_RGB888
    return QImage(pix.samples_mv, pix.width, pix.height, pix.stride, fmt)


def _drawing(page, area):
    """snapshot() as the area's own drawing."""
    doc = page.parent
    tmp = pymupdf.open()
    try:
        tmp.insert_pdf(doc, from_page=page.number, to_page=page.number, annots=True,
                       widgets=True)
        _add_group_members(page, tmp[0], area)
        _drop_markups_outside(tmp[0], area)
        tmp.bake()                       # markups and form fields become page drawing
        _upright(tmp[0])                 # the page now shows as displayed, unrotated
        tp = tmp[0]
        keep = area & tp.rect
        whole = _crop_pictures(tp, keep)
        _remove_outside(tp, keep, whole)
        box = (area * pdfcoords.to_pdf(tp)).normalize()
        return tmp.tobytes(garbage=3, deflate=True), list(box)
    finally:
        tmp.close()


def _add_group_members(src, dst, area):
    """Copy onto dst the grouped markups of src reaching into `area` (a displayed-page rect):
    insert_pdf leaves out every markup with /IRT, and the members of a group (Arrange > Group)
    hang from its first markup by one (/RT /Group). Replies, hidden notes, stay out."""
    from . import annotations
    doc = src.parent
    keep = pymupdf.Rect(area) * src.derotation_matrix     # (Annot.rect is unrotated)
    for a in src.annots():
        if doc.xref_get_key(a.xref, "RT")[1] == "/Group" and a.rect.intersects(keep):
            annotations.write(dst, annotations.read(a))


def _drop_markups_outside(page, area):
    """Delete the markups that don't reach into `area` (a displayed-page rect): they can't
    show in the capture. A pasted capture holds the whole page it was taken from, so kept,
    every capture of a page with captures pasted on it carried all of them, each with the
    ones before it inside, twice as big each time: a dozen captures took over a minute."""
    keep = pymupdf.Rect(area) * page.derotation_matrix     # (Annot.rect is unrotated)
    out = [a.xref for a in page.annots() if not a.rect.intersects(keep)]
    if out:
        from . import pdf_speed
        # (a group's markups and replies hang from its first one: one inside stays)
        pdf_speed.delete_many(page, out, keep_replies=True)


def _upright(page):
    """Turn the page's drawing so that its PDF space is the page as displayed (y up), with
    no rotation and no crop. (PyMuPDF's remove_rotation drops the CropBox of a cropped
    page and leaves the drawing where the crop no longer shows it.)"""
    doc = page.parent
    w, h = page.rect.width, page.rect.height
    m = pdfcoords.to_page(page) * page.rotation_matrix * pymupdf.Matrix(1, 0, 0, -1, 0, h)
    data = b"\n".join([b"%.6f %.6f %.6f %.6f %.6f %.6f cm" % tuple(m)] +
                      [doc.xref_stream(x) or b"" for x in page.get_contents()])
    xref = doc.get_new_xref()
    doc.update_object(xref, "<<>>")
    doc.update_stream(xref, data)
    page.set_contents(xref)
    box = f"[0 0 {w:.6f} {h:.6f}]"
    doc.xref_set_key(page.xref, "MediaBox", box)
    doc.xref_set_key(page.xref, "CropBox", box)
    page.set_rotation(0)


def _crop_pictures(page, keep):
    """Cut each picture down to its pixels in `keep` (and a few around): a scanned sheet is one
    picture of the whole page, and blanking all of it outside the box (as _remove_outside
    does) still left a picture of the whole sheet's size in every paste, each one decoded
    whenever the page was drawn. The cut picture goes where the whole one was, as a drawing
    group placing it where its pixels were, so it shows exactly as before at its own
    resolution. A picture this can't cut (a stencil, a color key, an unusual color space) is
    left to _remove_outside. Returns whether one was left whole."""
    doc = page.parent
    # each placement's picture, told by its size in pixels (get_image_info's own matching
    # decodes every picture twice: a second for a scanned sheet); two of one size are left
    # whole rather than risk cutting one to where the other shows
    by_size = {}
    for it in page.get_images(full=True):
        by_size.setdefault((it[2], it[3]), set()).add(it[0])
    want = {}
    whole = False
    for info in page.get_image_info():
        found = by_size.get((info["width"], info["height"]), ())
        xref = next(iter(found)) if len(found) == 1 else 0
        if xref <= 0:
            # (one of two of a size, or an inline picture: left whole if it shows)
            whole |= not (pymupdf.Rect(info["bbox"]) & keep).is_empty
            continue
        t = pymupdf.Matrix(info["transform"])
        if abs(t.a * t.d - t.b * t.c) < 1e-9:
            continue
        seen = pymupdf.Rect(info["bbox"]) & keep
        # (the unit square's top left is the picture's first pixel; y runs down its rows)
        unit = pymupdf.Rect(0, 0, 0, 0) if seen.is_empty else (seen * ~t).normalize()
        want[xref] = unit if xref not in want else want[xref] | unit
    for xref, unit in want.items():
        try:
            whole |= not _crop_one(doc, xref, unit)
        except Exception:
            # (left whole: _remove_outside blanks its pixels outside the box)
            whole = True
    return whole


def _crop_one(doc, xref, unit):
    """Replace picture xref by its part over `unit` (a rect of its unit square). Returns False
    when it's left whole (it can't be cut, or the part is most of it)."""
    get = lambda k: doc.xref_get_key(xref, k)
    if get("Subtype")[1] != "/Image" or get("ImageMask")[1] == "true" or \
            get("Mask")[0] != "null" or get("Decode")[0] != "null":
        return False
    w, h = int(get("Width")[1]), int(get("Height")[1])
    m = 1                               # (a pixel kept around: smoothing reads its neighbors)
    c0, r0 = max(0, int(unit.x0 * w) - m), max(0, int(unit.y0 * h) - m)
    c1, r1 = min(w, int(unit.x1 * w + 0.999) + m), min(h, int(unit.y1 * h + 0.999) + m)
    if unit.is_empty or c1 <= c0 or r1 <= r0:
        c0, r0, c1, r1 = 0, 0, 1, 1     # not seen in the box at all: one pixel
    if (c1 - c0) * (r1 - r0) > 0.8 * w * h:
        return False
    jpeg = "DCTDecode" in get("Filter")[1]
    part = _part(pymupdf.Pixmap(doc, xref), c0, r0, c1, r1)
    sm = get("SMask")
    mask = None
    if sm[0] == "xref":
        mx = int(sm[1].split()[0])
        mp = pymupdf.Pixmap(doc, mx)
        if (mp.width, mp.height) != (w, h) or mp.n != 1:
            return False
        mask = _new_picture(doc, _part(mp, c0, r0, c1, r1), False)
    inner = _new_picture(doc, part, jpeg, mask)
    # the picture's unit square, its pixels [c0, c1) x [r0, r1) placed where they were (PDF's
    # unit square has y up: row 0 at the top)
    u0, u1, v0, v1 = c0 / w, c1 / w, 1 - r1 / h, 1 - r0 / h
    doc.update_object(xref, "<< /Type /XObject /Subtype /Form /BBox [0 0 1 1] "
                            f"/Resources << /XObject << /P {inner} 0 R >> >> >>")
    doc.update_stream(xref, b"q %.9f 0 0 %.9f %.9f %.9f cm /P Do Q"
                      % (u1 - u0, v1 - v0, u0, v0))
    return True


def _part(pix, c0, r0, c1, r1):
    """Pixels [c0, c1) x [r0, r1) of pix as a pixmap of their own, gray or RGB."""
    if pix.colorspace is None or pix.colorspace.n not in (1, 3):
        pix = pymupdf.Pixmap(pymupdf.csRGB, pix)
    if pix.alpha:
        pix = pymupdf.Pixmap(pix, 0)
    out = pymupdf.Pixmap(pix.colorspace, pymupdf.IRect(c0, r0, c1, r1), False)
    out.copy(pix, pymupdf.IRect(c0, r0, c1, r1))
    out.set_origin(0, 0)
    return out


def _new_picture(doc, pix, jpeg, mask=None):
    """A new picture object of pix (JPEG at high quality when the original was a JPEG, so a
    scan's part isn't many times its size; otherwise lossless). Returns its xref."""
    cs = "/DeviceGray" if pix.n == 1 else "/DeviceRGB"
    xref = doc.get_new_xref()
    smask = f" /SMask {mask} 0 R" if mask else ""
    head = (f"<< /Type /XObject /Subtype /Image /Width {pix.width} /Height {pix.height} "
            f"/ColorSpace {cs} /BitsPerComponent 8{smask}")
    if jpeg:
        doc.update_object(xref, head + " >>")
        doc.update_stream(xref, _jpeg(pix), compress=False)
        doc.xref_set_key(xref, "Filter", "/DCTDecode")     # (update_stream drops /Filter)
    else:
        doc.update_object(xref, head + " >>")
        doc.update_stream(xref, pix.samples, compress=True)
    return xref


def _remove_outside(page, keep, pixels=True):
    """Delete what lies outside `keep`, so the pasted copy doesn't carry the rest of the page
    hidden in the file: text and image pixels outside, and lines entirely outside. A line
    crossing the edge stays whole (the box clips it from view); so does a character only
    partly inside, which is removed. With pixels False the pictures are left as they are
    (_crop_pictures cut them all: blanking a pixel's edge would only write one again, a JPEG
    as a much bigger lossless picture)."""
    r = page.rect
    strips = [pymupdf.Rect(r.x0, r.y0, r.x1, keep.y0), pymupdf.Rect(r.x0, keep.y1, r.x1, r.y1),
              pymupdf.Rect(r.x0, r.y0, keep.x0, r.y1), pymupdf.Rect(keep.x1, r.y0, r.x1, r.y1)]
    hit = False
    for s in strips:
        if s.width > 0 and s.height > 0:
            page.add_redact_annot(s, fill=False)
            hit = True
    if hit:
        page.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_PIXELS if pixels
                              else pymupdf.PDF_REDACT_IMAGE_NONE,
                              graphics=pymupdf.PDF_REDACT_LINE_ART_REMOVE_IF_COVERED,
                              text=pymupdf.PDF_REDACT_TEXT_REMOVE)


def place(page, data, box, rect):
    """Paste the snapshot into `page` itself (its content, not a markup), its box filling
    `rect` (an unrotated page rect), upright as the page is shown."""
    src = pymupdf.open("pdf", data)
    try:
        h = src[0].rect.height
        x0, y0, x1, y1 = box
        clip = pymupdf.Rect(x0, h - y1, x1, h - y0)     # (the box is in PDF space, y up)
        page.show_pdf_page(rect, src, 0, clip=clip, keep_proportion=False, overlay=True,
                           rotate=page.rotation)
    finally:
        src.close()


def make_form(doc, data, box):
    """Put the snapshot into `doc` as a Form XObject scaled to the unit square (like an
    image), clipped to `box`. Returns its xref."""
    src = pymupdf.open("pdf", data)
    try:
        scratch = doc.new_page(width=10, height=10)
        try:
            inner = scratch.show_pdf_page(scratch.rect, src, 0)   # the whole page as a form
        finally:
            doc.delete_page(scratch.number)
    finally:
        src.close()
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    xref = doc.get_new_xref()
    doc.update_object(xref, (
        f"<< /Type /XObject /Subtype /Form /BBox [{x0:.4f} {y0:.4f} {x1:.4f} {y1:.4f}] "
        f"/Matrix [{1 / w:.8f} 0 0 {1 / h:.8f} {-x0 / w:.8f} {-y0 / h:.8f}] "
        f"/Resources << /XObject << /P {inner} 0 R >> >> >>"))
    doc.update_stream(xref, b"/P Do")
    return xref


def is_form(doc, xref):
    try:
        return doc.xref_get_key(int(xref), "Subtype")[1] == "/Form"
    except Exception:
        return False
