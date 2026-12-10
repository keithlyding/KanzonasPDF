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


class ManyLines(unittest.TestCase):
    """Lines in Helvetica, Times, Courier and Helvetica Bold, two sizes, two resolutions: a
    line the engine spaced right is never changed, and nearly every line it ran together
    gets its spaces back (Courier's letters are all as wide: matched with its widths)."""

    SENTENCES = ["The pump discharge pressure is 120 psi at rated flow.",
                 "GENERAL NOTES AND SPECIFICATIONS", "Invoice 2026-117 dated December 1, 2026",
                 "Total due: $5,350.00 within 30 days.",
                 "Refer to the mechanical drawings for equipment details.",
                 "NOTE: VERIFY DIMENSIONS IN FIELD.",
                 "Connect to existing 8\" water main (see sheet C-4).",
                 "All work shall comply with local codes.",
                 "Pump P-1 failed; pumps P-2 and P-3 passed.",
                 "General note 1: verify all dimensions in the field."]

    def test_fonts_sizes_resolutions(self):
        kept = back = total = 0
        missed = []
        for font in ("helv", "tiro", "cour", "hebo"):
            for size in (9, 12):
                for dpi in (200, 300):
                    for text in self.SENTENCES:
                        gray, box = line_picture(text, font=font, size=size, dpi=dpi)
                        total += 1
                        kept += ocr._spaced(gray, box, text) == text
                        got = ocr._spaced(gray, box, text.replace(" ", ""))
                        back += got == text
                        if got != text:
                            missed.append((font, size, dpi, got))
        self.assertEqual(kept, total)
        self.assertGreaterEqual(back, 0.9 * total, missed)


class LeftAsRead(unittest.TestCase):
    def test_a_line_already_spaced(self):
        text = "Pipe supports spaced as shown on the schedule."
        gray, box = line_picture(text)
        self.assertEqual(ocr._spaced(gray, box, text), text)

    def test_courier(self):
        text = "GENERAL NOTES AND SPECIFICATIONS"
        gray, box = line_picture(text, font="cour", size=11)
        self.assertEqual(ocr._spaced(gray, box, text.replace(" ", "")), text)

    def test_upside_down(self):
        text = "INSTALL CHECK VALVE HERE"
        gray, box = line_picture(text, font="hebo", size=14)
        turned = gray[::-1, ::-1].copy()
        h, w = gray.shape
        (x0, y0), (x1, _y), (_x, y1) = box[0], box[1], box[2]
        flipped = [[w - x1, h - y1], [w - x0, h - y1], [w - x0, h - y0], [w - x1, h - y0]]
        corners = [flipped[2], flipped[3], flipped[0], flipped[1]]      # (reading order)
        self.assertEqual(ocr._spaced(turned, corners, text.replace(" ", "")), text)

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


class BesideALineToWriteOn(unittest.TestCase):
    def test_no_space_before_the_colon(self):
        """"Inspector name: ____": the engine's box takes in the start of the line drawn
        after the colon; that sliver isn't a word of its own ("name :")."""
        doc = pymupdf.open()
        page = doc.new_page(width=612, height=120)
        text = "Inspector name:"
        page.insert_text((40, 60), text, fontname="helv", fontsize=11)
        end = 40 + pymupdf.get_text_length(text + " ", "helv", 11)
        page.draw_line((end, 62), (end + 200, 62), width=0.8)
        for dpi in (200, 300):
            pix = page.get_pixmap(dpi=dpi, colorspace=pymupdf.csGRAY)
            gray = np.frombuffer(pix.samples, np.uint8).reshape(pix.height, pix.width)
            k = dpi / 72
            x0, x1 = 40 * k - 4, end * k + 3             # (a few pixels into the line)
            y0, y1 = (60 - 0.95 * 11) * k - 3, (60 + 0.25 * 11) * k + 3
            box = [[x0, y0], [x1, y0], [x1, y1], [x0, y1]]
            self.assertEqual(ocr._spaced(gray.copy(), box, text), text, dpi)
