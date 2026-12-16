"""The engine's angle classifier took short words that still look like letters upside down
for upside-down lines ("pump" read as "dwnd" in an equipment schedule): a line it turns on a
page read the right way up stays upright unless it reads clearly better turned. A line that
really is upside down still reads right."""
import unittest

import numpy as np
import pymupdf

from kanzonas import ocr


def scanned(draw, dpi=300):
    """A page drawn by draw(page), as a scan: one soft gray picture."""
    src = pymupdf.open()
    page = src.new_page(width=792, height=612)
    draw(page)
    pix = page.get_pixmap(dpi=dpi, colorspace=pymupdf.csGRAY)
    a = np.frombuffer(pix.samples, np.uint8).reshape(pix.height, pix.stride)[:, :pix.width]
    a = a.astype(float)
    a = (a + np.roll(a, 1, 0) + np.roll(a, 1, 1)) / 3 * 0.93 + 10
    a += np.random.default_rng(3).normal(0, 4, a.shape)
    gray = pymupdf.Pixmap(pymupdf.csGRAY, pix.width, pix.height,
                          np.clip(a, 0, 255).astype(np.uint8).tobytes(), False)
    doc = pymupdf.open()
    doc.new_page(width=792, height=612).insert_image(pymupdf.Rect(0, 0, 792, 612), pixmap=gray)
    return doc


def read(doc):
    results, _rendering = ocr.drive(ocr.read_page(doc, 0, "normal"))
    return [r[1] for r in results]


class TurnedWords(unittest.TestCase):
    def test_a_schedule_s_pumps(self):
        def draw(page):
            for i in range(14):
                y = 60 + i * 36
                page.draw_rect(pymupdf.Rect(40, y - 14, 752, y + 14), width=0.5)
                for x, t in ((50, "P-%d" % (i + 1)), (120, "Submersible"), (120, "pump"),
                             (330, "Acme"), (450, "SP-%d" % (300 + i)), (600, "460")):
                    page.insert_text((x, y + (6 if t == "pump" else -3)), t, fontsize=9)
        texts = read(scanned(draw))
        self.assertGreaterEqual(sum(t.strip() == "pump" for t in texts), 12, texts)
        self.assertFalse([t for t in texts if t.strip() in ("dwnd", "dnd", "dund")], texts)

    def test_a_label_printed_upside_down_on_an_upright_sheet(self):
        def draw(page):
            for i in range(12):
                page.insert_text((60, 60 + i * 22), "General note %d: verify all dimensions in "
                                 "the field before fabrication." % (i + 1), fontsize=11)
            page.insert_text((700, 450), "INSTALL CHECK VALVE HERE", fontsize=14, rotate=180)
            page.insert_text((700, 520), "Connect to existing main", fontsize=14, rotate=180)
        texts = read(scanned(draw))
        joined = " | ".join(texts)
        self.assertIn("INSTALL CHECK VALVE HERE", joined)
        self.assertIn("Connect to existing main", joined)


if __name__ == "__main__":
    unittest.main()
