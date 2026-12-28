"""File > Document properties...: the title, author, subject and keywords are shown and
changed (one undo step), in the document information and in the XMP metadata when the file
has it; the facts about the file are shown; a protected file's properties can't be changed.
(Issue #212.)

    QT_QPA_PLATFORM=offscreen python -m unittest tests.test_doc_properties
"""
import datetime
import os
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import pymupdf  # noqa: E402
from PySide6.QtWidgets import QApplication, QDialog  # noqa: E402

APP = QApplication.instance() or QApplication([])

from kanzonas import doc_properties  # noqa: E402
from kanzonas.document_view import DocumentView  # noqa: E402
from kanzonas.pdfa import xmp_packet  # noqa: E402

OLD = {"title": "Old title", "author": "Ann", "subject": "Old subject", "keywords": "a, b",
       "creator": "Writer 7", "producer": "Maker 2", "creationDate": "D:20250102030405Z"}
NEW = {"title": "Pump & valve <manual>", "author": "Bo", "subject": "", "keywords": "pump; valve"}


def made_up(path, xmp=False, encrypt=False):
    d = pymupdf.open()
    d.new_page(width=612, height=792).insert_text((72, 72), "Hello")
    d.new_page(width=612, height=792)
    d.set_metadata(OLD)
    if xmp:
        d.set_xml_metadata(xmp_packet(OLD, 2))
    if encrypt:
        d.save(path, encryption=pymupdf.PDF_ENCRYPT_AES_256, owner_pw="owner",
               permissions=pymupdf.PDF_PERM_ACCESSIBILITY | pymupdf.PDF_PERM_COPY)
    else:
        d.save(path)
    d.close()
    return path


class Write(unittest.TestCase):
    def test_info_and_xmp_say_the_same(self):
        d = pymupdf.open()
        d.new_page()
        d.set_metadata(OLD)
        d.set_xml_metadata(xmp_packet(OLD, 2))
        now = datetime.datetime(2026, 12, 14, 9, 30, tzinfo=datetime.timezone.utc)
        doc_properties.write(d, NEW, now)
        m = d.metadata
        self.assertEqual((m["title"], m["author"], m["subject"], m["keywords"]),
                         ("Pump & valve <manual>", "Bo", "", "pump; valve"))
        # (the others stay; the modification date is now)
        self.assertEqual((m["creator"], m["producer"], m["creationDate"]),
                         ("Writer 7", "Maker 2", "D:20250102030405Z"))
        self.assertTrue(m["modDate"].startswith("D:20261214093000"))
        x = d.get_xml_metadata()
        self.assertIn("Pump &amp; valve &lt;manual&gt;", x)
        self.assertIn("<rdf:li>Bo</rdf:li>", x)
        self.assertNotIn("Ann", x)
        self.assertNotIn("Old subject", x)          # (an empty subject goes from both)
        self.assertNotIn("<dc:description>", x)
        self.assertIn("<pdf:Keywords>pump; valve</pdf:Keywords>", x)
        self.assertIn("<rdf:li>pump</rdf:li><rdf:li>valve</rdf:li>", x)
        self.assertIn("<xmp:ModifyDate>2026-12-14T09:30:00+00:00</xmp:ModifyDate>", x)
        self.assertEqual(x.count("<dc:title>"), 1)
        self.assertIn("<pdfaid:part>2</pdfaid:part>", x)    # (the rest of it stays)
        # (it's still XML a reader can read)
        import xml.dom.minidom
        body = x[x.index("<x:xmpmeta"):x.index("</x:xmpmeta>") + len("</x:xmpmeta>")]
        xml.dom.minidom.parseString(body)

    def test_no_xmp_is_made_when_the_file_has_none(self):
        d = pymupdf.open()
        d.new_page()
        d.set_metadata(OLD)
        doc_properties.write(d, NEW)
        self.assertEqual(d.metadata["title"], NEW["title"])
        self.assertFalse((d.get_xml_metadata() or "").strip())


class Dialog(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.views = []
        self.addCleanup(self.close_views)

    def close_views(self):
        for v in self.views:
            v.dirty = False
            v.close_doc()
            v.hide()
            v.deleteLater()
        APP.processEvents()

    def view(self, **kw):
        v = DocumentView(made_up(os.path.join(self.tmp, "d%d.pdf" % len(self.views)), **kw))
        self.views.append(v)
        return v

    def typed(self, values):
        """PropertiesDialog.exec, as if values were typed and OK pressed."""
        def run(dlg):
            for k, val in values.items():
                dlg.edits[k].setText(val)
            return QDialog.Accepted
        return mock.patch.object(doc_properties.PropertiesDialog, "exec", run)

    def test_shows_the_properties_and_changes_them_in_one_undo_step(self):
        v = self.view(xmp=True)
        dlg = doc_properties.PropertiesDialog(None, v)
        self.assertEqual({k: e.text() for k, e in dlg.edits.items()},
                         {k: OLD[k] for k in doc_properties.EDITABLE})
        facts = dict(doc_properties.facts(v))
        self.assertEqual(facts["Pages"], "2")
        self.assertEqual(facts["Page size"], "8.5 x 11 in (216 x 279 mm)")
        self.assertEqual(facts["Application"], "Writer 7")
        self.assertEqual(facts["PDF producer"], "Maker 2")
        self.assertEqual(facts["Security"], "None")
        self.assertEqual(facts["PDF/A"], "PDF/A-2")
        self.assertIn("bytes", facts["File size"])
        dlg.deleteLater()
        with self.typed(NEW):
            self.assertTrue(doc_properties.show(None, v))
        self.assertEqual(v.doc.metadata["title"], NEW["title"])
        self.assertIn("Pump &amp; valve", v.doc.get_xml_metadata())
        self.assertTrue(v.has_unsaved())
        v.undo()
        self.assertEqual(v.doc.metadata["title"], OLD["title"])
        self.assertEqual(v.doc.metadata["subject"], OLD["subject"])
        self.assertNotIn("Pump", v.doc.get_xml_metadata())
        v.redo()
        self.assertEqual(v.doc.metadata["title"], NEW["title"])
        # (saved and opened again)
        out = os.path.join(self.tmp, "saved.pdf")
        v.doc.save(out)
        d = pymupdf.open(out)
        self.assertEqual(d.metadata["author"], "Bo")
        d.close()

    def test_nothing_changed_makes_no_edit(self):
        v = self.view()
        with self.typed({}):
            self.assertFalse(doc_properties.show(None, v))
        self.assertFalse(v.has_unsaved())

    def test_a_protected_file_shows_its_properties_but_cant_change_them(self):
        v = self.view(encrypt=True)
        dlg = doc_properties.PropertiesDialog(None, v)
        self.assertTrue(all(e.isReadOnly() for e in dlg.edits.values()))
        self.assertEqual(dlg.edits["title"].text(), OLD["title"])
        sec = dict(doc_properties.facts(v))["Security"]
        self.assertIn("Encrypted", sec)
        self.assertIn("Printing", sec)
        self.assertNotIn("Copying", sec)
        dlg.deleteLater()
        with self.typed({"title": "Changed"}):
            self.assertFalse(doc_properties.show(None, v))
        self.assertEqual(v.doc.metadata["title"], OLD["title"])

    def test_fill_in_suggests_where_empty_or_junk_and_offers_the_rest(self):
        path = os.path.join(self.tmp, "Pump_Spec.pdf")
        d = pymupdf.open()
        page = d.new_page(width=612, height=792)
        page.insert_text((72, 80), "PUMP STATION UPGRADE", fontsize=24)
        for i in range(8):
            page.insert_text((72, 120 + 14 * i), "Body text of the report.", fontsize=10)
        d.set_metadata({"title": "Old title", "author": "Administrator"})
        d.save(path)
        d.close()
        v = DocumentView(path)
        self.views.append(v)
        dlg = doc_properties.PropertiesDialog(None, v)
        with mock.patch.object(doc_properties, "my_name", return_value="Keith L."):
            dlg.fill_in()
        # (its own title stays, the suggestion a click away; the junk author is replaced)
        self.assertEqual(dlg.edits["title"].text(), "Old title")
        self.assertIn("Pump Station Upgrade", dlg.notes["title"].text())
        self.assertEqual(dlg.edits["author"].text(), "Keith L.")
        dlg._take("title")
        self.assertEqual(dlg.edits["title"].text(), "Pump Station Upgrade")
        self.assertEqual(dlg.changed()["author"], "Keith L.")
        dlg.deleteLater()

    def test_fill_in_says_how_to_get_your_name_suggested(self):
        v = self.view()
        dlg = doc_properties.PropertiesDialog(None, v)
        with mock.patch.object(doc_properties, "my_name", return_value=""):
            dlg.fill_in()
        self.assertIn("Author name for markups", dlg.fill_note.text())
        self.assertEqual(dlg.edits["author"].text(), "Ann")
        dlg.deleteLater()


class Menu(unittest.TestCase):
    def test_in_the_file_menu(self):
        from kanzonas import main_window
        w = main_window.MainWindow()
        try:
            file_menu = w.menuBar().actions()[0].menu()
            self.assertIn(w.a_doc_props, file_menu.actions())
            self.assertFalse(w.a_doc_props.isEnabled())         # (no document open)
        finally:
            w.close()
            w.deleteLater()
            APP.processEvents()


if __name__ == "__main__":
    unittest.main()
