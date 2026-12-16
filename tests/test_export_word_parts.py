"""The parts of Export to Word that rebuild a scanned page and tidy the Word file, each on its
own (tests/test_export_word_scans.py exports whole pages): ruled lines found in a scan's ink,
shaded boxes, how far a scan is turned, the typeface of a page, and what pdf2docx leaves
wrong in a Word file (table widths, rows that cut their text, two blocks side by side).

    QT_QPA_PLATFORM=offscreen python -m unittest tests.test_export_word_parts
"""
import os
import tempfile
import unittest

import numpy as np

from kanzonas import export

Z = export._WORD_DPI / 72          # pixels a point, as a scan is looked at


def px(pt):
    return int(round(pt * Z))


def blank(w_pt=300, h_pt=200):
    return np.zeros((px(h_pt), px(w_pt)), np.uint8)


class RuledLines(unittest.TestCase):
    def lines(self, ink, under_text=lambda g: False):
        return export._ruled_lines(ink, Z, under_text)

    def test_a_box_s_four_sides_are_four_lines_meeting_at_the_corners(self):
        ink = blank()
        t = max(1, px(0.8))
        ink[px(40):px(40) + t, px(30):px(250)] = 1
        ink[px(150):px(150) + t, px(30):px(250)] = 1
        ink[px(40):px(150), px(30):px(30) + t] = 1
        ink[px(40):px(150), px(250):px(250) + t] = 1
        got = self.lines(ink)
        self.assertEqual(sorted(g["across"] for g in got), [False, False, True, True])
        for g in got:
            ends = [o["pos"] for o in got if o["across"] != g["across"]]
            # each end lies on the line it stops at (within a pixel)
            self.assertLessEqual(min(abs(g["a"] - e) for e in ends), 1.5, g)
            self.assertLessEqual(min(abs(g["b"] - e) for e in ends), 1.5, g)

    def test_a_double_border_is_one_line(self):
        ink = blank()
        t = max(1, px(0.6))
        for y in (40, 42.5):                                  # two lines 2.5 pt apart
            ink[px(y):px(y) + t, px(30):px(250)] = 1
        ink[px(40):px(150), px(30):px(30) + t] = 1
        ink[px(40):px(150), px(250):px(250) + t] = 1
        across = [g for g in self.lines(ink) if g["across"]]
        self.assertEqual(len(across), 1, across)
        # as thick as both together, where they are
        self.assertGreater(across[0]["thick"], 1.5 * t)
        self.assertAlmostEqual(across[0]["pos"], px(41.25), delta=px(1))

    def test_a_line_a_copier_broke_is_whole(self):
        ink = blank()
        t = max(1, px(0.8))
        for k in range(10):                     # ten dashes 20 pt long, 2.2 pt apart
            x = 30 + 22.2 * k
            ink[px(100):px(100) + t, px(x):px(x + 20)] = 1
        ink[px(40):px(160), px(30):px(30) + t] = 1
        ink[px(40):px(160), px(250):px(250) + t] = 1
        across = [g for g in self.lines(ink) if g["across"]]
        self.assertEqual(len(across), 1, across)
        self.assertLessEqual(across[0]["a"], px(31))
        self.assertGreaterEqual(across[0]["b"], px(249))

    def test_a_line_on_its_own_is_kept_only_under_text(self):
        """A form's line to write on stays; any other lone stroke is left to the pictures."""
        ink = blank()
        ink[px(100):px(100) + max(1, px(0.8)), px(60):px(200)] = 1
        self.assertEqual(self.lines(ink), [])
        self.assertEqual(len(self.lines(ink, lambda g: True)), 1)

    def test_a_filled_bar_is_not_a_line(self):
        ink = blank()
        ink[px(60):px(72), px(30):px(250)] = 1               # 12 pt tall: a filled area
        ink[px(40):px(150), px(30):px(31)] = 1
        self.assertFalse([g for g in self.lines(ink) if g["across"]])


class ShadedArea(unittest.TestCase):
    def area(self, w_pt=120, h_pt=40, step_pt=1.2, dot_px=1, paper=235, dot=120):
        """A box of dots every step_pt points: (ink, gray, nothing taken)."""
        h, w = px(h_pt), px(w_pt)
        ink = np.zeros((h, w), bool)
        s = max(2, int(round(step_pt * Z)))
        for y in range(0, h - dot_px, s):
            for x in range((y // s % 2) * s // 2, w - dot_px, s):
                ink[y:y + dot_px, x:x + dot_px] = True
        gray = np.where(ink, dot, paper).astype(float)
        return ink, gray, np.zeros_like(ink)

    def test_fine_dots_all_over_are_a_shade_of_gray(self):
        ink, gray, taken = self.area()
        tone = export._shaded_area(ink, gray, taken, Z)
        self.assertIsNotNone(tone)
        want = gray.mean() / 235
        self.assertAlmostEqual(tone, want, delta=0.02)
        self.assertLess(tone, 1.0)

    def test_dots_in_only_part_of_the_box_are_not(self):
        ink, gray, taken = self.area()
        ink[:, ink.shape[1] // 2:] = False
        gray[:, gray.shape[1] // 2:] = 235
        self.assertIsNone(export._shaded_area(ink, gray, taken, Z))

    def test_letters_are_not_dots(self):
        ink, gray, taken = self.area(step_pt=6, dot_px=px(4))   # blobs 4 pt across
        self.assertIsNone(export._shaded_area(ink, gray, taken, Z))

    def test_a_thin_strip_is_not_a_shaded_box(self):
        ink, gray, taken = self.area(h_pt=4)
        self.assertIsNone(export._shaded_area(ink, gray, taken, Z))


class Skew(unittest.TestCase):
    def rows(self, turn):
        """Rows of letter-like ink, turned turn degrees counterclockwise."""
        import cv2
        h, w = 900, 700
        a = np.zeros((h, w), np.uint8)
        rng = np.random.default_rng(3)
        for y in range(80, h - 80, 30):
            x = 60
            while x < w - 80:
                n = int(rng.integers(20, 70))
                a[y:y + 12, x:x + n] = 1
                x += n + int(rng.integers(8, 20))
        m = cv2.getRotationMatrix2D((w / 2, h / 2), turn, 1.0)
        return cv2.warpAffine(a, m, (w, h), flags=cv2.INTER_NEAREST)

    def test_how_far_a_page_is_turned(self):
        for turn in (1.5, -2.0, 0.7):
            got = export._skew(self.rows(turn))
            # the turn that straightens it: as far, the other way round
            self.assertAlmostEqual(abs(got), abs(turn), delta=0.15, msg=turn)
            self.assertEqual(np.sign(got), -np.sign(turn), turn)

    def test_a_straight_page_is_left_alone(self):
        self.assertEqual(export._skew(self.rows(0.0)), 0)


class PageFamily(unittest.TestCase):
    def test_the_typeface_most_of_the_sure_letters_are_in(self):
        def line(text, family, unsure=False):
            sc = {"font": ("x", family, None, False, False, None), "unsure": unsure}
            return (None, None, text, sc)
        found = [line("A long line of body text in Times", "Times"),
                 line("Another line of body text", "Times"),
                 line("HEADING", "Arial"),
                 line("a misread line, very long but not sure at all", "Courier", True),
                 (None, None, "no match", None)]
        self.assertEqual(export._page_family(found), "Times")
        self.assertIsNone(export._page_family(found[3:]))


class StyledRuns(unittest.TestCase):
    def test_words_of_one_weight_and_slant_are_one_run(self):
        self.assertEqual(export._styled_runs("Inspection Number: 1926666",
                                             [True, True, False], None, False, False),
                         [("Inspection Number: ", True, False), ("1926666", False, False)])
        # a word its letters didn't tell about has the line's weight and slant
        self.assertEqual(export._styled_runs("Update 1. The work", [True, None, False, False],
                                             None, True, False),
                         [("Update 1. ", True, False), ("The work", False, False)])
        self.assertEqual(export._styled_runs("the revised date is", None,
                                             [False, True, True, None], False, False),
                         [("the ", False, False), ("revised date ", False, True),
                          ("is", False, False)])
        self.assertEqual(export._styled_runs("a b", None, None, False, True),
                         [("a b", False, True)])


class CheckBoxes(unittest.TestCase):
    """A form's check boxes are told from letters: thin square outlines with straight sides
    (a bold n, H, O, D or m has thick stems, rounded or open sides)."""

    @staticmethod
    def ink(draw, dpi=200):
        import pymupdf
        doc = pymupdf.open()
        page = doc.new_page(width=300, height=60)
        draw(page)
        pix = page.get_pixmap(dpi=dpi, colorspace=pymupdf.csGRAY)
        gray = np.frombuffer(pix.samples, np.uint8).reshape(pix.height, pix.width)
        return gray < 160, dpi / 72

    def test_empty_and_marked_boxes(self):
        def draw(page):
            for k, x in enumerate((20, 80, 140)):
                page.draw_rect((x, 20, x + 8, 28), width=0.7)
                if k == 2:
                    page.draw_line((x + 1.5, 21.5), (x + 6.5, 26.5), width=0.7)
                    page.draw_line((x + 6.5, 21.5), (x + 1.5, 26.5), width=0.7)
                page.insert_text((x + 12, 28), "Good", fontname="helv", fontsize=11)
        ink, z = self.ink(draw)
        boxes = export._check_boxes(ink, z)
        self.assertEqual([(round((x + w / 2) / z), m) for x, _y, w, _h, m in boxes],
                         [(24, False), (84, False), (144, True)])

    def test_letters_are_not_boxes(self):
        for font in ("hebo", "tibo", "helv", "tiro", "cobo"):
            for size in (11, 14, 20):
                def draw(page):
                    page.insert_text((10, 45), "nHODm ugo 0 8 # \u25a0", fontname=font,
                                     fontsize=size)
                    page.draw_rect((250, 20, 258, 28), color=None, fill=(0, 0, 0))  # filled
                ink, z = self.ink(draw)
                self.assertEqual(export._check_boxes(ink, z), [], (font, size))


class TidyWord(unittest.TestCase):
    def setUp(self):
        self.path = os.path.join(tempfile.mkdtemp(), "t.docx")
        self.addCleanup(lambda: (os.path.exists(self.path) and os.remove(self.path),
                                 os.rmdir(os.path.dirname(self.path))))

    def table_doc(self, texts, widths, height_pt):
        """A Word file with a table as pdf2docx writes one: the grid's columns all as wide
        (the even share), the cells' own widths right, each row exactly height_pt tall."""
        from docx import Document
        from docx.oxml import OxmlElement
        from docx.oxml.ns import qn
        doc = Document()
        tbl = doc.add_table(rows=len(texts), cols=len(widths))
        even = sum(widths) // len(widths)
        for col in tbl._tbl.find(qn("w:tblGrid")).findall(qn("w:gridCol")):
            col.set(qn("w:w"), str(even))
        for r, row in enumerate(texts):
            tr = tbl.rows[r]._tr
            trpr = tr.get_or_add_trPr()
            h = OxmlElement("w:trHeight")
            h.set(qn("w:val"), str(int(height_pt * 20)))
            h.set(qn("w:hRule"), "exact")
            trpr.append(h)
            for c, text in enumerate(row):
                cell = tbl.cell(r, c)
                cell.text = text
                tcw = cell._tc.get_or_add_tcPr().get_or_add_tcW()
                tcw.set(qn("w:w"), str(widths[c]))
                tcw.set(qn("w:type"), "dxa")
        doc.save(self.path)

    def read(self):
        from docx import Document
        from docx.oxml.ns import qn
        d = Document(self.path)
        tbl = d.element.body.find(qn("w:tbl"))
        grid = [int(c.get(qn("w:w"))) for c in tbl.find(qn("w:tblGrid")).findall(qn("w:gridCol"))]
        rules = [tr.find(qn("w:trPr") + "/" + qn("w:trHeight")).get(qn("w:hRule"))
                 for tr in tbl.findall(qn("w:tr"))]
        return grid, rules

    def test_columns_get_their_cells_widths(self):
        self.table_doc([("Item", "Qty"), ("Pump", "1")], [6000, 1500], 20)
        export._tidy_word(self.path)
        grid, _rules = self.read()
        self.assertEqual(grid, [6000, 1500])

    def test_a_row_whose_text_takes_more_lines_grows_others_keep_their_height(self):
        long = "A description long enough that it wraps onto a second line in this column"
        self.table_doc([("Short", "1"), (long, "2")], [2500, 1500], 16)
        export._tidy_word(self.path)
        _grid, rules = self.read()
        self.assertEqual(rules, ["exact", "atLeast"])

    def side_by_side_doc(self):
        """Two blocks side by side as pdf2docx writes them: a two-column section, the second
        column begun with a "next column" section break."""
        from docx import Document
        from docx.oxml import OxmlElement
        from docx.oxml.ns import qn
        doc = Document()
        body = doc.element.body
        doc.add_paragraph("Before")

        def section_end(kind, num=2):
            p = doc.add_paragraph()._p
            ppr = p.get_or_add_pPr()
            sp = OxmlElement("w:sectPr")
            if kind:
                t = OxmlElement("w:type")
                t.set(qn("w:val"), kind)
                sp.append(t)
            cols = OxmlElement("w:cols")
            cols.set(qn("w:num"), str(num))
            for w in ((4000, 5000) if num == 2 else ()):
                c = OxmlElement("w:col")
                c.set(qn("w:w"), str(w))
                cols.append(c)
            sp.append(cols)
            ppr.append(sp)
        section_end("continuous", 1)            # (the page's text before them: one column)
        doc.add_paragraph("Left block")
        section_end("continuous")
        doc.add_paragraph("Right block")
        section_end("nextColumn")
        doc.add_paragraph("After")
        doc.save(self.path)
        return body

    def test_two_blocks_side_by_side_become_a_borderless_table(self):
        from docx import Document
        from docx.oxml.ns import qn
        self.side_by_side_doc()
        export._tidy_word(self.path)
        d = Document(self.path)
        body = d.element.body
        tables = body.findall(qn("w:tbl"))
        self.assertEqual(len(tables), 1)
        cells = tables[0].findall(".//" + qn("w:tc"))
        self.assertEqual(["".join(t.text for t in c.iter(qn("w:t"))) for c in cells],
                         ["Left block", "Right block"])
        widths = [int(c.get(qn("w:w"))) for c in tables[0].iter(qn("w:gridCol"))]
        self.assertEqual(widths, [4000, 5000])
        # no section breaks left between them (the one before them stays), the rest in order
        breaks = [p for p in body.findall(qn("w:p"))
                  if p.find(qn("w:pPr") + "/" + qn("w:sectPr")) is not None]
        self.assertEqual(len(breaks), 1)
        self.assertTrue(body.index(breaks[0]) < body.index(tables[0]))
        text = ["".join(t.text for t in p.iter(qn("w:t"))) for p in body.findall(qn("w:p"))]
        self.assertEqual([t for t in text if t], ["Before", "After"])

    def test_a_paragraph_broken_into_lines_loses_its_right_indent(self):
        from docx import Document
        from docx.oxml.ns import qn
        doc = Document()
        p = doc.add_paragraph()
        p.add_run("First line").add_break()
        p.add_run("Second line")
        p.paragraph_format.right_indent = 20000
        q = doc.add_paragraph("Plain paragraph")
        q.paragraph_format.right_indent = 20000
        doc.save(self.path)
        export._tidy_word(self.path)
        d = Document(self.path)
        rights = [p.find(qn("w:pPr") + "/" + qn("w:ind")).get(qn("w:right"))
                  for p in d.element.body.findall(qn("w:p"))]
        self.assertEqual(rights[0], "0")
        self.assertNotEqual(rights[1], "0")


if __name__ == "__main__":
    unittest.main()
