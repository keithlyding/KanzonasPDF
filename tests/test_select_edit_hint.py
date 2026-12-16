"""The hint between Select and Edit objects: a click with Select on the page's own lines or
pictures, or with Edit objects on a markup, says in the status bar which tool picks it; text
(Select selects it), markups (Select) and empty paper say nothing.

    QT_QPA_PLATFORM=offscreen python -m unittest tests.test_select_edit_hint
"""
import os
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import pymupdf as F  # noqa: E402
from PySide6.QtWidgets import QApplication  # noqa: E402

APP = QApplication.instance() or QApplication([])

from kanzonas.document_view import DocumentView  # noqa: E402


class Hint(unittest.TestCase):
    def setUp(self):
        d = F.open()
        page = d.new_page()
        page.draw_line((100, 300), (400, 300), color=(0, 0, 0), width=2)
        page.insert_text((100, 100), "Some words here", fontsize=14)
        page.add_rect_annot(F.Rect(300, 500, 400, 600))
        self.path = os.path.join(tempfile.mkdtemp(), "h.pdf")
        d.save(self.path)
        d.close()
        self.v = DocumentView(self.path)
        self.addCleanup(self.v.close_doc)
        self.said = []
        self.v.statusMessage.connect(self.said.append)

    def hint(self, x, y, tool):
        return self.v.hint_other_tool(0, F.Point(x, y), tool)

    def test_select_on_a_line(self):
        self.assertIn("Edit objects", self.hint(250, 300, "select"))
        self.assertEqual(len(self.said), 1)

    def test_select_on_text_or_paper_says_nothing(self):
        self.assertIsNone(self.hint(130, 96, "select"))
        self.assertIsNone(self.hint(250, 700, "select"))
        self.assertEqual(self.said, [])

    def test_edit_objects_on_a_markup(self):
        self.assertIn("Select", self.hint(300, 550, "editobjects"))   # (on its outline)

    def test_edit_objects_on_paper_says_nothing(self):
        self.assertIsNone(self.hint(250, 700, "editobjects"))

    def test_select_on_a_scan_says_nothing(self):
        # a scanned page is one picture under everything (page_objects takes it as the
        # background, never picked by a click): blank paper there is no hint
        d = F.open()
        page = d.new_page()
        pix = F.Pixmap(F.csRGB, F.IRect(0, 0, 60, 80), 0)
        pix.set_rect(pix.irect, (250, 250, 250))
        page.insert_image(page.rect, pixmap=pix)
        page.insert_image(F.Rect(100, 300, 200, 400), pixmap=pix)     # (a small one on it)
        path = os.path.join(tempfile.mkdtemp(), "s.pdf")
        d.save(path)
        d.close()
        v = DocumentView(path)
        self.addCleanup(v.close_doc)
        self.assertIsNone(v.hint_other_tool(0, F.Point(400, 650), "select"))
        self.assertIn("Edit objects", v.hint_other_tool(0, F.Point(150, 350), "select"))

    def test_not_in_cad_mode(self):
        with mock.patch.object(DocumentView, "cad_like", lambda self: True):
            self.assertIsNone(self.hint(250, 300, "select"))
            self.assertIsNone(self.hint(300, 550, "editobjects"))


if __name__ == "__main__":
    unittest.main()
