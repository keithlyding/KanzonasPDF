"""Digital signatures made and checked end to end (an outside audit, 22 Dec 2026, asked for
the signing path to be checked after each PyMuPDF update): a signature KanzonasPDF makes
validates; a byte changed in what it signed makes it invalid; a second signer keeps the first
valid; a change saved after signing shows as one; a signed file opens read-only.

Certificates are made here (self-signed, as Digital signature > Create my certificate makes
them); no signed file from elsewhere is used.

    QT_QPA_PLATFORM=offscreen python -m unittest tests.test_digital_signatures
"""
import os
import tempfile
import unittest

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import pymupdf  # noqa: E402
from PySide6.QtWidgets import QApplication  # noqa: E402

APP = QApplication.instance() or QApplication([])

try:
    import pyhanko  # noqa: F401
    HAVE_PYHANKO = True
except ImportError:          # (the build always has it; a bare checkout may not)
    HAVE_PYHANKO = False

from kanzonas import digisign  # noqa: E402


def plain_pdf(pages=2):
    d = pymupdf.open()
    for i in range(pages):
        p = d.new_page(width=595, height=842)
        p.insert_text((72, 72), "Page %d of the contract" % (i + 1), fontsize=14)
    return d.tobytes()


@unittest.skipUnless(HAVE_PYHANKO, "pyHanko isn't installed")
class Signatures(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.certs = {}
        for who in ("Ana Test", "Ben Test"):
            path = os.path.join(cls.tmp.name, who.split()[0] + ".p12")
            digisign.create_certificate(who, who.split()[0].lower() + "@example.com",
                                        "Testing", "pw", path)
            cls.certs[who] = digisign.load_signer(path, "pw")

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def signed(self, data, who="Ana Test", name="signed.pdf", **kw):
        out = os.path.join(self.tmp.name, name)
        digisign.sign(data, out, self.certs[who], reason="Approved", **kw)
        with open(out, "rb") as f:
            return f.read()

    def test_a_signature_validates(self):
        data = self.signed(plain_pdf())
        (r,) = digisign.validate(data)
        self.assertTrue(r["intact"], r)
        self.assertFalse(r["modified"], r)
        self.assertTrue(r["ok"], r)
        self.assertEqual(r["name"], "Ana Test")
        self.assertEqual(r["email"], "ana@example.com")
        self.assertEqual(r["reason"], "Approved")
        self.assertIsNotNone(r["time"])
        self.assertFalse(r["trusted"])          # (self-signed, not trusted here yet)
        self.assertIn("unchanged since signing", r["summary"])
        # the file itself is still a good PDF, with its text
        with pymupdf.open("pdf", data) as d:
            self.assertIn("Page 2 of the contract", d[1].get_text())

    def test_trusting_the_certificate_confirms_the_identity(self):
        data = self.signed(plain_pdf(), name="trust.pdf")
        (r,) = digisign.validate(data)
        digisign.trust(r["fingerprint"])
        (r,) = digisign.validate(data)
        self.assertTrue(r["trusted"])
        self.assertIn("identity confirmed", r["summary"])

    def test_a_byte_changed_in_what_was_signed_makes_it_invalid(self):
        data = self.signed(plain_pdf(), name="tamper.pdf")
        start = data.index(b"/ByteRange")
        spot = data.rindex(b"595", 0, start)            # (a page size, before the signature)
        bad = data[:spot] + b"594" + data[spot + 3:]
        (r,) = digisign.validate(bad)
        self.assertFalse(r["intact"], r)
        self.assertFalse(r["ok"])
        self.assertIn("INVALID", r["summary"])

    def test_a_second_signer_keeps_the_first_valid(self):
        once = self.signed(plain_pdf(), name="one.pdf")
        twice = self.signed(once, who="Ben Test", name="two.pdf")
        self.assertTrue(twice.startswith(once))          # (added to the file as it was)
        results = digisign.validate(twice)
        self.assertEqual([r["name"] for r in results], ["Ana Test", "Ben Test"])
        for r in results:
            self.assertTrue(r["ok"], r)

    def test_a_change_saved_after_signing_shows(self):
        for lock in (False, True):
            with self.subTest(lock=lock):
                data = self.signed(plain_pdf(), name="changed%d.pdf" % lock, lock=lock)
                path = os.path.join(self.tmp.name, "after%d.pdf" % lock)
                with open(path, "wb") as f:
                    f.write(data)
                with pymupdf.open(path) as d:
                    d[0].add_rect_annot((100, 100, 200, 150))
                    d.saveIncr()
                with open(path, "rb") as f:
                    after = f.read()
                self.assertTrue(after.startswith(data))
                (r,) = digisign.validate(after)
                self.assertTrue(r["intact"], r)          # (what it signed is untouched)
                self.assertTrue(r["modified"], r)
                self.assertFalse(r["ok"])
                self.assertIn("changes were made after signing", r["summary"])

    def test_a_signed_file_opens_read_only_and_says_it_is_valid(self):
        from kanzonas.document_view import DocumentView
        data = self.signed(plain_pdf(), name="open.pdf")
        path = os.path.join(self.tmp.name, "open.pdf")
        view = DocumentView(path)
        self.addCleanup(view.close_doc)
        view.check_digital_signatures()
        self.assertTrue(view.read_only)
        self.assertTrue(all(r["ok"] for r in view.sig_results))
        # signing again starts from the file as it is, so the first signature stays valid
        self.assertEqual(view.signing_bytes(), data)


if __name__ == "__main__":
    unittest.main()
