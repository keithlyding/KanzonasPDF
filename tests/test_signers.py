"""Signing as: more than one person signs on one computer (the owner, 3 Dec 2026: "Both myself
and my wife use the same home computer, and we would both need our signatures (and initials
saved)"). Each person has their own signature, initials and PIN; Protect > Signing as picks
who signs, and everything that signs uses that person's. The first person's files are the
ones saved before there were people.

    QT_QPA_PLATFORM=offscreen python -m unittest tests.test_signers
"""
import os
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import pymupdf  # noqa: E402
from PySide6.QtWidgets import QApplication, QMessageBox  # noqa: E402

APP = QApplication.instance() or QApplication([])

from kanzonas import paths, signatures  # noqa: E402
from kanzonas.main_window import MainWindow, english_name  # noqa: E402


def pump(n=6):
    for _ in range(n):
        APP.processEvents()


def png(color):
    pix = pymupdf.Pixmap(pymupdf.csRGB, pymupdf.IRect(0, 0, 60, 20), 0)
    pix.set_rect(pix.irect, color)
    return pix.tobytes("png")


KEITH, WIFE = png((200, 0, 0)), png((0, 0, 200))
KEITH_I, WIFE_I = png((150, 0, 0)), png((0, 0, 150))


class Folder(unittest.TestCase):
    """Each test with its own empty signatures folder and no PIN remembered."""

    def setUp(self):
        self.folder = tempfile.mkdtemp()
        p = mock.patch.object(paths, "data_dir",
                              lambda sub="": os.path.join(self.folder, sub) if sub else self.folder)
        p.start()
        self.addCleanup(p.stop)
        os.makedirs(os.path.join(self.folder, "signatures"))
        pins = mock.patch.object(signatures.Session, "pins", {})
        pins.start()
        self.addCleanup(pins.stop)


class Storage(Folder):
    def test_the_signature_saved_before_people_is_the_first_persons(self):
        # (what 1.17.19 and before saved: the folder's own files and PIN check)
        signatures.store("signature", KEITH, "1234")
        signatures.set_pin("1234", "1234")
        self.assertEqual(signatures.people(), [signatures.FIRST])
        self.assertEqual(signatures.current(), signatures.FIRST)
        self.assertTrue(os.path.exists(os.path.join(self.folder, "signatures", "signature.kzsig")))
        self.assertTrue(signatures.has_pin())
        self.assertEqual(signatures.load("signature", "1234"), KEITH)

    def test_two_people_keep_their_own_signature_initials_and_pin(self):
        signatures.rename_person(signatures.FIRST, "Keith")
        signatures.store("signature", KEITH)
        signatures.store("initials", KEITH_I)
        wife = signatures.add_person("Ana")
        self.assertEqual(signatures.people(), [signatures.FIRST, wife])
        self.assertEqual(signatures.current(), signatures.FIRST)   # (adding doesn't switch)
        self.assertFalse(signatures.exists("signature", wife))
        signatures.store("signature", WIFE, who=wife)
        signatures.set_pin("9999", who=wife)
        self.assertFalse(signatures.has_pin())
        self.assertTrue(signatures.has_pin(wife))
        self.assertEqual(signatures.load("signature"), KEITH)
        with self.assertRaises(ValueError):
            signatures.load("signature", who=wife)          # (her PIN, not his)
        self.assertEqual(signatures.load("signature", "9999", wife), WIFE)
        self.assertFalse(signatures._pin_ok("0000", wife))
        signatures.set_current(wife)
        self.assertEqual(signatures.current(), wife)
        self.assertEqual(signatures.name(), "Ana")
        self.assertEqual(signatures.name(signatures.FIRST), "Keith")
        self.assertEqual(signatures.load("initials", who=signatures.FIRST), KEITH_I)

    def test_removing_a_person_deletes_theirs_and_signs_as_the_first(self):
        wife = signatures.add_person("Ana")
        signatures.store("signature", WIFE, who=wife)
        signatures.set_current(wife)
        signatures.Session.pins[wife] = "x"
        signatures.remove_person(wife)
        self.assertEqual(signatures.people(), [signatures.FIRST])
        self.assertEqual(signatures.current(), signatures.FIRST)
        self.assertNotIn(wife, signatures.Session.pins)
        self.assertFalse(os.path.exists(os.path.join(self.folder, "signatures", wife)))
        with self.assertRaises(ValueError):
            signatures.remove_person(signatures.FIRST)

    def test_the_first_persons_name_is_the_author_name_until_given(self):
        with mock.patch("kanzonas.annotations.author", return_value="kdoe"):
            self.assertEqual(signatures.name(), "kdoe")
            signatures.rename_person(signatures.FIRST, "Keith")
            self.assertEqual(signatures.name(), "Keith")


class Window(Folder):
    def setUp(self):
        super().setUp()
        signatures.rename_person(signatures.FIRST, "Keith")
        signatures.store("signature", KEITH)
        signatures.store("initials", KEITH_I)
        self.wife = signatures.add_person("Ana")
        signatures.store("signature", WIFE, who=self.wife)
        signatures.store("initials", WIFE_I, who=self.wife)
        self.w = w = MainWindow()
        self.addCleanup(self.close)
        w.resize(1200, 900)
        w.show()
        pump()
        d = pymupdf.open()
        d.new_page()
        path = os.path.join(tempfile.mkdtemp(), "a.pdf")
        d.save(path)
        w.open_file(path)
        pump()
        self.v = w.view()

    def close(self):
        self.w._close_confirmed = True
        self.w.close()
        pump()

    def placed(self, kind="signature"):
        return self.v.sig_images[kind][0]

    def signer_menu_names(self):
        self.w._fill_signer_menu()
        return [(a.text(), a.isChecked()) for a in self.w.signer_menu.actions()
                if a.isCheckable()]

    def test_signing_as_switches_whose_signature_is_placed(self):
        self.w.set_tool("signature")
        self.assertEqual(self.placed(), KEITH)
        self.w.set_signer(self.wife)        # (with the tool on: hers from now on)
        self.assertEqual(self.w.tool, "signature")
        self.assertEqual(self.placed(), WIFE)
        self.assertTrue(self.w._ensure_sig("initials"))
        self.assertEqual(self.placed("initials"), WIFE_I)
        self.w.set_signer(signatures.FIRST)
        self.assertEqual(self.placed(), KEITH)
        self.assertEqual(self.placed("initials"), WIFE_I)   # (until initials are used again)
        self.assertTrue(self.w._ensure_sig("initials"))
        self.assertEqual(self.placed("initials"), KEITH_I)

    def test_a_person_with_a_pin_is_asked_for_it_once(self):
        signatures.set_pin("4321", who=self.wife)
        asked = []

        def ask(_parent, prompt, who=None):
            asked.append(who)
            return "4321"
        with mock.patch("kanzonas.signatures.ask_pin", side_effect=ask):
            self.w.set_signer(self.wife)
            self.w.set_tool("signature")
            self.assertEqual(self.placed(), WIFE)
            self.assertEqual(asked, [self.wife])
            self.w.set_tool("hand")
            self.w.set_signer(signatures.FIRST)
            self.w.set_tool("signature")
            self.assertEqual(self.placed(), KEITH)
            self.w.set_signer(self.wife)
            self.assertEqual(self.placed(), WIFE)
        self.assertEqual(asked, [self.wife])                # (remembered, from the cache)

    def test_a_wrong_or_canceled_pin_leaves_the_tool(self):
        signatures.set_pin("4321", who=self.wife)
        self.w.set_tool("signature")
        with mock.patch("kanzonas.signatures.ask_pin", return_value=None):
            self.w.set_signer(self.wife)
        self.assertNotEqual(self.w.tool, "signature")
        self.assertEqual(self.placed(), KEITH)              # (hers wasn't given)

    def test_the_menu_and_the_button(self):
        self.assertEqual(self.signer_menu_names(), [("Keith", True), ("Ana", False)])
        self.assertEqual(self.w.a_signer.iconText(), "Keith")
        protect = next(a.menu() for a in self.w.menuBar().actions()
                       if english_name(a.text()) == "&Protect")
        self.assertIn(self.w.signer_menu, [a.menu() for a in protect.actions()])
        acts = [a for a in self.w.signer_menu.actions() if a.isCheckable()]
        acts[1].trigger()
        pump()
        self.assertEqual(signatures.current(), self.wife)
        self.assertEqual(self.w.a_signer.iconText(), "Ana")
        self.assertEqual(self.signer_menu_names(), [("Keith", False), ("Ana", True)])
        rest = [english_name(a.text()) for a in self.w.signer_menu.actions()
                if not a.isCheckable() and not a.isSeparator()]
        self.assertEqual(rest, ["&Add a person...", "&People and their signatures..."])

    def test_add_a_person(self):
        with mock.patch("kanzonas.main_window.QInputDialog.getText",
                        return_value=("  Sam  ", True)):
            self.w.add_signer()
        self.assertEqual(signatures.name(), "Sam")
        self.assertEqual(len(signatures.people()), 3)
        with mock.patch("kanzonas.main_window.QInputDialog.getText", return_value=("", True)):
            self.w.add_signer()                             # (no name: nobody added)
        self.assertEqual(len(signatures.people()), 3)

    def test_preferences_you(self):
        from kanzonas.preferences import PreferencesDialog
        dlg = PreferencesDialog(self.w)
        self.addCleanup(dlg.deleteLater)
        self.assertEqual(dlg.sections.list.item(dlg.you_index).text(), "You")
        self.assertEqual([dlg.signer.itemText(i) for i in range(dlg.signer.count())],
                         ["Keith", "Ana"])
        self.assertFalse(dlg.remove_signer_btn.isEnabled())     # (the first person)
        dlg.signer.setCurrentIndex(1)
        dlg._pick_signer(1)
        self.assertEqual(signatures.current(), self.wife)
        self.assertTrue(dlg.remove_signer_btn.isEnabled())
        with mock.patch("kanzonas.preferences.QMessageBox.question",
                        return_value=QMessageBox.Yes):
            dlg._remove_signer()
        self.assertEqual(signatures.people(), [signatures.FIRST])
        self.assertEqual(self.w.a_signer.iconText(), "Keith")
        self.assertEqual(dlg.signer.count(), 1)

    def test_a_field_signed_by_one_and_replaced_by_the_other(self):
        d = pymupdf.open()
        p = d.new_page()
        f = pymupdf.Widget()
        f.field_type = pymupdf.PDF_WIDGET_TYPE_SIGNATURE
        f.field_name = "Signature1"
        f.rect = pymupdf.Rect(72, 200, 272, 240)
        p.add_widget(f)
        path = os.path.join(tempfile.mkdtemp(), "field.pdf")
        d.save(path)
        self.w.open_file(path)
        pump()
        v = self.w.view()
        v._asked_protect = True             # (the "Protect signed document?" question)
        xref = next(x.xref for x in v.doc[0].widgets())

        def colors():
            pix = v.doc[0].get_pixmap(clip=pymupdf.Rect(72, 200, 272, 240), annots=False)
            return {pix.pixel(x, y) for x in range(0, pix.width, 3)
                    for y in range(0, pix.height, 3)}
        v.requestSignature.emit(0, xref)
        pump()
        self.assertIn((200, 0, 0), colors())
        self.w.set_signer(self.wife)
        with mock.patch("kanzonas.main_window.QMessageBox.question",
                        return_value=QMessageBox.Yes) as asked:
            v.requestSignature.emit(0, xref)
            pump()
        self.assertEqual(asked.call_count, 1)                # (signed already: asked first)
        seen = colors()
        self.assertIn((0, 0, 200), seen)
        self.assertNotIn((200, 0, 0), seen)

    def test_the_manual_describes_the_commands(self):
        from kanzonas import manual
        self.assertEqual(manual.missing_from_manual(self.w), [])
        text = manual._plain_manual()
        for name in ("signing as", "add a person...", "people and their signatures..."):
            self.assertIn(name, text)


if __name__ == "__main__":
    unittest.main()
