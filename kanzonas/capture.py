"""Capture area: the area is kept as what it is and pasted into the page itself as that: lines,
shapes and text stay lines, shapes and text (PDF drawing, sharp at any zoom and in print, an
OCR layer over a scan included), pictures stay the pictures they are, in the same stacking
order. A capture copies the pictures whole, as they are in the file, without decoding them (a
600 dpi scan took most of a second to decode): pasted into the same document, the paste uses
the very picture already in it (share: stored once, drawn from one copy); into another
document, each is first cut to its pixels in the area (cut), so the rest of a scan isn't
hidden in that file. A picture of the area is offered to other programs, drawn only when one
asks for it (picture)."""

import hashlib
import re

import pymupdf

from . import pdfcoords


def snapshot(page, area):
    """One-page PDF (bytes) of `page` as displayed in `area` (a displayed-page rect), markups
    included, and the PDF-space box of the area on it. Its pictures are whole: cut() before
    putting it into another document."""
    data, box, _opaque = _drawing(page, area)
    return data, box


def take(page, area):
    """snapshot(), {fingerprint: xref} of the pictures and pasted captures it holds as they
    are in page's document (for share()), and whether a picture without see-through parts
    covers all of it (a scan: what was under it where it's pasted can't show)."""
    data, box, opaque = _drawing(page, area)
    doc = page.parent
    memo = {}
    known = {}
    for x in {it[0] for it in page.get_images(full=True)} | _pasted_forms(doc, page.xref):
        try:
            known[_fingerprint(doc, x, memo)] = x
        except Exception:
            continue                    # (not one we can read: copied as it is)
    return data, box, known, opaque


REF = re.compile(r"(\d+) 0 R")
PACKING = re.compile(r"/(Length|Filter|DecodeParms)\s*(/\w+|\[[^\]]*\]|<<[^>]*>>|\d+( 0 R)?)")
NAMED = re.compile(r"/([^\s/<>\[\]()]+)\s*(\d+) 0 R")


def _fingerprint(doc, xref, memo):
    """An object's dictionary and stream (as stored), with each object it refers to by its
    own fingerprint (not its number): two objects with one fingerprint draw alike, in any
    document."""
    if xref in memo:
        return memo[xref]
    memo[xref] = "loop"                 # (an object reached again inside itself)
    h = hashlib.blake2b(digest_size=20)
    text = doc.xref_object(xref, compressed=True)
    picture = doc.xref_get_key(xref, "Subtype")[1] == "/Image"
    if doc.xref_is_stream(xref) and not picture:
        # (by what it holds: saving a snapshot packs a stream stored unpacked, a color
        # profile say; a picture by its bytes as stored, which nothing repacks)
        text = PACKING.sub("", text)
    h.update(REF.sub(lambda m: "<%s>" % _fingerprint(doc, int(m.group(1)), memo), text)
             .encode())
    if doc.xref_is_stream(xref):
        h.update((doc.xref_stream_raw(xref) if picture else doc.xref_stream(xref)) or b"")
    memo[xref] = h.hexdigest()
    return memo[xref]


def _pasted_forms(doc, xref, seen=None):
    """The pasted captures (Form XObjects marked by place()) drawn by page or form xref, at
    any depth."""
    seen = set() if seen is None else seen
    out = set()
    holder, path = _xobjects(doc, xref)
    if holder is None:
        return out
    for _name, ref in NAMED.findall(doc.xref_get_key(holder, path)[1] if path else
                                    doc.xref_object(holder, compressed=True)):
        ref = int(ref)
        if ref in seen or doc.xref_get_key(ref, "Subtype")[1] != "/Form":
            continue
        seen.add(ref)
        if doc.xref_get_key(ref, "KZCapture")[0] != "null":
            out.add(ref)
        out |= _pasted_forms(doc, ref, seen)
    return out


def share(doc, form, known):
    """After place() into the document the capture was taken from: the pictures and earlier
    pasted captures the paste copied into it (inside Form XObject `form`) are pointed at the
    ones already there that they're copies of (`known`, from take(), each checked to be
    unchanged), so the paste stores and draws no second copy of a scan, and captures of
    captures don't nest copies of copies. The copies are left unused (Save leaves them
    out)."""
    if not known:
        return
    memo = {}
    seen = set()
    todo = [form]
    while todo:
        x = todo.pop()
        if x in seen:
            continue
        seen.add(x)
        holder, path = _xobjects(doc, x)
        if holder is None:
            continue
        for name, ref in NAMED.findall(doc.xref_get_key(holder, path)[1] if path else
                                       doc.xref_object(holder, compressed=True)):
            ref = int(ref)
            kind = doc.xref_get_key(ref, "Subtype")[1]
            if kind not in ("/Form", "/Image"):
                continue
            orig = known.get(_fingerprint(doc, ref, memo))
            if orig is not None and orig != ref and _fingerprint(doc, orig, memo) in known:
                doc.xref_set_key(holder, (path + "/" if path else "") + name, f"{orig} 0 R")
            elif kind == "/Form":
                todo.append(ref)


def _xobjects(doc, xref):
    """(xref, key path) of page or Form xref's /XObject dictionary: "Resources/XObject" on
    it, or the path on the indirect object holding it. (None, None) when it has none."""
    res = doc.xref_get_key(xref, "Resources")
    if res[0] == "xref":
        xref, path = int(res[1].split()[0]), "XObject"
    elif res[0] == "dict":
        path = "Resources/XObject"
    else:
        return None, None
    xo = doc.xref_get_key(xref, path)
    if xo[0] == "xref":
        return int(xo[1].split()[0]), ""
    return (xref, path) if xo[0] == "dict" else (None, None)


def _put_xobject(doc, page_xref, name, xref):
    """Add /name xref to the page's /XObject resources (made when it has none)."""
    holder, path = _xobjects(doc, page_xref)
    if holder is None:
        res = doc.xref_get_key(page_xref, "Resources")
        if res[0] == "xref":
            holder, path = int(res[1].split()[0]), "XObject"
        else:
            if res[0] != "dict":
                doc.xref_set_key(page_xref, "Resources", "<<>>")
            holder, path = page_xref, "Resources/XObject"
        doc.xref_set_key(holder, path, "<<>>")
    doc.xref_set_key(holder, (path + "/" if path else "") + name, f"{xref} 0 R")


def cut(data, box):
    """The snapshot with each picture cut to its pixels in box (and a few around), for another
    document: it shows the same, without the rest of a scanned sheet in that file."""
    tmp = pymupdf.open("pdf", data)
    try:
        tp = tmp[0]
        h = tp.rect.height
        x0, y0, x1, y1 = box
        keep = pymupdf.Rect(x0, h - y1, x1, h - y0) & tp.rect
        if not tp.get_images(full=True):
            return data
        whole = _crop_pictures(tp, keep)
        if whole:
            _remove_outside(tp, keep, True, text=False)
        return tmp.tobytes(garbage=3, deflate=True)
    finally:
        tmp.close()


def picture(data, box, dpi):
    """QImage of the snapshot's area at dpi (for other programs: drawn when one asks)."""
    from PySide6.QtGui import QImage
    tmp = pymupdf.open("pdf", data)
    try:
        tp = tmp[0]
        h = tp.rect.height
        x0, y0, x1, y1 = box
        pix = tp.get_pixmap(clip=pymupdf.Rect(x0, h - y1, x1, h - y0), dpi=dpi, alpha=False)
        return QImage(pix.samples_mv, pix.width, pix.height, pix.stride,
                      QImage.Format.Format_RGB888).copy()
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
        m = _upright(tmp[0])             # the page now shows as displayed, unrotated
        tp = tmp[0]
        keep = area & tp.rect
        box = (area * pdfcoords.to_pdf(tp)).normalize()
        held = _hold_pastes(tp, m, box)
        # (the pictures stay whole, not decoded: share() or cut() when it's pasted)
        _remove_outside(tp, keep, False)
        _put_back(tmp[0], held)
        tp = tmp[0]
        opaque = _covered_by_picture(tp, keep)
        return tmp.tobytes(garbage=3, deflate=True), list(box), opaque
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
    return m


PASTE_DO = re.compile(rb"q\s+(?:((?:[-+.\deE]+\s+){6})cm\s+)?/([^\s/\[\]<>()]+)\s+Do\s+Q")


def _hold_pastes(page, m, box):
    """Take the captures pasted on the page (place()) out of its drawing before the rest of
    it is trimmed to the box: trimming rewrites every drawing group it passes through, so a
    capture taking in earlier pasted captures held fresh copies of them, and of the ones
    inside them, twice as many each time. Each one that shows in the box stays where it was
    in the drawing as a marker (_put_back puts it back as it is: share() then finds it is
    the one already in the document); one outside the box, or wholly under a later pasted
    scan (an opaque capture), is left out. m: the matrix _upright put first; box: the area
    in PDF space. Returns {marker: xref}."""
    doc = page.parent
    holder, path = _xobjects(doc, page.xref)
    contents = page.get_contents()
    if holder is None or len(contents) != 1:
        return {}
    names = {}
    for name, ref in NAMED.findall(doc.xref_get_key(holder, path)[1] if path else
                                   doc.xref_object(holder, compressed=True)):
        ref = int(ref)
        mark = doc.xref_get_key(ref, "KZCapture")
        if mark[0] != "null" and doc.xref_get_key(ref, "Subtype")[1] == "/Form":
            names[name.encode()] = (ref, mark[1] == "/Opaque")
    if not names:
        return {}
    data = doc.xref_stream(contents[0])
    found = []
    for hit in PASTE_DO.finditer(data):
        got = names.get(hit.group(2))
        if got is None:
            continue
        ref, opaque = got
        r = _form_box(doc, ref)
        if hit.group(1):
            r = r * pymupdf.Matrix(*(float(v) for v in hit.group(1).split()))
        found.append((hit, ref, opaque, r * m))
    if not found:
        return {}
    held = {}
    out = []
    end = 0
    for k, (hit, ref, opaque, r) in enumerate(found):
        seen = r & box
        later = [q + (0.5, 0.5, -0.5, -0.5) for _h, _x, o, q in found[k + 1:] if o]
        out.append(data[end:hit.start()])
        end = hit.end()
        if seen.is_empty or _covered(seen, later):
            continue                    # (doesn't show in the box)
        marker = b"KZPaste%d" % len(held)
        g, a, b = hit.group(0), hit.start(2) - hit.start(), hit.end(2) - hit.start()
        held[marker] = (ref, g[:a] + marker + g[b:])
        out.append(b"/" + marker + b" MP")
    out.append(data[end:])
    doc.update_stream(contents[0], b"".join(out))
    return held


def _form_box(doc, xref):
    """A Form XObject's /BBox as its /Matrix places it."""
    nums = lambda key, d: [float(v) for v in
                           re.findall(r"[-+.\deE]+", doc.xref_get_key(xref, key)[1])] or d
    r = pymupdf.Rect(nums("BBox", [0, 0, 0, 0]))
    mat = nums("Matrix", [1, 0, 0, 1, 0, 0])
    return r * pymupdf.Matrix(*mat) if len(mat) == 6 else r


def _covered(r, covers):
    """Whether rect r is wholly under the rects covers."""
    pieces = [r]
    for c in covers:
        nxt = []
        for p in pieces:
            i = p & c
            if i.is_empty:
                nxt.append(p)
                continue
            nxt += [q for q in (pymupdf.Rect(p.x0, p.y0, p.x1, i.y0),
                                pymupdf.Rect(p.x0, i.y1, p.x1, p.y1),
                                pymupdf.Rect(p.x0, i.y0, i.x0, i.y1),
                                pymupdf.Rect(i.x1, i.y0, p.x1, i.y1))
                    if q.width > 1e-3 and q.height > 1e-3]
        pieces = nxt
        if not pieces:
            return True
    return False


def _put_back(page, held):
    """The pasted captures _hold_pastes took out, back where their markers are, as they
    were."""
    if not held:
        return
    doc = page.parent
    for x in page.get_contents():
        data = doc.xref_stream(x) or b""
        if b"KZPaste" not in data:
            continue
        for marker, (_ref, use) in held.items():
            data = data.replace(b"/" + marker + b" MP", b" " + use + b" ")
        doc.update_stream(x, data)
    for marker, (ref, _use) in held.items():
        _put_xobject(doc, page.xref, marker.decode(), ref)


def _covered_by_picture(page, keep):
    """Whether one picture with no see-through parts covers all of keep, and nothing on the
    page is drawn see-through (then a paste of it hides what's under it)."""
    doc = page.parent
    for x in range(1, doc.xref_length()):
        try:
            text = doc.xref_object(x, compressed=True)
        except Exception:
            continue
        if re.search(r"/(ca|CA)\s+(0?\.\d|0\b)|/BM\s*/(?!Normal)|/SMask\s*<<", text):
            return False
    plain = {}
    for it in page.get_images(full=True):
        x = it[0]
        ok = all(doc.xref_get_key(x, k)[0] == "null"
                 for k in ("SMask", "Mask", "Decode")) and \
            doc.xref_get_key(x, "ImageMask")[1] != "true"
        plain.setdefault((it[2], it[3]), []).append(ok)
    for info in page.get_image_info():
        oks = plain.get((info["width"], info["height"]))
        if oks and all(oks) and pymupdf.Rect(info["bbox"]).contains(keep):
            return True
    return False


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


def _remove_outside(page, keep, pixels=True, text=True):
    """Delete what lies outside `keep`, so the pasted copy doesn't carry the rest of the page
    hidden in the file: text and image pixels outside, and lines entirely outside. A line
    crossing the edge stays whole (the box clips it from view); so does a character only
    partly inside, which is removed. With pixels False the pictures are left as they are
    (blanking a pixel's edge would write one again, a JPEG as a much bigger lossless
    picture). text False: pictures only (the rest went at the capture)."""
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
                              graphics=pymupdf.PDF_REDACT_LINE_ART_REMOVE_IF_COVERED if text
                              else pymupdf.PDF_REDACT_LINE_ART_NONE,
                              text=pymupdf.PDF_REDACT_TEXT_REMOVE if text
                              else pymupdf.PDF_REDACT_TEXT_NONE)


def place(page, data, box, rect, opaque=False):
    """Paste the snapshot into `page` itself (its content, not a markup), its box filling
    `rect` (an unrotated page rect), upright as the page is shown. Its drawing group is
    marked as a pasted capture (/KZCapture: /Opaque when a picture covers all of it, see
    take()), for the next captures taking it in (_hold_pastes). Returns the xref of the
    Form XObject it's in (for share())."""
    src = pymupdf.open("pdf", data)
    try:
        h = src[0].rect.height
        x0, y0, x1, y1 = box
        clip = pymupdf.Rect(x0, h - y1, x1, h - y0)     # (the box is in PDF space, y up)
        inner = page.show_pdf_page(rect, src, 0, clip=clip, keep_proportion=False,
                                   overlay=True, rotate=page.rotation)
    finally:
        src.close()
    doc = page.parent
    holder, path = _xobjects(doc, page.xref)
    if holder is not None:
        for _name, ref in NAMED.findall(doc.xref_get_key(holder, path)[1] if path else
                                        doc.xref_object(holder, compressed=True)):
            ref = int(ref)
            if ref != inner and f" {inner} 0 R" in " " + doc.xref_object(ref, compressed=True):
                doc.xref_set_key(ref, "KZCapture", "/Opaque" if opaque else "true")
    return inner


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
