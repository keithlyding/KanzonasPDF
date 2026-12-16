"""The unsaved-changes mark (the * on the tab): Undo or Redo back to where the document was
last saved, or as it was opened, clears it, and leaving that place sets it again (MrWorldAr,
#217). An edit that joins the step before it, or a change made outside the undo history,
can't be undone back to the saved document: the mark stays.

    QT_QPA_PLATFORM=offscreen python -m unittest tests.test_unsaved_mark
"""
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import pymupdf as F  # noqa: E402
from PySide6.QtWidgets import QApplication  # noqa: E402

APP = QApplication.instance() or QApplication([])

from kanzonas.document_view import DocumentView  # noqa: E402


class UnsavedMark(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        d = F.open()
        d.new_page(width=612, height=792)
        self.path = os.path.join(self.tmp, "d.pdf")
        d.save(self.path)
        d.close()
        self.v = DocumentView(self.path)
        self.addCleanup(self.close)

    def close(self):
        self.v.close_doc()
        self.v.deleteLater()
        APP.processEvents()

    def edit(self, x=100):
        self.v.modify(lambda: self.v.doc[0].add_rect_annot(F.Rect(x, 100, x + 50, 150)),
                      pages=[0])

    def test_undo_back_to_as_opened(self):
        v = self.v
        self.assertFalse(v.has_unsaved())
        self.edit()
        self.assertTrue(v.has_unsaved())
        v.undo()
        self.assertFalse(v.has_unsaved(), "back as it was opened")
        v.redo()
        self.assertTrue(v.has_unsaved())

    def test_undo_and_redo_back_to_the_save(self):
        v = self.v
        self.edit(100)
        v.save()
        self.assertFalse(v.has_unsaved())
        self.edit(200)
        self.edit(300)
        v.undo()
        self.assertTrue(v.has_unsaved())
        v.undo()
        self.assertFalse(v.has_unsaved(), "back where it was saved")
        v.undo()
        self.assertTrue(v.has_unsaved(), "before the save")
        v.redo()
        self.assertFalse(v.has_unsaved(), "redone up to the save")
        v.redo()
        self.assertTrue(v.has_unsaved())

    def test_saved_with_steps_to_redo(self):
        v = self.v
        self.edit(100)
        self.edit(200)
        v.undo()
        v.save()                        # (saved with one step still to redo)
        self.assertFalse(v.has_unsaved())
        v.redo()
        self.assertTrue(v.has_unsaved())
        v.undo()
        self.assertFalse(v.has_unsaved())
        self.edit(300)                  # (the step to redo is gone)
        self.assertTrue(v.has_unsaved())
        v.undo()
        self.assertFalse(v.has_unsaved())

    def test_a_new_edit_after_undoing_past_the_save(self):
        v = self.v
        self.edit(100)
        v.save()
        v.undo()
        self.assertTrue(v.has_unsaved())
        self.edit(200)                  # the saved state can't be reached any more
        v.undo()
        self.assertTrue(v.has_unsaved())
        v.redo()
        self.assertTrue(v.has_unsaved())

    def test_an_edit_joined_to_the_saved_step_keeps_the_mark(self):
        v = self.v
        self.edit(100)
        v.save()
        v._merge_edit = True            # (as a burst of arrow-key nudges)
        try:
            self.edit(200)
        finally:
            v._merge_edit = False
        self.assertTrue(v.has_unsaved())
        v.undo()
        v.redo()
        self.assertTrue(v.has_unsaved(), "the redone step isn't the saved document")

    def test_a_change_outside_the_history_keeps_the_mark(self):
        v = self.v
        v.dirty = True                  # (as a recovered document: closing asks to save)
        self.edit()
        v.undo()
        self.assertTrue(v.has_unsaved())


if __name__ == "__main__":
    unittest.main()
