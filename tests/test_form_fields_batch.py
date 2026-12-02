"""Form fields, as the owner asked on 2 Dec 2026 ("1. align the form fields (currently I can't
select multiple at a time). 2. copy and paste form fields. Currently if I select, copy, and
paste, the form field doesn't paste but instead a lot of the content behind the form field
... gets pasted. 3. tab through the forms (when in hand mode) and be able to hit space to
select a checkbox"):

- Ctrl+click adds a field to the selection (and takes it out again), and Align lines the
  selected fields up, one undo step;
- Copy and Paste make new fields of the same kinds and settings where the mouse is, each with
  a name of its own; Cut takes the fields away;
- Tab goes through the fields even after a toolbar button took the keyboard focus, and Space
  ticks the checkbox Tab reached.

    QT_QPA_PLATFORM=offscreen python -m unittest discover -s tests -p test_form_fields_batch.py -t .
"""
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import pymupdf  # noqa: E402
from PySide6.QtCore import Qt  # noqa: E402
from PySide6.QtGui import QCursor  # noqa: E402
from PySide6.QtTest import QTest  # noqa: E402
from PySide6.QtWidgets import QApplication, QToolButton  # noqa: E402

APP = QApplication.instance() or QApplication([])

from tests.qt_fonts import ensure_font  # noqa: E402

ensure_font()      # (Windows' offscreen Qt has no font: texts measure 0 px)

from kanzonas.main_window import MainWindow  # noqa: E402


def pump(n=8):
    for _ in range(n):
        APP.processEvents()


def add(page, kind, rect, name, **kw):
    w = pymupdf.Widget()
    w.field_type = kind
    w.rect = pymupdf.Rect(rect)
    w.field_name = name
    for k, v in kw.items():
        setattr(w, k, v)
    page.add_widget(w)


class FormFields(unittest.TestCase):
    def setUp(self):
        d = pymupdf.open()
        p = d.new_page()
        p.insert_text((60, 120), "Behind the fields: words that mustn't be pasted", fontsize=11)
        add(p, pymupdf.PDF_WIDGET_TYPE_CHECKBOX, (100, 100, 114, 114), "Check1",
            border_color=(0.2, 0.35, 0.7), fill_color=(0.92, 0.95, 1.0))
        add(p, pymupdf.PDF_WIDGET_TYPE_CHECKBOX, (130, 140, 144, 154), "Check2")
        add(p, pymupdf.PDF_WIDGET_TYPE_TEXT, (110, 180, 270, 200), "Text1",
            text_fontsize=9, field_value="hello")
        path = os.path.join(tempfile.mkdtemp(), "fields.pdf")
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

    def widgets(self):
        return {w.field_name: (w.field_type, pymupdf.Rect(w.rect))
                for w in self.v.doc[0].widgets()}

    def ctrl_click_all(self, tool="f_check"):
        self.w.set_tool(tool)
        pump()
        QTest.mouseClick(self.pw, Qt.LeftButton, Qt.NoModifier, self.at(107, 107))
        QTest.mouseClick(self.pw, Qt.LeftButton, Qt.ControlModifier, self.at(137, 147))
        QTest.mouseClick(self.pw, Qt.LeftButton, Qt.ControlModifier, self.at(200, 190))
        pump()

    def test_ctrl_click_selects_several_and_align_lines_them_up(self):
        self.ctrl_click_all()
        self.assertEqual(len(self.v.selected_fields()), 3)
        QTest.mouseClick(self.pw, Qt.LeftButton, Qt.ControlModifier, self.at(137, 147))
        pump()
        self.assertEqual(len(self.v.selected_fields()), 2)        # (taken out again)
        QTest.mouseClick(self.pw, Qt.LeftButton, Qt.ControlModifier, self.at(137, 147))
        pump()
        before = self.widgets()
        self.v.align("left")
        pump()
        got = self.widgets()
        self.assertEqual({round(r.x0, 1) for _t, r in got.values()}, {100.0})
        self.v.undo()
        pump()
        self.assertEqual(self.widgets(), before)

    def test_copy_and_paste_make_new_fields_where_the_mouse_is(self):
        self.ctrl_click_all()
        QCursor.setPos(self.pw.mapToGlobal(self.at(300, 400)))
        content = self.v.doc[0].read_contents()
        QTest.keyClick(self.v, Qt.Key_C, Qt.ControlModifier)
        QTest.keyClick(self.v, Qt.Key_V, Qt.ControlModifier)
        pump(20)
        got = self.widgets()
        self.assertEqual(len(got), 6)
        self.assertEqual(self.v.doc[0].read_contents(), content)   # (no page content)
        new = {n: v for n, v in got.items() if n not in ("Check1", "Check2", "Text1")}
        kinds = sorted(t for t, _r in new.values())
        self.assertEqual(kinds, sorted([pymupdf.PDF_WIDGET_TYPE_CHECKBOX] * 2 +
                                       [pymupdf.PDF_WIDGET_TYPE_TEXT]))
        top_left = (min(r.x0 for _t, r in new.values()), min(r.y0 for _t, r in new.values()))
        self.assertAlmostEqual(top_left[0], 300, delta=2)
        self.assertAlmostEqual(top_left[1], 400, delta=2)
        txt = [w for w in self.v.doc[0].widgets() if w.field_name in new and
               w.field_type == pymupdf.PDF_WIDGET_TYPE_TEXT][0]
        self.assertEqual(txt.field_value, "hello")
        self.assertAlmostEqual(txt.rect.width, 160, delta=0.5)
        self.assertEqual(len(self.v.selected_fields()), 3)        # (the pasted ones)
        self.v.undo()
        pump()
        self.assertEqual(len(self.widgets()), 3)

    def test_edit_objects_selects_several_too(self):
        self.ctrl_click_all("editobjects")
        self.assertEqual(len(self.v.selected_fields()), 3)
        self.v.align("top")
        pump()
        self.assertEqual({round(r.y0, 1) for _t, r in self.widgets().values()}, {100.0})

    def test_a_checkbox_on_a_line_of_text_is_picked_before_the_text(self):
        # (a checkbox placed on a line of a Word form: with Edit objects, or the CAD mouse
        # mode, a click in it took the line under it; the Mac's build found it, its window
        # showing the page smaller, which widened the text's hit margin onto Check1)
        add(self.v.doc[0], pymupdf.PDF_WIDGET_TYPE_CHECKBOX, (62, 110, 74, 122), "OnText")
        self.v.modify(lambda: None, [0])
        pump()
        for cad in (False, True):
            self.w.set_tool("editobjects")
            self.v.cad_select = cad
            self.v.clear_selection()
            self.v.clear_object_selection()
            pump()
            QTest.mouseClick(self.pw, Qt.LeftButton, Qt.NoModifier, self.at(68, 116))
            pump()
            self.assertIsNone(self.v.obj_sel, cad)
            sel = self.v.selected_fields()
            self.assertEqual([self.v.doc[0].load_widget(x).field_name for _i, x in sel],
                             ["OnText"], cad)

    def test_cut_takes_the_fields_away(self):
        self.ctrl_click_all()
        QTest.keyClick(self.v, Qt.Key_X, Qt.ControlModifier)
        pump(20)
        self.assertEqual(self.widgets(), {})
        QCursor.setPos(self.pw.mapToGlobal(self.at(300, 400)))
        QTest.keyClick(self.v, Qt.Key_V, Qt.ControlModifier)
        pump(20)
        self.assertEqual(len(self.widgets()), 3)

    def test_tab_after_a_toolbar_button_and_space_ticks_the_checkbox(self):
        self.w.set_tool("hand")
        pump()
        b = [b for b in self.w.findChildren(QToolButton) if b.isVisible()][0]
        b.setFocus()
        pump()
        QTest.keyClick(APP.focusWidget() or b, Qt.Key_Tab)
        pump()
        self.assertIsNotNone(self.v.field_focus)
        w = self.v.doc[0].load_widget(self.v.field_focus[1])
        self.assertEqual(w.field_name, "Check1")
        QTest.keyClick(APP.focusWidget(), Qt.Key_Space)
        pump(10)
        self.assertNotIn(self.v.doc[0].load_widget(self.v.field_focus[1]).field_value,
                         (False, "Off", ""))


if __name__ == "__main__":
    unittest.main()
