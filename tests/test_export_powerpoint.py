"""Export to PowerPoint: each page's text as PowerPoint text boxes (each line one, in its
font, size, color, bold and italic, where it is on the page) over a picture of the rest of the
page, the page's text in the speaker notes; scanned pages with recognized text rebuilt first,
as for Word.

    QT_QPA_PLATFORM=offscreen python -m unittest tests.test_export_powerpoint
"""
import io
import os
import tempfile
import unittest

import numpy as np
import pymupdf

from kanzonas import export
from tests.test_export_word_scans import scanned

EMU = 12700


def page():
    """A page as printed: a heading, a paragraph of three lines, a bold label and its value
    set apart, an italic line, a filled box with a word in it, and a line turned on its side."""
    doc = pymupdf.open()
    p = doc.new_page()
    p.insert_text((72, 80), "Quarterly Report", fontname="hebo", fontsize=20,
                  color=(0.1, 0.2, 0.6))
    for k, t in enumerate(("The first paragraph of the report runs over three lines of text,",
                           "each one starting at the same place on the left, evenly spaced,",
                           "the way a paragraph is set in a word processor.")):
        p.insert_text((72, 120 + 14 * k), t, fontname="tiro", fontsize=11)
    p.insert_text((72, 190), "Total:", fontname="hebo", fontsize=11)
    p.insert_text((110, 190), "$5,350.00", fontname="helv", fontsize=11)
    p.insert_text((72, 220), "An italic remark.", fontname="tiit", fontsize=11)
    p.draw_rect((72, 240, 300, 320), color=(0, 0, 0), fill=(0.9, 0.9, 0.5), width=1)
    p.insert_text((80, 260), "Inside a box", fontname="helv", fontsize=10)
    p.insert_text((400, 500), "Turned text", fontname="helv", fontsize=12, rotate=90)
    p.insert_text((72, 600), "Hidden words", fontname="helv", fontsize=12, render_mode=3)
    return doc


def export_of(doc, **kw):
    from pptx import Presentation
    out = os.path.join(tempfile.mkdtemp(), "out.pptx")
    try:
        got = export.to_powerpoint(doc.tobytes(), out, **kw)
        prs = Presentation(out)
    finally:
        os.remove(out)
        os.rmdir(os.path.dirname(out))
    return got, prs


def boxes(slide):
    return [s for s in slide.shapes if s.has_text_frame]


def runs(box):
    return [r for p in box.text_frame.paragraphs for r in p.runs]


class PrintedPage(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.got, cls.prs = export_of(page())
        cls.slide = cls.prs.slides[0]
        cls.boxes = boxes(cls.slide)
        cls.text = {b.text_frame.text: b for b in cls.boxes}

    def test_result(self):
        self.assertEqual(self.got, {"rebuilt": [], "unread": []})
        self.assertEqual((self.prs.slide_width, self.prs.slide_height), (595 * EMU, 842 * EMU))

    def test_the_text_is_text_boxes(self):
        for t in ("Quarterly Report", "An italic remark.", "Inside a box"):
            self.assertIn(t, self.text)

    def test_each_line_a_box_where_it_is(self):
        lines = [b for b in self.boxes if b.text_frame.text.startswith(
            ("The first paragraph", "each one starting", "the way a paragraph"))]
        self.assertEqual(len(lines), 3)
        lines.sort(key=lambda b: b.top)
        for a, b in zip(lines, lines[1:]):
            self.assertEqual(a.left, b.left)
            self.assertAlmostEqual((b.top - a.top) / 12700, 14, delta=0.05)
        for b in lines:
            self.assertEqual(len(b.text_frame.paragraphs), 1)

    def test_font_size_color_bold_italic(self):
        head = runs(self.text["Quarterly Report"])[0]
        self.assertEqual((head.font.name, head.font.size.pt, head.font.bold, head.font.italic),
                         ("Arial", 20.0, True, False))
        self.assertEqual(str(head.font.color.rgb), "1A3399")
        remark = runs(self.text["An italic remark."])[0]
        self.assertEqual((remark.font.name, remark.font.italic), ("Times New Roman", True))

    def test_where_it_is(self):
        head = self.text["Quarterly Report"]
        self.assertAlmostEqual(head.left / EMU, 72, delta=0.5)
        # (its top where the font's letters reach over the baseline at 80)
        self.assertAlmostEqual(head.top / EMU, 80 - 0.905 * 20, delta=0.5)

    def test_a_value_set_apart_stays_apart(self):
        total = [b for b in self.boxes if b.text_frame.text.startswith("Total:")][0]
        label, value = runs(total)
        self.assertTrue(label.font.bold)
        self.assertFalse(value.font.bold)
        self.assertRegex(value.text, r"^ {3,5}\$5,350\.00$")

    def test_turned_and_hidden_text_are_no_boxes(self):
        everything = " ".join(self.text)
        self.assertNotIn("Turned", everything)
        self.assertNotIn("Hidden", everything)

    def test_the_picture_without_the_boxes_text(self):
        pics = [s for s in self.slide.shapes if s.shape_type == 13]
        self.assertEqual(len(pics), 1)
        im = pymupdf.Pixmap(io.BytesIO(pics[0].image.blob).getvalue())
        s = im.width / 595

        def dark(x0, y0, x1, y1):
            a = np.frombuffer(im.samples, np.uint8).reshape(im.height, im.width, im.n)
            return (a[int(y0 * s):int(y1 * s), int(x0 * s):int(x1 * s), :3].max(axis=2)
                    < 100).mean()
        self.assertLess(dark(72, 60, 250, 85), 0.001)            # (the heading: gone)
        self.assertLess(dark(80, 250, 140, 262), 0.001)          # (in the box: gone)
        self.assertGreater(dark(395, 430, 405, 500), 0.02)       # (turned text: there)
        self.assertGreater(dark(70, 245, 74, 315), 0.1)          # (the box's 1 pt border in a 4 pt strip: there)

    def test_the_notes_have_the_text(self):
        notes = self.slide.notes_slide.notes_text_frame.text
        self.assertIn("Quarterly Report", notes)
        self.assertIn("Turned text", notes)


class ScannedPage(unittest.TestCase):
    def test_its_recognized_text_is_text_boxes(self):
        got, prs = export_of(scanned())
        self.assertEqual(got, {"rebuilt": [1], "unread": []})
        text = " ".join(b.text_frame.text for b in boxes(prs.slides[0]))
        for t in ("Acme Pump Service", "INVOICE 2026-117", "Pump inspection", "$1350.00",
                  "Authorized signature"):
            self.assertIn(t, text)

    def test_without_recognized_text_a_picture(self):
        got, prs = export_of(scanned(with_text=False))
        self.assertEqual(got, {"rebuilt": [], "unread": [1]})
        self.assertEqual(boxes(prs.slides[0]), [])


class OtherPages(unittest.TestCase):
    def test_a_sheet_bigger_than_a_slide_is_made_smaller(self):
        doc = pymupdf.open()
        p = doc.new_page(width=72 * 72, height=36 * 72)          # (72 by 36 inches)
        p.insert_text((720, 720), "Sheet title", fontname="helv", fontsize=40)
        _got, prs = export_of(doc)
        self.assertEqual(prs.slide_width, export._PPT_MOST)
        k = export._PPT_MOST / (72 * 72 * EMU)
        box = boxes(prs.slides[0])[0]
        self.assertAlmostEqual(box.left / EMU, 720 * k, delta=1)
        self.assertAlmostEqual(runs(box)[0].font.size.pt, round(40 * k, 1), delta=0.05)

    def test_a_turned_page_as_shown(self):
        doc = page()
        doc[0].set_rotation(90)
        _got, prs = export_of(doc)
        self.assertEqual((prs.slide_width, prs.slide_height), (842 * EMU, 595 * EMU))
        # (as it's shown: the line turned on its side runs across, the rest runs down)
        self.assertEqual([b.text_frame.text for b in boxes(prs.slides[0])], ["Turned text"])

    def test_only_the_pages_asked_for(self):
        doc = page()
        doc.new_page().insert_text((72, 72), "Second page", fontname="helv", fontsize=12)
        _got, prs = export_of(doc, pages=[1])
        self.assertEqual(len(prs.slides), 1)
        self.assertEqual([b.text_frame.text for b in boxes(prs.slides[0])], ["Second page"])

    def test_font_names(self):
        self.assertEqual(export._ppt_font("ABCDEF+ArialMT"), "Arial")
        self.assertEqual(export._ppt_font("Arial-BoldMT"), "Arial")
        self.assertEqual(export._ppt_font("Times-Roman"), "Times New Roman")
        self.assertEqual(export._ppt_font("TimesNewRomanPS-BoldItalicMT"), "Times New Roman")
        self.assertEqual(export._ppt_font("Helvetica-Oblique"), "Arial")
        self.assertEqual(export._ppt_font("Calibri,Bold"), "Calibri")
        self.assertEqual(export._ppt_font("Georgia"), "Georgia")


if __name__ == "__main__":
    unittest.main()
