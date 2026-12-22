"""Redaction checked by readers that aren't MuPDF (the owner, 22 Dec 2026, after an outside
audit: "test redaction independently against other PDF readers").

Every other redaction test reads the result back through MuPDF, the engine that redacted it:
a place MuPDF doesn't look (or a way of writing MuPDF reads differently from other
programs) would pass there and still show the words in another reader. Here one made-up
document hides a secret word in many places a PDF can hold text. Search & redact and a box
drawn by hand are applied as a person would (DocumentView.search_redact, a redaction mark,
apply_redactions with its clean-up, save), and the saved file is read by:

- pypdf (pure Python, its own parser and text extraction, fonts' ToUnicode maps included):
  each page's text, and every string and decoded stream of every object;
- pyHanko's own PDF reader (also pure Python, already the app's for signatures): every
  object of every revision, streams decoded, and the strings inside content streams
  decoded (MuPDF writes text as <hex> strings, which a plain byte search misses);
- poppler's pdftotext, where it is installed (Linux builds install it).

Each reader must also find the words that weren't redacted, so a reader that silently read
nothing can't pass. pypdf is installed for the tests only (the build workflow; it is not in
the app). Without it this test fails rather than skips: it would otherwise prove nothing.

    QT_QPA_PLATFORM=offscreen python -m unittest tests.test_redaction_other_readers
"""
import io
import os
import re
import shutil
import subprocess
import tempfile
import unittest
import zlib

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import pymupdf  # noqa: E402
from PySide6.QtWidgets import QApplication  # noqa: E402

from kanzonas.document_view import DocumentView  # noqa: E402

APP = QApplication.instance() or QApplication([])

WORD = "QUIXOTIC"               # searched for and redacted
AREA = "MARMALADE"              # under a box drawn by hand
KEPT = ("Ordinary words stay", "Second page keeps this")


def _variants(word):
    """The word as bytes in the encodings a PDF stores text in."""
    out = set()
    for w in (word, word.lower(), word.title()):
        out |= {w.encode("latin-1"), w.encode("utf-16-be"), w.encode("utf-16-le")}
    return out


SECRETS = _variants(WORD) | _variants(AREA)


def _font_text(page, text, pos, size=12):
    """Text in an embedded CID font (Identity-H, the letters glyph numbers): only a reader
    that uses the font's ToUnicode map can read it."""
    tw = pymupdf.TextWriter(page.rect)
    tw.append(pos, text, font=pymupdf.Font("cjk"), fontsize=size)
    tw.write_text(page)


def secret_pdf():
    """One document with WORD in every place below, AREA under a box drawn by hand, and the
    words of KEPT that must stay."""
    d = pymupdf.open()
    p = d.new_page(width=595, height=842)
    p.insert_text((50, 60), "%s plain text" % WORD, fontsize=12)
    p.insert_text((50, 90), KEPT[0], fontsize=12)
    _font_text(p, "Embedded font %s text" % WORD, (50, 120))
    p.insert_text((50, 150), "white %s" % WORD, fontsize=3, color=(1, 1, 1))
    p.insert_text((50, 180), "invisible %s" % WORD, fontsize=12, render_mode=3)
    # a placed page (a form XObject) holding the word
    g = pymupdf.open()
    g.new_page(width=300, height=100).insert_text((10, 40), "placed %s" % WORD, fontsize=12)
    p.show_pdf_page(pymupdf.Rect(50, 200, 350, 300), g, 0)
    # a hidden layer
    ocg = d.add_ocg("Notes", on=False)
    p.insert_text((50, 330), "layer %s" % WORD, fontsize=12, oc=ocg)
    # text cropped away (outside the visible area, still in the page)
    p.insert_text((50, 820), "cropped %s" % WORD, fontsize=12)
    # a tagged span's ActualText (the words again, for copying and screen readers)
    x = d.get_new_xref()
    d.update_object(x, "<<>>")
    d.update_stream(x, b"/Span <</ActualText (%s spoken)>> BDC BT /helv 12 Tf 50 360 Td "
                       b"(%s spoken) Tj ET EMC" % (WORD.encode(), WORD.encode()))
    contents = p.get_contents() + [x]
    d.xref_set_key(p.xref, "Contents", "[%s]" % " ".join("%d 0 R" % c for c in contents))
    # markups and a form field
    p.add_text_annot((400, 60), "note %s" % WORD)
    p.add_freetext_annot((350, 380, 550, 410), "box %s" % WORD, fontsize=10)
    w = pymupdf.Widget()
    w.field_name = "name"
    w.field_type = pymupdf.PDF_WIDGET_TYPE_TEXT
    w.rect = pymupdf.Rect(50, 430, 300, 450)
    w.field_value = "field %s" % WORD
    p.add_widget(w)
    p.insert_link({"kind": pymupdf.LINK_URI, "from": pymupdf.Rect(50, 470, 200, 490),
                   "uri": "https://example.com/%s" % WORD})
    p.set_cropbox(pymupdf.Rect(0, 0, 595, 800))
    # page two: a paragraph a box is drawn over by hand
    p2 = d.new_page(width=595, height=842)
    p2.insert_text((50, 60), "%s under the box" % AREA, fontsize=12)
    p2.insert_text((50, 200), KEPT[1], fontsize=12)
    # the document's own places
    d.set_metadata({"title": "Title %s" % WORD, "subject": "about %s" % WORD,
                    "keywords": WORD, "author": "Ana"})
    d.set_xml_metadata('<?xpacket begin=""?><x:xmpmeta xmlns:x="adobe:ns:meta/"><rdf:RDF '
                       'xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#"><rdf:Description '
                       'xmlns:dc="http://purl.org/dc/elements/1.1/"><dc:title>%s</dc:title>'
                       '</rdf:Description></rdf:RDF></x:xmpmeta><?xpacket end="w"?>' % WORD)
    d.set_toc([[1, "Chapter %s" % WORD, 1]])
    d.embfile_add("notes.txt", ("attached %s" % WORD).encode(), filename="notes.txt")
    d.set_page_labels([{"startpage": 0, "prefix": "%s-" % WORD, "style": "D"}])
    js = d.get_new_xref()
    d.update_object(js, "<</S/JavaScript/JS(app.alert('%s'))>>" % WORD)
    d.xref_set_key(d.pdf_catalog(), "OpenAction", "%d 0 R" % js)
    d.subset_fonts()
    return d


# ---- the readers ------------------------------------------------------------------------
_STR = re.compile(rb"\((?:\\.|[^\\)])*\)|<[0-9A-Fa-f\s]*>")


def _strings_in(stream):
    """The strings a content stream shows or holds, decoded: (literal) and <hex>."""
    out = []
    for m in _STR.finditer(stream):
        s = m.group()
        if s.startswith(b"<"):
            h = re.sub(rb"\s", b"", s[1:-1])
            if len(h) % 2:
                h += b"0"
            try:
                out.append(bytes.fromhex(h.decode()))
            except ValueError:
                pass
        else:
            out.append(re.sub(rb"\\(.)", rb"\1", s[1:-1]))
    return out


def _found(blobs):
    """The secret words found in any of blobs (bytes), in any encoding of _variants."""
    hits = set()
    for b in blobs:
        for v in SECRETS:
            if v in b:
                hits.add(v)
    return hits


def read_with_pypdf(data):
    """(each page's text, every string and decoded stream of every object)."""
    import pypdf
    from pypdf import generic as g
    r = pypdf.PdfReader(io.BytesIO(data), strict=False)
    texts = [page.extract_text() or "" for page in r.pages]
    blobs = []
    seen = set()
    todo = [r.trailer]
    nums = set(r.xref_objStm)
    for table in r.xref.values():
        nums |= set(table)
    for num in sorted(nums):
        try:
            todo.append(r.get_object(num))
        except Exception:
            pass                    # (an entry pypdf can't read: the other readers look too)
    while todo:
        o = todo.pop()
        if isinstance(o, g.IndirectObject):
            if o.idnum in seen:
                continue
            seen.add(o.idnum)
            try:
                o = o.get_object()
            except Exception:
                continue
        if isinstance(o, g.StreamObject):
            try:
                raw = o.get_data()
            except Exception:
                raw = o._data or b""
            blobs.append(raw)
            blobs.extend(_strings_in(raw))
        if isinstance(o, dict):
            todo.extend(o.values())
        elif isinstance(o, list):
            todo.extend(o)
        elif isinstance(o, (g.TextStringObject, g.ByteStringObject)):
            blobs.append(o.original_bytes if hasattr(o, "original_bytes") else bytes(o))
            blobs.append(str(o).encode("utf-8", "replace"))
    return texts, blobs


def read_with_pyhanko(data):
    """Every object of every revision, as pyHanko reads it: strings, decoded streams and the
    strings inside them."""
    from pyhanko.pdf_utils import generic as g
    from pyhanko.pdf_utils.reader import PdfFileReader
    r = PdfFileReader(io.BytesIO(data), strict=False)
    refs = set()
    for rev in range(r.xrefs.total_revisions):
        refs |= set(r.xrefs.explicit_refs_in_revision(rev))
    blobs = []
    todo = [r.trailer]
    for ref in refs:
        try:
            todo.append(r.get_object(ref))
        except Exception:
            pass
    while todo:
        o = todo.pop()
        if isinstance(o, g.StreamObject):
            try:
                raw = o.data
            except Exception:
                raw = o.encoded_data
            blobs.append(raw)
            blobs.extend(_strings_in(raw))
        if isinstance(o, dict):
            todo.extend(v for v in o.values() if not isinstance(v, g.IndirectObject))
        elif isinstance(o, list):
            todo.extend(v for v in o if not isinstance(v, g.IndirectObject))
        elif isinstance(o, (g.TextStringObject, g.ByteStringObject)):
            blobs.append(o.original_bytes)
            blobs.append(str(o).encode("utf-8", "replace"))
    return blobs


def read_with_poppler(path):
    """pdftotext's text of the whole file, or None where poppler isn't installed."""
    exe = shutil.which("pdftotext")
    if not exe:
        return None
    out = subprocess.run([exe, "-q", "-enc", "UTF-8", path, "-"], capture_output=True,
                         timeout=60)
    return out.stdout.decode("utf-8", "replace")


def _raw_file(data):
    """The file's bytes, with every Flate stream inflated where it can be (a reader-free
    look: what a person searching the file in a text editor or with zlib would see)."""
    out = [data]
    for m in re.finditer(rb"stream\r?\n", data):
        try:
            out.append(zlib.decompressobj().decompress(data[m.end():m.end() + 2_000_000]))
        except zlib.error:
            pass
    return out


class TheReadersCatchALeak(unittest.TestCase):
    """The check itself: each way a word can be left behind is found by the readers that
    can see it (else a reader that went blind would pass every redaction)."""

    def leak(self, how):
        d = pymupdf.open()
        p = d.new_page(width=595, height=842)
        p.insert_text((50, 60), KEPT[0], fontsize=12)
        how(d, p)
        data = d.tobytes(garbage=3, deflate=True, use_objstms=1)
        texts, blobs = read_with_pypdf(data)
        return " ".join(texts), bool(_found(blobs)), bool(_found(read_with_pyhanko(data)))

    def test_text_in_an_embedded_font_is_read(self):
        # (the letters are glyph numbers: no byte search finds them, the text readers do)
        text, _, _ = self.leak(lambda d, p: _font_text(p, "left %s" % WORD, (50, 90)))
        self.assertIn(WORD, text)

    def test_a_hex_string_in_a_stream_is_found(self):
        def how(d, p):
            x = d.get_new_xref()
            d.update_object(x, "<<>>")
            d.update_stream(x, b"BT <%s> Tj ET" % WORD.encode().hex().encode())
            d.xref_set_key(d.pdf_catalog(), "Extra", "%d 0 R" % x)
        self.assertEqual(self.leak(how)[1:], (True, True))

    def test_a_utf16_string_is_found(self):
        def how(d, p):
            d.xref_set_key(d.pdf_catalog(), "Lang",
                           "<FEFF%s>" % WORD.encode("utf-16-be").hex())
        self.assertEqual(self.leak(how)[1:], (True, True))


class OtherReaders(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        src = os.path.join(cls.tmp.name, "secret.pdf")
        cls.original = secret_pdf()
        cls.original.save(src)
        cls.original_data = cls.original.tobytes()
        v = DocumentView(src)
        cls.found = v.search_redact(WORD)
        # a box drawn by hand over page two's first line (as the Redact tool makes one)
        pg = v.doc[1]
        hit = pg.search_for(AREA)[0]
        v.modify(lambda: v.doc[1].add_redact_annot(hit + (-2, -2, 2, 2)), [1])
        v.apply_redactions(True)
        cls.path = os.path.join(cls.tmp.name, "redacted.pdf")
        v.save(cls.path)
        v.dirty = False
        v.close_doc()
        with open(cls.path, "rb") as f:
            cls.data = f.read()

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_the_readers_see_the_secrets_before(self):
        # (each reader finds the words in the document as made: else it proves nothing)
        texts, blobs = read_with_pypdf(self.original_data)
        self.assertIn(WORD, " ".join(texts))
        self.assertIn("Embedded font", " ".join(texts))
        self.assertIn(WORD.encode(), b"".join(blobs))
        self.assertTrue(_found(read_with_pyhanko(self.original_data)))
        self.assertGreater(self.found, 5)       # (Search & redact found the visible ones)

    def test_pypdf_finds_no_secret_and_the_other_words(self):
        texts, blobs = read_with_pypdf(self.data)
        joined = " ".join(texts)
        for kept in KEPT:
            self.assertIn(kept, joined)
        self.assertNotIn(WORD.lower(), joined.lower())
        self.assertNotIn(AREA.lower(), joined.lower())
        self.assertEqual(_found(blobs), set())

    def test_pyhanko_finds_no_secret_in_any_object(self):
        blobs = read_with_pyhanko(self.data)
        self.assertTrue(any(KEPT[0].encode() in b for b in blobs))     # (it read the page)
        self.assertEqual(_found(blobs), set())

    def test_no_secret_in_the_file_bytes(self):
        self.assertEqual(_found(_raw_file(self.data)), set())

    def test_poppler_finds_no_secret_and_the_other_words(self):
        text = read_with_poppler(self.path)
        if text is None:
            self.skipTest("poppler's pdftotext isn't installed (the Linux build installs it)")
        for kept in KEPT:
            self.assertIn(kept, text)
        self.assertNotIn(WORD.lower(), text.lower())
        self.assertNotIn(AREA.lower(), text.lower())

    def test_the_app_never_uses_pypdf(self):
        # (it's installed for this test only: PyInstaller packs what the app imports, and
        # an import of it in the app would ship it, and pass here with a reader it uses)
        root = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                            "kanzonas")
        for name in os.listdir(root):
            if name.endswith(".py"):
                with open(os.path.join(root, name), encoding="utf-8") as f:
                    self.assertNotRegex(f.read(), r"\bpypdf\b", name)

    def test_only_the_saved_revision(self):
        # (a save written as an update to the old file would keep the old text in it)
        from pyhanko.pdf_utils.reader import PdfFileReader
        r = PdfFileReader(io.BytesIO(self.data), strict=False)
        self.assertEqual(r.xrefs.total_revisions, 1)


if __name__ == "__main__":
    unittest.main()
