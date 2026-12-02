"""Save is grayed out while the document shown has nothing to save (the owner, 2 Dec 2026:
"When a document is saved, the save button should be grayed out"). It's offered after a
change, for a document never saved, and while text typed in a box on the page isn't applied
yet (Save applies it).

    QT_QPA_PLATFORM=offscreen python -m unittest discover -s tests -p test_save_grayed.py -t .
"""
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import pymupdf  # noqa: E402
from PySide6.QtCore import Qt  # noqa: E402
from PySide6.QtTest import QTest  # noqa: E402
from PySide6.QtWidgets import QApplication  # noqa: E402

APP = QApplication.instance() or QApplication([])

from tests.qt_fonts import ensure_font  # noqa: E402

ensure_font()      # (Windows' offscreen Qt has no font: texts measure 0 px)

from kanzonas import annotations  # noqa: E402
from kanzonas.main_window import MainWindow  # noqa: E402


def pump(n=8):
    for _ in range(n):
        APP.processEvents()


class SaveGrayed(unittest.TestCase):
    def setUp(self):
        annotations.reset_tool_props("addtext")
        d = pymupdf.open()
        d.new_page().insert_text((100, 150), "Some text", fontsize=14)
        self.path = os.path.join(tempfile.mkdtemp(), "saved.pdf")
        d.save(self.path)
        self.w = w = MainWindow()
        w.resize(1200, 900)
        w.show()
        pump()
        w.open_file(self.path)
        pump()
        self.v = w.view()

    def tearDown(self):
        self.w._close_confirmed = True
        self.w.close()
        pump()

    def test_grayed_until_a_change_and_again_once_saved(self):
        self.assertFalse(self.w.a_save.isEnabled())
        self.w.a_rot_r.trigger()
        pump()
        self.assertTrue(self.v.dirty)
        self.assertTrue(self.w.a_save.isEnabled())
        self.w.a_save.trigger()
        pump()
        self.assertFalse(self.v.dirty)
        self.assertFalse(self.w.a_save.isEnabled())

    def test_offered_while_text_is_typed_in_a_box(self):
        self.w.set_tool("addtext")
        pump()
        pw = self.v.pages[0]
        at = pw.to_screen(pymupdf.Rect(100, 300, 100, 300)).topLeft().toPoint()
        QTest.mouseClick(pw, Qt.LeftButton, Qt.NoModifier, at)
        pump()
        self.assertIsNotNone(self.v._inline)
        self.assertTrue(self.w.a_save.isEnabled())
        self.v._inline.text.insertPlainText("typed")
        self.w.a_save.trigger()                 # (applies the text, then saves)
        pump(20)
        self.assertIsNone(self.v._inline)
        self.assertIn("typed", pymupdf.open(self.path)[0].get_text())
        self.assertFalse(self.w.a_save.isEnabled())

    def test_a_new_document_can_be_saved(self):
        from kanzonas import new_pdf
        self.w._open_untitled(new_pdf.blank_doc(next(iter(new_pdf.SIZES.values()))))
        pump()
        self.assertTrue(self.w.view().untitled)
        self.assertTrue(self.w.a_save.isEnabled())
        self.w.tabs.setCurrentIndex(0)
        pump()
        self.assertFalse(self.w.a_save.isEnabled())


if __name__ == "__main__":
    unittest.main()
