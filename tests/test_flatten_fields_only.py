"""Flatten with "Form fields only": the fields' values become page content, the markups stay
markups, and with "Current page only" the other pages' fields stay fillable, in a form other
programs still read.

    QT_QPA_PLATFORM=offscreen python -m unittest tests.test_flatten_fields_only -t .
"""
import os
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import pymupdf as F  # noqa: E402
import pypdf  # noqa: E402
from PySide6.QtWidgets import QApplication, QDialog, QMessageBox  # noqa: E402

APP = QApplication.instance() or QApplication([])

from kanzonas.document_view import DocumentView  # noqa: E402


def text_field(page, name, value, y=50):
    w = F.Widget()
    w.field_type = F.PDF_WIDGET_TYPE_TEXT
    w.field_name = name
    w.rect = F.Rect(50, y, 300, y + 30)
    w.field_value = value
    page.add_widget(w)


def radio(page, name, on, y):
    w = F.Widget()
    w.field_type = F.PDF_WIDGET_TYPE_RADIOBUTTON
    w.field_name = name
    w.rect = F.Rect(50, y, 70, y + 20)
    w.field_value = on
    page.add_widget(w)


class FieldsOnly(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        for name in ("warning", "information"):
            patch = mock.patch.object(QMessageBox, name, return_value=None)
            patch.start()
            self.addCleanup(patch.stop)

    def sample(self, pages=3):
        d = F.open()
        for i in range(pages):
            pg = d.new_page()
            text_field(pg, f"name{i}", f"Filled {i}")
            pg.add_highlight_annot(F.Rect(50, 120, 200, 140)).set_info(content=f"note {i}")
            pg.add_rect_annot(F.Rect(50, 200, 150, 260))
        p = os.path.join(self.tmp, "in.pdf")
        d.save(p)
        d.close()
        return p

    def view(self, path):
        v = DocumentView(path)
        self.addCleanup(v.close_doc)
        return v

    @staticmethod
    def kinds(doc, i):
        return sorted(k for _x, k, *_ in doc[i].annot_xrefs())

    def saved(self, v):
        out = os.path.join(self.tmp, "out.pdf")
        v.save(out)
        return out

    def test_all_pages_burns_every_field_and_keeps_markups(self):
        v = self.view(self.sample())
        v.flatten(None, annots=False)
        for i in range(3):
            self.assertEqual(self.kinds(v.doc, i),
                             sorted([F.PDF_ANNOT_SQUARE, F.PDF_ANNOT_HIGHLIGHT]))
            self.assertIn(f"Filled {i}", v.doc[i].get_text())
        out = self.saved(v)
        with F.open(out) as d:
            self.assertFalse(d.is_form_pdf)
            self.assertEqual([a.info["content"] for a in d[1].annots()
                              if a.type[0] == F.PDF_ANNOT_HIGHLIGHT], ["note 1"])

    def test_current_page_leaves_the_other_pages_fillable(self):
        v = self.view(self.sample())
        v.flatten([1], annots=False)
        self.assertEqual([w.field_name for w in v.doc[1].widgets()], [])
        self.assertIn("Filled 1", v.doc[1].get_text())
        self.assertEqual(len(list(v.doc[1].annots())), 2)
        out = self.saved(v)
        with F.open(out) as d:
            self.assertTrue(d.is_form_pdf)
            self.assertEqual([w.field_name for w in d[0].widgets()], ["name0"])
            self.assertEqual([w.field_name for w in d[2].widgets()], ["name2"])
            self.assertEqual(d[2].first_widget.field_value, "Filled 2")
        # another program reads the same form: the burned field is gone from it
        fields = pypdf.PdfReader(out).get_fields() or {}
        self.assertEqual(sorted(fields), ["name0", "name2"])

    def test_a_radio_group_across_pages_keeps_its_other_buttons(self):
        d = F.open()
        for i in range(2):
            pg = d.new_page()
            radio(pg, "choice", i == 0, 100)
            text_field(pg, f"t{i}", "x", 200)
        p = os.path.join(self.tmp, "radio.pdf")
        d.save(p)
        d.close()
        v = self.view(p)
        before = {w.field_name for w in v.doc[1].widgets()}
        v.flatten([0], annots=False)
        self.assertEqual({w.field_name for w in v.doc[1].widgets()}, before)
        out = self.saved(v)
        fields = pypdf.PdfReader(out).get_fields() or {}
        self.assertIn("t1", fields)
        self.assertNotIn("t0", fields)
        self.assertIn("choice", fields)
        with F.open(out) as d2:
            self.assertEqual(len(list(d2[0].widgets())), 0)
            self.assertEqual({w.field_name for w in d2[1].widgets()}, before)

    def test_undo_gives_back_the_fields(self):
        v = self.view(self.sample())
        v.flatten([0], annots=False)
        v.undo()
        self.assertEqual([w.field_name for w in v.doc[0].widgets()], ["name0"])
        out = self.saved(v)
        self.assertEqual(sorted(pypdf.PdfReader(out).get_fields()),
                         ["name0", "name1", "name2"])

    def test_redaction_marks_stay_marks(self):
        d = F.open()
        pg = d.new_page()
        text_field(pg, "a", "secret")
        pg.add_redact_annot(F.Rect(50, 300, 200, 320))
        p = os.path.join(self.tmp, "red.pdf")
        d.save(p)
        d.close()
        v = self.view(p)
        v.flatten(None, annots=False)
        self.assertEqual(v.pending_redactions(), 1)


class FlattenWindow(unittest.TestCase):
    """Document > Flatten...: what to flatten and which pages."""

    def setUp(self):
        from kanzonas.main_window import MainWindow
        self.tmp = tempfile.mkdtemp()
        d = F.open()
        for i in range(2):
            pg = d.new_page()
            text_field(pg, f"f{i}", f"v{i}")
            pg.add_rect_annot(F.Rect(50, 200, 150, 260))
        self.path = os.path.join(self.tmp, "w.pdf")
        d.save(self.path)
        d.close()
        self.win = MainWindow()
        self.addCleanup(lambda: (setattr(self.win, "_close_confirmed", True), self.win.close()))
        self.win.open_file(self.path)
        APP.processEvents()

    def run_window(self, fields_only, current):
        from kanzonas import main_window as M

        def answer(dlg):
            (dlg.rb_fields if fields_only else dlg.rb_all_kinds).setChecked(True)
            dlg.pages.setCurrentIndex(1 if current else 0)
            return QDialog.Accepted

        with mock.patch.object(M.FlattenDialog, "exec", answer):
            self.win.flatten()
        return self.win.view().doc

    def test_fields_only_current_page(self):
        doc = self.run_window(True, True)
        self.assertEqual(len(list(doc[0].widgets())), 0)
        self.assertEqual(len(list(doc[1].widgets())), 1)
        self.assertEqual(len([a for a in doc[0].annots()]), 1)

    def test_everything_all_pages(self):
        doc = self.run_window(False, False)
        for i in range(2):
            self.assertEqual(list(doc[i].annot_xrefs()), [])

    def test_no_fields_disables_fields_only(self):
        from kanzonas.main_window import FlattenDialog
        dlg = FlattenDialog(self.win, has_fields=False)
        self.assertFalse(dlg.rb_fields.isEnabled())
        self.assertTrue(dlg.rb_all_kinds.isChecked())


if __name__ == "__main__":
    unittest.main()
