"""Edit text works as text boxes do in PowerPoint (the owner, 1 Dec 2026: "If I click on text
box. Just the text box is selected. I can move it or copy it with a single click or a single
click and hold. I have to double click the selected text box to edit it"): a click selects the
text as one piece, a press and drag moves it, Copy, Paste, Duplicate and Delete work on it,
and a double-click opens it to type in. (Before: a click opened it to type in, and copying it
as page text needed Edit objects or the CAD mouse mode.)

    QT_QPA_PLATFORM=offscreen python -m unittest discover -s tests -p test_edit_text_select.py -t .
"""
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import pymupdf  # noqa: E402
from PySide6.QtCore import QPoint, Qt  # noqa: E402
from PySide6.QtGui import QCursor  # noqa: E402
from PySide6.QtTest import QTest  # noqa: E402
from PySide6.QtWidgets import QApplication  # noqa: E402

APP = QApplication.instance() or QApplication([])

from tests.qt_fonts import ensure_font  # noqa: E402

ensure_font()      # (Windows' offscreen Qt has no font: texts measure 0 px)

from kanzonas import annotations, text_edit  # noqa: E402
from kanzonas.main_window import MainWindow  # noqa: E402


def pump(n=8):
    for _ in range(n):
        APP.processEvents()


class EditTextSelects(unittest.TestCase):
    def setUp(self):
        for tool in ("addtext", "edittext"):
            annotations.reset_tool_props(tool)
        d = pymupdf.open()
        d.new_page().insert_text((100, 150), "Box one text", fontsize=14)
        path = os.path.join(tempfile.mkdtemp(), "select.pdf")
        d.save(path)
        self.w = w = MainWindow()
        w.resize(1400, 900)
        w.show()
        pump()
        w.open_file(path)
        pump()
        self.v = w.view()
        self.pw = self.v.pages[0]
        w.set_tool("edittext")
        pump()

    def tearDown(self):
        self.w._close_confirmed = True
        self.w.close()
        pump()

    def at(self, x, y):
        return self.pw.to_screen(pymupdf.Rect(x, y, x, y)).topLeft().toPoint()

    def lines(self):
        return [(text_edit.line_text(ln), round(ln["bbox"][0]), round(ln["bbox"][1]))
                for _r, ln in text_edit.text_lines(self.v.doc[0])]

    def select_it(self):
        QTest.mouseClick(self.pw, Qt.LeftButton, Qt.NoModifier, self.at(130, 146))
        pump()

    def test_a_click_selects_the_text_and_opens_nothing(self):
        self.select_it()
        self.assertIsNone(self.v._inline)
        sel = self.v.selected_objects()
        self.assertEqual([it["kind"] for it in sel], ["text"])
        QTest.keyClick(self.v, Qt.Key_Escape)
        pump()
        self.assertEqual(self.v.selected_objects(), [])

    def test_copy_and_paste_write_it_where_the_mouse_is(self):
        self.select_it()
        QCursor.setPos(self.pw.mapToGlobal(self.at(100, 300)))
        QTest.keyClick(self.v, Qt.Key_C, Qt.ControlModifier)
        QTest.keyClick(self.v, Qt.Key_V, Qt.ControlModifier)
        pump(20)
        got = self.lines()
        self.assertEqual([t for t, _x, _y in got], ["Box one text", "Box one text"])
        self.assertAlmostEqual(got[1][2], 300, delta=2)
        self.assertEqual(len(self.v.selected_objects()), 1)         # the pasted text
        self.v.undo()
        pump()
        self.assertEqual([t for t, _x, _y in self.lines()], ["Box one text"])

    def test_duplicate_and_delete(self):
        self.select_it()
        QTest.keyClick(self.v, Qt.Key_D, Qt.ControlModifier)
        pump(20)
        self.assertEqual(len(self.lines()), 2)
        QTest.keyClick(self.v, Qt.Key_Delete)
        pump(20)
        self.assertEqual([t for t, _x, _y in self.lines()], ["Box one text"])

    def test_press_and_drag_moves_it_without_opening_it(self):
        top = self.lines()[0][2]
        start = self.at(130, 146)
        QTest.mousePress(self.pw, Qt.LeftButton, Qt.NoModifier, start)
        for k in range(1, 11):
            QTest.mouseMove(self.pw, start + QPoint(0, 9 * k))
            pump(2)
        ed = self.pw._obj_edit
        moved = ed["preview"].topLeft() - ed["bounds_rect"].topLeft()
        QTest.mouseRelease(self.pw, Qt.LeftButton, Qt.NoModifier, start + QPoint(0, 90))
        pump(20)
        self.assertIsNone(self.v._inline)
        got = self.lines()
        self.assertEqual(len(got), 1)
        self.assertGreater(moved.y(), 40)
        self.assertAlmostEqual(got[0][2] - top, moved.y() / self.v.zoom, delta=1.5)

    def test_a_double_click_opens_it_to_type_in(self):
        self.select_it()
        QTest.mouseDClick(self.pw, Qt.LeftButton, Qt.NoModifier, self.at(130, 146))
        pump()
        ed = self.v._inline
        self.assertIsNotNone(ed)
        self.assertEqual(self.v.selected_objects(), [])
        self.assertIn("Box one text", ed.text.toPlainText())

    def test_a_box_from_empty_space_selects_the_text_inside_it(self):
        a, b = self.at(80, 120), self.at(300, 170)
        QTest.mousePress(self.pw, Qt.LeftButton, Qt.NoModifier, a)
        for k in range(1, 6):
            QTest.mouseMove(self.pw, a + (b - a) * k / 5)
            pump(2)
        QTest.mouseRelease(self.pw, Qt.LeftButton, Qt.NoModifier, b)
        pump()
        self.assertEqual([it["kind"] for it in self.v.selected_objects()], ["text"])


if __name__ == "__main__":
    unittest.main()
