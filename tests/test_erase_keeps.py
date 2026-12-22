"""Erase content keeps what crosses the box's edge, or says when it couldn't (an audit of
22 Dec 2026): a hatch whose pattern the page inherits, a hatch that couldn't be put back.

    QT_QPA_PLATFORM=offscreen python -m unittest tests.test_erase_keeps
"""
import os
import tempfile
import unittest
from pathlib import Path
from unittest import mock

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import pymupdf  # noqa: E402
from PySide6.QtWidgets import QApplication  # noqa: E402

from kanzonas import erase, erase_patterns  # noqa: E402

APP = QApplication.instance() or QApplication([])

# A page that inherits its resources (a pattern) from its Pages node, and fills a box with a
# red-line hatch of that pattern.
INHERITED = b"""%PDF-1.7
1 0 obj <</Type/Catalog/Pages 2 0 R>> endobj
2 0 obj <</Type/Pages/Kids[3 0 R]/Count 1/Resources<</Pattern<</P1 5 0 R>>>>/MediaBox[0 0 300 200]>> endobj
3 0 obj <</Type/Page/Parent 2 0 R/Contents 4 0 R>> endobj
4 0 obj <</Length 38>> stream
/Pattern cs /P1 scn 20 20 260 160 re f
endstream endobj
5 0 obj <</Type/Pattern/PatternType 1/PaintType 1/TilingType 1/BBox[0 0 10 10]/XStep 10/YStep 10/Resources<<>>/Length 24>> stream
1 0 0 RG 0 0 m 10 10 l S
endstream endobj
trailer <</Root 1 0 R/Size 6>>
%%EOF
"""
BOX = pymupdf.Rect(100, 60, 200, 140)


def red(page, clip):
    s = page.get_pixmap(clip=clip, alpha=False).samples
    return sum(1 for i in range(0, len(s), 3) if s[i] > 150 and s[i + 1] < 120)


class InheritedPattern(unittest.TestCase):
    def test_repainted_with_a_copy_of_the_inherited_resources(self):
        # (MuPDF's redaction gives the page resources of its own first; repaint alone
        # gave up when it hadn't, and the hatch was lost)
        doc = pymupdf.open("pdf", INHERITED)
        page = doc[0]
        found = erase_patterns.find_crossing(page, BOX)
        self.assertEqual(len(found), 1)
        self.assertEqual(doc.xref_get_key(page.xref, "Resources")[0], "null")
        self.assertEqual(erase_patterns.repaint(page, found, BOX), 1)
        self.assertNotEqual(doc.xref_get_key(page.xref, "Resources")[0], "null")
        # what was added is the page's own: the Pages node's resources are as they were
        self.assertEqual(doc.xref_get_key(2, "Resources/Pattern"),
                         ("dict", "<</P1 5 0 R>>"))

    def test_erased_through_it_keeps_the_hatch_around_the_box(self):
        doc = pymupdf.open("pdf", INHERITED)
        page = doc[0]
        before = red(page, (30, 30, 90, 170))
        lost = []
        erase.erase(page, BOX, lost)
        self.assertEqual(lost, [])
        self.assertEqual(red(page, (30, 30, 90, 170)), before)
        self.assertEqual(red(page, (110, 70, 190, 130)), 0)       # (gone inside the box)


def _at(p0, p1, p2, p3, t):
    u = 1 - t
    return p0 * (u ** 3) + p1 * (3 * u * u * t) + p2 * (3 * u * t * t) + p3 * (t ** 3)


def _off_curve(curves, q):
    """How far point q is from the curves: the nearest of dense points, then narrowed down
    around it."""
    import numpy as np
    best = None
    for c in curves:
        xy = np.array([(p.x, p.y) for p in c])
        lo, hi = 0.0, 1.0
        for _ in range(6):              # (each round 200 points, around the nearest)
            t = np.linspace(lo, hi, 201)
            u = 1 - t
            w = np.stack([u ** 3, 3 * u * u * t, 3 * u * t * t, t ** 3], 1)
            d = np.hypot(*(w @ xy - (q.x, q.y)).T)
            i = int(d.argmin())
            step = (hi - lo) / 200
            lo, hi = max(0.0, t[i] - step), min(1.0, t[i] + step)
        best = d[i] if best is None else min(best, d[i])
    return best


def _curves(page):
    return [tuple(it[1:]) for d in page.get_drawings() for it in d["items"] if it[0] == "c"]


class CurvesCutExactly(unittest.TestCase):
    """A stroked curve crossing the box is cut where it meets the edge and stays the same
    curve outside it (it was drawn again as 24 straight pieces each: 0.1 to 0.5 point off a
    large arc, seen when zoomed in)."""

    def setUp(self):
        self.doc = pymupdf.open()
        self.page = self.doc.new_page(width=800, height=800)
        self.page.draw_circle((400, 400), 300, color=(0, 0, 1), width=1)
        self.box = pymupdf.Rect(380, 50, 420, 300)     # (across the top of the circle)
        self.curves = _curves(self.page)

    def test_the_pieces_left_are_on_the_curve(self):
        erase.erase(self.page, self.box)
        got = self.page.get_drawings()
        self.assertEqual(len(got), 1)
        worst = 0
        for it in got[0]["items"]:
            if it[0] == "l":                # (the straight pieces it was drawn as)
                it = ("c", it[1], it[1], it[2], it[2])
            for t in (0.25, 0.5, 0.75):
                worst = max(worst, _off_curve(self.curves, _at(*it[1:], t)))
        self.assertLess(worst, 0.002)       # (the numbers are written to 0.001)

    def test_cut_at_the_edge(self):
        erase.erase(self.page, self.box)
        ends = [p for it in self.page.get_drawings()[0]["items"] for p in (it[1], it[-1])]
        on_edge = [p for p in ends if abs(p.x - 380) < 0.01 or abs(p.x - 420) < 0.01]
        self.assertEqual(len(on_edge), 2)
        for p in on_edge:
            self.assertLess(_off_curve(self.curves, p), 0.002)

    def test_a_curve_through_the_box_twice(self):
        # an S curve leaving and entering the box again keeps its middle part
        page = self.doc.new_page()
        shape = page.new_shape()
        shape.draw_bezier((50, 100), (400, -100), (-100, 400), (250, 200))
        shape.finish(color=(0, 0, 0), width=1)
        shape.commit()
        box = pymupdf.Rect(100, 60, 200, 150)
        before = _curves(page)
        self.assertEqual(len(before), 1)
        erase.erase(page, box)
        items = _curves(page)
        self.assertEqual(len(items), 3)     # (before, between and after its two visits)
        for it in items:
            for t in (0.0, 0.5, 1.0):
                q = _at(*it, t)
                self.assertLess(_off_curve(before, q), 0.002)
                self.assertFalse(box.x0 + 0.01 < q.x < box.x1 - 0.01 and
                                 box.y0 + 0.01 < q.y < box.y1 - 0.01, "inside the box")


class LostHatch(unittest.TestCase):
    def test_a_repaint_that_fails_is_reported(self):
        doc = pymupdf.open("pdf", INHERITED)
        lost = []
        with mock.patch.object(erase_patterns, "repaint", side_effect=RuntimeError("odd")):
            erase.erase(doc[0], BOX, lost)
        self.assertEqual(len(lost), 1)

    def test_a_repaint_that_draws_fewer_is_reported(self):
        doc = pymupdf.open("pdf", INHERITED)
        lost = []
        with mock.patch.object(erase_patterns, "repaint", return_value=0):
            erase.erase(doc[0], BOX, lost)
        self.assertEqual(len(lost), 1)

    def test_a_search_that_fails_is_reported(self):
        doc = pymupdf.open("pdf", INHERITED)
        lost = []
        with mock.patch.object(erase_patterns, "find_crossing", side_effect=ValueError("odd")):
            erase.erase(doc[0], BOX, lost)
        self.assertEqual(len(lost), 1)

    def test_the_erase_tool_says_so(self):
        from kanzonas.document_view import DocumentView
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        path = Path(tmp.name) / "hatch.pdf"
        path.write_bytes(INHERITED)
        view = DocumentView(str(path))
        self.addCleanup(view.close_doc)
        said = []
        view.statusMessage.connect(said.append)
        view.erase_content(0, BOX)
        self.assertNotIn("couldn't be kept", said[-1])
        view.undo()
        with mock.patch.object(erase_patterns, "repaint", side_effect=RuntimeError("odd")):
            view.erase_content(0, BOX)
        self.assertIn("patterned fill crossing its edge couldn't be kept", said[-1])


if __name__ == "__main__":
    unittest.main()
