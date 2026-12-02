"""A Word form's checkboxes are Wingdings "q"s (the owner, 2 Dec 2026: lines of a Word form
rewritten had their boxes turn into the letter q, and the words after them shifted, so the
checkbox fields placed on the boxes covered the words). Rewritten, a Wingdings symbol is
written in Wingdings under its symbol table's code when a Wingdings can, else as the
Unicode symbol it is; never as the letter.

    QT_QPA_PLATFORM=offscreen python -m unittest discover -s tests -p test_wingdings_boxes.py -t .
"""
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import pymupdf  # noqa: E402
from PySide6.QtWidgets import QApplication  # noqa: E402

APP = QApplication.instance() or QApplication([])

from kanzonas import text_edit  # noqa: E402


def cut_down_font():
    """A TrueType font embedded as a Mac's Word cuts it down: no table from letters to its
    shapes (here a whole font with its letters table renamed), so it can't write new text."""
    data = bytearray(open(_any_ttf(), "rb").read())
    n = int.from_bytes(data[4:6], "big")
    for k in range(n):
        at = 12 + 16 * k
        if data[at:at + 4] == b"cmap":
            data[at:at + 4] = b"xmap"
    return bytes(data)


def _any_ttf():
    """A TrueType font file PyMuPDF ships (its Unicode fallback) or the system has."""
    from kanzonas import text_edit
    for path in text_edit._system_fonts().values():
        if str(path).lower().endswith(".ttf"):
            return path
    raise unittest.SkipTest("no TrueType font on this computer")


def word_form(path):
    """A line "<box> Cash <box> Check" as Word writes it: the boxes Wingdings "q"s, in a
    cut-down Wingdings embedded in the file."""
    d = pymupdf.open()
    p = d.new_page()
    data = cut_down_font()
    ff = d.get_new_xref()
    d.update_object(ff, "<<>>")
    d.update_stream(ff, data)
    d.xref_set_key(ff, "Length1", str(len(data)))
    p.insert_text((90, 100), "Cash", fontsize=12)
    p.insert_text((150, 100), "Check", fontsize=12)
    fd = d.get_new_xref()
    d.update_object(fd, "<</Type/FontDescriptor/FontName/AAAAAW+Wingdings-Regular/Flags 4"
                        "/FontBBox[0 -211 1359 899]/ItalicAngle 0/Ascent 899/Descent -211"
                        "/CapHeight 0/StemV 80/FontFile2 %d 0 R>>" % ff)
    fo = d.get_new_xref()
    d.update_object(fo, "<</Type/Font/Subtype/TrueType/BaseFont/AAAAAW+Wingdings-Regular"
                        "/FirstChar 113/LastChar 113/Widths[778]/FontDescriptor %d 0 R>>" % fd)
    t, res = d.xref_get_key(p.xref, "Resources")
    holder = int(res.split()[0]) if t == "xref" else p.xref
    key = "Font/WD" if t == "xref" else "Resources/Font/WD"
    t2, fonts = d.xref_get_key(holder, key.rsplit("/", 1)[0])
    if t2 == "xref":
        d.xref_set_key(int(fonts.split()[0]), "WD", "%d 0 R" % fo)
    else:
        d.xref_set_key(holder, key, "%d 0 R" % fo)
    c = d.get_new_xref()
    d.update_object(c, "<<>>")
    d.update_stream(c, b"BT /WD 12 Tf 78 742 Td (q) Tj 60 0 Td (q) Tj ET")
    t, cont = d.xref_get_key(p.xref, "Contents")
    d.xref_set_key(p.xref, "Contents", "[%s %d 0 R]" % (cont.strip("[]"), c))
    d.save(path)


class WordFormBoxes(unittest.TestCase):
    def setUp(self):
        path = os.path.join(tempfile.mkdtemp(), "form.pdf")
        word_form(path)
        self.doc = pymupdf.open(path)
        self.page = self.doc[0]
        self.addCleanup(self.doc.close)

    def box_span(self):
        for _r, ln in text_edit.text_lines(self.page):
            for sp in ln["spans"]:
                if "Wingdings" in sp["font"]:
                    return ln, sp
        self.fail("no Wingdings box on the page")

    def assert_box(self, ch, font):
        # (Wingdings' own box under its symbol table's code, or the Unicode box)
        self.assertTrue(ch == "\u2751" or (ord(ch) == 0xF071 and "ingdings" in font.lower()),
                        (ch, font))

    def test_a_wingdings_box_is_written_as_a_box(self):
        _ln, sp = self.box_span()
        self.assertEqual(sp["text"], "q")                       # (as Word wrote it)
        found, text = text_edit._font_for(self.page, sp, "q")
        self.assertEqual(len(text), 1)
        self.assert_box(text, found[0] if found else "")

    def test_a_line_rewritten_keeps_its_boxes(self):
        from kanzonas import text_styles
        ln, _sp = self.box_span()
        st = text_styles.read_line(self.page, ln)
        fonts, text, keys = text_styles.resolve_all(self.page, st.text, st.keys)
        self.assertNotIn("q", text)
        for ch, k in zip(text, keys):
            if not ch.isspace() and ch not in "CashCheck":
                self.assert_box(ch, fonts[k].name if fonts[k].name else "")


if __name__ == "__main__":
    unittest.main()
