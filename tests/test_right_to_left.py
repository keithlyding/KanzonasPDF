"""Arabic, Persian and Hebrew in Edit text and Add text (1.19; issue #182, items 4 and 7).

Text written right to left was refused (1.9 to 1.18): a page's letters were written left to
right, unshaped, so it came out backwards with Arabic's letters unjoined. Now a row with such
letters is laid out by MuPDF (right_to_left.py): letters joined, words and numbers in the
order Unicode's bidirectional rules give, a right-to-left paragraph right-aligned, and the
letters read back, copied and found as typed.

    QT_QPA_PLATFORM=offscreen python -m unittest tests.test_right_to_left
"""
import os
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import pymupdf  # noqa: E402
from PySide6.QtWidgets import QApplication  # noqa: E402

APP = QApplication.instance() or QApplication([])

from kanzonas import added_text, right_to_left as rtl, text_edit, text_styles  # noqa: E402
from kanzonas.document_view import DocumentView  # noqa: E402

PERSIAN = "زبان فارسی، یکی از ۱۲۳ زبان‌های پرگویشور است."
ARABIC = "اللغة العربية هي أكثر اللغات"
MIXED = "سلام دنیا 123 abc"
HEBREW = "שלום עולם טוב"


def lines_of(page):
    return [(r, ln) for r, ln in text_edit.text_lines(page)]


def texts(page):
    return [text_edit.line_text(ln) for _r, ln in text_edit.text_lines(page)]


def open_view(doc, test):
    path = os.path.join(tempfile.mkdtemp(), "rtl.pdf")
    doc.save(path)
    v = DocumentView(path)
    v.resize(900, 1100)
    v.show()
    APP.processEvents()
    v.tool = "edittext"
    test.addCleanup(lambda: v.doc.is_closed or v.close_doc())
    return v


class Direction(unittest.TestCase):
    def test_a_paragraph_takes_its_direction_from_its_first_letter_that_has_one(self):
        self.assertTrue(rtl.rtl_paragraph("123 سلام abc"))
        self.assertFalse(rtl.rtl_paragraph("abc سلام"))
        self.assertTrue(rtl.rtl_paragraph(rtl.RLM + "abc سلام"))       # (said otherwise)
        self.assertFalse(rtl.rtl_paragraph(rtl.LRM + "سلام"))
        self.assertFalse(rtl.rtl_paragraph("123"))
        self.assertTrue(rtl.has_rtl("abc " + HEBREW))
        self.assertTrue(rtl.has_rtl("۱۲۳"))                 # (Persian digits: laid out too)
        self.assertFalse(rtl.has_rtl("abc 123 Καλημέρα"))

    def test_presentation_forms_read_as_the_letters_typed(self):
        self.assertEqual(rtl.plain_letters("ﺳﻠﺎﻡ"), "سلام")
        self.assertEqual(rtl.plain_letters("plain"), "plain")


class Writing(unittest.TestCase):
    """text_styles.write_lines (Add text's blocks, Edit text's styled writing)."""

    def write(self, page, text, origin=(100, 200), rotate=0, width=None, **style):
        keys = [text_styles.Style(font="Helvetica", size=14, **style)] * len(text)
        fonts, text, keys = text_styles.resolve_all(page, text, keys)
        fonts = text_styles.reinsert(page, fonts)
        return text_styles.write_lines(page, pymupdf.Point(origin), rotate,
                                       list(zip(text, keys)), fonts, 1.2 * 14, width)

    def test_persian_arabic_and_hebrew_read_back_and_are_found_as_typed(self):
        for text in (PERSIAN, ARABIC, MIXED, HEBREW):
            with self.subTest(text=text):
                d = pymupdf.open()
                p = d.new_page()
                self.write(p, text)
                self.assertEqual(texts(p), [text])
                for word in text.split():
                    if word.isascii() or "‌" in word:
                        continue
                    self.assertTrue(p.search_for(word), word)

    def test_a_right_to_left_line_starts_where_it_is_written_at_every_quarter_turn(self):
        for rot in (0, 90, 180, 270):
            with self.subTest(rotate=rot):
                d = pymupdf.open()
                p = d.new_page()
                rows = self.write(p, MIXED, origin=(300, 400), rotate=rot)
                (r, ln), = lines_of(p)
                self.assertEqual(text_edit.line_text(ln), MIXED)
                self.assertEqual(text_edit.line_rotation(ln), rot)
                start, length = text_edit.line_start(ln)
                self.assertAlmostEqual(start.x, 300, delta=1.0)
                self.assertAlmostEqual(start.y, 400, delta=1.0)
                self.assertAlmostEqual(length, rows[0][3], delta=1.5)

    def test_a_right_to_left_paragraph_is_right_aligned_to_its_width(self):
        d = pymupdf.open()
        p = d.new_page()
        rows = self.write(p, PERSIAN + "\n" + ARABIC + "\nEnglish stays left", width=300)
        got = lines_of(p)
        self.assertEqual(len(got), len(rows))
        self.assertEqual(" ".join(text_edit.line_text(ln) for _r, ln in got[:-1]),
                         PERSIAN + " " + ARABIC)
        for r, ln in got[:-1]:
            self.assertAlmostEqual(r.x1, 400, delta=1.5)
        r, ln = got[-1]
        self.assertEqual(text_edit.line_text(ln), "English stays left")
        self.assertAlmostEqual(r.x0, 100, delta=1.0)
        box = added_text.box_of((100, 200), 0, rows, 14)
        self.assertGreater(box.x1, 399)

    def test_words_keep_their_color_and_strikethrough(self):
        d = pymupdf.open()
        p = d.new_page()
        self.write(p, ARABIC, color=0xC00000, strike=True)
        (_r, ln), = lines_of(p)
        st = text_styles.read_line(p, ln)
        self.assertEqual(st.text, ARABIC)
        self.assertTrue(all(k.color == 0xC00000 for c, k in zip(st.text, st.keys)
                            if not c.isspace()))
        self.assertEqual([c for c, k in zip(st.text, st.keys) if not k.strike and not c.isspace()], [])

    def test_the_font_is_kept_once_however_many_rows_use_it(self):
        d = pymupdf.open()
        for _k in range(6):
            p = d.new_page()
            self.write(p, PERSIAN + "\n" + ARABIC)
        rtl.prune(d)
        names = {f[3] for p in d for f in p.get_fonts()}
        self.assertFalse(any(n.startswith("DejaVu") for n in names), names)
        # (one font file; a font's character map can differ between rows: a shape two
        # letters share reads as the one a row has)
        files = {ff for p in d for f in p.get_fonts() if "Naskh" in f[3]
                 for _fd, _k, ff in rtl._font_files(d, f[0])}
        self.assertEqual(len(files), 1)
        data = d.tobytes(garbage=3, deflate=True)
        self.assertLess(len(data), 400_000)


class Editing(unittest.TestCase):
    """Edit text on right-to-left lines: replaced in, moved, recolored, a paragraph rewritten."""

    def hebrew_page(self):
        d = pymupdf.open()
        p = d.new_page()
        p.insert_htmlbox(pymupdf.Rect(72, 80, 500, 120),
                         "<p dir='rtl' style='font-size:14px'>%s</p>" % HEBREW)
        p.insert_text((72, 200), "Plain words on a line", fontsize=12)
        return d

    def test_a_line_edited_keeps_its_right_end(self):
        d = self.hebrew_page()
        p = d[0]
        (r, ln), = [(r, ln) for r, ln in lines_of(p) if r.y1 < 150]
        new = HEBREW.replace("טוב", "רע")
        text_edit.replace_line(p, ln, new)
        (r2, ln2), = [(r, ln) for r, ln in lines_of(p) if r.y1 < 150]
        self.assertEqual(text_edit.line_text(ln2), new)
        self.assertAlmostEqual(r2.x1, r.x1, delta=1.5)
        self.assertAlmostEqual(ln2["spans"][0]["origin"][1], ln["spans"][0]["origin"][1],
                               delta=0.5)

    def test_an_english_line_takes_persian(self):
        d = self.hebrew_page()
        p = d[0]
        (r, en), = [(r, ln) for r, ln in lines_of(p) if r.y0 > 150]
        text_edit.replace_line(p, en, "Plain " + PERSIAN)
        (r2, ln2), = [(r, ln) for r, ln in lines_of(p) if r.y0 > 150]
        self.assertEqual(text_edit.line_text(ln2), "Plain " + PERSIAN)
        self.assertAlmostEqual(r2.x0, r.x0, delta=1.5)

    def test_lines_moved_and_recolored_read_as_before(self):
        d = self.hebrew_page()
        p = d[0]
        (r, ln), = [(r, ln) for r, ln in lines_of(p) if r.y1 < 150]
        text_edit.move_lines(p, [ln], pymupdf.Point(10, 30))
        (r2, ln2), = [(r, ln) for r, ln in lines_of(p) if r.y1 < 150]
        self.assertEqual(text_edit.line_text(ln2), HEBREW)
        self.assertAlmostEqual(r2.x1, r.x1 + 10, delta=1.5)
        text_edit.recolor_lines(p, [ln2], (0, 0, 1))
        (r3, ln3), = [(r, ln) for r, ln in lines_of(p) if r.y1 < 150]
        self.assertEqual(text_edit.line_text(ln3), HEBREW)
        self.assertEqual(ln3["spans"][0]["color"], 0x0000FF)
        self.assertAlmostEqual(r3.x1, r2.x1, delta=1.5)

    def test_a_paragraph_rewritten_in_persian(self):
        d = pymupdf.open()
        p = d.new_page()
        p.insert_htmlbox(pymupdf.Rect(72, 80, 400, 300),
                         "<p dir='rtl' style='font-size:12px'>%s</p>" % ((ARABIC + " ") * 4))
        lines = [ln for _r, ln in lines_of(p)]
        self.assertGreater(len(lines), 1)
        right = max(ln["bbox"][2] for ln in lines)
        text_edit.replace_paragraph(p, lines, PERSIAN + " " + PERSIAN)
        got = lines_of(p)
        self.assertEqual(" ".join(text_edit.line_text(ln) for _r, ln in got),
                         PERSIAN + " " + PERSIAN)
        for r, _ln in got:
            self.assertAlmostEqual(r.x1, right, delta=2.0)

    def test_add_text_writes_persian(self):
        d = pymupdf.open()
        p = d.new_page()
        text_edit.add_text(p, (100, 300), PERSIAN, size=16)
        self.assertEqual(texts(p), [PERSIAN])
        self.assertTrue(p.search_for("پرگویشور"))


class InTheApp(unittest.TestCase):
    def test_edit_text_opens_on_a_right_to_left_line_and_writes_it(self):
        d = pymupdf.open()
        p = d.new_page()
        p.insert_htmlbox(pymupdf.Rect(72, 80, 500, 120),
                         "<p dir='rtl' style='font-size:14px'>%s</p>" % HEBREW)
        v = open_view(d, self)
        (_r, ln), = lines_of(v.doc[0])
        pt = pymupdf.Point(ln["bbox"][0] + 5, (ln["bbox"][1] + ln["bbox"][3]) / 2)
        with mock.patch("kanzonas.document_view.QMessageBox") as box:
            v.edit_text_at(0, pt)
            self.assertFalse(box.information.called)
            self.assertIsNotNone(v._inline)
            v.move_text_line(0, pt, (10, 20))
            self.assertFalse(box.warning.called)
        v.commit_pending()
        self.assertEqual(texts(v.doc[0]), [HEBREW])
        v.undo()
        self.assertEqual(texts(v.doc[0]), [HEBREW])

    def test_replace_text_in_hebrew(self):
        d = pymupdf.open()
        p = d.new_page()
        p.insert_htmlbox(pymupdf.Rect(72, 80, 500, 120),
                         "<p dir='rtl' style='font-size:14px'>%s</p>" % HEBREW)
        v = open_view(d, self)
        with mock.patch("kanzonas.document_view.QMessageBox"):
            v.replace_text("טוב", "רע")
        self.assertEqual(texts(v.doc[0]), [HEBREW.replace("טוב", "רע")])


if __name__ == "__main__":
    unittest.main()
