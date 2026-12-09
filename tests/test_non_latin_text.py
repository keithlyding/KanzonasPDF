"""Text in any script where the app writes text into a PDF (found checking the places that
wrote with the built-in Helvetica after issue #179, 9 Dec 2026):
- text boxes, callouts and signature placeholders with Chinese show every character (MuPDF
  left out the characters used only in simplified Chinese: 在此签名 came out as 在此名);
- Compare's report (its summary page and the lines on its pages) writes Chinese, Arabic,
  Greek... (Helvetica wrote dots or question marks);
- Recognize text (OCR) puts the Chinese it reads into the text layer, so Find finds it
  (it went in as dots);
- Arabic and Persian written through MuPDF's HTML layout (headers, footers, watermarks,
  Compare), and text boxes and callouts flattened or captured, copy and search as typed
  (MuPDF's letter shapes came back as other characters).

    QT_QPA_PLATFORM=offscreen python -m unittest tests.test_non_latin_text
"""
import os
import shutil
import sys
import tempfile
import unicodedata
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import pymupdf  # noqa: E402
from PySide6.QtWidgets import QApplication  # noqa: E402

APP = QApplication.instance() or QApplication([])

from kanzonas import annotations, capture, compare, ocr, page_tools  # noqa: E402
from kanzonas.document_view import DocumentView  # noqa: E402

CHINESE = "在此签名 页面"           # 签 and 页 are used only in simplified Chinese
ARABIC = "مرحبا بالعالم"
PERSIAN = "سلام دنیا"
GREEK = "Καλημέρα κόσμε"


def plain(text):
    return unicodedata.normalize("NFKC", text).replace(" ", "").replace("\n", "")


def shown(doc):
    """The text of page 0 as drawn, markups included (baked into a copy)."""
    copy = pymupdf.open("pdf", doc.tobytes())
    copy.bake()
    return copy[0].get_text()


def markup(kind, text, doc=None):
    d = doc or pymupdf.open()
    page = d[0] if doc else d.new_page()
    model = {"kind": kind, "rect": pymupdf.Rect(220, 100, 520, 160),
             "points": [pymupdf.Point(60, 120)], "props": {"fontsize": 14}, "text": text}
    if kind == "placeholder":
        model["props"]["for"] = "signature"
    annotations.write(page, model)
    return d


class ChineseMarkups(unittest.TestCase):
    def test_text_boxes_and_callouts_show_every_character(self):
        for kind in ("textbox", "callout"):
            for text in (CHINESE, "込峠 签页 繁體 한국 ありがとう"):
                with self.subTest(kind=kind, text=text):
                    self.assertEqual(plain(shown(markup(kind, text))), plain(text))

    def test_a_signature_placeholder_in_chinese(self):
        with mock.patch.dict(annotations.PLACEHOLDER_TEXT, {"signature": "在此签名"}):
            self.assertEqual(plain(shown(markup("placeholder", ""))), "在此签名")

    def test_only_chinese_text_is_tagged_and_a_documents_own_language_is_kept(self):
        d = markup("textbox", CHINESE)
        annot = next(d[0].annots())
        self.assertEqual(d.xref_get_key(annot.xref, "Lang"), ("string", "zh-CN"))
        for text in ("Plain text", ARABIC, GREEK):
            d = markup("textbox", text)
            annot = next(d[0].annots())
            self.assertEqual(d.xref_get_key(annot.xref, "Lang")[0], "null")
        ja = pymupdf.open()
        ja.new_page()
        ja.xref_set_key(ja.pdf_catalog(), "Lang", "(ja-JP)")
        self.assertIsNone(annotations.han_lang(ja, CHINESE))
        self.assertEqual(annotations.han_lang(pymupdf.open(), CHINESE), "zh-CN")


class CompareReport(unittest.TestCase):
    def test_the_summary_writes_any_script(self):
        for text in (CHINESE, ARABIC, PERSIAN, GREEK):
            with self.subTest(text=text):
                out = pymupdf.open()
                compare._summary_pages(out, ["Page 1: " + text, "", "Page 2: plain"])
                got = out[0].get_text()
                self.assertIn(plain(text), plain(got))
                self.assertIn("Page2:plain", plain(got))
                self.assertIn("Compare", got)

    def test_a_long_summary_still_runs_over_pages(self):
        out = pymupdf.open()
        lines = ["%d %s" % (k, CHINESE) for k in range(200)]
        compare._summary_pages(out, lines)
        self.assertGreater(out.page_count, 1)
        text = "".join(p.get_text() for p in out)
        self.assertIn(plain("199 " + CHINESE), plain(text))

    def test_page_lines_in_any_script_upright_on_turned_pages(self):
        for rotation in (0, 90):
            with self.subTest(rotation=rotation):
                d = pymupdf.open()
                page = d.new_page()
                page.set_rotation(rotation)
                compare._legend(page, ["Compare: " + CHINESE + " / " + PERSIAN])
                got = page.get_text()
                self.assertIn(plain(CHINESE), plain(got))
                self.assertIn(plain(PERSIAN), plain(got))
                # within the top strip of the page as shown, and upright
                for b in page.get_text("dict")["blocks"]:
                    box = pymupdf.Rect(b["bbox"]) * page.rotation_matrix
                    self.assertLess(box.y1, 40)
                    for ln in b["lines"]:
                        self.assertAlmostEqual(ln["dir"][0], 1.0 if rotation == 0 else 0.0,
                                               places=3)

    def test_western_lines_keep_helvetica(self):
        d = pymupdf.open()
        page = d.new_page()
        compare._legend(page, ["Compare | red = only in OLD"])
        self.assertEqual({f[3] for f in page.get_fonts()}, {"Helvetica"})


class OcrTextLayer(unittest.TestCase):
    def layer(self, text):
        d = pymupdf.open()
        page = d.new_page()
        rendering = ocr.Rendering(page, dpi=72)
        box = [(100, 100), (300, 100), (300, 130), (100, 130)]
        self.assertEqual(ocr.add_text_layer(page, [(box, text, 0.99)], rendering), 1)
        return pymupdf.open("pdf", d.tobytes())[0]

    def test_chinese_read_by_ocr_can_be_found(self):
        page = self.layer(CHINESE)
        self.assertEqual(plain(page.get_text()), plain(CHINESE))
        self.assertTrue(page.search_for("签名"))
        # (never shown: the built-in font is named, not embedded)
        self.assertEqual([f[1] for f in page.get_fonts()], ["n/a"])

    def test_western_text_stays_helvetica(self):
        page = self.layer("Hello 2026")
        self.assertEqual(page.get_text().strip(), "Hello 2026")
        self.assertEqual({f[3] for f in page.get_fonts()}, {"Helvetica"})

    def test_the_text_fills_its_box(self):
        page = self.layer(CHINESE)
        words = page.get_text("words")
        x0, x1 = min(w[0] for w in words), max(w[2] for w in words)
        self.assertAlmostEqual(x0, 100, delta=3)
        self.assertAlmostEqual(x1, 300, delta=3)


class CopyAndFind(unittest.TestCase):
    def test_arabic_and_persian_headers_copy_and_search_as_typed(self):
        for text in (ARABIC, PERSIAN):
            with self.subTest(text=text):
                d = pymupdf.open()
                d.new_page()
                page_tools.add_header_footer(d, {"pages": [0], "size": 12, "color": "#000000",
                                                 "margin": 24,
                                                 "texts": {("header", "center"): text}},
                                             "x.pdf")
                page = pymupdf.open("pdf", d.tobytes())[0]
                self.assertEqual(page.get_text().strip(), text)
                for word in text.split():
                    self.assertTrue(page.search_for(word), word)

    def test_an_arabic_watermark_reads_as_typed_and_still_comes_off(self):
        d = pymupdf.open()
        d.new_page().insert_text((72, 72), "Body text")
        page_tools.add_watermark(d, {"text": PERSIAN, "size": 40, "color": "#ff0000",
                                     "opacity": 0.3, "angle": 45, "pages": [0],
                                     "behind": False})
        d = pymupdf.open("pdf", d.tobytes())
        self.assertIn(PERSIAN, d[0].get_text())
        self.assertTrue(d[0].search_for("دنیا"))
        self.assertEqual(page_tools.remove_watermarks(d, [0]), 1)
        self.assertEqual(d[0].get_text().strip(), "Body text")


class FlattenedTextBoxes(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.dir, True)

    def view(self, kind, text):
        d = pymupdf.open()
        d.new_page()
        d.new_page()
        markup(kind, text, d)
        path = os.path.join(self.dir, "boxes.pdf")
        d.save(path)
        d.close()
        v = DocumentView(path)
        self.addCleanup(v.close)
        return v

    def test_flattened_arabic_and_persian_copy_and_search_as_typed(self):
        for pages in (None, [0]):
            for kind, text in (("textbox", PERSIAN), ("callout", ARABIC)):
                with self.subTest(kind=kind, pages=pages):
                    v = self.view(kind, text)
                    v.flatten(pages)
                    page = v.doc[0]
                    self.assertFalse(list(page.annots()))
                    self.assertEqual(page.get_text().strip(), text)
                    for word in text.split():
                        self.assertTrue(page.search_for(word), word)

    def test_a_captured_text_box_pastes_as_text(self):
        v = self.view("textbox", PERSIAN)
        data, _box = capture.snapshot(v.doc[0], pymupdf.Rect(200, 80, 540, 180))
        self.assertIn(PERSIAN, pymupdf.open("pdf", data)[0].get_text())

    def test_a_western_text_box_is_left_as_it_is(self):
        d = markup("textbox", "Plain text, café")
        a = d[0].first_annot
        ap = int(d.xref_get_key(a.xref, "AP/N")[1].split()[0])
        before = d.xref_stream(ap)
        annotations.text_for_flatten(d)
        self.assertEqual(d.xref_stream(ap), before)

    def test_a_drawing_with_actualtext_already_gets_no_second_one(self):
        d = markup("textbox", PERSIAN)
        annotations.text_for_flatten(d)
        annotations.text_for_flatten(d)
        a = d[0].first_annot
        ap = int(d.xref_get_key(a.xref, "AP/N")[1].split()[0])
        self.assertEqual(d.xref_stream(ap).count(b"ActualText"), 1)


if __name__ == "__main__":
    unittest.main()
