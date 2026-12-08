"""Text boxes and callouts (the owner, 8 Dec 2026): "fit box to text isn't working. Need
ability to fit text to box and box to text. Also need to be able to edit the markup text
boxes", and a color picked in the color dialog's field (not a swatch) didn't take.

Fit box to text makes the box as narrow as its longest line too (it only set the height: a
wide box stayed wide); Fit text to box makes the text as large as fits in the box; a click
with the Text box or Callout tool on one edits its text (with the tool still picked after
drawing one, a double-click on it made a second box over it); and a click in the color
field on black (text's color) gives a color, not black again.

    QT_QPA_PLATFORM=offscreen python -m unittest tests.test_text_box_fit
"""
import os
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import pymupdf  # noqa: E402
from PySide6.QtCore import QEvent, QPoint, QPointF, Qt  # noqa: E402
from PySide6.QtGui import QColor, QMouseEvent  # noqa: E402
from PySide6.QtTest import QTest  # noqa: E402
from PySide6.QtWidgets import QApplication  # noqa: E402

APP = QApplication.instance() or QApplication([])

from kanzonas import annotations as A  # noqa: E402
from kanzonas import color_picker, dialogs  # noqa: E402
from kanzonas.main_window import MainWindow  # noqa: E402

R = pymupdf.Rect
TEXT = "Hello world, this is a note\nsecond line"


def pump(n=5):
    for _ in range(n):
        APP.processEvents()


def box(rect, text=TEXT, size=11):
    props = dict(A.tool_props("textbox"))
    props["fontsize"] = size
    return {"kind": "textbox", "rect": R(rect), "text": text, "props": props}


def lines(page, model):
    """How many lines the box's text takes, laid out in it as it is."""
    got = A._laid_out(page, model)
    return got[2].height / (float(model["props"]["fontsize"]) * 1.15) if got else 0


class Fitting(unittest.TestCase):
    def setUp(self):
        self.doc = pymupdf.open()
        self.page = self.doc.new_page()
        self.addCleanup(self.doc.close)

    def test_box_to_text_is_as_narrow_as_its_longest_line(self):
        m = box((100, 100, 400, 300))
        r = A.fitted_rect(self.page, m, tight=True)
        self.assertEqual((r.x0, r.y0), (100, 100))
        self.assertLess(r.width, 200)                       # (was 300 wide, kept)
        self.assertLess(r.height, 40)
        # its lines break where they did: laid out in the new box, all its text fits it
        fit = dict(m, rect=r)
        self.assertLessEqual(A.fitted_rect(self.page, fit).height, r.height + 0.5)
        self.assertAlmostEqual(lines(self.page, fit), lines(self.page, m), delta=0.3)

    def test_box_to_text_keeps_a_wrapped_paragraph_wrapped(self):
        words = "one two three four five six seven eight nine ten eleven twelve"
        m = box((100, 100, 180, 140), words)
        r = A.fitted_rect(self.page, m, tight=True)
        self.assertLessEqual(r.width, 80)
        self.assertGreater(r.height, 60)                    # (many lines, as before)
        self.assertAlmostEqual(lines(self.page, dict(m, rect=r)),
                               lines(self.page, dict(m, rect=A.fitted_rect(self.page, m))),
                               delta=0.3)

    def test_text_to_box_fills_it(self):
        for rect in ((100, 100, 400, 300), (100, 100, 160, 300), (100, 100, 400, 130)):
            with self.subTest(box=rect):
                m = A.text_fitted_to_box(self.page, box(rect))
                size = m["props"]["fontsize"]
                self.assertFalse(m["props"]["fit"])
                self.assertEqual(m["rect"], R(rect))
                self.assertLessEqual(A.fitted_rect(self.page, m).height, R(rect).height + 0.5)
                bigger = A.copy(m)
                bigger["props"]["fontsize"] = size + 1
                self.assertGreater(A.fitted_rect(self.page, bigger).height, R(rect).height)


class InTheWindow(unittest.TestCase):
    def setUp(self):
        A.reset_tool_props("textbox")
        self.addCleanup(lambda: A.reset_tool_props("textbox"))
        d = pymupdf.open()
        d.new_page()
        path = os.path.join(tempfile.mkdtemp(), "boxes.pdf")
        d.save(path)
        self.w = w = MainWindow()
        w.resize(1300, 900)
        w.show()
        pump()
        w.set_mouse_mode("standard")
        w.open_file(path)
        pump()
        self.v = w.view()
        self.addCleanup(self.close)

    def close(self):
        self.v.dirty = False
        self.w._close_confirmed = True
        self.w.close()
        pump()

    def send(self, kind, pt, buttons):
        pw = self.v.pages[0]
        pos = QPointF(pw.to_screen_pt(pymupdf.Point(pt)))
        ev = QMouseEvent(kind, pos, pw.mapToGlobal(pos), Qt.LeftButton, buttons, Qt.NoModifier)
        {QEvent.MouseButtonPress: pw.mousePressEvent, QEvent.MouseMove: pw.mouseMoveEvent,
         QEvent.MouseButtonRelease: pw.mouseReleaseEvent,
         QEvent.MouseButtonDblClick: pw.mouseDoubleClickEvent}[kind](ev)
        pump(2)

    def boxes(self):
        page = self.v.doc[0]                    # (kept alive while its markups are read)
        return [a.info["content"] for a in page.annots()]

    def test_a_click_with_the_text_box_tool_on_one_edits_it(self):
        answers = iter([("Hello there", True), ("Changed", True)])
        asked = []

        def get_text(_parent, title, *_a, **_k):
            asked.append(title)
            return next(answers)
        with mock.patch.object(dialogs, "get_text", get_text):
            self.w.set_tool("textbox")
            pump()
            self.send(QEvent.MouseButtonPress, (100, 100), Qt.LeftButton)
            self.send(QEvent.MouseMove, (200, 130), Qt.LeftButton)
            self.send(QEvent.MouseMove, (300, 160), Qt.LeftButton)
            self.send(QEvent.MouseButtonRelease, (300, 160), Qt.NoButton)
            self.assertEqual(self.boxes(), ["Hello there"])
            self.assertEqual(self.w.tool, "textbox")
            # a double-click on it (it's as tall as its text): its first click edits it;
            # no second box
            self.send(QEvent.MouseButtonPress, (150, 108), Qt.LeftButton)
            self.send(QEvent.MouseButtonRelease, (150, 108), Qt.NoButton)
            self.send(QEvent.MouseButtonDblClick, (150, 108), Qt.LeftButton)
            self.send(QEvent.MouseButtonRelease, (150, 108), Qt.NoButton)
        self.assertEqual(self.boxes(), ["Changed"])
        self.assertEqual(asked[1], "Edit Text box")

    def test_fit_box_to_text_and_text_to_box(self):
        with mock.patch.object(dialogs, "get_text", lambda *a, **k: (TEXT, True)):
            self.w.set_tool("textbox")
            pump()
            self.send(QEvent.MouseButtonPress, (100, 100), Qt.LeftButton)
            self.send(QEvent.MouseMove, (300, 200), Qt.LeftButton)
            self.send(QEvent.MouseMove, (500, 300), Qt.LeftButton)
            self.send(QEvent.MouseButtonRelease, (500, 300), Qt.NoButton)
        self.assertTrue(self.v.fit_selected_to_text())
        page = self.v.doc[0]
        self.assertLess(next(page.annots()).rect.width, 200)
        self.v.undo()
        pump()
        page = self.v.doc[0]
        a = next(page.annots())
        x, m = a.xref, A.read(a)
        # made taller by hand (a box just drawn is as tall as its text)
        m["rect"] = R(100, 100, 500, 300)
        m["props"]["fit"] = False
        self.v.commit_model(0, x, m)
        page = self.v.doc[0]
        self.v.select_xref(0, next(page.annots()).xref)
        self.assertTrue(self.v.fit_selected_text_to_box())
        page = self.v.doc[0]
        m = A.read(next(page.annots()))
        self.assertGreater(m["props"]["fontsize"], 20)


class ColorField(unittest.TestCase):
    def test_a_click_in_the_color_field_on_black_gives_a_color(self):
        dlg = color_picker.ColorPicker(QColor("#000000"), None, "x", recent=[], in_document=[])
        dlg.show()
        pump()
        field = dlg._field
        self.assertIsNotNone(field)
        QTest.mouseClick(field, Qt.LeftButton, Qt.NoModifier,
                         QPoint(field.width() // 3, field.height() // 3))
        pump()
        dlg.accept()
        self.assertGreater(dlg.color().value(), 200)
        self.assertGreater(dlg.color().saturation(), 50)
        dlg.deleteLater()

    def test_a_color_not_dark_keeps_its_brightness(self):
        dlg = color_picker.ColorPicker(QColor("#336699"), None, "x", recent=[], in_document=[])
        dlg.show()
        pump()
        field = dlg._field
        QTest.mouseClick(field, Qt.LeftButton, Qt.NoModifier,
                         QPoint(field.width() // 3, field.height() // 3))
        pump()
        dlg.accept()
        self.assertEqual(dlg.color().value(), QColor("#336699").value())
        dlg.deleteLater()


if __name__ == "__main__":
    unittest.main()
