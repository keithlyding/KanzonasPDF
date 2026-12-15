"""A text box's or callout's line spacing (Properties > Line spacing; MrWorldAr, #179):
1 is single, as a text box always was (written the plain way, as before); 2 puts the lines
twice as far apart, and a box that follows its text grows with it. Kept in the file and
read back.

    QT_QPA_PLATFORM=offscreen python -m unittest tests.test_text_box_line_spacing
"""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import pymupdf  # noqa: E402
from PySide6.QtWidgets import QApplication  # noqa: E402

APP = QApplication.instance() or QApplication([])

from kanzonas import annotations as A  # noqa: E402

R = pymupdf.Rect
TEXT = "line one\nline two\nline three"


def model(kind, spacing):
    props = dict(A.tool_props(kind))
    props["fontsize"] = 12
    props["line_height"] = spacing
    m = {"kind": kind, "rect": R(100, 100, 300, 300), "text": TEXT, "props": props}
    if kind == "callout":
        m["points"] = [pymupdf.Point(60, 400)]
    return m


def baselines(page):
    return sorted({round(ln["spans"][0]["origin"][1], 1)
                   for b in page.get_text("dict")["blocks"] for ln in b.get("lines", ())
                   if ln["spans"] and ln["spans"][0]["text"].strip()})


class LineSpacing(unittest.TestCase):
    def drawn(self, kind, spacing):
        d = pymupdf.open()
        self.addCleanup(d.close)
        page = d.new_page()
        A.write(page, model(kind, spacing))
        d.bake(annots=True)
        return d[0]

    def test_single_is_written_as_before(self):
        self.assertIn("line_height", A.tool_props("textbox"))
        self.assertFalse(A.laid_out_rich(TEXT, model("textbox", 1.0)["props"]))
        ys = baselines(self.drawn("textbox", 1.0))
        self.assertEqual(len(ys), 3)
        self.assertAlmostEqual(ys[1] - ys[0], 12 * 1.2, delta=0.3)

    def test_double_spacing_for_text_boxes_and_callouts(self):
        for kind in ("textbox", "callout"):
            ys = baselines(self.drawn(kind, 2.0))
            self.assertEqual(len(ys), 3, kind)
            self.assertAlmostEqual(ys[1] - ys[0], 2 * 12 * 1.2, delta=0.3, msg=kind)
            self.assertAlmostEqual(ys[2] - ys[1], 2 * 12 * 1.2, delta=0.3, msg=kind)

    def test_the_box_grows_with_the_spacing(self):
        d = pymupdf.open()
        self.addCleanup(d.close)
        page = d.new_page()
        single = A.fitted_rect(page, model("textbox", 1.0))
        double = A.fitted_rect(page, model("textbox", 2.0))
        self.assertGreater(double.height, single.height + 2 * 12)

    def test_read_back(self):
        d = pymupdf.open()
        self.addCleanup(d.close)
        page = d.new_page()
        A.write(page, model("textbox", 1.5))
        page = d.reload_page(page)
        m = A.read(next(page.annots()))
        self.assertEqual(m["props"]["line_height"], 1.5)
        self.assertEqual(m["text"], TEXT)


if __name__ == "__main__":
    unittest.main()
