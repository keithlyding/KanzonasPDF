"""View > Fit to content (Ctrl+3): the zoom fits the width of what is drawn on the page in
view, leaving out its empty side margins, and centers it sideways; a white background doesn't count as drawn, markups do,
and a blank page falls back to Fit page.

    QT_QPA_PLATFORM=offscreen python -m unittest tests.test_fit_content
"""
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import pymupdf as F  # noqa: E402
from PySide6.QtWidgets import QApplication  # noqa: E402

APP = QApplication.instance() or QApplication([])

from kanzonas.document_view import DocumentView  # noqa: E402


class FitContent(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.views = []
        self.addCleanup(self.close_views)

    def close_views(self):
        # (a view left shown stays on screen, a window of its own, and takes the next tests'
        # mouse moves: test_fit_fields' hover saw nothing)
        for v in self.views:
            v.close_doc()
            v.hide()
            v.deleteLater()
        APP.processEvents()

    def view(self, build, rotate=0):
        d = F.open()
        page = d.new_page(width=612, height=792)
        build(page)
        if rotate:
            page.set_rotation(rotate)
        path = os.path.join(self.tmp, "d%d.pdf" % len(self.views))
        d.save(path)
        d.close()
        v = DocumentView(path)
        self.views.append(v)
        v.resize(1000, 700)
        v.show()
        APP.processEvents()
        return v

    def shown_center(self, v, box):
        """Where the middle of `box` (page points, as shown) is in the window."""
        w = v.pages[0]
        mid = w.mapTo(v.widget(), w.shown_rect(box).center().toPoint())
        return (mid.x() - v.horizontalScrollBar().value(),
                mid.y() - v.verticalScrollBar().value())

    def test_box_of_drawing_on_white_background(self):
        def build(page):
            page.draw_rect(page.rect, color=None, fill=(1, 1, 1))   # a white background
            page.draw_rect(F.Rect(200, 300, 300, 380), color=(0, 0, 0), width=2)
        v = self.view(build)
        box = v.content_box(0)
        self.assertIsNotNone(box)
        for got, want in zip(box, (199, 299, 301, 381)):
            self.assertAlmostEqual(got, want, delta=2)

    def test_fits_the_contents_width_and_centers_it(self):
        def build(page):
            page.draw_rect(F.Rect(150, 100, 450, 700), color=(0, 0, 0), width=2)
        v = self.view(build)
        v.fit_width()
        width_zoom = v.zoom
        v.fit_content()
        APP.processEvents()
        self.assertEqual(v.fit_mode, "content")
        # the drawing is half the page's width: about twice Fit to width's zoom
        self.assertAlmostEqual(v.zoom / width_zoom, 612 / 314, delta=0.15)
        self.assertGreater(v.zoom * 302, v.viewport().width() * 0.9)
        self.assertLess(v.zoom * 302, v.viewport().width())
        x, _y = self.shown_center(v, F.Rect(149, 99, 451, 701))
        self.assertAlmostEqual(x, v.viewport().width() / 2, delta=3)

    def test_keeps_the_place_on_the_page(self):
        def build(page):
            page.draw_rect(F.Rect(150, 100, 450, 700), color=(0, 0, 0), width=2)
        v = self.view(build)
        v.fit_width()
        bar = v.verticalScrollBar()
        w = v.pages[0]
        bar.setValue(int(w.y() + w.height() * 0.25))
        APP.processEvents()
        v.fit_content()
        APP.processEvents()
        w = v.pages[0]
        self.assertAlmostEqual((bar.value() - w.y()) / w.height(), 0.25, delta=0.02)

    def test_markups_count_and_hidden_markups_dont(self):
        def build(page):
            page.insert_text((72, 100), "Title", fontsize=20)
            page.add_rect_annot(F.Rect(400, 600, 500, 700))
        v = self.view(build)
        box = v.content_box(0)
        self.assertGreater(box.x1, 495)
        self.assertGreater(box.y1, 695)
        v.show_markups = False
        box = v.content_box(0)
        self.assertLess(box.x1, 200, "with markups hidden only the text counts")
        self.assertLess(box.y1, 110)

    def test_rotated_page(self):
        def build(page):
            page.draw_rect(F.Rect(50, 50, 150, 100), color=(0, 0, 0), width=2)
        v = self.view(build, rotate=90)
        box = v.content_box(0)
        # turned a quarter clockwise: the top-left corner of the paper is now its top right
        expect = F.Rect(50, 50, 150, 100) * v.doc[0].rotation_matrix
        for got, want in zip(box, expect):
            self.assertAlmostEqual(got, want, delta=3)

    def test_blank_page_fits_page(self):
        v = self.view(lambda page: None)
        self.assertIsNone(v.content_box(0))
        v.fit_content()
        self.assertEqual(v.fit_mode, "page")

    def test_box_follows_an_edit(self):
        def build(page):
            page.draw_rect(F.Rect(200, 300, 300, 380), color=(0, 0, 0), width=2)
        v = self.view(build)
        self.assertLess(v.content_box(0).x1, 310)
        v.modify(lambda: v.doc[0].add_rect_annot(F.Rect(500, 700, 550, 750)), pages=[0])
        self.assertGreater(v.content_box(0).x1, 545)


if __name__ == "__main__":
    unittest.main()
