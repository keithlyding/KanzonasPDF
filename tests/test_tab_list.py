"""Issue #150 (cloydcc-dev): a list of the open documents beside the tabs, one click to any of
them however many are open; and the ribbon's Find box with its match count and arrows laid out
again when the count changes or the window is maximized (the arrows were cut off until the next
resize).

    QT_QPA_PLATFORM=offscreen python -m unittest discover -s tests -p test_tab_list.py -t .
"""
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import pymupdf  # noqa: E402
from PySide6.QtWidgets import QApplication, QMenu  # noqa: E402

APP = QApplication.instance() or QApplication([])

from kanzonas.main_window import MainWindow  # noqa: E402


def pump(n=8):
    for _ in range(n):
        APP.processEvents()


class TabList(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.w = MainWindow()
        self.w.resize(1300, 900)
        self.w.show()
        pump()

    def tearDown(self):
        self.w._close_confirmed = True
        self.w.close()
        pump()

    def test_the_list_shows_every_open_document_and_picks_one(self):
        names = []
        for k in range(6):
            d = pymupdf.open()
            d.new_page()
            path = os.path.join(self.tmp, "doc%d.pdf" % k)
            d.save(path)
            self.w.open_file(path)
            names.append("doc%d" % k)
            pump()
        self.assertIs(self.w.tabs.cornerWidget(), self.w.tab_list_btn)
        menu = QMenu()
        self.w._fill_tab_list(menu)
        acts = menu.actions()
        self.assertEqual(len(acts), self.w.tabs.count())
        self.assertTrue(all(any(n in a.text() for a in acts) for n in names))
        self.assertTrue(acts[self.w.tabs.currentIndex()].isChecked())
        acts[1].trigger()
        self.assertEqual(self.w.tabs.currentIndex(), 1)

    def test_the_ribbon_corner_fits_the_find_box_after_the_count_grows(self):
        self.w.a_ribbon.setChecked(True)
        self.w._toggle_ribbon()
        pump()
        self.w._show_find_count(3, 12000, True)
        pump()
        rr = self.w.ribbon_right
        self.assertGreaterEqual(rr.width(), rr.sizeHint().width())
        self.assertLessEqual(self.w.find_next_btn.geometry().right(),
                             self.w.find_group.width())
        from PySide6.QtCore import Qt
        from PySide6.QtGui import QWindowStateChangeEvent
        self.w.changeEvent(QWindowStateChangeEvent(Qt.WindowNoState))   # (maximized)
        pump()
        self.assertGreaterEqual(rr.width(), rr.sizeHint().width())


if __name__ == "__main__":
    unittest.main()
