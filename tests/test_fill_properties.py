"""Filling in document properties (File > Document properties > Fill in, and Batch's Set
document properties): the suggested title, author and kind of document, what counts as junk,
what's kept, and the review before a batch run. Every PDF here is made up."""

import os
import shutil
import tempfile
import unittest
from unittest import mock

import pymupdf

from kanzonas import batch as B
from kanzonas import doc_properties as P


def _pdf(path, lines, size=(612, 792), meta=None, pages=1, big=None):
    """A PDF at path: big (a heading, 24 pt) then lines (10 pt) on its first page."""
    doc = pymupdf.open()
    for n in range(pages):
        page = doc.new_page(width=size[0], height=size[1])
        y = 40
        if big and n == 0:
            for t in big if isinstance(big, list) else [big]:
                page.insert_text((36, y + 24), t, fontsize=24)
                y += 30
        for t in lines:
            page.insert_text((36, y + 14), t, fontsize=10)
            y += 14
    if meta:
        doc.set_metadata(meta)
    doc.save(path)
    doc.close()
    return path


class Kinds(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.dir = tempfile.mkdtemp()

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.dir, ignore_errors=True)

    def kind(self, name, lines, **kw):
        path = _pdf(os.path.join(self.dir, name + ".pdf"), lines, **kw)
        with pymupdf.open(path) as doc:
            return P.kind_of(doc)

    def test_an_invoice(self):
        self.assertEqual(self.kind("inv", [
            "INVOICE", "Invoice No: 4471", "Bill to: Acme Supply", "Due date: 01/30/2027",
            "Widget  2  $40.00", "Subtotal $80.00", "Tax $6.40", "Amount due $86.40"]),
            "invoice")

    def test_a_till_receipt_by_its_narrow_page(self):
        self.assertEqual(self.kind("rcpt", [
            "CORNER MARKET", "Milk 3.49", "Bread 2.99", "TOTAL 6.48", "VISA ****1234"],
            size=(226, 600)), "receipt")

    def test_a_receipt_on_a_letter_page(self):
        self.assertEqual(self.kind("rcpt2", [
            "Receipt", "Cashier: Dana", "Subtotal $12.00", "Tax $0.96", "Total $12.96",
            "Cash $20.00", "Change $7.04", "Thank you!"]), "receipt")

    def test_a_business_card_by_its_size_with_no_text(self):
        self.assertEqual(self.kind("card", [], size=(252, 144), pages=2), "business card")

    def test_a_drawing_by_its_sheet_and_title_block(self):
        self.assertEqual(self.kind("dwg", ["SHEET 3 OF 9", "SCALE 1/4\" = 1'-0\"",
                                           "DRAWN BY: KL"], size=(1224, 792)), "drawing")

    def test_a_letter(self):
        self.assertEqual(self.kind("letter", ["Dear Ms. Lopez,", "Thank you for the visit.",
                                              "Sincerely,", "Pat"]), "letter")

    def test_plain_text_is_no_kind(self):
        self.assertEqual(self.kind("plain", ["The pump runs at 1,750 rpm.",
                                             "Check the seals every month."]), "")

    def test_the_word_alone_is_not_enough(self):
        self.assertEqual(self.kind("word", ["We will send the invoice next week."]), "")


class Suggestions(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.dir = tempfile.mkdtemp()

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.dir, ignore_errors=True)

    def test_junk(self):
        for t in ("", "  ", "Untitled", "untitled-3", "Document1", "Microsoft Word - Spec.docx",
                  "Drawing1.dwg", "C:\\Jobs\\spec.pdf", "Book1", "---"):
            self.assertTrue(P.is_junk("title", t), t)
        for t in ("Pump Specification", "First Floor Plan", "Invoice 4471"):
            self.assertFalse(P.is_junk("title", t), t)
        for a in ("Administrator", "user", "DESKTOP-4K2J9QX", "Microsoft Office User"):
            self.assertTrue(P.is_junk("author", a), a)
        self.assertFalse(P.is_junk("author", "Keith L."))
        self.assertFalse(P.is_junk("keywords", "pump"))

    def test_the_title_is_the_first_pages_heading(self):
        path = _pdf(os.path.join(self.dir, "x_1.pdf"), ["Body text."] * 20,
                    big=["PUMP STATION UPGRADE", "PHASE 2"])
        with pymupdf.open(path) as doc:
            self.assertEqual(P.heading(doc[0]), "Pump Station Upgrade Phase 2")

    def test_no_heading_falls_back_to_the_files_name(self):
        path = _pdf(os.path.join(self.dir, "Pump_Spec_rev2.pdf"), ["Body text."] * 5)
        with pymupdf.open(path) as doc:
            self.assertEqual(P.suggestions(doc, path).get("title"), "Pump Spec rev2")
        path = _pdf(os.path.join(self.dir, "Document1.pdf"), ["Body text."] * 5)
        with pymupdf.open(path) as doc:
            self.assertNotIn("title", P.suggestions(doc, path))

    def test_the_author_is_the_name_set_for_markups_only(self):
        path = _pdf(os.path.join(self.dir, "a.pdf"), ["x"])
        with pymupdf.open(path) as doc:
            with mock.patch.object(P, "my_name", return_value="Keith L."):
                self.assertEqual(P.suggestions(doc, path)["author"], "Keith L.")
            with mock.patch.object(P, "my_name", return_value=""):
                self.assertNotIn("author", P.suggestions(doc, path))
            with mock.patch.object(P, "my_name", return_value="Administrator"):
                self.assertNotIn("author", P.suggestions(doc, path))

    def test_what_is_kept_and_what_is_offered(self):
        meta = {"title": "Pump Spec", "author": "Administrator", "keywords": "pump, 2026"}
        sug = {"title": "Pump Station", "author": "Keith L.", "keywords": "Invoice"}
        got = {k: (now, new, apply) for k, now, new, apply in P.changes(meta, {}, "missing", sug)}
        self.assertEqual(got["title"], ("Pump Spec", "Pump Station", False))   # offered
        self.assertEqual(got["author"], ("Administrator", "Keith L.", True))   # junk replaced
        self.assertEqual(got["keywords"], ("pump, 2026", "pump, 2026, Invoice", True))
        got = {k: apply for k, _n, _w, apply in P.changes(meta, {}, "replace", sug)}
        self.assertTrue(got["title"])
        # (typed wins over suggested; a keyword already there isn't added twice)
        got = P.changes({"keywords": "pump;invoice"}, {"title": "Case 12"}, "missing", sug)
        self.assertEqual([(k, new) for k, _n, new, _a in got if k != "author"],
                         [("title", "Case 12")])


class InTheBatch(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.mkdtemp()
        self.inv = _pdf(os.path.join(self.dir, "inv.pdf"), [
            "Invoice No: 4471", "Bill to: Acme", "Amount due $86.40", "Tax $6.40",
            "Subtotal $80.00"], big="Acme Invoice", meta={"title": "Untitled"})
        self.kept = _pdf(os.path.join(self.dir, "kept.pdf"), ["Body."] * 5, big="Big Heading",
                         meta={"title": "My Own Title", "author": "Pat"})
        self.out = os.path.join(self.dir, "out")
        os.makedirs(self.out)

    def tearDown(self):
        shutil.rmtree(self.dir, ignore_errors=True)

    def run_batch(self, opts, reviewed=None):
        st = B.step("properties", **opts)
        b = B.Batch([self.inv, self.kept], [st], {"mode": "folder", "folder": self.out,
                                                  "keep_structure": False}, reviewed=reviewed)
        b.run_all()
        for r in b.results:
            self.assertEqual(r.status, B.DONE, r.details())
        return {os.path.basename(r.path): pymupdf.open(r.outputs[0]).metadata
                for r in b.results}

    def test_fill_in_only_whats_missing(self):
        with mock.patch.object(P, "my_name", return_value="Keith L."):
            m = self.run_batch({})
        self.assertEqual(m["inv.pdf"]["title"], "Acme Invoice")
        self.assertEqual(m["inv.pdf"]["author"], "Keith L.")
        self.assertEqual(m["inv.pdf"]["keywords"], "Invoice")
        self.assertEqual(m["kept.pdf"]["title"], "My Own Title")
        self.assertEqual(m["kept.pdf"]["author"], "Pat")

    def test_replace(self):
        with mock.patch.object(P, "my_name", return_value="Keith L."):
            m = self.run_batch({"mode": "replace"})
        self.assertEqual(m["kept.pdf"]["title"], "Big Heading")
        self.assertEqual(m["kept.pdf"]["author"], "Keith L.")

    def test_the_review_lists_and_the_run_writes_what_was_ticked(self):
        o = B.step("properties")["options"]
        with mock.patch.object(P, "my_name", return_value=""):
            rows = {k: apply for k, _n, _w, apply in B.review_rows(self.kept, o)}
        self.assertEqual(rows, {"title": False})            # offered, not ticked
        m = self.run_batch({}, reviewed={self.inv: {"title": "Edited"}, self.kept: {}})
        self.assertEqual(m["inv.pdf"]["title"], "Edited")
        self.assertEqual(m["inv.pdf"]["keywords"], "")      # unticked: left as it was
        self.assertEqual(m["kept.pdf"]["title"], "My Own Title")

    def test_a_recipe_from_before_still_replaces(self):
        st = B.normalized([{"kind": "properties", "options": {"title": "{name}"}}])[0]
        self.assertEqual((st["options"]["mode"], st["options"]["suggest"],
                          st["options"]["review"]), ("replace", False, False))
        new = B.normalized([B.step("properties")])[0]["options"]
        self.assertEqual((new["mode"], new["suggest"], new["review"]), ("missing", True, True))

    def test_suggest_alone_is_enough_to_run(self):
        self.assertEqual(B.check_steps([B.step("properties")]), [])
        self.assertTrue(B.check_steps([B.step("properties", suggest=False)]))



class ReviewWindow(unittest.TestCase):
    def test_ticked_and_edited_values_are_what_runs(self):
        os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        from PySide6.QtCore import Qt
        from PySide6.QtWidgets import QApplication
        QApplication.instance() or QApplication([])
        from kanzonas.batch_ui import ReviewDialog
        dlg = ReviewDialog(None, {"/x/a.pdf": [("title", "", "Pump Spec", True),
                                               ("author", "Pat", "Keith L.", False)],
                                  "/x/b.pdf": []})
        self.assertEqual(dlg.chosen(), {"/x/a.pdf": {"title": "Pump Spec"}, "/x/b.pdf": {}})
        dlg.tree.topLevelItem(0).setText(3, "Pump Specification")
        dlg.tree.topLevelItem(1).setCheckState(0, Qt.Checked)
        self.assertEqual(dlg.chosen()["/x/a.pdf"],
                         {"title": "Pump Specification", "author": "Keith L."})
        dlg._tick_all(Qt.Unchecked)
        self.assertEqual(dlg.chosen()["/x/a.pdf"], {})
        dlg.deleteLater()


if __name__ == "__main__":
    unittest.main()
