"""Export to Word of pages made by a program (the owner, 12 Dec 2026, a valve's manual made
with InDesign): the installation drawing was left out, its circled numbers came out as the
letters a to h, the symbols as boxes, and the technical data table, its rows told apart only
by shading, as loose text out of line. Made-up pages here (kanzonas/word_native.py)."""
import io
import os
import tempfile
import unittest

import pymupdf

from kanzonas import export, word_native


def sign_font():
    """A made-up font of signs, as a manual's are: family "TestPi", its letter a drawn as a
    circle with a bar in it (a circled 1), its other codes as nothing."""
    from fontTools.fontBuilder import FontBuilder
    from fontTools.pens.ttGlyphPen import TTGlyphPen
    fb = FontBuilder(1000, isTTF=True)
    fb.setupGlyphOrder([".notdef", "space", "a"])
    fb.setupCharacterMap({0x20: "space", 0x61: "a"})
    import math
    pen = TTGlyphPen(None)
    for rad, turn in ((350, -1), (280, 1)):          # a ring: outside clockwise, inside not
        pts = [(400 + round(rad * math.cos(turn * i * math.pi / 12)),
                350 + round(rad * math.sin(turn * i * math.pi / 12))) for i in range(24)]
        pen.moveTo(pts[0])
        for pt in pts[1:]:
            pen.lineTo(pt)
        pen.closePath()
    pen.moveTo((370, 160))                           # the 1 in it
    pen.lineTo((370, 540))
    pen.lineTo((430, 540))
    pen.lineTo((430, 160))
    pen.closePath()
    circled = pen.glyph()
    empty = TTGlyphPen(None).glyph()
    fb.setupGlyf({".notdef": empty, "space": empty, "a": circled})
    fb.setupHorizontalMetrics({".notdef": (500, 0), "space": (300, 0), "a": (800, 50)})
    fb.setupHorizontalHeader(ascent=800, descent=-200)
    fb.setupNameTable({"familyName": "TestPi", "styleName": "Regular",
                       "psName": "TestPi-One"})
    fb.setupOS2(sTypoAscender=800, usWinAscent=800, usWinDescent=200)
    fb.setupPost()
    out = io.BytesIO()
    fb.save(out)
    return out.getvalue()


def manual_page(doc):
    """A made-up page of a manual: a drawing of a part (curves and slanted lines) with its
    labels on it, steps numbered with circled numbers from a font of signs, and a table of
    technical data whose every other row is shaded gray, without a line in it, notes beside
    it."""
    p = doc.new_page()
    # the drawing, 120 x 120 at (60, 80), labelled
    for i in range(6):
        p.draw_circle((120, 140), 10 + 8 * i, color=(0, 0, 0), width=0.6)
    for i in range(5):
        p.draw_line((60 + 20 * i, 80), (80 + 20 * i, 200), color=(0, 0, 0), width=0.6)
    p.insert_text((150, 100), "B7", fontsize=7, fontname="helv")
    p.insert_text((70, 190), "C9", fontsize=7, fontname="helv")
    p.insert_text((260, 100), "The part as it comes from the factory, ready to fit.",
                  fontsize=10, fontname="helv")
    # a step, numbered by a sign
    p.insert_font(fontname="pi", fontbuffer=sign_font())
    p.insert_text((260, 140), "a", fontsize=10, fontname="pi")
    p.insert_text((276, 140), "Fit the part to the valve.", fontsize=10, fontname="helv")
    # the table: label and value, rows 14 points high, the even ones shaded
    for r in range(9):
        top = 300 + 14 * r
        if r % 2 == 0:
            p.draw_rect(pymupdf.Rect(60, top, 250, top + 14), color=None, fill=(0.85, 0.85, 0.85))
            p.draw_rect(pymupdf.Rect(250, top, 420, top + 14), color=None,
                        fill=(0.85, 0.85, 0.85))
        p.insert_text((64, top + 10), "Setting %d" % (r + 1), fontsize=9, fontname="helv")
        p.insert_text((254, top + 10), "%d bar" % (10 * (r + 1)), fontsize=9, fontname="helv")
    # notes in a column beside the table, not level with its rows (with them pdf2docx made
    # one borderless grid of the table and the notes, the table's text out of line)
    for k, y in enumerate((296, 331, 359, 402)):
        p.insert_textbox(pymupdf.Rect(440, y, 560, y + 30),
                         "Note %d: keep the valve clean and dry." % (k + 1), fontsize=8,
                         fontname="helv")
    return p


def word_of(doc):
    """The Word file Export to Word makes of doc: (python-docx Document, path)."""
    from docx import Document
    fd, out = tempfile.mkstemp(suffix=".docx")
    os.close(fd)
    export.to_word(doc.tobytes(), out)
    return Document(out), out


def all_text(d):
    from docx.oxml.ns import qn
    return ["".join(t.text or "" for t in p.iter(qn("w:t")))
            for p in d.element.body.iter(qn("w:p"))]


class WordNativeTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.doc = pymupdf.open()
        manual_page(cls.doc)
        cls.word, cls.path = word_of(cls.doc)

    @classmethod
    def tearDownClass(cls):
        os.remove(cls.path)

    def test_plain_page_is_left_alone(self):
        doc = pymupdf.open()
        doc.new_page().insert_text((72, 72), "Just a line of text.", fontsize=11)
        self.assertFalse(word_native.needed(doc[0]))
        self.assertEqual(export._readable(doc, [0], word=True)[0], None)

    def test_drawing_becomes_a_picture_with_its_labels(self):
        doc = pymupdf.open()
        manual_page(doc)
        page = doc[0]
        self.assertTrue(word_native.needed(page))
        word_native.prepare(page)
        words = {w[4] for w in page.get_text("words")}
        self.assertNotIn("B7", words)            # written on the picture
        self.assertNotIn("C9", words)
        self.assertIn("factory,", words)         # the text beside it stays text
        self.assertGreaterEqual(len(page.get_images()), 1)
        from pdf2docx.shape.Path import Path
        self.assertTrue(all(Path(raw).is_iso_oriented for raw in page.get_cdrawings()))
        text = " ".join(all_text(self.word))
        self.assertIn("ready to fit", text)
        self.assertNotIn("B7", text)
        self.assertTrue(self.word.inline_shapes or "graphic" in open(self.path, "rb").read(
            ).decode("latin-1"))

    def test_sign_becomes_a_picture(self):
        doc = pymupdf.open()
        manual_page(doc)
        page = doc[0]
        signs = word_native._sign_spans(page)
        self.assertEqual(len(signs), 1)
        self.assertLess(signs[0].x0, 276)
        word_native.prepare(page)
        self.assertEqual(word_native._sign_spans(page), [])
        self.assertIn("Fit the part to the valve.", page.get_text())
        text = all_text(self.word)
        step = [t for t in text if "Fit the part" in t]
        self.assertTrue(step)
        self.assertFalse(any(t.strip().startswith("a") for t in step), step)

    def test_shaded_rows_become_a_table(self):
        tables = word_native._shaded_tables(manual_page(pymupdf.open()))
        self.assertEqual(len(tables), 1)
        self.assertEqual(len(tables[0]), 5)
        from docx.oxml.ns import qn
        found = None
        for tbl in self.word.element.body.iter(qn("w:tbl")):
            rows = []
            for tr in tbl.findall(qn("w:tr")):
                rows.append(["".join(t.text or "" for t in tc.iter(qn("w:t"))).strip()
                             for tc in tr.findall(qn("w:tc"))])
            if any(r and r[0] == "Setting 1" for r in rows):
                found = rows
        self.assertIsNotNone(found, "the shaded rows didn't come out as a table")
        for r in range(9):
            self.assertIn(["Setting %d" % (r + 1), "%d bar" % (10 * (r + 1))], found)

    def test_text_in_a_drawn_frame_stays_text(self):
        # (a circle round a warning: one curved shape, its words its text, not labels)
        doc = pymupdf.open()
        p = doc.new_page()
        p.draw_circle((140, 100), 75, color=(0, 0, 0), width=0.8)
        p.insert_text((85, 104), "Caution: hot surface", fontsize=12, fontname="helv")
        self.assertTrue(word_native.needed(p))
        word_native.prepare(p)
        self.assertIn("Caution: hot surface", p.get_text())


if __name__ == "__main__":
    unittest.main()
