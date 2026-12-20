"""Edit objects on made-up pages: cases found by checking moves and deletes on real PDFs.

    QT_QPA_PLATFORM=offscreen python -m unittest tests.test_edit_objects_checks
"""
import os
import tempfile
import unittest
from pathlib import Path

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import pymupdf as F
from PySide6.QtWidgets import QApplication, QMessageBox
from unittest.mock import patch

from kanzonas import page_objects, text_edit, text_shift
from kanzonas.document_view import DocumentView

APP = QApplication.instance() or QApplication([])


class EditObjectsChecks(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.addCleanup(self.tmp.cleanup)
        self.addCleanup(patch.stopall)
        for name in ("information", "warning", "critical"):
            patch.object(QMessageBox, name, return_value=None).start()
        self.views = []
        self.addCleanup(lambda: [v.close_doc() for v in self.views])

    def _view(self, doc, name="page.pdf"):
        path = self.root / name
        doc.save(path)
        doc.close()
        view = DocumentView(str(path))
        self.views.append(view)
        view.set_tool("editobjects")
        return view

    def _items(self, view):
        return view.cad_objects(0, page_objects.Box(view.doc[0].rect))

    def test_level_and_upright_lines_move(self):
        # A straight line's box has no height (or no width); it was refused as "off the
        # page" because an empty box meets nothing in PyMuPDF's Rect.intersects.
        doc = F.open()
        page = doc.new_page()
        page.draw_line((100, 300), (300, 300), width=1)
        page.draw_line((400, 100), (400, 250), width=1)
        view = self._view(doc)
        for k in range(2):
            item = self._items(view)[k]
            view.select_objects(0, [item])
            box = view.selected_objects_rect()
            self.assertTrue(view.move_objects(box + (10, 20, 10, 20)))
        rects = sorted(tuple(d["rect"]) for d in view.doc[0].get_drawings())
        self.assertEqual(rects, [(110, 320, 310, 320), (410, 120, 410, 270)])
        view.undo()
        view.undo()
        rects = sorted(tuple(d["rect"]) for d in view.doc[0].get_drawings())
        self.assertEqual(rects, [(100, 300, 300, 300), (400, 100, 400, 250)])

    def test_a_line_moved_off_the_page_is_still_refused(self):
        doc = F.open()
        page = doc.new_page()
        page.draw_line((100, 300), (300, 300), width=1)
        view = self._view(doc)
        view.select_objects(0, [self._items(view)[0]])
        box = view.selected_objects_rect()
        before = view.doc[0].read_contents()
        self.assertFalse(view.move_objects(box + (0, 2000, 0, 2000)))
        self.assertEqual(view.doc[0].read_contents(), before)


# (PDF space, y up. A running head and its page number shown by one TJ, as TeX writes them,
# and the other way round: a number, then a title)
HEAD = b"""
BT /tiro 9 Tf 72 800 Td [(CURL)-325(AND)-325(STOKES)-325(THEOREM)-30000(4)]TJ ET
BT /tiro 9 Tf 72 760 Td [(12)-30000(Chapter title)]TJ ET
BT /tiro 12 Tf 72 700 Td (Body text stays where it is.) Tj ET
"""


def chars(page):
    out = []
    for b in page.get_text("rawdict")["blocks"]:
        for ln in b.get("lines", ()):
            for s in ln["spans"]:
                for c in s["chars"]:
                    if c["c"].strip():
                        out.append((c["c"], s["font"], round(c["origin"][0], 1),
                                    round(c["origin"][1], 1)))
    return sorted(out)


class SharedInstruction(unittest.TestCase):
    """One TJ that shows the text moved and other text: only the text moved goes, in its
    own font (it was written again in a stand-in font, the page number moving or not)."""

    def page(self):
        d = F.open()
        p = d.new_page()
        p.insert_font(fontname="tiro")
        page_objects._set_contents(p, HEAD)
        self.addCleanup(d.close)
        return p

    def check_move(self, text):
        p = self.page()
        lines = [ln for _r, ln in text_edit.text_lines(p) if text in text_edit.line_text(ln)]
        self.assertEqual(len(lines), 1)
        box = F.Rect(lines[0]["bbox"])
        before = chars(p)
        self.assertTrue(text_shift.shift_lines(p, lines, (14, 9)))
        want = sorted((c, f, round(x + 14, 1), round(y + 9, 1)) if F.Point(x, y - 1) in box
                      else (c, f, x, y) for c, f, x, y in before)
        self.assertNotEqual(want, before)
        got = chars(p)
        self.assertEqual(len(got), len(want))
        for g, w in zip(got, want):
            self.assertEqual(g[:2], w[:2])
            self.assertAlmostEqual(g[2], w[2], delta=0.15)
            self.assertAlmostEqual(g[3], w[3], delta=0.15)
        self.assertEqual({f for _c, f, _x, _y in got}, {"Times-Roman"})

    def test_running_head_moves_without_its_page_number(self):
        self.check_move("THEOREM")

    def test_title_moves_without_the_number_before_it(self):
        self.check_move("Chapter")


if __name__ == "__main__":
    unittest.main()
