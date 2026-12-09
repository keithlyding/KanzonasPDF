"""Text written right to left (Arabic, Persian, Urdu, Hebrew...) in Edit text and Add text.

A row with such letters is laid out by MuPDF's own layout (its HTML engine, with HarfBuzz):
letters joined as those scripts join them, a line's words and numbers in the order Unicode's
bidirectional rules give, and MuPDF's built-in Arabic and Hebrew fonts for letters the
text's font lacks. The row is put on the page as a drawing (a form XObject) exactly where
and at the size it was laid out, at any angle. Rows without such letters are written as
before (text_styles.write_row).

Reading it back: MuPDF writes the joined letter shapes, and a shape reached only through
the font's shaping rules (GSUB) has no letter in the font's character map: MuPDF's own
character map for it (ToUnicode) says nothing true (lam came back as U+01C4). So each font
gets a character map made from its own shaping rules: every shape back to the letter it is
(initial, medial and final forms, lam-alef as two letters). The text then copies, searches
and opens in Edit text as typed, letter by letter where it is drawn.

Each paragraph takes its direction from its first letter that has one (Unicode's rules P2
and P3); RLM or LRM (U+200F, U+200E) at its start says otherwise, as anywhere else.
"""

import hashlib
import html
import io
import re
import unicodedata

import pymupdf

RLM, LRM, ZWNJ = "\u200f", "\u200e", "\u200c"


def is_rtl(c):
    """Whether c is a letter written right to left (Hebrew, Arabic, Persian, Syriac...)."""
    return c >= "\u0590" and unicodedata.bidirectional(c) in ("R", "AL")


def _rtl_script(c):
    """A character of a right-to-left script's blocks (letters, and Persian digits and
    Arabic punctuation, which are laid out with them)."""
    o = ord(c)
    return 0x0590 <= o <= 0x08FF or 0xFB1D <= o <= 0xFDFF or 0xFE70 <= o <= 0xFEFF


def has_rtl(text):
    """Whether text has letters written right to left (or Persian digits): a row with them
    is laid out by MuPDF."""
    return any(c >= "\u0590" and (_rtl_script(c) or
                                   unicodedata.bidirectional(c) in ("R", "AL")) for c in text)


def rtl_paragraph(text):
    """Whether a paragraph reads right to left: its first letter with a direction (RLM and
    LRM count) is a right-to-left one."""
    for c in text:
        b = unicodedata.bidirectional(c)
        if b == "L":
            return False
        if b in ("R", "AL"):
            return True
    return False


def _presentation(cp):
    """Arabic presentation forms: the shapes as code points of their own (old encodings)."""
    return 0xFB50 <= cp <= 0xFDFF or 0xFE70 <= cp <= 0xFEFF


def plain_letters(text):
    """text with Arabic presentation forms (what some PDFs hold for joined letters) as the
    letters they are, the way they're typed."""
    if not any(_presentation(ord(c)) for c in text):
        return text
    return "".join(unicodedata.normalize("NFKC", c) if _presentation(ord(c)) else c
                   for c in text)


# ---- each glyph's letters, from the font's own rules --------------------------------------
_GLYPHS = {}


def _glyph_letters(buf):
    """{glyph id: [text, ...]} every way the font reaches each glyph: its character map,
    then its substitutions (one for one, alternates, one for several: the first of them,
    ligatures: their parts' letters) until nothing new. Most glyphs have one; a shape two
    letters share (Persian and Arabic digit six) has both."""
    key = hashlib.sha1(buf).digest()
    got = _GLYPHS.get(key)
    if got is not None:
        return got
    from fontTools.ttLib import TTFont
    font = TTFont(io.BytesIO(buf), lazy=True, fontNumber=0)
    out = {}

    def add(name, s):
        have = out.setdefault(name, [])
        if s in have:
            return False
        have.append(s)
        return True

    cmap = font.getBestCmap() or {}
    for cp, name in sorted(cmap.items(), key=lambda kv: (_presentation(kv[0]), kv[0])):
        if _presentation(cp):
            if name not in out:
                add(name, unicodedata.normalize("NFKC", chr(cp)))
        else:
            add(name, chr(cp))
    subs = []
    if "GSUB" in font and font["GSUB"].table.LookupList:
        for lookup in font["GSUB"].table.LookupList.Lookup:
            for st in lookup.SubTable:
                kind = lookup.LookupType
                if kind == 7:
                    kind, st = st.ExtSubTable.LookupType, st.ExtSubTable
                subs.append((kind, st))
    for _round in range(8):
        grew = False
        for kind, st in subs:
            if kind == 1:
                pairs = [(a, (b,)) for a, b in st.mapping.items()]
            elif kind == 3:
                pairs = list(st.alternates.items())
            elif kind == 2:
                pairs = [(a, bs[:1]) for a, bs in st.mapping.items() if bs]
            elif kind == 4:
                for first, ligatures in st.ligatures.items():
                    for lig in ligatures:
                        parts = [first] + list(lig.Component)
                        if all(out.get(p) for p in parts):
                            grew |= add(lig.LigGlyph, "".join(out[p][0] for p in parts))
                continue
            else:
                continue
            for a, bs in pairs:
                for s in list(out.get(a, ())):
                    for b in bs:
                        grew |= add(b, s)
        if not grew:
            break
    ids = {n: i for i, n in enumerate(font.getGlyphOrder())}
    got = {ids[n]: v for n, v in out.items() if n in ids and v}
    if len(_GLYPHS) > 16:
        _GLYPHS.clear()
    _GLYPHS[key] = got
    return got


def _to_unicode(letters, text):
    """A ToUnicode character map for a font whose codes are its glyph ids: a shape two
    letters share reads as the one of them the row has (else the first)."""
    want = set(text)
    entries = []
    for gid in sorted(letters):
        if gid > 0xFFFF:
            continue
        ways = letters[gid]
        s = next((w for w in ways if set(w) <= want), ways[0])
        entries.append("<%04x> <%s>" % (gid, s.encode("utf-16-be").hex()))
    out = ["/CIDInit /ProcSet findresource begin", "12 dict begin", "begincmap",
           "/CIDSystemInfo <</Registry(Adobe)/Ordering(UCS)/Supplement 0>> def",
           "/CMapName /Adobe-Identity-UCS def", "/CMapType 2 def",
           "1 begincodespacerange", "<0000> <FFFF>", "endcodespacerange"]
    for i in range(0, len(entries), 100):
        part = entries[i:i + 100]
        out += ["%d beginbfchar" % len(part)] + part + ["endbfchar"]
    out += ["endcmap", "CMapName currentdict /CMap defineresource pop", "end", "end"]
    return "\n".join(out).encode()


def _fix_letters(doc, text):
    """Give each font MuPDF's layout used a character map from its own rules (above)."""
    for f in doc[0].get_fonts(full=True):
        xref = f[0]
        if f[2] != "Type0" or "Identity" not in f[5]:
            continue
        kind, ref = doc.xref_get_key(xref, "ToUnicode")
        if kind != "xref":
            continue
        _name, ext, _t, buf = doc.extract_font(xref)
        if ext not in ("ttf", "otf") or not buf:
            continue        # (a bare CFF font: MuPDF's map is right for the Latin it writes)
        try:
            letters = _glyph_letters(buf)
        except Exception:
            continue        # (a font fontTools can't read keeps MuPDF's own map)
        doc.update_stream(int(ref.split()[0]), _to_unicode(letters, text))


# ---- laying a row out ----------------------------------------------------------------------
class Laid:
    """A row as MuPDF laid it out: a one-page PDF; the box around what it draws (ink); its
    baseline (y) and where it starts and ends along it (a0, a1); where each of its
    characters is drawn, from left to right ((x0, x1), or None for one not found): all in
    that page's space."""
    __slots__ = ("doc", "ink", "base", "a0", "a1", "extents")

    def __init__(self, doc, ink, base, a0, a1, extents=()):
        self.doc, self.ink, self.base, self.a0, self.a1 = doc, ink, base, a0, a1
        self.extents = extents

    @property
    def length(self):
        return self.a1 - self.a0


_LAID = {}


def _css_color(c):
    return "#%06x" % (int(c) & 0xFFFFFF)


_ZW_SIZE = 0.25         # (a size nothing else is written in: _mark_non_joiners finds it)


def _html(text, style):
    """A run of text for the layout, in a span of style. A zero-width non-joiner (between
    the parts of a Persian word) is written as a no-break space too small to see, in a span
    of its own: the span break keeps the letters on each side from joining, as it should.
    (MuPDF's layout writes a non-joiner itself as wide as a space, and reorders the words
        around it as if it ended a sentence: a word after a Persian word with one came out between
    that word's parts.)"""
    out = html.escape(text).replace(
        ZWNJ, '</span><span style="%s; font-size: %gpx">\u00a0</span><span style="%s">'
        % (style, _ZW_SIZE, style))
    return '<span style="%s">%s</span>' % (style, out)


_NON_JOINER = re.compile(rb"/\S+ %s Tf\s+[^\n]*Tm\s+\[<[0-9A-Fa-f]+>\]\s*TJ"
                         % ("%g" % _ZW_SIZE).lstrip("0").encode())


def _mark_non_joiners(doc):
    """The tiny spaces written for zero-width non-joiners read as what they are (their
    shape is the space's: the font's character map can't tell them apart)."""
    page = doc[0]
    for x in page.get_contents():
        data = doc.xref_stream(x) or b""
        new = _NON_JOINER.sub(lambda m: b"/Span <</ActualText <FEFF200C>>> BDC\n" + m.group(0)
                              + b"\nEMC", data)
        if new != data:
            doc.update_stream(x, new)


def lay_out(runs, rtl):
    """Lay out one row. runs: [(text, css, font_id, font_buffer)]: css the run's style
    (size, color, bold...), font_buffer its font (None: MuPDF's own, for letters the text's
    font lacks), font_id naming that buffer. rtl: the paragraph reads right to left. A Laid,
    or None (nothing drawn). Kept for the next ask: measuring and writing ask for the same."""
    key = (tuple((t, c, fid) for t, c, fid, _b in runs), rtl)
    got = _LAID.get(key, False)
    if got is not False:
        return got
    arch = pymupdf.Archive()
    faces, names, body, size = [], {}, [], 12.0
    for text, css, fid, buf in runs:
        m = re.search(r"font-size:\s*([\d.]+)", css)
        if m:
            size = max(size, float(m.group(1)))
        family = ""
        if buf:
            fam = names.get(fid)
            if fam is None:
                fam = names[fid] = "kz%d" % len(names)
                arch.add(bytes(buf), fam + ".ttf")
                faces.append("@font-face {font-family: %s; src: url(%s.ttf);}" % (fam, fam))
            family = "font-family: %s; " % fam
        body.append(_html(text, family + css))
    text = "".join(t for t, _c, _f, _b in runs)
    width = 40 * size * max(1, len(text)) + 200
    where = pymupdf.Rect(0, 0, width, 20 * size)
    src = ('<p dir="%s" style="margin: 0; white-space: pre; line-height: 1.2">%s</p>'
           % ("rtl" if rtl else "ltr", "".join(body)))
    story = pymupdf.Story(src, user_css="\n".join(faces), archive=arch)
    buf = io.BytesIO()
    writer = pymupdf.DocumentWriter(buf)
    story.place(where)
    dev = writer.begin_page(where)
    story.draw(dev)
    writer.end_page()
    writer.close()
    doc = pymupdf.open("pdf", buf.getvalue())
    _fix_letters(doc, text)
    if ZWNJ in text:
        _mark_non_joiners(doc)
    page = doc[0]
    ink = pymupdf.Rect()
    for _kind, r in page.get_bboxlog():
        ink |= pymupdf.Rect(r)
    spans = [s for b in page.get_text("dict")["blocks"] for ln in b.get("lines", ())
             for s in ln["spans"]]
    if not spans or ink.is_empty:
        got = None
    else:
        got = Laid(doc, ink, spans[0]["origin"][1], min(s["bbox"][0] for s in spans),
                   max(s["bbox"][2] for s in spans), _extents(page, text))
    if len(_LAID) > 64:
        _LAID.clear()
    _LAID[key] = got
    return got


def _extents(page, text):
    """Where each character of text is drawn on the layout's page: [(x0, x1) or None]. The
    letters read back are matched to the text (a shape two letters share can read as the
    other one)."""
    import difflib
    got = [(c["c"], c["bbox"][0], c["bbox"][2])
           for b in page.get_text("rawdict")["blocks"] for ln in b.get("lines", ())
           for s in ln["spans"] for c in s["chars"]]
    out = [None] * len(text)
    sm = difflib.SequenceMatcher(None, text, "".join(c for c, _a, _b in got), autojunk=False)
    for i, j, size in sm.get_matching_blocks():
        for k in range(size):
            out[i + k] = (got[j + k][1], got[j + k][2])
    return out


# ---- putting it on the page ----------------------------------------------------------------
def _fingerprint(doc, xref):
    """What makes two copies of a font the same: its name, its character map and its font
    file (MuPDF's layout writes the whole font each time)."""
    h = hashlib.sha1(doc.xref_get_key(xref, "BaseFont")[1].encode())
    kind, ref = doc.xref_get_key(xref, "ToUnicode")
    if kind == "xref":
        h.update(doc.xref_stream(int(ref.split()[0])) or b"")
    kind, ref = doc.xref_get_key(xref, "DescendantFonts")
    if kind == "array":
        m = re.search(r"(\d+) 0 R", ref)
        if m:
            desc = int(m.group(1))
            h.update(doc.xref_object(desc, compressed=True).encode())
            kind, fd = doc.xref_get_key(desc, "FontDescriptor")
            if kind == "xref":
                fdx = int(fd.split()[0])
                for k in ("FontFile", "FontFile2", "FontFile3"):
                    kind, ff = doc.xref_get_key(fdx, k)
                    if kind == "xref":
                        h.update(doc.xref_stream_raw(int(ff.split()[0])) or b"")
    return h.hexdigest()


def _share_fonts(doc, form):
    """A font the layout embedded that the document already has from an earlier row: use
    that one (each row's layout brings its own copy; Save leaves out the copy nothing uses)."""
    kind, res = doc.xref_get_key(form, "Resources")
    if kind != "xref":
        return
    rx = int(res.split()[0])
    kind, fonts = doc.xref_get_key(rx, "Font")
    if kind != "dict":
        return
    known = getattr(doc, "rtl_fonts", None)      # {fingerprint: its xref here}
    if known is None:
        known = doc.rtl_fonts = {}
    for name, xref in re.findall(r"/([^\s/<>\[\]()]+)\s+(\d+) 0 R", fonts):
        xref = int(xref)
        fp = _fingerprint(doc, xref)
        had = known.get(fp)
        if had and had != xref and _still(doc, had, fp, _fingerprint):
            doc.xref_set_key(rx, "Font/" + name, "%d 0 R" % had)
            continue
        known[fp] = xref
        # another character map (another row's letters share a shape differently): the
        # same font file all the same
        for holder, key, file in _font_files(doc, xref):
            ffp = "file:" + hashlib.sha1(doc.xref_stream_raw(file) or b"").hexdigest()
            had = known.get(ffp)
            if had and had != file and _still(doc, had, ffp, _file_fingerprint):
                doc.xref_set_key(holder, key, "%d 0 R" % had)
            else:
                known[ffp] = file


def _file_fingerprint(doc, xref):
    return "file:" + hashlib.sha1(doc.xref_stream_raw(xref) or b"").hexdigest()


def _still(doc, xref, fp, how):
    """Whether xref is still what was kept under fp (an undo can take it away, and its
    number be used again)."""
    if xref >= doc.xref_length():
        return False
    try:
        return how(doc, xref) == fp
    except Exception:
        return False        # (not there any more)


def _font_files(doc, font):
    """[(font descriptor, its key, the font file's xref)] of a Type0 font."""
    out = []
    kind, ref = doc.xref_get_key(font, "DescendantFonts")
    m = re.search(r"(\d+) 0 R", ref) if kind == "array" else None
    if m is None:
        return out
    kind, fd = doc.xref_get_key(int(m.group(1)), "FontDescriptor")
    if kind != "xref":
        return out
    fdx = int(fd.split()[0])
    for k in ("FontFile", "FontFile2", "FontFile3"):
        kind, ff = doc.xref_get_key(fdx, k)
        if kind == "xref":
            out.append((fdx, k, int(ff.split()[0])))
    return out


def place(page, origin, angle, laid, names=()):
    """Put a laid-out row on page, its start on the baseline at origin (unrotated page
    space), along angle (degrees counterclockwise, as insert_text's rotate). names: the
    page's fonts picked for the row's text (unused when nothing else writes with them:
    prune)."""
    import math
    doc = page.parent
    if names:
        pending = getattr(doc, "rtl_pending", None)
        if pending is None:
            pending = doc.rtl_pending = {}
        pending.setdefault(page.xref, set()).update(names)
    a = math.radians(angle)
    d = (math.cos(a), -math.sin(a))
    n = (-d[1], d[0])
    clip = pymupdf.Rect(laid.ink.x0 - 1, laid.ink.y0 - 1, laid.ink.x1 + 1, laid.ink.y1 + 1)
    form = page.show_pdf_page(pymupdf.Rect(0, 0, clip.width, clip.height), laid.doc, 0,
                              clip=clip, overlay=True)
    _share_fonts(doc, form)
    # the wrapper show_pdf_page added (the last content stream draws it): its matrix maps
    # the layout page's PDF space straight to this page's, turned to the angle
    last = page.get_contents()[-1]
    m = re.search(rb"/(\S+)\s+Do", doc.xref_stream(last) or b"")
    if m is None:
        return
    kind, ref = doc.xref_get_key(page.xref, "Resources/XObject/" + m.group(1).decode())
    if kind != "xref":
        return
    h = laid.doc[0].rect.height
    to_layout = pymupdf.Matrix(1, 0, 0, -1, 0, h)
    along = pymupdf.Matrix(d[0], d[1], n[0], n[1],
                           origin.x - d[0] * laid.a0 - n[0] * laid.base,
                           origin.y - d[1] * laid.a0 - n[1] * laid.base)
    mat = to_layout * along * ~page.transformation_matrix
    doc.xref_set_key(int(ref.split()[0]), "Matrix",
                     "[%s]" % " ".join("%.6g" % v for v in tuple(mat)))


def _contents(doc, page_xref):
    kind, val = doc.xref_get_key(page_xref, "Contents")
    if kind == "xref":
        xrefs = [int(val.split()[0])]
    elif kind == "array":
        xrefs = [int(x) for x in re.findall(r"(\d+) 0 R", val)]
    else:
        xrefs = []
    return b"\n".join(doc.xref_stream(x) or b"" for x in xrefs)


def prune(doc):
    """Take off the pages the fonts an edit picked for right-to-left rows and nothing
    writes with (the layout embeds its own): a whole font each, kept by Save otherwise.
    DocumentView.modify calls it once an edit is done."""
    pending = getattr(doc, "rtl_pending", None)
    if not pending:
        return
    doc.rtl_pending = {}
    for page_xref, names in pending.items():
        try:
            kind, fonts = doc.xref_get_key(page_xref, "Resources/Font")
            if kind not in ("dict", "xref"):
                continue
            used = _contents(doc, page_xref)
            for name in names:
                if not name.startswith("KZ"):
                    continue        # (only the fonts Edit text adds: KZ...)
                if re.search(rb"/" + re.escape(name.encode()) + rb"[\s/<\[(]", used):
                    continue
                if doc.xref_get_key(page_xref, "Resources/Font/" + name)[0] == "null":
                    continue
                doc.xref_set_key(page_xref, "Resources/Font/" + name, "null")
        except Exception:
            continue        # (a page gone with the edit: nothing to take off)
