"""Capture area (capture.snapshot, DocumentView.paste): what goes into a capture, that it pastes
into the page itself, and that captures don't grow with the captures pasted before them.

    QT_QPA_PLATFORM=offscreen python -m unittest tests.test_capture_snapshot
"""
import os
import random
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import pymupdf  # noqa: E402

from kanzonas import annotations, capture, erase  # noqa: E402
from tests.test_undo_journal import Quiet  # noqa: E402

R = pymupdf.Rect
BLUE, RED = (0, 0, 1), (1, 0, 0)


def colors(data):
    """The stroke colors drawn on the snapshot's page."""
    d = pymupdf.open("pdf", data)
    try:
        page = d[0]
        return {tuple(round(c, 2) for c in (g.get("color") or ())) for g in page.get_drawings()}
    finally:
        d.close()


def pictures(data):
    """[(width, height)] of the pictures in the snapshot."""
    d = pymupdf.open("pdf", data)
    try:
        return [(it[2], it[3]) for it in d[0].get_images(full=True)]
    finally:
        d.close()


def square(page, rect, color):
    """A square markup drawn at `rect` as displayed. Its xref."""
    a = page.add_rect_annot(R(rect) * page.derotation_matrix)
    a.set_colors(stroke=color)
    a.update()
    return a.xref


def blue_near(page, rect):
    """Blue lines the page draws reaching into rect (unrotated)."""
    return [g for g in page.get_drawings() if g.get("color") and
            tuple(round(c, 2) for c in g["color"]) == BLUE and R(g["rect"]).intersects(rect)]


def scan(path, dpi=300):
    """A one-page 'scanned' sheet: a JPEG of the whole page (17 x 11 in) at dpi, dashes on
    white."""
    w, h = 1224 * dpi // 72, 792 * dpi // 72
    pm = pymupdf.Pixmap(pymupdf.csRGB, pymupdf.IRect(0, 0, w, h), False)
    pm.clear_with(255)
    rnd = random.Random(1)
    for _ in range(400):
        x, y = rnd.randrange(w - 300), rnd.randrange(h - 8)
        pm.set_rect(pymupdf.IRect(x, y, x + rnd.randrange(30, 300), y + 6), (30, 30, 60))
    d = pymupdf.open()
    p = d.new_page(width=1224, height=792)
    p.insert_image(p.rect, stream=pm.tobytes("jpg"))
    d.save(path)
    d.close()


class WhatGoesIn(unittest.TestCase):
    def test_a_markup_outside_the_box_stays_out(self):
        # (the user, 8 Dec 2026: a dozen captures, each slower, the last over a minute: a
        # capture carried every markup of its page, captures pasted earlier included,
        # each with the ones before it inside)
        for rot in (0, 90, 180, 270):
            with self.subTest(rotation=rot):
                d = pymupdf.open()
                page = d.new_page(width=600, height=800)
                page.set_rotation(rot)
                box = R(50, 50, 250, 250)               # (as displayed)
                square(page, R(100, 100, 150, 150), BLUE)
                square(page, R(400, 400, 500, 500), RED)
                data, _box = capture.snapshot(page, box)
                found = colors(data)
                self.assertIn(BLUE, found)
                self.assertNotIn(RED, found)
                del page
                d.close()

    def test_a_group_member_inside_stays_when_its_group_hangs_from_one_outside(self):
        # (PyMuPDF's insert_pdf leaves out every markup with /IRT: grouped markups other
        # than a group's first never showed in a capture)
        d = pymupdf.open()
        page = d.new_page(width=600, height=800)
        head = square(page, R(400, 400, 500, 500), RED)
        member = square(page, R(100, 100, 150, 150), BLUE)
        annotations.set_group_link(d, member, head)
        data, _box = capture.snapshot(page, R(50, 50, 250, 250))
        self.assertIn(BLUE, colors(data))
        self.assertNotIn(RED, colors(data))
        del page
        d.close()

    def test_a_markup_crossing_the_edge_stays(self):
        d = pymupdf.open()
        page = d.new_page(width=600, height=800)
        square(page, R(200, 200, 300, 300), BLUE)
        data, _box = capture.snapshot(page, R(50, 50, 250, 250))
        self.assertIn(BLUE, colors(data))
        del page
        d.close()

    def test_a_picture_keeps_only_its_pixels_in_the_box(self):
        # a picture under part of the box (not a scan under all of it): the capture is
        # drawing, the picture in it cut down to the box
        d = pymupdf.open()
        page = d.new_page(width=600, height=800)
        pm = pymupdf.Pixmap(pymupdf.csRGB, pymupdf.IRect(0, 0, 1000, 1000), False)
        pm.clear_with(90)
        page.insert_image(R(100, 100, 500, 500), pixmap=pm)     # (2.5 pixels a point)
        page.draw_line((20, 20), (590, 20))
        data, _box = capture.snapshot(page, R(10, 10, 200, 200))
        (w, h), = pictures(data)
        self.assertLess(w * h, 300 * 300, (w, h))                # (was 1000 x 1000)
        self.assertGreaterEqual(min(w, h), 250)
        del page
        d.close()


class Scans(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)

    def test_a_scan_is_captured_as_a_picture_at_its_own_resolution(self):
        path = os.path.join(self.tmp.name, "scan.pdf")
        scan(path, dpi=300)
        d = pymupdf.open(path)
        for rot in (0, 90):
            with self.subTest(rotation=rot):
                page = d[0]
                page.set_rotation(rot)
                area = R(300.3, 100.2, 600.6, 350.1)            # (as displayed)
                data, box = capture.snapshot(page, area)
                (w, h), = pictures(data)
                # 300 dpi: 1,251 x 1,041 pixels for the area, a pixel or so more around
                self.assertLessEqual(abs(w - 1253), 3, (w, h))
                self.assertLessEqual(abs(h - 1043), 3, (w, h))
                self.assertLess(len(data), 1_500_000)
                # pasted where it was taken, it looks as the scan does there
                out = pymupdf.open()
                q = out.new_page(width=1224, height=792)
                q.set_rotation(rot)
                capture.place(q, data, box, area * q.derotation_matrix)
                a = page.get_pixmap(dpi=72)
                b = q.get_pixmap(dpi=72)
                diff = [abs(a.pixel(x, y)[0] - b.pixel(x, y)[0])
                        for y in range(int(area.y0) + 2, int(area.y1) - 2)
                        for x in range(int(area.x0) + 2, int(area.x1) - 2)]
                # (only the screen's own smoothing of the scan's dots differs)
                self.assertLess(sum(diff) / len(diff), 4)
                del page, q
                out.close()
        d.close()


    def test_markups_on_a_scan_stay_drawing(self):
        # (the user, 8 Dec 2026: "if it captures lines, it should paste lines")
        path = os.path.join(self.tmp.name, "scan.pdf")
        scan(path, dpi=150)
        d = pymupdf.open(path)
        page = d[0]
        square(page, R(350, 150, 450, 250), BLUE)
        square(page, R(900, 500, 1000, 600), RED)
        data, _box = capture.snapshot(page, R(300, 100, 600, 350))
        self.assertIn(BLUE, colors(data))
        self.assertNotIn(RED, colors(data))
        self.assertEqual(len(pictures(data)), 1)
        del page
        d.close()

    def test_lines_stay_lines(self):
        d = pymupdf.open()
        page = d.new_page(width=600, height=800)
        page.draw_line((60, 100), (300, 100), color=BLUE, width=3)
        data, _box = capture.snapshot(page, R(50, 50, 320, 320))
        self.assertIn(BLUE, colors(data))
        self.assertEqual(pictures(data), [])
        del page
        d.close()


class Pasting(Quiet):
    def test_a_capture_pastes_into_the_page_not_as_a_markup(self):
        from kanzonas import clip
        v = self.view()
        v.modify(lambda: v.doc[0].draw_line((60, 100), (300, 100), color=BLUE, width=3), [0])
        v.capture_area(0, R(50, 50, 320, 320))
        self.assertIn("pdf", clip._state["payload"])
        before = len(list(v.doc[1].annots()))
        with mock.patch.object(v, "paste_target", lambda: (1, pymupdf.Point(100, 400))):
            self.assertEqual(v.paste(), "capture")
        page = v.doc[1]
        self.assertEqual(len(list(page.annots())), before)
        pasted = R(100, 400, 370, 670) * page.derotation_matrix
        self.assertTrue(blue_near(page, pasted))
        del page
        # Erase content erases in it, as in the rest of the page
        v.modify(lambda: erase.erase(v.doc[1], pasted), [1])
        self.assertFalse(blue_near(v.doc[1], pasted))
        v.undo()
        self.assertTrue(blue_near(v.doc[1], pasted))
        v.undo()
        self.assertFalse(blue_near(v.doc[1], pasted))

    def test_a_capture_reaching_into_the_gray_pastes_as_a_markup(self):
        v = self.view()
        v.capture_area(0, R(50, 50, 320, 320))
        far = v.doc[1].rect.width - 100                 # (reaches past the right edge)
        before = len(list(v.doc[1].annots()))
        with mock.patch.object(v, "paste_target", lambda: (1, pymupdf.Point(far, 100))):
            self.assertEqual(v.paste(), "capture")
        self.assertEqual(len(list(v.doc[1].annots())), before + 1)

    def test_captures_of_earlier_pasted_captures_dont_grow(self):
        # (the user, 8 Dec 2026, on a 600 dpi scan: each capture slower, the last over a
        # minute. Each pasted capture held what was under it, earlier pasted captures
        # included: a capture taking in the earlier ones was twice as big each time)
        from kanzonas import clip
        scan(self.path("src.pdf"), dpi=150)
        v = self.view()
        sizes = []
        for k in range(8):
            v.capture_area(0, R(300 + 15 * k, 100, 600 + 15 * k, 350))
            sizes.append(len(clip._state["payload"]["pdf"]))
            # pasted over the next capture's box
            with mock.patch.object(v, "paste_target",
                                   lambda k=k: (0, pymupdf.Point(320 + 15 * k, 120))):
                self.assertEqual(v.paste(), "capture")
        # (each a picture of its area: what's in it changes a little, never doubling)
        self.assertLess(max(sizes), 1.6 * sizes[0], sizes)


if __name__ == "__main__":
    unittest.main()
