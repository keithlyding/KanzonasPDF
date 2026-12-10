"""The OCR engine often reads a line of English without the spaces between its words
("GENERALNOTESANDSPECIFICATIONS"); ocr._spaced puts them back from the gaps in the picture,
and keeps the text as read when the picture doesn't show more words than it has."""
import unittest

import numpy as np
import pymupdf

from kanzonas import ocr

DPI = 200


def line_picture(text, font="helv", size=11, stretch=1.0, dpi=DPI):
    """text drawn on white paper; returns (gray pixels, the box the engine would find:
    top-left, top-right, bottom-right, bottom-left, a few pixels around the letters)."""
    doc = pymupdf.open()
    page = doc.new_page(width=612, height=120)
    w = pymupdf.get_text_length(text, font, size) * stretch
    origin = pymupdf.Point(40, 60)
    morph = (origin, pymupdf.Matrix(stretch, 1)) if stretch != 1 else None
    page.insert_text(origin, text, fontname=font, fontsize=size, morph=morph)
    pix = page.get_pixmap(dpi=dpi, colorspace=pymupdf.csGRAY)
    gray = np.frombuffer(pix.samples, np.uint8).reshape(pix.height, pix.width)
    k = dpi / 72
    x0, x1 = 40 * k - 4, (40 + w) * k + 4
    y0, y1 = (60 - 0.95 * size) * k - 3, (60 + 0.25 * size) * k + 3
    return gray.copy(), [[x0, y0], [x1, y0], [x1, y1], [x0, y1]]


class SpacesPutBack(unittest.TestCase):
    def check(self, text, **kw):
        gray, box = line_picture(text, **kw)
        self.assertEqual(ocr._spaced(gray, box, text.replace(" ", "")), text)

    def test_capitals(self):
        self.check("GENERAL NOTES AND SPECIFICATIONS", font="hebo", size=14)

    def test_a_sentence_in_another_font(self):
        # Times is narrower than the Helvetica widths the letters are shared out by
        self.check("Refer to the mechanical drawings for equipment details.", font="tiro")

    def test_condensed_capitals(self):
        self.check("TO OUR NASHVILLE OFFICE", size=15, stretch=0.62)

    def test_numbers(self):
        self.check("INVOICE 2026-117", font="hebo", size=16)

    def test_some_spaces_read_some_not(self):
        text = "Contractor to coordinate with the owner before work."
        gray, box = line_picture(text)
        self.assertEqual(ocr._spaced(gray, box, "Contractor tocoordinate withthe ownerbefore work."),
                         text)


class LeftAsRead(unittest.TestCase):
    def test_a_line_already_spaced(self):
        text = "Pipe supports spaced as shown on the schedule."
        gray, box = line_picture(text)
        self.assertEqual(ocr._spaced(gray, box, text), text)

    def test_a_number_s_digits_stay_together(self):
        # Helvetica's 1 stands well clear of the 2 in "120": not a space
        text = "The pump discharge pressure is 120 psi at rated flow."
        for dpi in (150, 200, 300):
            gray, box = line_picture(text, size=10, dpi=dpi)
            self.assertEqual(ocr._spaced(gray, box, text), text)
            self.assertEqual(ocr._spaced(gray, box, text.replace(" ", "")), text)

    def test_a_number_alone(self):
        for text in ("$1350.00", "Total $1350.00"):
            gray, box = line_picture(text, font="hebo")
            self.assertEqual(ocr._spaced(gray, box, text.replace(" ", "")), text)

    def test_one_word(self):
        gray, box = line_picture("SPECIFICATIONS", font="hebo", size=14)
        self.assertEqual(ocr._spaced(gray, box, "SPECIFICATIONS"), "SPECIFICATIONS")

    def test_a_space_it_read_is_never_taken_out(self):
        # the engine's own space where the picture shows none: kept
        gray, box = line_picture("NASHVILLE", size=15)
        self.assertEqual(ocr._spaced(gray, box, "NASH VILLE"), "NASH VILLE")

    def test_sideways_and_blank(self):
        gray, box = line_picture("GENERAL NOTES", font="hebo", size=14)
        sideways = [box[1], box[2], box[3], box[0]]
        self.assertEqual(ocr._spaced(gray, sideways, "GENERALNOTES"), "GENERALNOTES")
        blank = np.full_like(gray, 255)
        self.assertEqual(ocr._spaced(blank, box, "GENERALNOTES"), "GENERALNOTES")

    def test_widths_are_helvetica_s(self):
        # the table stands in for PyMuPDF's (not used on the threads tiles are read on)
        for o in range(32, 127):
            self.assertAlmostEqual(ocr._width(chr(o)),
                                   pymupdf.get_text_length(chr(o), "helv", 1000), delta=1)


if __name__ == "__main__":
    unittest.main()
