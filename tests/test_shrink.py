"""Compress without losing anything that shows (kanzonas/shrink.py): a picture shown only in part
keeps only that part, its pixels copied exactly and drawn where they were; a picture also drawn
where the page's drawing doesn't lead (a markup's appearance) is left whole; "Same quality"
doesn't lower any picture's resolution; the message's size breakdown.

    QT_QPA_PLATFORM=offscreen python -m unittest discover -s tests -p "test_shrink.py" -t .
"""
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import numpy as np  # noqa: E402
import pymupdf  # noqa: E402
from PySide6.QtWidgets import QApplication  # noqa: E402

APP = QApplication.instance() or QApplication([])

from kanzonas import page_tools, shrink  # noqa: E402

W, H = 1200, 900


def _picture(doc, seed=1):
    """A picture of noise (W x H, RGB), the hardest kind to shrink: its xref."""
    rng = np.random.default_rng(seed)
    x = doc.get_new_xref()
    doc.update_object(x, f"<< /Type /XObject /Subtype /Image /Width {W} /Height {H} "
                         "/ColorSpace /DeviceRGB /BitsPerComponent 8 >>")
    doc.update_stream(x, rng.integers(0, 256, (H, W, 3), np.uint8).tobytes(), compress=True)
    return x


def pasted(bbox="100 50 400 250"):
    """A page showing a W x H picture at one pixel per point, through a form whose box shows
    only its part in bbox (as a capture pasted by 1.17.26 to 1.17.29 did): PDF bytes."""
    doc = pymupdf.open()
    page = doc.new_page(width=600, height=400)
    x = _picture(doc)
    f = doc.get_new_xref()
    doc.update_object(f, f"<< /Type /XObject /Subtype /Form /BBox [{bbox}] "
                         f"/Resources << /XObject << /I {x} 0 R >> >> >>")
    doc.update_stream(f, b"q 1200 0 0 900 -300 -400 cm /I Do Q")
    doc.xref_set_key(page.xref, "Resources", f"<< /XObject << /F {f} 0 R >> >>")
    c = doc.get_new_xref()
    doc.update_object(c, "<<>>")
    doc.update_stream(c, b"q 1 0 0 1 0 0 cm (a (Do) \\) b) Tj /F Do Q")
    doc.xref_set_key(page.xref, "Contents", f"{c} 0 R")
    return doc.tobytes(garbage=3)


def whole_page():
    """A page with a 600 dpi picture over all of it: PDF bytes."""
    doc = pymupdf.open()
    page = doc.new_page(width=144, height=108)
    x = _picture(doc, 2)
    doc.xref_set_key(page.xref, "Resources", f"<< /XObject << /I {x} 0 R >> >>")
    c = doc.get_new_xref()
    doc.update_object(c, "<<>>")
    doc.update_stream(c, b"q 144 0 0 108 0 0 cm /I Do Q")
    doc.xref_set_key(page.xref, "Contents", f"{c} 0 R")
    return doc.tobytes(garbage=3)


def pixels(data, dpi=72):
    pm = pymupdf.open("pdf", data)[0].get_pixmap(dpi=dpi)
    return np.frombuffer(pm.samples, np.uint8)


def sizes(data):
    """(width, height) of every picture in the PDF."""
    doc = pymupdf.open("pdf", data)
    return sorted((int(doc.xref_get_key(x, "Width")[1]), int(doc.xref_get_key(x, "Height")[1]))
                  for x in range(1, doc.xref_length())
                  if doc.xref_get_key(x, "Subtype")[1] == "/Image")


class Cut(unittest.TestCase):
    def about(self, got, w, h):
        """One picture, w x h pixels and the pixel kept around them (one more where the
        edge falls a hair past a pixel's)."""
        self.assertEqual(len(got), 1)
        self.assertTrue(w + 2 <= got[0][0] <= w + 3 and h + 2 <= got[0][1] <= h + 3, got)

    def cut(self, data):
        doc = pymupdf.open("pdf", data)
        n = shrink.cut_hidden(doc)
        return n, doc.tobytes(garbage=3)

    def test_a_picture_shown_in_part_keeps_exactly_that_part(self):
        data = pasted()
        n, out = self.cut(data)
        self.assertEqual(n, 1)
        # the 300 x 200 part in the box (and a pixel around it), not the whole 1200 x 900
        self.about(sizes(out), 300, 200)
        self.assertLess(len(out), len(data) / 10)
        # at one pixel per point every pixel lands where it was
        self.assertTrue(np.array_equal(pixels(data), pixels(out)))

    def test_the_page_edges_hide_too(self):
        # the form shows all of it, but only its 600 x 400 points on the page show
        n, out = self.cut(pasted("-300 -400 900 500"))
        self.assertEqual(n, 1)
        self.about(sizes(out), 600, 400)

    def test_a_picture_that_doesnt_show_at_all_keeps_one_pixel(self):
        n, out = self.cut(pasted("2000 2000 2100 2100"))
        self.assertEqual(n, 1)
        self.assertEqual(sizes(out), [(1, 1)])

    def test_a_picture_shown_whole_is_left_as_it_is(self):
        n, out = self.cut(whole_page())
        self.assertEqual(n, 0)
        self.assertEqual(sizes(out), [(W, H)])

    def test_a_picture_also_in_a_markup_is_left_whole(self):
        doc = pymupdf.open("pdf", pasted())
        page = doc[0]
        annot = page.add_rect_annot(pymupdf.Rect(10, 10, 60, 60))
        ap = int(doc.xref_get_key(annot.xref, "AP/N")[1].split()[0])
        image = next(x for x in range(1, doc.xref_length())
                     if doc.xref_get_key(x, "Subtype")[1] == "/Image")
        doc.xref_set_key(ap, "Resources", f"<< /XObject << /I {image} 0 R >> >>")
        doc.update_stream(ap, b"q 50 0 0 50 0 0 cm /I Do Q")
        self.assertEqual(shrink.cut_hidden(doc), 0)
        self.assertEqual(sizes(doc.tobytes()), [(W, H)])

    def test_strings_and_inline_pictures_are_read_past(self):
        ops = [v for k, v in shrink._tokens(
            b"BT (a (Do) \\) b) Tj ET BI /W 1 /H 1 /CS /G /BPC 8 ID \x00 EI /F Do") if k == "op"]
        self.assertEqual(ops, [b"BT", b"Tj", b"ET", b"Do"])


class Compress(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.mkdtemp()
        self.out = os.path.join(self.dir, "small.pdf")

    def tearDown(self):
        for f in os.listdir(self.dir):
            os.remove(os.path.join(self.dir, f))
        os.rmdir(self.dir)

    def test_same_quality_keeps_the_resolution_and_the_others_lower_it(self):
        data = whole_page()
        page_tools.compress(data, self.out, "Same quality (pictures not reduced)")
        with open(self.out, "rb") as f:
            self.assertEqual(sizes(f.read()), [(W, H)])
        page_tools.compress(data, self.out, "Smaller (100 dpi images)")
        with open(self.out, "rb") as f:
            self.assertLess(sizes(f.read())[0][0], W)

    def test_same_quality_cuts_a_picture_shown_in_part(self):
        data = pasted()
        before, after = page_tools.compress(data, self.out, "Same quality (pictures not reduced)")
        self.assertLess(after, before / 10)
        with open(self.out, "rb") as f:
            self.assertTrue(np.array_equal(pixels(data), pixels(f.read())))

    def test_the_breakdown_names_the_pictures_and_their_resolution(self):
        with open(self.out, "wb") as f:
            f.write(whole_page())
        b = shrink.breakdown(self.out)
        self.assertEqual(b["count"], 1)
        self.assertEqual(b["largest"][0][1:], (W, H, 600))
        self.assertGreater(b["pictures"], 0.9 * os.path.getsize(self.out))
        from kanzonas.main_window import MainWindow
        text = MainWindow._size_breakdown(self.out)
        self.assertIn("Pictures:", text)
        self.assertIn("1200 × 900 pixels, 600 dpi", text)


if __name__ == "__main__":
    unittest.main()
