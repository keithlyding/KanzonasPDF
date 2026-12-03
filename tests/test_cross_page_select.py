"""A selection across pages (the owner, 3 Dec 2026: "when selecting multiple, both in cad
mouse and regular edit objects, if I select across different pages, the old selections get
unselected"): what's picked on one page stays selected while more is picked on another
(Ctrl+click, a CAD click or box), Delete deletes all of it as one undo step, and a plain
click or Escape starts over.

    QT_QPA_PLATFORM=offscreen python -m unittest tests.test_cross_page_select
"""
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import pymupdf  # noqa: E402
from PySide6.QtCore import QEvent, QPointF, Qt  # noqa: E402
from PySide6.QtGui import QKeyEvent, QMouseEvent  # noqa: E402
from PySide6.QtWidgets import QApplication  # noqa: E402

APP = QApplication.instance() or QApplication([])

from kanzonas.document_view import DocumentView  # noqa: E402


def two_pages():
    d = pymupdf.open()
    for n in range(2):
        p = d.new_page(width=612, height=792)
        # the page's own shapes: a box on each page, and a markup on each
        p.draw_rect((100, 100, 200, 160), color=(0, 0, 0), fill=(0.8, 0.2, 0.2))
        p.draw_rect((300, 100, 400, 160), color=(0, 0, 0), fill=(0.2, 0.2, 0.8))
        a = p.add_rect_annot((100, 400, 200, 460))
        a.update()
        a = p.add_rect_annot((300, 400, 400, 460))
        a.update()
    path = os.path.join(tempfile.mkdtemp(), "two.pdf")
    d.save(path)
    return path


class CrossPage(unittest.TestCase):
    def setUp(self):
        for key in ("cad_select", "plus_cursor", "click_click", "lasso"):
            self.addCleanup(setattr, DocumentView, key, getattr(DocumentView, key))
        DocumentView.click_click = DocumentView.lasso = False
        self.v = v = DocumentView(two_pages())

        def close():
            if not v.doc.is_closed:
                v.dirty = False
                v.close_doc()
        self.addCleanup(close)
        v.resize(1000, 1100)
        v.show()
        v.set_zoom(0.6)
        APP.processEvents()

    def mouse(self, i, kind, pt, mods=Qt.NoModifier):
        w = self.v.pages[i]
        pos = QPointF(w.to_screen_pt(pymupdf.Point(pt)))
        t = {"press": QEvent.MouseButtonPress, "release": QEvent.MouseButtonRelease}[kind]
        buttons = Qt.NoButton if kind == "release" else Qt.LeftButton
        ev = QMouseEvent(t, pos, w.mapToGlobal(pos), Qt.LeftButton, buttons, mods)
        {"press": w.mousePressEvent, "release": w.mouseReleaseEvent}[kind](ev)
        APP.processEvents()

    def click(self, i, pt, mods=Qt.NoModifier):
        self.mouse(i, "press", pt, mods)
        self.mouse(i, "release", pt, mods)

    def key(self, k):
        self.v.keyPressEvent(QKeyEvent(QEvent.KeyPress, k, Qt.NoModifier))
        APP.processEvents()

    def shapes(self, i):
        return len([d for d in self.v.doc[i].get_drawings() if d.get("fill")])

    def markups(self, i):
        return len(list(self.v.doc[i].annots()))

    def selected_everywhere(self):
        v = self.v
        n = len(v.obj_sel[1]) if v.obj_sel else 0
        n += len(v.selected_xrefs())
        objs, marks = v.held_count()
        return n + objs + marks

    def check_delete_and_undo(self):
        self.key(Qt.Key_Delete)
        after = [(self.shapes(i), self.markups(i)) for i in range(2)]
        self.v.undo()
        APP.processEvents()
        back = [(self.shapes(i), self.markups(i)) for i in range(2)]
        return after, back

    def test_edit_objects_ctrl_click_on_two_pages(self):
        self.v.set_tool("editobjects")
        self.v.cad_select = False
        self.click(0, (150, 130))
        self.click(1, (350, 130), Qt.ControlModifier)
        self.assertEqual(self.v.obj_sel[0], 1)
        self.assertEqual(self.selected_everywhere(), 2)
        self.assertTrue(self.v.held.get(0))
        after, back = self.check_delete_and_undo()
        self.assertEqual(after, [(1, 2), (1, 2)])
        self.assertEqual(back, [(2, 2), (2, 2)])        # (one undo step brings both back)

    def test_cad_clicks_on_two_pages_and_back(self):
        self.v.set_tool("editobjects")
        self.v.cad_select = True
        self.click(0, (150, 130))
        self.click(1, (350, 130))
        self.click(1, (300, 430))                       # (a markup's edge, with the shapes)
        self.click(0, (350, 130))                       # (back on the first page: added)
        self.assertEqual(self.v.obj_sel[0], 0)
        self.assertEqual(len(self.v.obj_sel[1]), 2)
        self.assertEqual(self.selected_everywhere(), 4)
        after, back = self.check_delete_and_undo()
        self.assertEqual(after, [(0, 2), (1, 1)])
        self.assertEqual(back, [(2, 2), (2, 2)])

    def test_select_tool_ctrl_click_markups_on_two_pages(self):
        self.v.set_tool("select")
        self.v.cad_select = False
        self.click(0, (100, 430))                       # (the markups' edges)
        self.click(1, (300, 430), Qt.ControlModifier)
        self.assertEqual(self.selected_everywhere(), 2)
        after, back = self.check_delete_and_undo()
        self.assertEqual(after, [(2, 1), (2, 1)])
        self.assertEqual(back, [(2, 2), (2, 2)])

    def test_select_tool_ctrl_box_on_another_page(self):
        self.v.set_tool("select")
        self.v.cad_select = False
        self.click(0, (100, 430))
        self.mouse(1, "press", (50, 350), Qt.ControlModifier)
        w = self.v.pages[1]
        pos = QPointF(w.to_screen_pt(pymupdf.Point(450, 500)))
        w.mouseMoveEvent(QMouseEvent(QEvent.MouseMove, pos, w.mapToGlobal(pos), Qt.NoButton,
                                     Qt.LeftButton, Qt.ControlModifier))
        self.mouse(1, "release", (450, 500), Qt.ControlModifier)
        self.assertEqual(self.selected_everywhere(), 3)
        after, back = self.check_delete_and_undo()
        self.assertEqual(after, [(2, 1), (2, 0)])
        self.assertEqual(back, [(2, 2), (2, 2)])

    def test_a_plain_click_or_escape_starts_over(self):
        self.v.set_tool("editobjects")
        self.v.cad_select = False
        self.click(0, (150, 130))
        self.click(1, (350, 130), Qt.ControlModifier)
        self.click(1, (150, 130))                       # (plain click: this one alone)
        self.assertEqual(self.selected_everywhere(), 1)
        self.click(0, (150, 130), Qt.ControlModifier)
        self.assertEqual(self.selected_everywhere(), 2)
        self.key(Qt.Key_Escape)
        self.assertEqual(self.selected_everywhere(), 0)
        self.assertFalse(self.v.held)

    def test_cad_escape_with_only_other_pages_selected(self):
        self.v.set_tool("editobjects")
        self.v.cad_select = True
        self.click(0, (150, 130))
        self.v.hold_others(1)                           # (a box on page 2 that took nothing)
        self.assertIsNone(self.v.obj_sel and self.v.obj_sel[1] or None)
        self.assertTrue(self.v.held)
        self.key(Qt.Key_Escape)
        self.assertFalse(self.v.held)

    def test_an_edit_on_a_held_page_lets_it_go(self):
        self.v.set_tool("editobjects")
        self.v.cad_select = False
        self.click(0, (150, 130))
        self.click(1, (350, 130), Qt.ControlModifier)
        self.assertTrue(self.v.held.get(0))
        self.v.modify(lambda: None, [0])                # (an edit lets go of the selection)
        self.assertFalse(self.v.held)
        self.click(0, (150, 130))
        self.click(1, (350, 130), Qt.ControlModifier)
        self.assertTrue(self.v.held.get(0))
        self.v.undo()
        APP.processEvents()
        self.assertFalse(self.v.held)


if __name__ == "__main__":
    unittest.main()
