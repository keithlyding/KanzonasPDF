"""Redaction marks made from text (Search & redact, Redact on selected text) in tightly set
lines: applied, they take out their own words and nothing of the lines above and below. A
letter's box spans its font's full height, so there a word's box reaches into the next lines,
and MuPDF removes every letter whose box touches a mark: "ter sets of the IO-Link device"
lost "ets of th" over a redacted "current" (found while fixing Find, 11 Dec 2026).

    QT_QPA_PLATFORM=offscreen python -m unittest tests.test_redact_tight_lines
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

from kanzonas.document_view import DocumentView  # noqa: E402

ABOVE = "ter sets of the IO-Link device"
LINE = "The current is high and the current is low."
BELOW = "Check the supply voltage at the terminals."


def made_up(gap):
    """Three lines of 8-point Helvetica gap points apart: its letters' boxes are 11 points
    tall, so at 9.2 they overlap the next line's by 1.8 points."""
    d = pymupdf.open()
    pg = d.new_page()
    for k, s in enumerate((ABOVE, LINE, BELOW)):
        pg.insert_text((72, 100 + k * gap), s, fontsize=8, fontname="helv")
    path = os.path.join(tempfile.mkdtemp(), "tight.pdf")
    d.save(path)
    return path


class TightLines(unittest.TestCase):
    def view(self, gap=9.2):
        v = DocumentView(made_up(gap))
        self.addCleanup(v.close_doc)
        return v

    def lines_after(self, v):
        v.apply_redactions(True)
        return [s.strip() for s in v.doc[0].get_text().splitlines()]

    def test_search_and_redact_leaves_the_lines_around_it(self):
        v = self.view()
        self.assertEqual(v.search_redact("current"), 2)
        lines = self.lines_after(v)
        self.assertEqual(lines[0], ABOVE)
        self.assertEqual(lines[-1], BELOW)
        self.assertNotIn("current", " ".join(lines))
        self.assertIn("is high and the", " ".join(lines))

    def test_the_mark_covers_its_word_across(self):
        v = self.view()
        v.search_redact("current")
        page = v.doc[0]
        word = [pymupdf.Rect(w[:4]) for w in page.get_text("words") if w[4] == "current"][0]
        mark = [a.rect for a in page.annots() if a.type[0] == pymupdf.PDF_ANNOT_REDACT][0]
        self.assertLess(abs(mark.x0 - word.x0), 0.5)
        self.assertLess(abs(mark.x1 - word.x1), 0.5)
        self.assertLess(mark.height, word.height)           # (cut back from the next lines)
        self.assertGreater(mark.height, 0.4 * word.height)

    def test_lines_apart_keep_the_whole_box(self):
        v = self.view(gap=14)
        v.search_redact("current")
        page = v.doc[0]
        word = [pymupdf.Rect(w[:4]) for w in page.get_text("words") if w[4] == "current"][0]
        mark = [a.rect for a in page.annots() if a.type[0] == pymupdf.PDF_ANNOT_REDACT][0]
        self.assertLess(abs(mark.y0 - word.y0), 0.5)
        self.assertLess(abs(mark.y1 - word.y1), 0.5)

    def test_lines_set_over_each_other_still_lose_the_word(self):
        v = self.view(gap=5)
        v.search_redact("current")
        self.assertNotIn("current", " ".join(self.lines_after(v)))

    def test_redacting_selected_text_leaves_the_lines_around_it(self):
        v = self.view()
        units = v._words(0)
        text = "".join(u[4] for u in units)
        start = text.index("current")
        v.set_text_selection(0, units[start:start + len("current")])
        v.markup_text_selection("redact")
        lines = self.lines_after(v)
        self.assertEqual(lines[0], ABOVE)
        self.assertEqual(lines[-1], BELOW)
        self.assertEqual(" ".join(lines).count("current"), 1)


if __name__ == "__main__":
    unittest.main()
