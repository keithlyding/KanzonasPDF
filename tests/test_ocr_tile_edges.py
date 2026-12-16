"""A scan is read in tiles (ocr.TILE_PX) that overlap by ocr.OVERLAP_PX: a line longer than
the overlap was cut by a tile's edge, each tile read its piece, and the line came out in two
pieces ("December 1, 202" and "ber 1, 2026"), which broke Find and the tables of Export to
Word. Such a line is read again whole, once; a line a tile read whole isn't read twice."""
import re
import unittest
from unittest import mock

import numpy as np
import pymupdf

from kanzonas import ocr

LINES = ["Payment terms: net 30 days, checks payable to Riverside Engineering Group.",
         "The contractor shall furnish all labor, materials and equipment required.",
         "Any discrepancy between the drawings and the specifications is reported.",
         "Invoice date: December 1, 2026. Due date: December 31, 2026."]


def scanned(dpi=300):
    """A letter page whose lines run across the tiles' side edges (x 336 to 384 pt at 300 dpi)
    at heights below, inside and across their top and bottom edges (y 336 to 384 pt), as a
    scan: one soft gray picture."""
    src = pymupdf.open()
    page = src.new_page(width=612, height=792)
    for i, y in enumerate((150, 338, 362, 386, 600)):
        page.insert_text((72, y), LINES[i % len(LINES)], fontsize=11)
    pix = page.get_pixmap(dpi=dpi, colorspace=pymupdf.csGRAY)
    a = np.frombuffer(pix.samples, np.uint8).reshape(pix.height, pix.stride)[:, :pix.width]
    a = a.astype(float)
    a = (a + np.roll(a, 1, 0) + np.roll(a, 1, 1)) / 3 * 0.93 + 10
    a += np.random.default_rng(5).normal(0, 4, a.shape)
    gray = pymupdf.Pixmap(pymupdf.csGRAY, pix.width, pix.height,
                          np.clip(a, 0, 255).astype(np.uint8).tobytes(), False)
    doc = pymupdf.open()
    doc.new_page(width=612, height=792).insert_image(pymupdf.Rect(0, 0, 612, 792), pixmap=gray)
    return doc


def read(doc):
    results, _rendering = ocr.drive(ocr.read_page(doc, 0, "normal"))
    return [re.sub(r"\s+", " ", r[1]).strip() for r in sorted(
        results, key=lambda r: r[0][0][1])]


def same(a, b):
    """The same words, give or take a letter the engine misreads."""
    wa, wb = a.split(), b.split()
    return len(wa) == len(wb) and sum(x != y for x, y in zip(wa, wb)) <= 1


class TileEdges(unittest.TestCase):
    def test_a_line_across_a_tile_edge_reads_whole_once(self):
        texts = read(scanned())
        want = [LINES[i % len(LINES)] for i in range(5)]
        self.assertEqual(len(texts), len(want), texts)
        for t, w in zip(texts, want):
            self.assertTrue(same(t, w), (t, w))

    def test_its_pieces_are_kept_when_it_cannot_be_read_whole(self):
        with mock.patch.object(ocr, "_read_strip", return_value=[]):
            texts = read(scanned())
        joined = " ".join(texts)
        for w in ("Payment", "Riverside", "contractor", "required.", "December"):
            self.assertIn(w, joined)

    def test_rejoin_joins_one_line_s_pieces_only(self):
        # two pieces of one line side by side (cut by a side edge), the top and bottom
        # halves of another (cut by a bottom edge), and table cells stacked one above the
        # other (each cut by a side edge): those stay apart
        cut = [(100, 500, 1600, 540, True, None), (1400, 502, 2200, 541, True, None),
               (100, 1580, 900, 1600, False, None), (100, 1600, 900, 1622, False, None),
               (1500, 900, 1700, 930, True, None), (1500, 945, 1700, 975, True, None)]
        groups = sorted(g[:4] for g in ocr._rejoin(cut, []))
        self.assertEqual(groups, [(100, 500, 2200, 541), (100, 1580, 900, 1622),
                                  (1500, 900, 1700, 930), (1500, 945, 1700, 975)])

    def test_rejoin_leaves_out_a_line_read_whole(self):
        line = ([[90, 498], [2210, 498], [2210, 543], [90, 543]], "whole", 0.95)
        cut = [(100, 500, 1600, 540, True, None), (1400, 502, 2200, 541, True, None)]
        self.assertEqual(ocr._rejoin(cut, [line]), [])


if __name__ == "__main__":
    unittest.main()
