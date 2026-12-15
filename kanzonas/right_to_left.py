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
from typing import NamedTuple, Optional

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


# the marks written as a no-break space too small to see, each in a size nothing else is
# written in (_mark_invisibles finds them again and says what they are)
_MARK_SIZES = {ZWNJ: 0.25, RLM: 0.26, LRM: 0.27}


def _tiny(style, mark):
    size = "font-size: %gpx" % _MARK_SIZES[mark]
    return '<span style="%s">\u00a0</span>' % ("%s; %s" % (style, size) if style else size)


def _html(text, style, first=False):
    """A run of text for the layout, in a span of style; first: the run starts its row.
    A zero-width non-joiner (between the parts of a Persian word) is written as a no-break
    space too small to see, in a span of its own: the span break keeps the letters on each
    side from joining, as it should. (MuPDF's layout writes a non-joiner itself as wide as
    a space, and reorders the words around it as if it ended a sentence: a word after a
    Persian word with one came out between that word's parts.) An RLM or LRM starting the
    row (Edit text's Right to left, said otherwise than its letters say) is written the same
    way, so it's read back with the text."""
    lead = ""
    if first and text[:1] in (RLM, LRM):
        lead, text = _tiny(style, text[0]), text[1:]
    out = html.escape(text).replace(
        ZWNJ, '</span>%s<span style="%s">' % (_tiny(style, ZWNJ), style))
    return '%s<span style="%s">%s</span>' % (lead, style, out)


def _mark_re(mark):
    return re.compile(rb"/\S+ %s Tf\s+[^\n]*Tm\s+\[<[0-9A-Fa-f]+>\]\s*TJ"
                      % ("%g" % _MARK_SIZES[mark]).lstrip("0").encode())


_MARKS = [(_mark_re(m), m) for m in _MARK_SIZES]


def _mark_invisibles(doc):
    """The tiny spaces written for invisible marks (_html) read as what they are (their
    shape is the space's: the font's character map can't tell them apart)."""
    page = doc[0]
    for x in page.get_contents():
        data = doc.xref_stream(x) or b""
        new = data
        for pattern, mark in _MARKS:
            tag = b"/Span <</ActualText <FEFF%04X>>> BDC\n" % ord(mark)
            new = pattern.sub(lambda m, tag=tag: tag + m.group(0) + b"\nEMC", new)
        if new != data:
            doc.update_stream(x, new)


class Run(NamedTuple):
    """A run of a row in one style, for lay_out. css: its size and weight; color: sRGB as
    an int; font: (a name for it, its font file), or None for MuPDF's own (letters the
    text's font lacks); bold, italic: made from the regular letters (thickened, slanted),
    as text_styles.write_row does; hidden: written invisibly (a hidden word, an OCR
    layer)."""
    text: str
    css: str
    color: int
    font: Optional[tuple] = None
    bold: bool = False
    italic: bool = False
    hidden: bool = False


def _tags(runs):
    """{run number: the color it's laid out in}: a color of its own for each run made bold,
    italic or hidden, nothing else is written in (_restyle finds it again)."""
    used = {r.color & 0xFFFFFF for r in runs}
    out = {}
    for k, r in enumerate(runs):
        if not (r.bold or r.italic or r.hidden):
            continue
        c = r.color & 0xFFFFFF
        for nudge in range(1, 4096):
            t = (c & ~0x0F0F0F) | ((nudge & 0xF) | ((nudge >> 4 & 0xF) << 8) |
                                   ((nudge >> 8 & 0xF) << 16))
            if t not in used:
                break
        used.add(t)
        out[k] = t
    return out


_RG = re.compile(rb"(-?[\d.]+)\s+(-?[\d.]+)\s+(-?[\d.]+)\s+rg\b")
_TM = re.compile(rb"(-?[\d.]+) (-?[\d.]+) (-?[\d.]+) (-?[\d.]+) (-?[\d.]+) (-?[\d.]+) Tm\b")


def _restyle(doc, runs, tags):
    """The runs laid out in a color of their own (_tags) written in their own color, bold
    ones thickened (outlined in their color, as text_styles.write_row does), italic ones
    slanted, hidden ones invisible."""
    from .text_styles import SHEAR, STROKE
    by_tag = {tags[k]: runs[k] for k in tags}
    page = doc[0]
    for x in page.get_contents():
        data = doc.xref_stream(x) or b""
        out, pos, cur = [], 0, None
        for m in _RG.finditer(data):
            seg = data[pos:m.start()]
            out.append(_slant(seg, SHEAR) if cur is not None and cur.italic else seg)
            rgb = tuple(min(255, max(0, round(float(v) * 255))) for v in m.groups())
            run = by_tag.get((rgb[0] << 16) | (rgb[1] << 8) | rgb[2])
            if run is None:
                out.append(m.group(0) + (b" 0 Tr" if cur is not None else b""))
                cur = None
            else:
                c = run.color & 0xFFFFFF
                col = b"%.4g %.4g %.4g" % ((c >> 16) / 255, (c >> 8 & 255) / 255,
                                           (c & 255) / 255)
                size = float(re.search(r"font-size:\s*([\d.]+)", run.css).group(1))
                if run.hidden:
                    mode = b" 3 Tr"
                elif run.bold:
                    mode = b" 2 Tr %.4g w %s RG" % (STROKE * size, col)
                else:
                    mode = b" 0 Tr"
                out.append(col + b" rg" + mode)
                cur = run
            pos = m.end()
        seg = data[pos:]
        out.append(_slant(seg, SHEAR) if cur is not None and cur.italic else seg)
        doc.update_stream(x, b"".join(out))


def _slant(seg, shear):
    """seg's text matrices leaning each letter's top forward (the layout's page is upside
    down: its text matrices turn y over)."""
    def lean(m):
        a, b, c, d, e, f = (float(v) for v in m.groups())
        # (shear [1 0 t 1] first: x' = x + t * y in the letters' own space)
        return b"%.6g %.6g %.6g %.6g %.6g %.6g Tm" % (a, b, c + shear * a, d + shear * b, e, f)
    return _TM.sub(lean, seg)


def lay_out(runs, rtl):
    """Lay out one row (runs: [Run]); rtl: its paragraph reads right to left. A Laid, or
    None (nothing drawn). Kept for the next ask: measuring and writing ask for the same."""
    key = (tuple(r._replace(font=r.font[0] if r.font else None) for r in runs), rtl)
    got = _LAID.get(key, False)
    if got is not False:
        return got
    arch = pymupdf.Archive()
    tags = _tags(runs)
    faces, names, body, size = [], {}, [], 12.0
    for k, r in enumerate(runs):
        m = re.search(r"font-size:\s*([\d.]+)", r.css)
        if m:
            size = max(size, float(m.group(1)))
        style = r.css + "; color: #%06x" % tags.get(k, r.color & 0xFFFFFF)
        if r.font:
            fid, buf = r.font
            fam = names.get(fid)
            if fam is None:
                fam = names[fid] = "kz%d" % len(names)
                arch.add(bytes(buf), fam + ".ttf")
                faces.append("@font-face {font-family: %s; src: url(%s.ttf);}" % (fam, fam))
            style = "font-family: %s; " % fam + style
        body.append(_html(r.text, style, first=not body))
    text = "".join(r.text for r in runs)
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
    if tags:
        _restyle(doc, runs, tags)
    if ZWNJ in text or text[:1] in (RLM, LRM):
        _mark_invisibles(doc)
    page = doc[0]
    ink = pymupdf.Rect()
    for _kind, r in page.get_bboxlog():
        ink |= pymupdf.Rect(r)
    spans = [s for b in page.get_text("dict")["blocks"] for ln in b.get("lines", ())
             for s in ln["spans"]]
    if spans and ink.is_empty:
        # (hidden letters only: no ink, the box their letters take)
        for s in spans:
            ink |= pymupdf.Rect(s["bbox"])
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
_REF = re.compile(rb"\d+ 0 R")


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
            # (what it says, not where its parts are: a text box's layout keeps its
            # widths, /W, apart)
            h.update(_REF.sub(b"R", doc.xref_object(desc, compressed=True).encode()))
            for key in ("W", "CIDToGIDMap"):
                kind, val = doc.xref_get_key(desc, key)
                if kind == "xref":
                    x = int(val.split()[0])
                    h.update(key.encode() + (doc.xref_stream(x) or
                                             doc.xref_object(x, compressed=True).encode()))
            kind, fd = doc.xref_get_key(desc, "FontDescriptor")
            if kind == "xref":
                fdx = int(fd.split()[0])
                for k in ("FontFile", "FontFile2", "FontFile3"):
                    kind, ff = doc.xref_get_key(fdx, k)
                    if kind == "xref":
                        h.update(doc.xref_stream_raw(int(ff.split()[0])) or b"")
    return h.hexdigest()


def share_fonts(doc, form):
    """A font the layout embedded that the document already has from an earlier row: use
    that one (each row's layout brings its own copy; Save leaves out the copy nothing uses)."""
    kind, res = doc.xref_get_key(form, "Resources")
    if kind == "xref":
        rx, at = int(res.split()[0]), "Font/"
    elif kind == "dict":
        rx, at = form, "Resources/Font/"     # (a text box's appearance: kept in the form)
    else:
        return
    kind, fonts = doc.xref_get_key(rx, at[:-1])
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
            doc.xref_set_key(rx, at + name, "%d 0 R" % had)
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
    share_fonts(doc, form)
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


# ---- text boxes and callouts ---------------------------------------------------------------
_FAMILIES = {"helv": "sans-serif", "TiRo": "serif", "Cour": "monospace"}


def rich_text(text, size, rgb, font="helv", line_height=1.0):
    """A FreeText markup's rich text (its /RC, XHTML) for text: each paragraph a block of
    its own direction (its first letter with one: rtl_paragraph), so MuPDF lays each out
    as it reads (a plain text box's layout reads every line left to right). size: points;
    rgb: (r, g, b) from 0 to 1; font: the markup's font (helv, TiRo or Cour); line_height:
    the line spacing, 1 = single (1.2 times the size, as a plain text box's). Written with
    no space between its tags: MuPDF lays a space there out as an empty first line."""
    style = "font-size:%gpt;color:#%02x%02x%02x;font-family:%s" % (
        size, *(min(255, max(0, round(c * 255))) for c in rgb), _FAMILIES.get(font, "sans-serif"))
    if abs(line_height - 1.0) > 1e-6:
        style += ";line-height:%g" % round(1.2 * line_height, 4)
    blocks = []
    for para in text.split("\n"):
        way = "rtl" if rtl_paragraph(para) else "ltr"
        body = _html(para, "", first=True) if para else " "
        blocks.append('<p dir="%s" style="margin:0">%s</p>' % (way, body))
    return ('<?xml version="1.0"?><body xmlns="http://www.w3.org/1999/xhtml" '
            'xmlns:xfa="http://www.xfa.org/schema/xfa-data/1.0/" '
            'xfa:APIVersion="Acrobat:8.0.0" xfa:spec="2.4" style="%s">%s</body>'
            % (style, "".join(blocks)))
