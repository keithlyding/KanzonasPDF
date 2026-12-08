"""One tool for the page's text (the owner, 8 Dec 2026: "it's a pain going back and forth
between add text and edit text. I think we need just one option instead of two").

Edit text adds text too: a click on an empty spot types new text there (what Add text did), a
click on text selects it, a double-click edits it, a drag from an empty spot selects the text
in a box. A click on an empty spot while text is selected, or while a box is open, only clears
or finishes it (no stray box). With no text open, Properties shows the settings for new text.
Add text is gone from the menus, the ribbon and Shift+T.

    QT_QPA_PLATFORM=offscreen python -m unittest tests.test_one_text_tool
"""
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import pymupdf  # noqa: E402
from PySide6.QtCore import Qt  # noqa: E402
from PySide6.QtGui import QKeySequence  # noqa: E402
from PySide6.QtTest import QTest  # noqa: E402
from PySide6.QtWidgets import QApplication  # noqa: E402

APP = QApplication.instance() or QApplication([])

from kanzonas import annotations as A  # noqa: E402
from kanzonas.main_window import MainWindow  # noqa: E402


def pump(n=5):
    for _ in range(n):
        APP.processEvents()


class OneTextTool(unittest.TestCase):
    def setUp(self):
        A.reset_tool_props("addtext")
        self.addCleanup(lambda: A.reset_tool_props("addtext"))
        d = pymupdf.open()
        d.new_page().insert_text((100, 100), "Existing words here", fontsize=14)
        path = os.path.join(tempfile.mkdtemp(), "words.pdf")
        d.save(path)
        self.w = w = MainWindow()
        w.resize(1300, 900)
        w.show()
        pump()
        w.set_mouse_mode("standard")
        w.open_file(path)
        pump()
        self.v = w.view()
        self.pw = self.v.pages[0]
        self.addCleanup(self.close)
        w.set_tool("edittext")
        pump()

    def close(self):
        ed = self.v._inline
        if ed is not None:
            self.v._inline = None
            ed.close()
        self.v.dirty = False
        self.w._close_confirmed = True
        self.w.close()
        pump()

    def at(self, x, y):
        return self.pw.to_screen_pt(pymupdf.Point(x, y)).toPoint()

    def click(self, x, y):
        QTest.mouseClick(self.pw, Qt.LeftButton, Qt.NoModifier, self.at(x, y))
        pump()

    def text(self):
        page = self.v.doc[0]
        return page.get_text()

    def test_a_click_on_an_empty_spot_types_new_text(self):
        self.click(200, 300)
        ed = self.v._inline
        self.assertIsNotNone(ed)
        self.assertEqual(getattr(ed, "kz_tool", None), "addtext")
        QTest.keyClicks(ed.text, "New words")
        pump()
        self.click(300, 500)                    # (a click away finishes it: no second box)
        self.assertIsNone(self.v._inline)
        self.assertIn("New words", self.text())
        self.assertIn("Existing words here", self.text())

    def test_a_click_on_text_selects_it_and_a_double_click_edits_it(self):
        self.click(120, 96)
        self.assertTrue(self.v.obj_sel)
        self.assertIsNone(self.v._inline)
        self.click(300, 600)                    # (with text selected: only clears it)
        self.assertFalse(self.v.obj_sel)
        self.assertIsNone(self.v._inline)
        QTest.mouseDClick(self.pw, Qt.LeftButton, Qt.NoModifier, self.at(120, 96))
        pump()
        ed = self.v._inline
        self.assertEqual(getattr(ed, "kz_tool", None), "edittext")
        self.assertIn("Existing words here", ed.text.toPlainText())

    def test_a_double_click_on_an_empty_spot_keeps_the_new_box(self):
        QTest.mouseDClick(self.pw, Qt.LeftButton, Qt.NoModifier, self.at(200, 300))
        pump()
        self.assertEqual(getattr(self.v._inline, "kz_tool", None), "addtext")

    def test_properties_show_new_text_then_the_line(self):
        self.assertEqual(self.w._style_tool(), "addtext")
        self.assertIn(A.LABELS["addtext"], self.w.props.title.text())
        self.w._on_props_changed(dict(A.tool_props("addtext"), fontsize=20))
        self.assertEqual(A.tool_props("addtext")["fontsize"], 20)
        QTest.mouseDClick(self.pw, Qt.LeftButton, Qt.NoModifier, self.at(120, 96))
        pump()
        self.assertEqual(self.w._style_tool(), "edittext")
        self.assertIn(A.LABELS["edittext"], self.w.props.title.text())

    def test_add_text_is_not_offered_anymore(self):
        names = []

        def walk(menu):
            for a in menu.actions():
                if a.menu() is not None:
                    walk(a.menu())
                else:
                    names.append(a)
        for a in self.w.menuBar().actions():
            if a.menu() is not None:
                walk(a.menu())
        self.assertIn(self.w.tool_actions["edittext"], names)
        self.assertNotIn(self.w.tool_actions["addtext"], names)
        self.assertTrue(self.w.tool_actions["addtext"].shortcut().isEmpty())
        bound = [a for a in self.w.findChildren(type(self.w.tool_actions["addtext"]))
                 if a.shortcut() == QKeySequence("Shift+T")]
        self.assertEqual(bound, [])


if __name__ == "__main__":
    unittest.main()
