"""A signature field is signed once (the owner, 3 Dec 2026: "I think I can continually click
inside of a signature field. It should only let me do it once, and if I try to do it again, ask
to overwrite it"): signing a signed field asks first; No leaves it as it is, Yes takes the old
signature out and puts the new one in, as one undo step. A field signed before this (no mark
on it) counts as signed when a picture lies in it.

    QT_QPA_PLATFORM=offscreen python -m unittest tests.test_sign_once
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


def png(color):
    pix = pymupdf.Pixmap(pymupdf.csRGB, pymupdf.IRect(0, 0, 60, 20), 0)
    pix.set_rect(pix.irect, color)
    return pix.tobytes("png")


SIG_A, SIG_B = png((200, 0, 0)), png((0, 0, 200))


def make(rotation=0, presigned=False):
    d = pymupdf.open()
    p = d.new_page()
    p.insert_text((72, 120), "Sign here, and leave this picture alone:", fontsize=11)
    p.insert_image((300, 400, 360, 420), stream=png((0, 160, 0)))     # (not in a field)
    for name, rect in (("Signature1", (72, 200, 272, 240)), ("Initials1", (72, 300, 132, 330))):
        w = pymupdf.Widget()
        w.field_type = pymupdf.PDF_WIDGET_TYPE_SIGNATURE
        w.field_name = name
        w.rect = pymupdf.Rect(rect)
        p.add_widget(w)
    if presigned:       # (signed by an older version: a picture in the field, no mark)
        p.insert_image((80, 205, 200, 235), stream=png((90, 90, 90)))
    p.set_rotation(rotation)
    path = os.path.join(tempfile.mkdtemp(), "sign.pdf")
    d.save(path)
    return path


class SignOnce(unittest.TestCase):
    def open(self, **kw):
        self.w = w = MainWindow()
        self.addCleanup(self.close)
        w.resize(1200, 900)
        w.show()
        pump()
        w.open_file(make(**kw))
        pump()
        self.v = w.view()
        self.v._asked_protect = True        # (the "Protect signed document?" question)
        self.sig = {"signature": SIG_A, "initials": SIG_A}
        get = mock.patch("kanzonas.signatures.get_image",
                         side_effect=lambda _parent, kind: self.sig[kind])
        get.start()
        self.addCleanup(get.stop)
        self.asked = []

    def close(self):
        self.w._close_confirmed = True
        self.w.close()
        pump()

    def field(self, name):
        return next(w.xref for w in self.v.doc[0].widgets() if w.field_name == name)

    def sign(self, name, answer=QMessageBox.Yes):
        def question(_parent, title, text, *a, **k):
            self.asked.append(text)
            return answer
        with mock.patch("kanzonas.main_window.QMessageBox.question", side_effect=question):
            self.v.requestSignature.emit(0, self.field(name))
        pump()

    def pictures(self):
        """(xref, rect) of the page's pictures, by position."""
        return sorted(((i["xref"], tuple(round(c) for c in i["bbox"]))
                       for i in self.v.doc[0].get_image_info(xrefs=True)), key=lambda t: t[1])

    def colors_in(self, rect):
        """The colors drawn in rect (displayed coordinates)."""
        pix = self.v.doc[0].get_pixmap(clip=rect, annots=False)
        return {pix.pixel(x, y) for x in range(0, pix.width, 3) for y in range(0, pix.height, 3)}

    def test_a_second_click_asks_and_no_leaves_it(self):
        self.open()
        self.sign("Signature1")
        self.assertEqual(self.asked, [])
        once = self.pictures()
        self.assertEqual(len(once), 2)
        self.sig["signature"] = SIG_B
        self.w._sig_cache.clear()
        self.sign("Signature1", QMessageBox.No)
        self.assertEqual(self.asked, ["This field is already signed. Replace the signature?"])
        self.assertEqual(self.pictures(), once)
        self.assertNotIn((0, 0, 200), self.colors_in(pymupdf.Rect(72, 200, 272, 240)))

    def test_yes_replaces_it_in_one_undo_step(self):
        self.open()
        self.sign("Signature1")
        self.sig["signature"] = SIG_B
        self.w._sig_cache.clear()
        self.sign("Signature1")
        self.assertEqual(len(self.asked), 1)
        self.assertEqual(len(self.pictures()), 2)       # (the green one, and the new one)
        seen = self.colors_in(pymupdf.Rect(72, 200, 272, 240))
        self.assertIn((0, 0, 200), seen)
        self.assertNotIn((200, 0, 0), seen)
        self.assertIn((0, 160, 0), self.colors_in(pymupdf.Rect(300, 400, 360, 420)))
        self.sign("Signature1", QMessageBox.No)         # (still signed: asks again)
        self.assertEqual(len(self.asked), 2)
        self.v.undo()
        pump()
        self.assertIn((200, 0, 0), self.colors_in(pymupdf.Rect(72, 200, 272, 240)))
        self.v.undo()
        pump()
        self.assertEqual(len(self.pictures()), 1)
        self.sign("Signature1")                         # (unsigned again: no question)
        self.assertEqual(len(self.asked), 2)

    def test_initials_field_and_a_field_signed_before(self):
        self.open(presigned=True)
        self.sign("Initials1")
        self.assertEqual(self.asked, [])
        self.sign("Initials1", QMessageBox.No)
        self.assertEqual(self.asked[-1], "This field already has initials. Replace them?")
        self.sign("Signature1")                         # (an older signature in it)
        self.assertEqual(self.asked[-1], "This field is already signed. Replace the signature?")
        seen = self.colors_in(pymupdf.Rect(72, 200, 272, 240))
        self.assertIn((200, 0, 0), seen)
        self.assertNotIn((90, 90, 90), seen)

    def test_a_turned_page(self):
        self.open(rotation=90)
        self.sign("Signature1")
        self.sign("Signature1")
        self.assertEqual(len(self.asked), 1)
        self.assertEqual(len(self.pictures()), 2)

    def test_saved_and_opened_again(self):
        self.open()
        self.sign("Signature1")
        out = os.path.join(tempfile.mkdtemp(), "signed.pdf")
        self.v.doc.save(out, garbage=4)                 # (objects renumbered)
        d = pymupdf.open(out)
        w = next(x for x in d[0].widgets() if x.field_name == "Signature1")
        kind, val = d.xref_get_key(w.xref, "KZSigned")
        self.assertEqual(kind, "xref")
        self.assertIn(int(val.split()[0]), {i["xref"] for i in d[0].get_image_info(xrefs=True)})


if __name__ == "__main__":
    unittest.main()
