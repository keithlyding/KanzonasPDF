"""Edit objects on made-up pages: cases found by checking moves and deletes on real PDFs.

    QT_QPA_PLATFORM=offscreen python -m unittest tests.test_edit_objects_checks
"""
import os
import tempfile
import unittest
from pathlib import Path

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import pymupdf as F
from PySide6.QtWidgets import QApplication, QMessageBox
from unittest.mock import patch

from kanzonas import page_objects, text_edit, text_shift
from kanzonas.document_view import DocumentView

APP = QApplication.instance() or QApplication([])


class _Views(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.addCleanup(self.tmp.cleanup)
        self.addCleanup(patch.stopall)
        for name in ("information", "warning", "critical"):
            patch.object(QMessageBox, name, return_value=None).start()
        self.views = []
        self.addCleanup(lambda: [v.close_doc() for v in self.views])

    def _view(self, doc, name="page.pdf"):
        path = self.root / name
        doc.save(path)
        doc.close()
        view = DocumentView(str(path))
        self.views.append(view)
        view.set_tool("editobjects")
        return view

    def _items(self, view):
        return view.cad_objects(0, page_objects.Box(view.doc[0].rect))


class EditObjectsChecks(_Views):
    def test_level_and_upright_lines_move(self):
        # A straight line's box has no height (or no width); it was refused as "off the
        # page" because an empty box meets nothing in PyMuPDF's Rect.intersects.
        doc = F.open()
        page = doc.new_page()
        page.draw_line((100, 300), (300, 300), width=1)
        page.draw_line((400, 100), (400, 250), width=1)
        view = self._view(doc)
        for k in range(2):
            item = self._items(view)[k]
            view.select_objects(0, [item])
            box = view.selected_objects_rect()
            self.assertTrue(view.move_objects(box + (10, 20, 10, 20)))
        rects = sorted(tuple(d["rect"]) for d in view.doc[0].get_drawings())
        self.assertEqual(rects, [(110, 320, 310, 320), (410, 120, 410, 270)])
        view.undo()
        view.undo()
        rects = sorted(tuple(d["rect"]) for d in view.doc[0].get_drawings())
        self.assertEqual(rects, [(100, 300, 300, 300), (400, 100, 400, 250)])

    def test_a_line_moved_off_the_page_is_still_refused(self):
        doc = F.open()
        page = doc.new_page()
        page.draw_line((100, 300), (300, 300), width=1)
        view = self._view(doc)
        view.select_objects(0, [self._items(view)[0]])
        box = view.selected_objects_rect()
        before = view.doc[0].read_contents()
        self.assertFalse(view.move_objects(box + (0, 2000, 0, 2000)))
        self.assertEqual(view.doc[0].read_contents(), before)


# (PDF space, y up. A running head and its page number shown by one TJ, as TeX writes them,
# and the other way round: a number, then a title)
HEAD = b"""
BT /tiro 9 Tf 72 800 Td [(CURL)-325(AND)-325(STOKES)-325(THEOREM)-30000(4)]TJ ET
BT /tiro 9 Tf 72 760 Td [(12)-30000(Chapter title)]TJ ET
BT /tiro 12 Tf 72 700 Td (Body text stays where it is.) Tj ET
"""


def chars(page):
    out = []
    for b in page.get_text("rawdict")["blocks"]:
        for ln in b.get("lines", ()):
            for s in ln["spans"]:
                for c in s["chars"]:
                    if c["c"].strip():
                        out.append((c["c"], s["font"], round(c["origin"][0], 1),
                                    round(c["origin"][1], 1)))
    return sorted(out)


class SharedInstruction(unittest.TestCase):
    """One TJ that shows the text moved and other text: only the text moved goes, in its
    own font (it was written again in a stand-in font, the page number moving or not)."""

    def page(self):
        d = F.open()
        p = d.new_page()
        p.insert_font(fontname="tiro")
        page_objects._set_contents(p, HEAD)
        self.addCleanup(d.close)
        return p

    def check_move(self, text):
        p = self.page()
        lines = [ln for _r, ln in text_edit.text_lines(p) if text in text_edit.line_text(ln)]
        self.assertEqual(len(lines), 1)
        box = F.Rect(lines[0]["bbox"])
        before = chars(p)
        self.assertTrue(text_shift.shift_lines(p, lines, (14, 9)))
        want = sorted((c, f, round(x + 14, 1), round(y + 9, 1)) if F.Point(x, y - 1) in box
                      else (c, f, x, y) for c, f, x, y in before)
        self.assertNotEqual(want, before)
        got = chars(p)
        self.assertEqual(len(got), len(want))
        for g, w in zip(got, want):
            self.assertEqual(g[:2], w[:2])
            self.assertAlmostEqual(g[2], w[2], delta=0.15)
            self.assertAlmostEqual(g[3], w[3], delta=0.15)
        self.assertEqual({f for _c, f, _x, _y in got}, {"Times-Roman"})

    def test_running_head_moves_without_its_page_number(self):
        self.check_move("THEOREM")

    def test_title_moves_without_the_number_before_it(self):
        self.check_move("Chapter")


# (a code listing as word processors write it: each line on a shaded band, the band drawn
# just before its line, so the next line's band is drawn after the line above)
LISTING = b"""
q 0.93 g 72 700 300 14 re f Q
q 0 g BT /cour 10 Tf 76 704 Td (first line of code) Tj ET Q
q 0.93 g 72 686 300 14 re f Q
q 0 g BT /cour 10 Tf 76 690 Td (second line of code) Tj ET Q
q 0.93 g 72 672 300 14 re f Q
q 0 g BT /cour 10 Tf 76 676 Td (third line of code) Tj ET Q
"""


class CoveredWhereItGoes(unittest.TestCase):
    """Text moved where the page draws something over it later (the next line's band) is
    drawn last instead, as it was: it vanished under the band."""

    def page(self, content):
        d = F.open()
        p = d.new_page()
        p.insert_font(fontname="cour")
        page_objects._set_contents(p, content)
        self.addCleanup(d.close)
        return p

    def move(self, p, text, offset):
        lines = [ln for _r, ln in text_edit.text_lines(p) if text in text_edit.line_text(ln)]
        self.assertEqual(len(lines), 1)
        box = F.Rect(lines[0]["bbox"])
        before = chars(p)
        self.assertTrue(text_shift.shift_lines(p, lines, offset))
        dx, dy = offset
        want = sorted((c, f, round(x + dx, 1), round(y + dy, 1))
                      if F.Point(x, y - 1) in box else (c, f, x, y) for c, f, x, y in before)
        got = chars(p)
        self.assertEqual(len(got), len(want))
        for g, w in zip(got, want):
            self.assertEqual(g[:2], w[:2])
            self.assertAlmostEqual(g[2], w[2], delta=0.15)
            self.assertAlmostEqual(g[3], w[3], delta=0.15)
        return box + (dx, dy, dx, dy)

    def ink(self, p, rect):
        pix = p.get_pixmap(dpi=144, clip=rect)
        s = pix.samples
        return sum(1 for k in range(0, len(s), pix.n) if s[k] < 100)

    def test_a_line_moved_onto_the_next_band_stays_visible(self):
        p = self.page(LISTING)
        where = self.move(p, "first", (150, 14))
        self.assertGreater(self.ink(p, where), 100)
        self.assertTrue(page_objects._contents(p).rstrip().endswith(b"Q"))
        self.assertEqual(page_objects._contents(p).count(b"(first line of code)"), 1)

    def test_a_move_with_nothing_over_it_stays_in_place(self):
        p = self.page(LISTING)
        data = page_objects._contents(p)
        self.move(p, "first", (20, 0))
        after = page_objects._contents(p)
        # (still where it was in the drawing order: before the second line's band)
        self.assertLess(after.find(b"(first line of code)"), after.find(b"72 686 300 14 re"))
        self.assertEqual(len(data.splitlines()), len(after.splitlines()))


# (an equation's denominator, "4 L^2 + z^2": the base letters, then the exponents and the
# "+" drawn after them, each by its own instruction)
EQUATION = b"""
BT /tiro 12 Tf 80 700 Td (4) Tj ET
BT /tiit 12 Tf 100 700 Td (L) Tj ET
BT /tiit 12 Tf 126 700 Td (z) Tj ET
BT /tiro 8 Tf 108.5 705 Td (2) Tj ET
BT /tiro 12 Tf 115.5 700 Td (+) Tj ET
BT /tiro 8 Tf 131.5 705 Td (2) Tj ET
"""


class InsideAnotherPiece(unittest.TestCase):
    """A letter drawn by its own instruction inside the box of a line moved, but read as
    part of another piece of text, stays: the "+" of an equation moved with its letters,
    the move was refused, and the text written again in stand-in fonts."""

    def test_the_plus_between_moved_letters_stays(self):
        d = F.open()
        p = d.new_page()
        for name in ("tiro", "tiit"):
            p.insert_font(fontname=name)
        page_objects._set_contents(p, EQUATION)
        self.addCleanup(d.close)
        got = {text_edit.line_text(ln): ln for _r, ln in text_edit.text_lines(p)}
        # (L and z as one line, as a paragraph's lines hand them over)
        line = dict(got["L"])
        line["spans"] = got["L"]["spans"] + got["z"]["spans"]
        line["bbox"] = F.Rect(got["L"]["bbox"]) | F.Rect(got["z"]["bbox"])
        before = chars(p)
        self.assertTrue(text_shift.shift_lines(p, [line], (14, 9)))
        moved = [c for c, f, x, y in chars(p) if (c, f, x, y) not in before]
        self.assertEqual(sorted(moved), ["L", "z"])


if __name__ == "__main__":
    unittest.main()


# (PDF space, y up, a 300 x 200 page. A red line near the top; a blue box; then a gray box
# lower down, drawn after both)
LINES = b"""
q 1 0 0 RG 2 w 20 180 m 120 180 l S Q
q 0 0 1 rg 20 150 60 20 re f Q
q 0.5 g 150 20 100 60 re f Q
"""


def _made(content, size=(300, 200)):
    doc = F.open()
    page = doc.new_page(width=size[0], height=size[1])
    x = doc.get_new_xref()
    doc.update_object(x, "<<>>")
    doc.update_stream(x, content)
    page.set_contents(x)
    return doc


def _count(page, clip, test):
    """How many pixels in clip (page space) pass test(r, g, b)."""
    pix = page.get_pixmap(clip=F.Rect(clip), alpha=False)
    s = pix.samples
    return sum(1 for i in range(0, len(s), 3) if test(s[i], s[i + 1], s[i + 2]))


def _red(r, g, b):
    return r > 200 and g < 80 and b < 80


def _blue(r, g, b):
    return b > 200 and r < 80 and g < 80


class LinesComeToFront(_Views):
    """A line or outline moved onto a filled box drawn after it stays in sight, drawn last;
    a filled shape keeps its place in the drawing order (it would cover what it lands on:
    Arrange changes it)."""

    def _move(self, view, pick, d):
        view.select_objects(0, [it for it in self._items(view) if pick(it)])
        box = view.selected_objects_rect()
        self.assertTrue(view.move_objects(box + (d[0], d[1], d[0], d[1])))

    def test_a_line_moved_onto_a_later_fill_stays_visible(self):
        view = self._view(_made(LINES))
        before = view.doc[0].read_contents()
        line = lambda it: it["kind"] == "shape" and not it["fill"]
        self._move(view, line, (140, 150))          # (onto the gray box, at y 170)
        self.assertGreater(_count(view.doc[0], (160, 165, 260, 175), _red), 100)
        data = view.doc[0].read_contents()
        self.assertGreater(data.rfind(b"m 120 180 l S"), data.rfind(b"re f"))
        # moved again, it keeps one wrapper (the next move folds into it)
        self._move(view, line, (-5, 0))
        self.assertGreater(_count(view.doc[0], (155, 165, 255, 175), _red), 100)
        self.assertEqual(view.doc[0].read_contents().count(b" cm\n"), 2)
        view.undo()
        view.undo()
        self.assertEqual(view.doc[0].read_contents(), before)

    def test_a_filled_box_keeps_its_place(self):
        view = self._view(_made(LINES))
        self._move(view, lambda it: it["kind"] == "shape" and it["fill"] and
                   it["rect"].x0 < 100, (150, 100))
        self.assertEqual(_count(view.doc[0], (170, 130, 230, 150), _blue), 0)
        data = view.doc[0].read_contents()
        self.assertLess(data.find(b"20 150 60 20 re f"), data.find(b"150 20 100 60 re f"))

    def test_a_line_with_nothing_over_it_keeps_its_place(self):
        view = self._view(_made(LINES))
        self._move(view, lambda it: it["kind"] == "shape" and not it["fill"], (0, 5))
        data = view.doc[0].read_contents()
        self.assertLess(data.find(b"m 120 180 l S"), data.find(b"re f"))

    def test_its_clip_and_layer_come_with_it(self):
        # the line runs past a clip (x 0 to 200) and sits in a layer
        doc = _made(b"""
q 0 0 200 200 re W n /OC /L1 BDC 1 0 0 RG 2 w 20 180 m 280 180 l S EMC Q
q 0.5 g 150 20 100 60 re f Q
""")
        ocg = doc.add_ocg("L1")
        doc.xref_set_key(doc[0].xref, "Resources", "<</Properties <</L1 %d 0 R>>>>" % ocg)
        view = self._view(doc)
        self._move(view, lambda it: it["kind"] == "shape" and not it["fill"], (0, 150))
        page = view.doc[0]
        self.assertGreater(_count(page, (160, 165, 195, 175), _red), 30)   # in the clip
        self.assertEqual(_count(page, (205, 165, 245, 175), _red), 0)      # past it
        data = page.read_contents()
        self.assertGreater(data.rfind(b"/OC /L1 BDC"), data.rfind(b"re f"))
        view.doc.set_layer(-1, off=[ocg])
        hidden = F.open("pdf", view.doc.tobytes())      # (MuPDF shows the change once read)
        self.assertEqual(_count(hidden[0], (160, 165, 195, 175), _red), 0)

    def test_a_clip_shared_with_the_rest_still_cuts_it(self):
        # (a sheet's frame set once as a clip around everything, as CAD exports do)
        view = self._view(_made(b"""
q 0 0 200 200 re W n
1 0 0 RG 2 w 20 180 m 280 180 l S
0.5 g 150 20 100 60 re f
Q
"""))
        self._move(view, lambda it: it["kind"] == "shape" and not it["fill"], (0, 150))
        page = view.doc[0]
        self.assertGreater(_count(page, (160, 165, 195, 175), _red), 30)
        self.assertEqual(_count(page, (205, 165, 245, 175), _red), 0)

    def test_its_arrowheads_come_with_it(self):
        doc = _made(LINES)
        page = doc[0]
        page_objects.recolor(page, [0], heads={"end": "open"})
        objs = page_objects.Objects(page)
        line = [it for it in objs.items if it["kind"] == "shape" and not it["fill"]][0]
        r = F.Rect(line["rect"])
        got = page_objects.move_to(page, [line["n"]], r, r + (140, 150, 140, 150), objs)
        moved = [it for it in got.items if it["kind"] == "shape" and not it["fill"]][0]
        self.assertEqual(moved["n"], len(got.items) - 1)                    # drawn last
        self.assertEqual(page_objects.heads_of(got.data, got.found[moved["n"]])[:3],
                         ("none", "open", "none"))
        self.assertEqual(got.data, page_objects._contents(page))

