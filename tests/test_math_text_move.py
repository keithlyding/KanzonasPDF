"""Edit objects moves the page's own text where it's written, in its own fonts (MrWorldAr,
#217): a book's math, set in fonts of its own, came out garbled when its text was taken out
and written again in a font found for it. And an equation's pieces aren't joined to the
paragraph under it (lines join a paragraph only when lined up with the line above).

A small made-up page stands in for the book: Times for the words, Symbol for the Greek.

    QT_QPA_PLATFORM=offscreen python -m unittest tests.test_math_text_move
"""
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import pymupdf  # noqa: E402
from PySide6.QtWidgets import QApplication  # noqa: E402

APP = QApplication.instance() or QApplication([])

from kanzonas import page_objects, text_edit, text_shift  # noqa: E402
from kanzonas.document_view import DocumentView  # noqa: E402

# (PDF space: y up; the page is A4, 595 x 842: y 642 is 200 down from the top)
CONTENT = b"""
BT /tiro 12 Tf 72 700 Td (Text above the equation runs along here.) Tj ET
BT /tiit 12 Tf 120 650 Td (F) Tj /tiro 12 Tf 10 0 Td (=) Tj ET
BT /tiro 12 Tf 160 660 Td (1) Tj ET
0.5 w 150 655 m 180 655 l S
BT /tiro 12 Tf 152 642 Td (4) Tj /symb 12 Tf 6 0 Td (pe) Tj ET
BT /tiro 12 Tf 300 650 Td [(\\(1\\))] TJ ET
BT /tiro 12 Tf 14 TL 72 620 Td (We have written the law in this way so that) Tj T*
(the last factor gives a unit vector.) Tj ET
"""


def chars(page):
    """[(character, font, x, y)] of the page's text, rounded to 0.1 point."""
    out = []
    for b in page.get_text("rawdict")["blocks"]:
        for ln in b.get("lines", ()):
            for s in ln["spans"]:
                for c in s["chars"]:
                    if c["c"].strip():
                        out.append((c["c"], s["font"], round(c["origin"][0], 1),
                                    round(c["origin"][1], 1)))
    return sorted(out)


def lines_with(page, text):
    return [ln for _r, ln in text_edit.text_lines(page) if text in text_edit.line_text(ln)]


class Base(unittest.TestCase):
    def make_doc(self):
        d = pymupdf.open()
        p = d.new_page()
        for name in ("tiro", "tiit", "symb"):
            p.insert_font(fontname=name)
        page_objects._set_contents(p, CONTENT)
        return d

    def make_view(self):
        d = self.make_doc()
        path = os.path.join(tempfile.mkdtemp(), "math.pdf")
        d.save(path)
        d.close()
        v = DocumentView(path)
        self.addCleanup(v.close_doc)
        return v


class ShiftLines(Base):
    def test_greek_moves_in_its_own_font(self):
        d = self.make_doc()
        p = d[0]
        before = chars(p)
        mine = lines_with(p, "4")
        self.assertTrue(mine)
        moved = {c for c in before if abs(c[3] - 200) < 0.5}       # "4" and Symbol's "pe"
        self.assertEqual(len(moved), 3)
        self.assertTrue(text_shift.shift_lines(p, mine, (5, -3)))
        after = chars(p)
        want = sorted([c for c in before if c not in moved] +
                      [(ch, f, round(x + 5, 1), round(y - 3, 1)) for ch, f, x, y in moved])
        self.assertEqual(len(after), len(want))
        for a, w in zip(after, want):
            self.assertEqual(a[:2], w[:2])
            self.assertAlmostEqual(a[2], w[2], delta=0.15)
            self.assertAlmostEqual(a[3], w[3], delta=0.15)
        self.assertEqual(sorted(c[1] for c in after if abs(c[3] - 197) < 0.5),
                         ["Symbol", "Symbol", "Times-Roman"])

    def test_second_line_of_a_t_star_pair_alone(self):
        d = self.make_doc()
        p = d[0]
        first = [c for c in chars(p) if abs(c[3] - 222) < 0.5]
        mine = lines_with(p, "the last factor")
        self.assertTrue(text_shift.shift_lines(p, mine, (0, 20)))
        # the line before it, written in the same BT, stays where it was
        self.assertEqual([c for c in chars(p) if abs(c[3] - 222) < 0.5], first)
        self.assertTrue(lines_with(p, "the last factor"))
        y = text_edit.text_lines(p)
        line = next(ln for _r, ln in y if "the last factor" in text_edit.line_text(ln))
        self.assertAlmostEqual(line["spans"][0]["origin"][1], 842 - 606 + 20, delta=0.2)

    def test_text_written_with_no_spaces_between(self):
        d = pymupdf.open()
        p = d.new_page()
        p.insert_font(fontname="tiro")
        page_objects._set_contents(
            p, b"BT/tiro 12 Tf 72 500 TD(Tight)Tj 0 -20 TD[(Pack)-250(ed)]TJ ET")
        before = chars(p)
        self.assertTrue(text_shift.shift_lines(p, lines_with(p, "Pack"), (-10, 4)))
        after = chars(p)
        self.assertEqual([c for c in after if c[3] < 345], [c for c in before if c[3] < 345])
        self.assertEqual(sorted((c[0], round(c[2] - 10, 1), round(c[3] + 4, 1))
                                for c in before if c[3] > 345),
                         sorted((c[0], c[2], c[3]) for c in after if c[3] > 345))

    def test_turned_page_is_left_to_the_rewrite(self):
        d = self.make_doc()
        p = d[0]
        p.set_rotation(90)
        self.assertFalse(text_shift.shift_lines(p, lines_with(p, "4"), (5, 0)))

    def test_underlined_line_is_left_to_the_rewrite(self):
        d = pymupdf.open()
        p = d.new_page()
        p.insert_text((72, 100), "Underlined words", fontsize=12)
        # (an underline runs from the first letter to the last)
        p.draw_line((72, 102), (72 + pymupdf.get_text_length("Underlined words", fontsize=12),
                                102), width=0.8)
        before = page_objects._contents(p)
        self.assertFalse(text_shift.shift_lines(p, lines_with(p, "Underlined"), (0, 30)))
        self.assertEqual(page_objects._contents(p), before)


class EditObjects(Base):
    def test_equation_is_not_joined_to_the_paragraph(self):
        v = self.make_view()
        items = v.text_objects(0)
        para = [it for it in items
                if any("We have" in text_edit.line_text(ln) for _r, ln in it["lines"])]
        self.assertEqual(len(para), 1)
        got = [text_edit.line_text(ln) for _r, ln in para[0]["lines"]]
        self.assertEqual(len(got), 2)                       # its own two lines, nothing else
        self.assertIn("the last factor", got[1])

    def test_move_keeps_fonts_and_undo_gives_it_back(self):
        v = self.make_view()
        p = v.doc[0]
        fonts = sorted(f[3] for f in p.get_fonts())
        before = chars(p)
        content = page_objects._contents(p)
        v.set_tool("editobjects")
        sel = v.cad_objects(0, page_objects.Box(pymupdf.Rect(110, 165, 200, 210)))
        self.assertTrue(any(it["kind"] == "text" for it in sel))
        self.assertTrue(any(it["kind"] == "shape" for it in sel))     # the fraction bar
        v.select_objects(0, sel)
        r = v.selected_objects_rect()
        self.assertTrue(v.move_objects(r + (40, 10, 40, 10)))
        p = v.doc[0]
        self.assertEqual(sorted(f[3] for f in p.get_fonts()), fonts)   # no font written in
        after = chars(p)
        self.assertEqual(sorted(c[:2] for c in after), sorted(c[:2] for c in before))
        for c in before:
            if 110 <= c[2] <= 200 and 165 <= c[3] <= 210:
                self.assertIn(c[:2] + (round(c[2] + 40, 1), round(c[3] + 10, 1)), after)
            else:
                self.assertIn(c, after)
        v.undo()
        self.assertEqual(page_objects._contents(v.doc[0]), content)
        self.assertEqual(chars(v.doc[0]), before)


if __name__ == "__main__":
    unittest.main()
