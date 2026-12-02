"""Adding and editing the page's own text (the owner, 1 Dec 2026):
- a font picked in Properties while Add text's box is open changes the words in the box (the
  selected ones, or all of them), and they're written in it; the tool's own font stays.
  (Before: the box and the text written kept the font it was opened with.)
- the box is see-through: the page's lines under it show, to line the words up with them.
  Edit text takes the text being edited off the picture under its box. (Before: white.)
- page text dragged with Edit objects moves as itself, and its old spot is empty until it's
  dropped. (Before: an empty outline moved and the text stayed, so it looked copied.)

    QT_QPA_PLATFORM=offscreen python -m unittest discover -s tests -p test_text_box_look.py -t .
"""
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import pymupdf  # noqa: E402
from PySide6.QtCore import QPoint, QPointF, Qt  # noqa: E402
from PySide6.QtTest import QTest  # noqa: E402
from PySide6.QtWidgets import QApplication  # noqa: E402

APP = QApplication.instance() or QApplication([])

from tests.qt_fonts import ensure_font  # noqa: E402

ensure_font()      # (Windows' offscreen Qt has no font: texts measure 0 px)

from kanzonas import annotations, text_edit  # noqa: E402
from kanzonas.main_window import MainWindow  # noqa: E402

RED = (1, 0, 0)


def pump(n=8):
    for _ in range(n):
        APP.processEvents()


def dark(img, x, y):
    c = img.pixelColor(x, y)
    return c.red() < 110 and c.green() < 110 and c.blue() < 110


def reddish(img, x, y):
    c = img.pixelColor(x, y)
    return c.red() > 180 and c.green() < 120 and c.blue() < 120


class Fixture(unittest.TestCase):
    def setUp(self):
        for tool in ("addtext", "edittext"):
            annotations.reset_tool_props(tool)
        self.addCleanup(annotations.reset_tool_props, "addtext")
        d = pymupdf.open()
        page = d.new_page()
        page.draw_line((60, 200), (500, 200), color=RED, width=1.5)
        page.draw_line((60, 296), (500, 296), color=RED, width=1.5)     # (through the words)
        page.insert_text((100, 300), "Existing words on the page", fontsize=18)
        path = os.path.join(tempfile.mkdtemp(), "look.pdf")
        d.save(path)
        self.w = w = MainWindow()
        w.resize(1400, 900)
        w.show()
        pump()
        w.open_file(path)
        pump()
        self.v = w.view()
        self.pw = self.v.pages[0]

    def tearDown(self):
        self.w._close_confirmed = True
        self.w.close()
        pump()

    def at(self, x, y):
        return self.pw.to_screen(pymupdf.Rect(x, y, x, y)).topLeft().toPoint()

    def click(self, x, y):
        QTest.mouseClick(self.pw, Qt.LeftButton, Qt.NoModifier, self.at(x, y))
        pump()

    def screen(self):
        """The page as the window shows it now (the box over it included)."""
        return self.w.grab().toImage()

    def on_window(self, x, y):
        p = self.pw.mapTo(self.w, self.at(x, y))
        return p.x(), p.y()

    def spans(self):
        return [s for b in self.v.doc[0].get_text("dict")["blocks"]
                for ln in b.get("lines", []) for s in ln["spans"]]


class AddTextFont(Fixture):
    def test_a_font_picked_while_typing_changes_the_words_and_is_written(self):
        props = self.w.props
        self.w.set_tool("addtext")
        pump()
        props.font.setCurrentIndex(props.font.findData(""))         # Helvetica
        pump()
        self.click(100, 150)
        ed = self.v._inline
        QTest.keyClicks(ed.text, "Hello world")
        pump()
        mono = "DejaVu Sans Mono"
        i = props.font.findData(mono)
        if i < 0:
            self.skipTest("DejaVu Sans Mono isn't installed")
        props.font.setCurrentIndex(i)
        pump()
        self.assertIs(self.v._inline, ed)                          # still typing
        self.assertEqual(props.font.currentData(), mono)           # shown as the words'
        self.assertIn(mono, ed.text.currentCharFormat().font().family())
        self.assertEqual(annotations.tool_props("addtext")["font"], "")    # the tool's own
        QTest.keyClick(ed.text, Qt.Key_Return)
        pump()
        got = [s for s in self.spans() if s["text"] == "Hello world"]
        self.assertEqual(len(got), 1)
        self.assertIn("DejaVuSansMono", got[0]["font"])


class SeeThroughBox(Fixture):
    def test_add_text_box_shows_the_page_under_it(self):
        self.w.set_tool("addtext")
        pump()
        self.click(100, 205)            # (the red line runs through where the box is)
        ed = self.v._inline
        QTest.keyClicks(ed.text, "On the line")
        pump()
        self.assertFalse(ed.enlarged())
        img = self.screen()
        vp = ed.text.viewport()
        box = vp.rect().translated(vp.mapTo(self.w, QPoint(0, 0)))     # (where it's typed)
        _x, y = self.on_window(0, 200)
        self.assertTrue(box.top() < y < box.bottom())
        # the red line shows inside the box, between and past the letters
        xs = range(box.left() + 2, box.right() - 2)
        self.assertTrue(any(reddish(img, x, y) for x in xs))

    def test_edit_text_takes_the_old_words_off_under_its_box(self):
        before = self.screen()
        x0, y0 = self.on_window(110, 294)
        self.assertTrue(any(dark(before, x0 + k, y0) for k in range(0, 40)))   # "Existing"
        self.w.set_tool("edittext")
        pump()
        self.click(150, 294)
        QTest.mouseDClick(self.pw, Qt.LeftButton, Qt.NoModifier, self.at(150, 294))
        pump()
        ed = self.v._inline
        self.assertIsNotNone(ed)
        ed.text.selectAll()
        QTest.keyClick(ed.text, Qt.Key_Delete)          # (the box empty: nothing typed shows)
        pump()
        img = self.screen()
        self.assertFalse(any(dark(img, x0 + k, y0 + d) for k in range(0, 200)
                             for d in (-6, -3, 0)))
        # and the line under them shows through the box
        vp = ed.text.viewport()
        box = vp.rect().translated(vp.mapTo(self.w, QPoint(0, 0)))     # (where it's typed)
        _x, y = self.on_window(0, 296)
        self.assertTrue(box.top() < y < box.bottom())
        self.assertTrue(any(reddish(img, x, y) for x in range(box.left() + 2, box.right() - 2)))
        QTest.keyClick(ed.text, Qt.Key_Escape)
        pump(20)
        after = self.screen()
        self.assertTrue(any(dark(after, x0 + k, y0) for k in range(0, 40)))     # back


class MovedText(Fixture):
    def test_dragged_text_leaves_its_spot_and_moves_as_itself(self):
        self.w.set_tool("editobjects")
        pump()
        start = self.at(150, 294)
        QTest.mouseClick(self.pw, Qt.LeftButton, Qt.NoModifier, start)
        pump()
        self.assertTrue(self.v.selected_objects())
        x0, y0 = self.on_window(110, 294)
        dx, dy = 0, 90                  # (moved down 60 pt at the 1.5 zoom)
        QTest.mousePress(self.pw, Qt.LeftButton, Qt.NoModifier, start)
        for k in range(1, 11):
            QTest.mouseMove(self.pw, start + QPoint(dx * k // 10, dy * k // 10))
            pump(2)
        pump()
        img = self.screen()
        # (where the drag has it, snapped or not)
        ed = self.pw._obj_edit
        moved = ed["preview"].topLeft() - ed["bounds_rect"].topLeft()
        my = round(moved.y())
        self.assertGreater(my, 40)
        # nothing left where it was (the selection outline moved with it), the words where
        # the drag has them (anywhere in the box they're shown in: earlier tests' zoom or
        # snapping settings move them a little)
        self.assertFalse(any(dark(img, x0 + k, y0 + d) for k in range(0, 200)
                             for d in (-6, -3, 0)))
        box = ed["preview"].translated(QPointF(self.pw.mapTo(self.w, QPoint(0, 0)))).toRect()
        self.assertTrue(any(dark(img, x, y) for x in range(box.left() + 2, box.right() - 2)
                            for y in range(box.top() + 2, box.bottom() - 2, 2)))
        QTest.mouseRelease(self.pw, Qt.LeftButton, Qt.NoModifier, start + QPoint(dx, dy))
        pump(20)
        line = [s for s in self.spans() if s["text"].startswith("Existing")]
        self.assertEqual(len(line), 1)
        self.assertAlmostEqual(line[0]["origin"][1], 300 + moved.y() / self.v.zoom, delta=1.5)
        self.assertEqual([text_edit.line_text(ln) for _r, ln in text_edit.text_lines(
            self.v.doc[0])], ["Existing words on the page"])


if __name__ == "__main__":
    unittest.main()
