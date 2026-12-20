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

from kanzonas import page_objects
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


if __name__ == "__main__":
    unittest.main()
