"""Find and Search & redact on a paragraph whose lines end in hyphens: every match where its
words are, a word split at a line's end one match in two places. MuPDF 1.28 joins split words
itself (TEXT_DEHYPHENATE) but then gives the places of letters further on (a user's manual, 11
Dec 2026: "current" highlighted on "ters fo", and Search & redact marked those words instead).

    QT_QPA_PLATFORM=offscreen python -m unittest tests.test_find_text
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

from kanzonas import find_text  # noqa: E402
from kanzonas.document_view import DocumentView  # noqa: E402

LINES = ["Validation of the connected IO-Link de-",          # one paragraph (one block)
         "vices and automatic restore of parame-",
         "ter sets of the IO-Link device",
         "The current is high and the current is low."]


def made_up():
    d = pymupdf.open()
    pg = d.new_page()
    y = 100
    for s in LINES:
        pg.insert_text((72, y), s, fontsize=8, fontname="helv")
        y += 12                         # (apart: no letter's box reaches the next line)
    path = os.path.join(tempfile.mkdtemp(), "hyphens.pdf")
    d.save(path)
    return path


def word_boxes(page, word):
    return [pymupdf.Rect(w[:4]) for w in page.get_text("words") if w[4] == word]


def same(a, b):
    return max(abs(a.x0 - b.x0), abs(a.y0 - b.y0), abs(a.x1 - b.x1), abs(a.y1 - b.y1)) < 0.5


def words_in(page, rect):
    """The words whose middles are in rect, as one string."""
    return " ".join(w[4] for w in page.get_text("words")
                    if pymupdf.Point((w[0] + w[2]) / 2, (w[1] + w[3]) / 2) in rect)


class Search(unittest.TestCase):
    def setUp(self):
        self.doc = pymupdf.open(made_up())
        self.page = self.doc[0]

    def tearDown(self):
        self.doc.close()

    def test_matches_after_a_split_word_are_where_their_words_are(self):
        rects, _tp = find_text.search(self.page, "current")
        words = word_boxes(self.page, "current")
        self.assertEqual(len(rects), 2)
        for r, w in zip(rects, words):              # (MuPDF's were 2.2 points to the left)
            self.assertTrue(same(r, w), (r, w))

    def test_a_split_word_is_found_in_its_two_halves(self):
        for text, parts in (("devices", ["de-", "vices"]),
                            ("parameter sets", ["parame-", "ter sets"]),
                            ("IO-Link devices", ["IO-Link de-", "vices"])):
            rects, _tp = find_text.search(self.page, text)
            self.assertEqual([words_in(self.page, r) for r in rects], parts, text)
        rects, _tp = find_text.search(self.page, "devices")
        self.assertTrue(same(rects[0], word_boxes(self.page, "de-")[0]))
        self.assertTrue(same(rects[1], word_boxes(self.page, "vices")[0]))

    def test_a_split_word_comes_in_reading_order(self):
        rects, _tp = find_text.search(self.page, "device")
        self.assertEqual([words_in(self.page, r) for r in rects], ["de-", "vices", "device"])


class Find(unittest.TestCase):
    def view(self):
        v = DocumentView(made_up())
        self.addCleanup(v.close_doc)
        return v

    def test_find_shows_each_match_on_its_words(self):
        v = self.view()
        v.find("current")
        self.assertEqual(v._search_count(), 2)
        words = word_boxes(v.doc[0], "current")
        for k in range(2):
            rects = v.hit_rects((0, k))
            self.assertEqual(len(rects), 1)
            self.assertTrue(same(rects[0], words[k]), (rects[0], words[k]))

    def test_find_counts_a_split_word_once(self):
        v = self.view()
        v.find("devices")
        self.assertEqual(v._search_count(), 1)
        self.assertEqual([words_in(v.doc[0], r) for r in v.hit_rects((0, 0))],
                         ["de-", "vices"])

    def test_search_and_redact_marks_the_words_found(self):
        v = self.view()
        v.search_redact("current")
        page = v.doc[0]
        marked = [a.rect for a in page.annots() if a.type[0] == pymupdf.PDF_ANNOT_REDACT]
        words = word_boxes(page, "current")
        self.assertEqual(len(marked), 2)
        for r, w in zip(marked, words):
            self.assertTrue(same(r, w), (r, w))
        del page
        v.apply_redactions(True)
        text = v.doc[0].get_text()
        self.assertNotIn("current", text)
        self.assertIn("ter sets of the IO-Link device", text)


if __name__ == "__main__":
    unittest.main()
