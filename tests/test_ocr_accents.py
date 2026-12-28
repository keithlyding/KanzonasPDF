"""OCR reads accented letters (the owner, 28 Dec 2026, after the check that the old model has no
ñ, ç, ê, œ, ö, ß, ø or å: "Yes, fix the OCR's missing letters").

The text is read with PP-OCRv6 small (tools/ocr_model.py fetches it, pinned by SHA-256; every
build bundles it), and the invisible text layer keeps every letter it read: Western ones in
Helvetica, GBK's (Chinese, kana, pinyin) in MuPDF's built-in Chinese font, the rest (Polish,
Czech, Hungarian, Turkish) in an installed font that has them, cut down to the glyphs used on
save. Pages made up here; no real document.

    python tools/ocr_model.py      (once: the model these tests need)
    QT_QPA_PLATFORM=offscreen python -m unittest tests.test_ocr_accents
"""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import pymupdf  # noqa: E402

from kanzonas import ocr, text_edit  # noqa: E402
from tools import ocr_model  # noqa: E402

# (each line, and the words in it that Find must find after OCR)
LINES = [
    ("Señor Muñoz, niño y piña", ["Señor", "Muñoz", "niño", "piña"]),
    ("Le garçon a reçu une leçon à la fête", ["garçon", "reçu", "leçon", "fête"]),
    ("Où est la forêt ? Être ou ne pas être", ["Où", "forêt", "Être", "être"]),
    ("Die Straße über die Brücke: Größe", ["Straße", "über", "Brücke", "Größe"]),
    ("Smørrebrød på Åland, blåbær", ["Smørrebrød", "på", "Åland", "blåbær"]),
    ("Ação e informação: São Paulo, irmã", ["Ação", "informação", "São", "irmã"]),
    ("Łódź, Gdańsk, źródło, będzie", ["Łódź", "Gdańsk", "źródło", "będzie"]),
    ("Příliš kůň úpěl", ["Příliš", "kůň", "úpěl"]),
    # (ű is the model's weak letter: drawn in macOS's Arial Unicode it read Árvíztürő, and a
    # capital Ű as Ü on Linux; the text layer keeps what it read either way, below)
    ("Árvíztűrő tükörfúrógép", ["tükörfúrógép"]),
    ("ağaç, şehir, çiçek", ["ağaç", "şehir", "çiçek"]),
    ("这是中文测试句子", ["中文测试"]),
    ("こんにちは、カタカナです", ["こんにちは", "カタカナ"]),
]


def broad_font():
    """An installed font that has every letter above but the Chinese and Japanese (the same
    list the app falls back to for them)."""
    fonts = text_edit._system_fonts()
    letters = "".join(t for t, _ in LINES[:10])
    for key in text_edit.BROAD_FONTS:
        path = fonts.get(key)
        if path and all(pymupdf.Font(fontfile=path).has_glyph(ord(c)) for c in letters):
            return path
    return None


def scan(lines):
    """A page that is only a picture of lines (as a scanner makes)."""
    path = broad_font()
    src = pymupdf.open()
    page = src.new_page(width=620, height=56 * len(lines) + 40)
    for i, line in enumerate(lines):
        at = (30, 50 + 56 * i)
        if text_edit._winansi_ok(line):
            page.insert_text(at, line, fontname="helv", fontsize=18)
        elif "\u3040" <= line[0] <= "\u30ff":
            page.insert_text(at, line, fontname="japan", fontsize=18)
        elif ocr._gbk_ok(line) and not line[0].isascii():
            page.insert_text(at, line, fontname="china-s", fontsize=18)
        else:
            page.insert_text(at, line, fontname="broad", fontfile=path, fontsize=18)
    out = pymupdf.open()
    sp = out.new_page(width=page.rect.width, height=page.rect.height)
    sp.insert_image(sp.rect, pixmap=page.get_pixmap(dpi=200))
    return out


class Model(unittest.TestCase):
    def test_the_model_that_reads_accents_is_there_as_recorded(self):
        self.assertTrue(ocr_model.present(), "run: python tools/ocr_model.py")
        self.assertEqual(ocr.engine_options(), {"rec_model_path": ocr.REC_MODEL})
        self.assertEqual(os.path.abspath(ocr.REC_MODEL), os.path.abspath(ocr_model.TARGET))

    def test_it_has_the_letters_the_old_one_lacked(self):
        import onnxruntime
        s = onnxruntime.InferenceSession(ocr.REC_MODEL, providers=["CPUExecutionProvider"])
        chars = set(s.get_modelmeta().custom_metadata_map["character"].splitlines())
        for c in "ñçêœößøåÑÇÊŒÖØÅæãõłęřůőşğ":
            self.assertIn(c, chars)


class ReadAndFind(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        assert broad_font(), "no installed font has these letters (text_edit.BROAD_FONTS)"
        cls.doc = scan([t for t, _ in LINES])
        page = cls.doc[0]
        rendering = ocr.Rendering(page)
        cls.embedded = []
        cls.results = ocr.recognize(rendering)
        cls.lines = ocr.add_text_layer(page, cls.results, rendering, cls.embedded)

    @classmethod
    def tearDownClass(cls):
        ocr.release_engine(0)           # (later tests start with none loaded)

    def test_find_finds_every_word(self):
        page = self.doc[0]
        text = page.get_text()
        missing = [w for _, words in LINES for w in words
                   if w not in text or not page.search_for(w)]
        self.assertEqual(missing, [], text)

    def test_every_letter_the_engine_read_is_in_the_page(self):
        text = self.doc[0].get_text()
        read = [t.strip() for _, t, _ in ocr._good(self.results)]
        self.assertTrue(read)
        for line in read:
            self.assertIn(line, text)

    def test_letters_the_built_in_fonts_lack_go_in_with_an_installed_font(self):
        self.assertTrue(self.embedded)
        self.assertGreaterEqual(self.lines, len(LINES))

    def test_saved_the_font_keeps_only_its_glyphs_and_the_text_stays(self):
        whole = len(self.doc.tobytes(garbage=3, deflate=True))
        d = pymupdf.open("pdf", self.doc.tobytes())
        d.subset_fonts()                # (what Save does when a font was added)
        data = d.tobytes(garbage=3, deflate=True)
        # (a whole broad font is 300 KB and more packed; its glyphs for a few words, a few KB)
        self.assertLess(len(data), whole - 100_000)
        again = pymupdf.open("pdf", data)
        for word in ("Łódź", "tükörfúrógép", "Muñoz", "中文测试"):
            self.assertTrue(again[0].search_for(word), word)


class Layer(unittest.TestCase):
    """add_text_layer's font choice on its own (no engine)."""

    def written(self, text):
        d = pymupdf.open()
        page = d.new_page()

        class Rendering:
            def to_display(self, x, y):
                return pymupdf.Point(x, y)
        box = [(50, 80), (400, 80), (400, 100), (50, 100)]
        embedded = []
        self.assertEqual(ocr.add_text_layer(page, [(box, text, 0.99)], Rendering(), embedded), 1)
        return page.get_text().strip(), embedded

    def test_western_and_chinese_need_no_font_of_their_own(self):
        for text in ("Größe garçon Muñoz", "中文测试", "カタカナ", "Gdańsk"):
            got, embedded = self.written(text)
            self.assertEqual(got, text)
            self.assertEqual(embedded, [], text)

    def test_polish_czech_hungarian_turkish_keep_every_letter(self):
        for text in ("Łódź będzie", "Příliš kůň", "Árvíztűrő", "ağaç şehir"):
            got, embedded = self.written(text)
            self.assertEqual(got, text)
            self.assertTrue(embedded, text)


if __name__ == "__main__":
    unittest.main()
