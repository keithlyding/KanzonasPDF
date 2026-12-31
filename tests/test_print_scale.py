"""Print at a custom scale (issue #253: "print at a specified scale, like 100%, 101%,
99.5%, etc. which would allow me to print drawings or templates to precise scale"): the
page is printed at exactly that size, never fitted, centered, cut where it's bigger than
the paper, and each document remembers its scale.

    QT_QPA_PLATFORM=offscreen python -m unittest tests.test_print_scale
"""
import os
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import pymupdf  # noqa: E402
from PySide6.QtGui import QPageSize  # noqa: E402
from PySide6.QtWidgets import QApplication  # noqa: E402

APP = QApplication.instance() or QApplication([])

import tests  # noqa: E402,F401  (settings in a scratch folder)
from kanzonas.document_view import DocumentView  # noqa: E402
from kanzonas.print_dialog import PrintDialog  # noqa: E402

CUSTOM = 2


class PrintScale(unittest.TestCase):
    def dialog(self, width, height, name="t.pdf"):
        d = pymupdf.open()
        d.new_page(width=width, height=height)
        path = os.path.join(tempfile.mkdtemp(), name)
        d.save(path)
        v = DocumentView(path)
        self.addCleanup(v.close_doc)
        dlg = PrintDialog(None, v)
        self.addCleanup(dlg.deleteLater)
        k = next(k for k in range(dlg.paper.count())
                 if dlg.paper.itemData(k).id() == QPageSize.Letter)
        dlg.paper.setCurrentIndex(k)
        return dlg

    def test_the_scale_box_works_only_with_custom_scale(self):
        dlg = self.dialog(300, 200)
        self.assertFalse(dlg.scale.isEnabled())
        dlg.size.setCurrentIndex(CUSTOM)
        self.assertTrue(dlg.scale.isEnabled())
        self.assertEqual(dlg.scale.value(), 100.0)

    def test_the_page_prints_at_exactly_the_scale(self):
        dlg = self.dialog(288, 216)                     # 4 x 3 in
        dlg.size.setCurrentIndex(CUSTOM)
        for pct in (100.0, 101.0, 99.5, 250.0):
            dlg.scale.setValue(pct)
            paper, box = dlg.sheet(0)
            self.assertAlmostEqual(box.width(), 288 * pct / 100, places=4)
            self.assertAlmostEqual(box.height(), 216 * pct / 100, places=4)
            # centered on the paper's printable area
            m = dlg.printer.pageLayout().margins(dlg.printer.pageLayout().Unit.Point)
            cx = m.left() + (paper.width() - m.left() - m.right()) / 2
            self.assertAlmostEqual(box.center().x(), cx, places=3)

    def test_a_page_bigger_than_the_paper_is_not_shrunk(self):
        dlg = self.dialog(1728, 1152)                   # 24 x 16 in on Letter
        dlg.size.setCurrentIndex(CUSTOM)
        dlg.scale.setValue(100.0)
        paper, box = dlg.sheet(0)
        self.assertAlmostEqual(box.width(), 1728, places=3)
        self.assertGreater(box.width(), paper.width())
        dlg._draw_preview()                             # (drawn cut at the paper's edge)
        # the other two sizes still fit it
        dlg.size.setCurrentIndex(1)
        self.assertLessEqual(dlg.sheet(0)[1].width(), paper.width())  # (no margins: equal)

    def test_each_document_remembers_its_scale(self):
        dlg = self.dialog(300, 200, "plan.pdf")
        dlg.size.setCurrentIndex(CUSTOM)
        dlg.scale.setValue(99.5)
        with mock.patch.object(PrintDialog, "print_to", return_value=True):
            dlg._accept()
        again = PrintDialog(None, dlg.view)
        self.addCleanup(again.deleteLater)
        self.assertEqual(again.size.currentIndex(), CUSTOM)
        self.assertEqual(again.scale.value(), 99.5)
        self.assertTrue(again.scale.isEnabled())


if __name__ == "__main__":
    unittest.main()
