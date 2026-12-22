"""After the first signature in a document, "Protect signed document?" offers Just sign (Enter
and Escape) or Protect with a password..., with Don't ask again (the owner, 22 Dec 2026: "if I
want to just sign and not protect, it's not super intuitive"; a Yes/No question didn't say
which answer was just signing. The question stays).

    QT_QPA_PLATFORM=offscreen python -m unittest tests.test_protect_question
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

from kanzonas.main_window import MainWindow  # noqa: E402


def pump(n=8):
    for _ in range(n):
        APP.processEvents()


def make():
    d = pymupdf.open()
    d.new_page().insert_text((72, 120), "Sign below", fontsize=11)
    path = os.path.join(tempfile.mkdtemp(), "p.pdf")
    d.save(path)
    return path


class ProtectQuestion(unittest.TestCase):
    def setUp(self):
        self.w = w = MainWindow()
        self.addCleanup(self.close)
        w.settings.remove("ask_protect_signed")
        w.resize(1000, 800)
        w.show()
        pump()
        self.open()

    def open(self):
        self.w.open_file(make())
        pump()
        self.v = self.w.view()

    def close(self):
        box = getattr(self.w, "_protect_box", None)
        if box is not None:
            try:
                box.close()
            except RuntimeError:
                pass                    # (answered: deleted already)
        for v in (self.w.tabs.widget(i) for i in range(self.w.tabs.count())):
            v.dirty = False
        self.w._close_confirmed = True
        self.w.close()
        pump()

    def signed(self):
        """A signature was placed: the question, if it's asked."""
        self.w._protect_box = None
        self.v.signedDocument.emit()
        pump()
        return self.w._protect_box

    def answer(self, box, label, dont_ask=False):
        box.checkBox().setChecked(dont_ask)
        button = next(b for b in box.buttons() if b.text() == label)
        with mock.patch.object(self.w, "security_properties") as protect:
            button.click()
            pump()
        return protect.call_count

    def test_just_sign_is_the_default_and_protects_nothing(self):
        box = self.signed()
        self.assertIsNotNone(box)
        names = sorted(b.text() for b in box.buttons())
        self.assertEqual(names, ["Just sign", "Protect with a password..."])
        self.assertEqual(box.defaultButton().text(), "Just sign")
        self.assertEqual(box.escapeButton().text(), "Just sign")
        self.assertIn("Just sign", box.informativeText())
        self.assertEqual(self.answer(box, "Just sign"), 0)

    def test_protect_opens_the_password_window(self):
        self.assertEqual(self.answer(self.signed(), "Protect with a password..."), 1)

    def test_asked_once_per_document(self):
        self.answer(self.signed(), "Just sign")
        self.assertIsNone(self.signed())

    def test_dont_ask_again(self):
        self.answer(self.signed(), "Just sign", dont_ask=True)
        self.open()
        self.assertIsNone(self.signed())
        self.assertEqual(self.w.settings.value("ask_protect_signed"), "false")

    def test_asked_again_in_the_next_document_otherwise(self):
        self.answer(self.signed(), "Just sign")
        self.open()
        self.assertIsNotNone(self.signed())


if __name__ == "__main__":
    unittest.main()
