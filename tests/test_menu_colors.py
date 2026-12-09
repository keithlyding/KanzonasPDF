"""Right-click menus follow the theme (issue #175: with the Light theme, the menus on the pages
stayed dark gray). The gray around the pages was a style sheet with no selector on the canvas,
and it reached every widget made on the pages, their menus included.

    QT_QPA_PLATFORM=offscreen python -m unittest discover -s tests -p "test_menu_colors.py" -t .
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

from kanzonas import theme  # noqa: E402
from kanzonas.document_view import DocumentView  # noqa: E402


class MenuColors(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.dir.cleanup)
        d = pymupdf.open()
        d.new_page(width=200, height=200)
        self.path = os.path.join(self.dir.name, "m.pdf")
        d.save(self.path)
        self.addCleanup(theme.apply, APP, "light")

    def colors(self, mode):
        """(a page's menu's background, the canvas's gray) with the theme mode."""
        theme.apply(APP, mode)
        v = DocumentView(self.path)
        self.addCleanup(lambda: (setattr(v, "dirty", False), v.close_doc()))
        v.resize(800, 600)
        v.show()
        APP.processEvents()
        menu = QMenu(v.pages[0])
        menu.addAction("Copy")
        menu.popup(v.mapToGlobal(v.rect().center()))
        APP.processEvents()
        img = menu.grab().toImage()
        back = img.pixelColor(img.width() - 4, img.height() // 2).name()
        menu.close()
        canvas = v.viewport().grab().toImage().pixelColor(5, 5).name()
        return back, canvas

    def test_a_pages_menu_is_light_with_the_light_theme(self):
        back, canvas = self.colors("light")
        self.assertGreater(theme.QColor(back).lightness(), 200, back)
        self.assertEqual(canvas, "#525659")             # (the gray around the pages stays)

    def test_and_dark_with_the_dark_theme(self):
        back, canvas = self.colors("dark")
        self.assertNotEqual(back, "#525659")
        self.assertLess(theme.QColor(back).lightness(), 80)
        self.assertEqual(canvas, "#525659")


if __name__ == "__main__":
    unittest.main()
