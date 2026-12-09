"""Making a PDF smaller without losing anything that shows (Compress, all its choices).

A picture often holds far more than shows: a capture pasted by an earlier KanzonasPDF could keep
the whole scanned sheet, blanked outside the box, inside a form that shows only the box, and
every one of them was decoded whenever the page was drawn. visible_parts() follows each
page's drawing (its forms and their clipping boxes) to find the part of each picture that can
show, and cut_hidden() replaces a picture by that part, its pixels copied exactly, placed where
they were. A picture also drawn anywhere this doesn't follow (a markup's appearance, a pattern,
a soft mask) is left whole.

breakdown() tells what a PDF's bytes are spent on (pictures, fonts, drawing, attachments), for
the message after Compress.
"""
import re
import zlib

import pymupdf

KEEP = 0.8          # a picture with more than this share of it showing is left whole
MIN_BYTES = 32768   # pictures smaller than this aren't worth reading
MARGIN = 1          # pixels kept around the part that shows (smoothing reads its neighbors)

_TOKEN = re.compile(
    rb"\s*(?:(?P<num>[+-]?(?:\d+\.?\d*|\.\d+))|(?P<name>/[^\s/<>\[\]()%{}]*)"
    rb"|(?P<op>[A-Za-z'\"*][A-Za-z0-9'\"*]*)|(?P<hex><[0-9A-Fa-f\s]*>)"
    rb"|(?P<str>\()|(?P<com>%[^\r\n]*)|(?P<other><<|>>|[\[\]{}]))")
_REF = re.compile(r"(\d+) 0 R")
_NAMED_REF = re.compile(r"/([^\s/<>\[\]()%{}]+)\s*(\d+) 0 R")
_PAINT = {b"n", b"f", b"F", b"f*", b"S", b"s", b"B", b"B*", b"b", b"b*"}
_POINTS = {b"m": 1, b"l": 1, b"c": 3, b"v": 2, b"y": 2}
_EI = re.compile(rb"\sEI(?=\s|$)")


def _end_of_string(data, pos):
    """The end of the literal string starting just after `pos` (its "(")."""
    depth, i, n = 1, pos, len(data)
    while i < n:
        c = data[i]
        if c == 0x5C:                   # backslash: the next byte is escaped
            i += 2
            continue
        if c == 0x28:
            depth += 1
        elif c == 0x29:
            depth -= 1
            if depth == 0:
                return i + 1
        i += 1
    return n


def _tokens(data):
    """(kind, value) for each token of a content stream; strings and arrays are skipped (as
    ("other", None)); an inline picture is skipped whole."""
    pos, n = 0, len(data)
    while pos < n:
        m = _TOKEN.match(data, pos)
        if not m:
            pos += 1                    # (a byte no token starts with: skipped)
            continue
        pos = m.end()
        kind = m.lastgroup
        if kind == "num":
            yield "num", float(m.group("num"))
        elif kind == "name":
            yield "name", m.group("name")[1:].decode("latin-1")
        elif kind == "op":
            op = m.group("op")
            if op == b"BI":
                e = _EI.search(data, pos)
                pos = e.end() if e else n
                continue
            yield "op", op
        elif kind == "str":
            pos = _end_of_string(data, pos)
            yield "other", None
        elif kind == "com":
            continue
        else:
            yield "other", None


class _Walk:
    """Follows the pages' drawing, noting for each picture the part of it that can show."""

    def __init__(self, doc, wanted):
        self.doc = doc
        self.wanted = wanted            # the pictures worth following (xref -> (w, h))
        self.parts = {}                 # picture xref -> Rect of its unit square (y down)
        self.placed = {}                # picture xref -> the matrix it was first drawn with
        self.shown = {}                 # form xref -> whether any of its uses can show
        self.walked = set()             # objects whose drawing or resources were followed
        self._names = {}                # holder xref -> {name: xref}
        self._reaches = {}              # form xref -> whether a wanted picture is under it

    def _xobjects(self, x):
        """{name: xref} of the XObjects in the resources of page or form x."""
        if x in self._names:
            return self._names[x]
        doc = self.doc
        holder, res = x, doc.xref_get_key(x, "Resources")
        while res[0] == "null" and doc.xref_get_key(holder, "Type")[1] in ("/Page", "/Pages"):
            parent = doc.xref_get_key(holder, "Parent")          # (inherited resources)
            if parent[0] != "xref":
                break
            holder = int(parent[1].split()[0])
            res = doc.xref_get_key(holder, "Resources")
        self.walked.add(holder)
        key = "Resources/XObject"
        if res[0] == "xref":
            holder, key = int(res[1].split()[0]), "XObject"
            self.walked.add(holder)
        got = {}
        v = doc.xref_get_key(holder, key) if res[0] in ("xref", "dict") else ("null", "null")
        if v[0] == "xref":
            d = int(v[1].split()[0])
            self.walked.add(d)
            v = ("dict", doc.xref_object(d, compressed=True))
        if v[0] == "dict":
            got = {n: int(r) for n, r in _NAMED_REF.findall(v[1])}
        self._names[x] = got
        return got

    def _reach(self, x, depth=0):
        """Whether a wanted picture is drawn somewhere under form (or page) x."""
        if x in self._reaches:
            return self._reaches[x]
        self._reaches[x] = False        # (a form that draws itself: nothing found that way)
        found = False
        if depth < 16:
            for r in self._xobjects(x).values():
                if r in self.wanted or (self.doc.xref_get_key(r, "Subtype")[1] == "/Form"
                                        and self._reach(r, depth + 1)):
                    found = True
                    break
        self._reaches[x] = found
        return found

    def page(self, page, area=None):
        """Follow page's drawing; area: only what shows in it counts (a rect in the page's
        coordinates, as page.rect)."""
        if not self._reach(page.xref):
            return
        self.walked.add(page.xref)
        data = page.read_contents()
        # (the page's edges in its drawing's own coordinates: nothing outside them shows)
        clip = (page.cropbox if area is None else page.cropbox & area) * \
            ~page.transformation_matrix
        self._draw(data, page.xref, pymupdf.Matrix(1, 0, 0, 1, 0, 0), clip, 0)

    def _draw(self, data, holder, ctm, clip, depth):
        names = self._xobjects(holder)
        stack, args, path, clipping = [], [], [], False
        for kind, v in _tokens(data):
            if kind != "op":
                args.append(v)
                continue
            if v == b"q":
                stack.append((ctm, clip))
            elif v == b"Q":
                if stack:
                    ctm, clip = stack.pop()
            elif v == b"cm":
                if len(args) >= 6 and all(isinstance(a, float) for a in args[-6:]):
                    ctm = pymupdf.Matrix(*args[-6:]) * ctm
            elif v == b"re":
                if len(args) >= 4 and all(isinstance(a, float) for a in args[-4:]):
                    x, y, w, h = args[-4:]
                    path += [pymupdf.Point(px, py) * ctm
                             for px, py in ((x, y), (x + w, y), (x, y + h), (x + w, y + h))]
            elif v in _POINTS:
                k = _POINTS[v] * 2
                if len(args) >= k and all(isinstance(a, float) for a in args[-k:]):
                    nums = args[-k:]
                    path += [pymupdf.Point(nums[i], nums[i + 1]) * ctm for i in range(0, k, 2)]
            elif v in (b"W", b"W*"):
                clipping = True
            elif v in _PAINT:
                if clipping and path:
                    box = pymupdf.Rect(path[0], path[0])
                    for p in path[1:]:
                        box |= p
                    clip = box if clip is None else clip & box
                path, clipping = [], False
            elif v == b"Do" and args and isinstance(args[-1], str):
                r = names.get(args[-1])
                if r:
                    self._do(r, ctm, clip, depth)
            args = []

    def _do(self, x, ctm, clip, depth):
        doc = self.doc
        if x in self.wanted:
            self._picture(x, ctm, clip)
            return
        if depth >= 16 or doc.xref_get_key(x, "Subtype")[1] != "/Form" or not self._reach(x):
            return
        self.walked.add(x)
        m = doc.xref_get_key(x, "Matrix")
        if m[0] == "array":
            try:
                ctm = pymupdf.Matrix(*[float(t) for t in m[1].strip("[]").split()]) * ctm
            except (TypeError, ValueError):
                pass    # (an unreadable Matrix: the form's own coordinates taken as the outer)
        b = doc.xref_get_key(x, "BBox")
        if b[0] == "array":
            try:
                box = pymupdf.Rect(*[float(t) for t in b[1].strip("[]").split()]) * ctm
                clip = box if clip is None else clip & box
            except (TypeError, ValueError):
                pass    # (an unreadable BBox clips nothing)
        shows = clip is None or not clip.is_empty
        self.shown[x] = self.shown.get(x, False) or shows
        if shows:
            self._draw(doc.xref_stream(x) or b"", x, ctm, clip, depth + 1)

    def _picture(self, x, ctm, clip):
        if abs(ctm.a * ctm.d - ctm.b * ctm.c) < 1e-12:
            return                      # (squeezed to nothing: shows nowhere)
        self.placed.setdefault(x, ctm)
        unit = pymupdf.Rect(0, 0, 1, 1)
        seen = unit * ctm
        if clip is not None:
            seen &= clip
        if seen.is_empty:
            part = pymupdf.Rect()
        else:
            u = (seen * ~ctm) & unit
            # (PDF's unit square has y up; the picture's rows run down from its top)
            part = pymupdf.Rect(u.x0, 1 - u.y1, u.x1, 1 - u.y0)
        had = self.parts.get(x)
        if had is None or had.is_empty:
            self.parts[x] = part
        elif not part.is_empty:
            self.parts[x] = had | part


def _components(doc, x):
    """How many color components picture x's pixels have, or 0 for a color space this doesn't
    read."""
    cs = doc.xref_get_key(x, "ColorSpace")
    if cs[0] == "name":
        return {"/DeviceRGB": 3, "/DeviceGray": 1, "/DeviceCMYK": 4}.get(cs[1], 0)
    text = cs[1]
    if cs[0] == "xref":
        text = doc.xref_object(int(cs[1].split()[0]), compressed=True)
    m = re.match(r"\s*\[\s*/(\w+)\s*(.*)\]\s*$", text, re.S)
    if not m:
        return 0
    if m.group(1) == "Indexed":
        return 1
    if m.group(1) == "ICCBased":
        ref = _REF.search(m.group(2))
        if ref:
            n = doc.xref_get_key(int(ref.group(1)), "N")
            return int(n[1]) if n[0] == "int" and n[1] in ("1", "3", "4") else 0
    return 0


def _plain(doc, x):
    """(width, height, components) of picture x when its pixels can be copied exactly here:
    Flate (or no filter), 8 bits, no masks; otherwise None."""
    get = lambda k: doc.xref_get_key(x, k)
    if get("Subtype")[1] != "/Image" or get("ImageMask")[1] == "true" or \
            get("SMask")[0] != "null" or get("Mask")[0] != "null" or \
            get("BitsPerComponent")[1] != "8":
        return None
    f = get("Filter")
    if f[0] not in ("null", "name") or f[1] not in ("null", "/FlateDecode"):
        return None
    try:
        w, h = int(get("Width")[1]), int(get("Height")[1])
    except ValueError:
        return None
    n = _components(doc, x)
    return (w, h, n) if n and w > 0 and h > 0 else None


def _pixels(doc, x, w, h, n):
    """Picture x's pixels as rows (numpy, h x w*n), or None if they aren't all there."""
    import numpy as np
    data = doc.xref_stream(x)
    if not data or len(data) != w * h * n:
        return None
    return np.frombuffer(data, np.uint8).reshape(h, w * n)


def _predicted(rows, n):
    """rows (h x w*n, uint8) stored with PNG's Paeth prediction (a cut part of a scan comes
    out a sixth smaller than without), one filter byte per row, Flate-compressed; worked
    through in bands so a big part doesn't take several times its size in memory. (A whole
    picture isn't stored again this way: MuPDF undoes the prediction each time it's drawn,
    a third slower for a 600 dpi scan.)"""
    import numpy as np
    h, stride = rows.shape
    z = zlib.compressobj(6)
    out = []
    above = np.zeros(stride, np.int16)
    for top in range(0, h, 256):
        band = rows[top:top + 256].astype(np.int16)
        up = np.vstack([above[None], band[:-1]])
        left = np.zeros_like(band)
        left[:, n:] = band[:, :-n]
        upleft = np.zeros_like(band)
        upleft[:, n:] = up[:, :-n]
        p = left + up - upleft
        pa, pb, pc = np.abs(p - left), np.abs(p - up), np.abs(p - upleft)
        pred = np.where((pa <= pb) & (pa <= pc), left, np.where(pb <= pc, up, upleft))
        filtered = ((band - pred) & 0xFF).astype(np.uint8)
        block = np.empty((band.shape[0], stride + 1), np.uint8)
        block[:, 0] = 4                 # (PNG filter type 4: Paeth)
        block[:, 1:] = filtered
        out.append(z.compress(block.tobytes()))
        above = band[-1]
    out.append(z.flush())
    return b"".join(out)


def _store(doc, x, rows, w, h, n):
    """Write rows as picture x's pixels (w x h, n components), predicted and compressed."""
    doc.update_stream(x, _predicted(rows, n), compress=False)
    doc.xref_set_key(x, "Filter", "/FlateDecode")
    doc.xref_set_key(x, "DecodeParms",
                     f"<< /Predictor 15 /Colors {n} /Columns {w} /BitsPerComponent 8 >>")
    doc.xref_set_key(x, "Width", str(w))
    doc.xref_set_key(x, "Height", str(h))


def _candidates(doc):
    """{xref: (w, h, n)} of the pictures big enough to be worth reading whose pixels can be
    copied exactly."""
    out = {}
    for x in range(1, doc.xref_length()):
        try:
            if doc.xref_get_key(x, "Subtype")[1] != "/Image":
                continue
            ln = doc.xref_get_key(x, "Length")
            if ln[0] == "int" and int(ln[1]) < MIN_BYTES:
                continue
            p = _plain(doc, x)
        except Exception:
            continue    # (a damaged object: left as it is)
        if p:
            out[x] = p
    return out


def _referrers(doc):
    """{xref: set of the objects naming it}."""
    refs = {}
    for x in range(1, doc.xref_length()):
        try:
            text = doc.xref_object(x, compressed=True)
        except Exception:
            continue    # (a free or damaged entry names nothing)
        for r in _REF.findall(text):
            refs.setdefault(int(r), set()).add(x)
    return refs


def _only_followed(doc, walk, xrefs):
    """Those of xrefs drawn only where walk followed: every object naming one, and every one
    naming those up to the pages, is one whose drawing was followed."""
    refs = _referrers(doc)
    pages = {page.xref for page in doc}
    out = set()
    for x in xrefs:
        todo, seen, ok = [x], {x}, True
        while todo and ok:
            for r in refs.get(todo.pop(), ()):
                if r not in walk.walked:
                    ok = False
                    break
                if r not in seen and r not in pages:
                    seen.add(r)
                    todo.append(r)
        if ok:
            out.add(x)
    return out


def hidden_forms(doc, area):
    """The drawing groups (forms) that show nowhere they're drawn, or with area (a rect in a
    one-page document's page coordinates) nowhere in it: Capture area empties them, so a
    capture of a spot doesn't carry every earlier paste on the page."""
    pictures = {x: None for x in range(1, doc.xref_length())
                if doc.xref_get_key(x, "Subtype")[1] == "/Image"}
    walk = _Walk(doc, pictures)
    for page in doc:
        walk.page(page, area)
    hidden = [x for x, shows in walk.shown.items() if not shows]
    return _only_followed(doc, walk, hidden) if hidden else set()


def visible_parts(doc, wanted, area=None):
    """{xref: Rect} of the pictures in `wanted` drawn only where this follows (the pages and
    the forms they draw), each with the part of its unit square (y down) that can show; an
    empty Rect when none of it shows. area: only what shows in it counts (a rect in the
    coordinates of a one-page document's page: Capture area's box)."""
    walk = _Walk(doc, wanted)
    for page in doc:
        walk.page(page, area)
    if not walk.parts:
        return {}
    keep = _only_followed(doc, walk, walk.parts)
    return {x: part for x, part in walk.parts.items() if x in keep}


def empty_forms(doc, xrefs):
    """Make the drawing groups xrefs draw nothing (what they held goes at the next save).
    Returns how many were emptied."""
    for x in xrefs:
        doc.update_object(x, "<< /Type /XObject /Subtype /Form /BBox [0 0 0 0] >>")
        doc.update_stream(x, b"")
    return len(xrefs)


def cut_hidden(doc):
    """Empty the drawing groups that show nowhere, and cut each picture down to the part of
    it that can show (its pixels copied exactly). Returns how many groups were emptied and
    pictures cut."""
    try:
        cut = empty_forms(doc, hidden_forms(doc, None))
    except Exception:
        cut = 0     # (a drawing this can't follow: its groups left as they are)
    wanted = _candidates(doc)
    if not wanted:
        return cut
    parts = visible_parts(doc, wanted)
    for x, (w, h, n) in wanted.items():
        try:
            if x in parts and _cut_one(doc, x, parts[x], w, h, n):
                cut += 1
        except Exception:
            continue    # (a picture that couldn't be read or written: left as it was)
    return cut


def _cut_one(doc, x, unit, w, h, n):
    """Replace picture x by its pixels over `unit`, in a form placing them where they were.
    Returns False when it's left as it is (most of it shows)."""
    m = MARGIN
    if unit.is_empty:
        c0, r0, c1, r1 = 0, 0, 1, 1     # (none of it shows: one pixel kept)
    else:
        c0, r0 = max(0, int(unit.x0 * w) - m), max(0, int(unit.y0 * h) - m)
        c1, r1 = min(w, int(unit.x1 * w + 0.999) + m), min(h, int(unit.y1 * h + 0.999) + m)
    if c1 <= c0 or r1 <= r0 or (c1 - c0) * (r1 - r0) > KEEP * w * h:
        return False
    rows = _pixels(doc, x, w, h, n)
    if rows is None:
        return False
    part = rows[r0:r1, c0 * n:c1 * n]
    inner = doc.get_new_xref()
    doc.update_object(inner, doc.xref_object(x, compressed=True))
    for k in ("DecodeParms", "Length", "Name"):
        doc.xref_set_key(inner, k, "null")
    _store(doc, inner, part, c1 - c0, r1 - r0, n)
    u0, u1, v0, v1 = c0 / w, c1 / w, 1 - r1 / h, 1 - r0 / h
    doc.update_object(x, "<< /Type /XObject /Subtype /Form /BBox [0 0 1 1] "
                         f"/Resources << /XObject << /P {inner} 0 R >> >> >>")
    doc.update_stream(x, b"q %.9f 0 0 %.9f %.9f %.9f cm /P Do Q"
                      % (u1 - u0, v1 - v0, u0, v0))
    return True


def breakdown(path):
    """What the PDF at `path` spends its bytes on: {"pictures": bytes, "fonts", "drawing",
    "attachments", "other", "count": pictures, "largest": [(bytes, width, height, dpi), ...]}
    (its three largest pictures; dpi as first drawn, 0 when not drawn on a page)."""
    import math
    import os
    doc = pymupdf.open(path)
    try:
        sizes = {"pictures": 0, "fonts": 0, "drawing": 0, "attachments": 0}
        pictures = []
        fonts = set()
        streams = []
        for x in range(1, doc.xref_length()):
            try:
                if doc.xref_is_stream(x):
                    streams.append(x)
                    continue
                for k in ("FontFile", "FontFile2", "FontFile3"):
                    v = doc.xref_get_key(x, k)
                    if v[0] == "xref":
                        fonts.add(int(v[1].split()[0]))
            except Exception:
                continue    # (a damaged object: counted as other)
        for x in streams:
            try:
                ln = doc.xref_get_key(x, "Length")
                size = int(ln[1]) if ln[0] == "int" else len(doc.xref_stream_raw(x) or b"")
                kind = doc.xref_get_key(x, "Subtype")[1]
                typ = doc.xref_get_key(x, "Type")[1]
                if kind == "/Image":
                    w, h = int(doc.xref_get_key(x, "Width")[1]), int(doc.xref_get_key(x, "Height")[1])
            except Exception:
                continue    # (a damaged object: counted as other)
            if kind == "/Image":
                sizes["pictures"] += size
                pictures.append((size, x, w, h))
            elif x in fonts:
                sizes["fonts"] += size
            elif typ == "/EmbeddedFile":
                sizes["attachments"] += size
            elif typ not in ("/XRef", "/ObjStm", "/Metadata"):
                sizes["drawing"] += size
        sizes["other"] = max(0, os.path.getsize(path) - sum(sizes.values()))
        sizes["count"] = len(pictures)
        top = sorted(pictures, reverse=True)[:3]
        walk = _Walk(doc, {x: None for _s, x, _w, _h in top})
        for page in doc:
            if len(walk.placed) == len(top):
                break
            try:
                walk.page(page)
            except Exception:
                continue    # (a page whose drawing can't be followed: its sizes not known)
        largest = []
        for size, x, w, h in top:
            m = walk.placed.get(x)
            wide = math.hypot(m.a, m.b) if m else 0
            largest.append((size, w, h, round(w * 72 / wide) if wide else 0))
        sizes["largest"] = largest
        return sizes
    finally:
        doc.close()
