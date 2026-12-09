"""Two bugs from issue #179 (MrWorldAr, 9 Dec 2026).

The Pen: "when I choose pen or pencil every time I draw something for the next click I should
choose it again". A stroke started on an earlier stroke picked that one up and moved it (the
other drawing tools select a markup they're clicked on); handwriting crosses its own strokes
all the time. The Pen now always draws.

Headers and footers: "the page header and footer is not utf8 supported so when I add arabic
characters inside". They were written in Helvetica, a built-in PDF font limited to the WinAnsi
code page, so Arabic, Persian, Chinese, Greek or Cyrillic came out as dots. Such text now goes
through MuPDF's HTML layout (shaped, right to left where it should be, fonts embedded).

    QT_QPA_PLATFORM=offscreen python -m unittest tests.test_issue_179
"""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import pymupdf  # noqa: E402
from PySide6.QtCore import Qt  # noqa: E402
from PySide6.QtTest import QTest  # noqa: E402

from test_cad_click_draw import APP, Base, markups  # noqa: E402
from kanzonas import page_tools  # noqa: E402


class Pen(Base):
    MODE = "standard"

    def stroke(self, pts):
        w = self.w()
        QTest.mousePress(w, Qt.LeftButton, Qt.NoModifier, self.at(pts[0]))
        for p in pts[1:]:
            QTest.mouseMove(w, self.at(p))
        QTest.mouseRelease(w, Qt.LeftButton, Qt.NoModifier, self.at(pts[-1]), 300)
        APP.processEvents()

    def test_a_stroke_started_on_another_draws_a_new_one(self):
        self.v.set_tool("ink")
        self.stroke([(100, 100), (150, 140), (200, 100), (250, 140)])
        first = markups(self.v)
        self.stroke([(150, 140), (160, 170), (170, 190)])      # starts on the first's line
        now = markups(self.v)
        self.assertEqual(len(now), 2)
        self.assertEqual(now[0], first[0])                     # the first one didn't move
        self.assertEqual(self.v.tool, "ink")

    def test_select_still_picks_a_stroke_up(self):
        self.v.set_tool("ink")
        self.stroke([(100, 100), (150, 140), (200, 100), (250, 140)])
        self.v.set_tool("select")
        self.click((150, 140))
        self.assertIsNotNone(self.v.selection)


def header(text, rotation=0, tagged=False):
    d = pymupdf.open()
    page = d.new_page(width=612, height=792)
    page.set_rotation(rotation)
    if tagged:
        root = d.get_new_xref()
        d.update_object(root, "<</Type /StructTreeRoot>>")
        d.xref_set_key(d.pdf_catalog(), "StructTreeRoot", "%d 0 R" % root)
        d.xref_set_key(d.pdf_catalog(), "MarkInfo", "<</Marked true>>")
    page_tools.add_header_footer(d, {"pages": [0], "size": 12, "color": "#000000",
                                     "margin": 24,
                                     "texts": {("header", "center"): text}}, "x.pdf")
    return d


class HeaderFooter(unittest.TestCase):
    def test_arabic_persian_and_chinese_are_written_as_they_are(self):
        for text in ("صفحه {page} از {pages}", "第 {page} 页，共 {pages} 页",
                     "Σελίδα {page} · Страница"):
            d = header(text)
            got = d[0].get_text().split()
            want = text.replace("{page}", "1").replace("{pages}", "1")
            # (Arabic letters come back as their joined presentation forms: compare them
            # in NFKC, which turns those back into the letters typed)
            import unicodedata
            norm = [unicodedata.normalize("NFKC", w) for w in got]
            want = unicodedata.normalize("NFKC", want).split()
            for word in want:
                self.assertIn(word, norm, (text, got))

    def test_western_text_is_still_helvetica(self):
        d = header("Page {page} of {pages}")
        self.assertEqual([f[3] for f in d[0].get_fonts()], ["Helvetica"])

    def test_on_turned_pages_it_lies_where_helvetica_did(self):
        for rot in (0, 90, 180, 270):
            places = []
            for text in ("Pagina 1", "第 1 页"):
                page = header(text, rot)[0]
                line = [b for b in page.get_text("dict")["blocks"] if b.get("lines")][0]
                r = pymupdf.Rect(line["bbox"]) * page.rotation_matrix
                places.append((tuple(round(x) for x in line["lines"][0]["dir"]),
                               round(r.y0 / 10), round((r.x0 + r.x1) / 20)))
            self.assertEqual(places[0], places[1], rot)

    def test_a_tagged_documents_header_is_still_a_pagination_artifact(self):
        d = header("第 {page} 页", tagged=True)
        content = b"".join(d.xref_stream(x) for x in d[0].get_contents())
        self.assertIn(b"/Artifact <</Type /Pagination /Subtype /Header>> BDC", content)

    def test_too_long_still_says_so(self):
        with self.assertRaises(ValueError):
            header("第 {page} 页 " * 200)


class Watermark(unittest.TestCase):
    """The Watermark had the same limit (bold Helvetica)."""

    def mark(self, text, rotation=0, angle=45):
        d = pymupdf.open()
        page = d.new_page()
        page.set_rotation(rotation)
        page_tools.add_watermark(d, {"text": text, "size": 60, "color": "#ff0000",
                                     "opacity": 0.3, "angle": angle, "pages": [0]})
        return d

    def test_persian_and_chinese_are_written_as_they_are(self):
        import unicodedata
        for text in ("محرمانه", "机密文件"):
            got = unicodedata.normalize("NFKC", self.mark(text)[0].get_text()).split()
            self.assertEqual(got, [text])

    def test_it_lies_and_turns_as_the_helvetica_one(self):
        for rot in (0, 90):
            for angle in (45, 0, -30):
                found = []
                for text in ("SECRET", "机密机密机"):
                    page = self.mark(text, rot, angle)[0]
                    line = [ln for b in page.get_text("dict")["blocks"] if b.get("lines")
                            for ln in b["lines"]][0]
                    r = pymupdf.Rect(line["bbox"]) * page.rotation_matrix
                    found.append((tuple(round(x, 2) for x in line["dir"]),
                                  (r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2))
                self.assertEqual(found[0][0], found[1][0], (rot, angle))   # turned the same
                self.assertAlmostEqual(found[0][1], found[1][1], delta=8)  # centered the same
                self.assertAlmostEqual(found[0][2], found[1][2], delta=8)

    def test_it_is_see_through(self):
        page = self.mark("机密")[0]
        content = b"".join(page.parent.xref_stream(x) for x in page.get_contents())
        self.assertIn(b" gs", content)


if __name__ == "__main__":
    unittest.main()
