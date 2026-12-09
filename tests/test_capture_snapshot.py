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
        data, box = capture.snapshot(page, R(10, 10, 200, 200))
        self.assertEqual(pictures(data), [(1000, 1000)])        # (whole: not decoded yet)
        (w, h), = pictures(capture.cut(data, box))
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
                data = capture.cut(data, box)
                (w, h), = pictures(data)
                if rot == 90:
                    w, h = h, w                 # (the scan's own rows: turned on the page)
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

    def test_the_text_over_a_scan_stays_text(self):
        # (a scan made searchable keeps its words under the picture: a capture of a scan
        # was one picture of the area, the words lost)
        path = os.path.join(self.tmp.name, "scan.pdf")
        scan(path, dpi=150)
        d = pymupdf.open(path)
        page = d[0]
        page.insert_text((350, 200), "PUMP 3", fontsize=14, render_mode=3)
        data, box = capture.snapshot(page, R(300, 100, 600, 350))
        out = pymupdf.open("pdf", capture.cut(data, box))
        self.assertIn("PUMP 3", out[0].get_text())
        self.assertEqual(len(out[0].get_images(full=True)), 1)
        out.close()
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

    def test_captures_of_captures_of_one_spot_stay_bounded(self):
        # each capture keeps the captures pasted before it as they are, inside it, and they
        # the ones before them: pasted over the next one's box, the page drew twice as many
        # pictures each round (over a thousand by the tenth), and the file grew as much
        from kanzonas import clip, document_view
        scan(self.path("src.pdf"), dpi=150)
        v = self.view()
        grown = []
        for k in range(10):
            before = len(v.doc.tobytes(garbage=3))
            v.capture_area(0, R(300 + 15 * k, 100, 600 + 15 * k, 350))
            with mock.patch.object(v, "paste_target",
                                   lambda k=k: (0, pymupdf.Point(320 + 15 * k, 120))):
                self.assertEqual(v.paste(), "capture")
            grown.append(len(v.doc.tobytes(garbage=3)) - before)
            self.assertIsNotNone(clip._state["payload"].get("cut"))
        draws = len(v.doc[0].get_image_info())
        self.assertLess(draws, 10 * (capture.BUDGET + 4), draws)
        # (each paste stores its own part of the scan, the earlier ones used as they are)
        self.assertLess(max(grown), 3 * grown[0], grown)
        self.assertTrue(callable(document_view._capture_for))


class OldPastes(unittest.TestCase):
    """A page holding captures pasted by versions before 1.17.27: drawing groups each
    showing a box of a whole-sheet picture of the scan's size (the owner's file, 9 Dec 2026:
    160 of them, all 6600 x 10200). Two pictures of one size were left whole and blanked
    outside the box, a minute to paste, a whole sheet again in every paste."""

    def setUp(self):
        import numpy as np
        rng = np.random.default_rng(3)
        doc = pymupdf.open()
        page = doc.new_page(width=600, height=400)
        xo = {}
        for k in range(4):
            x = doc.get_new_xref()
            doc.update_object(x, "<< /Type /XObject /Subtype /Image /Width 1200 /Height 800 "
                                 "/ColorSpace /DeviceRGB /BitsPerComponent 8 >>")
            doc.update_stream(x, rng.integers(0, 256, (800, 1200, 3), np.uint8).tobytes(),
                              compress=True)
            xo["I%d" % k] = x
        body = [b"q 600 0 0 400 0 0 cm /I0 Do Q"]
        # (three old pastes, each a whole sheet shown through its own box: PDF space, y up)
        for k, bbox in enumerate(("50 250 150 350", "420 30 560 120", "200 150 320 230"), 1):
            f = doc.get_new_xref()
            doc.update_object(f, f"<< /Type /XObject /Subtype /Form /BBox [{bbox}] "
                                 f"/Resources << /XObject << /I {xo['I%d' % k]} 0 R >> >> >>")
            doc.update_stream(f, b"q 600 0 0 400 0 0 cm /I Do Q")
            xo["F%d" % k] = f
            body.append(b"/F%d Do" % k)
        doc.xref_set_key(page.xref, "Resources", "<< /XObject << %s >> >>" % " ".join(
            "/%s %d 0 R" % (n, x) for n, x in xo.items() if n == "I0" or n.startswith("F")))
        c = doc.get_new_xref()
        doc.update_object(c, "<<>>")
        doc.update_stream(c, b"\n".join(body))
        doc.xref_set_key(page.xref, "Contents", f"{c} 0 R")
        self.doc = pymupdf.open("pdf", doc.tobytes())
        self.addCleanup(self.doc.close)

    def test_old_pastes_of_one_size_are_cut_not_left_whole(self):
        # the box takes in the third old paste and part of the page's own scan; the other two
        # old pastes don't show in it
        data, box, _known, _opaque = capture.take(self.doc[0], R(180, 150, 340, 270))
        plan, jobs, planned = capture._plan(data, box)
        want, whole = plan
        self.assertFalse(whole)
        self.assertEqual(len(jobs), len(want))          # (all cut off the main thread)
        out = capture.start_cut(data, box).result()
        got = pictures(out)
        # (the scan's part and the third paste's part; the two that don't show are gone)
        self.assertEqual(len(got), 2, got)
        self.assertTrue(all(w * h < 400 * 350 for w, h in got), got)
        # in the box it looks as the page does, pixel for pixel (at 144 dpi, one pixel of the
        # pictures to one of the screen)
        def look(d):
            tmp = pymupdf.open("pdf", d)
            try:
                return tmp[0].get_pixmap(dpi=144, clip=R(181, 151, 339, 269)).samples
            finally:
                tmp.close()
        self.assertEqual(look(self.doc.tobytes()), look(out))


class Speed(unittest.TestCase):
    """A capture copies the pictures as they are (not decoded); they're cut to the area on a
    thread of their own, the main thread free meanwhile, before it's pasted."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        path = os.path.join(self.tmp.name, "scan.pdf")
        scan(path, dpi=300)
        self.doc = pymupdf.open(path)
        self.addCleanup(self.doc.close)

    def test_the_scan_is_cut_off_the_main_thread_as_the_main_thread_would(self):
        data, box, _known, opaque = capture.take(self.doc[0], R(300, 100, 600, 350))
        self.assertTrue(opaque)
        self.assertEqual(pictures(data), [(5100, 3300)])     # (copied whole, as it is)
        plan, jobs, planned = capture._plan(data, box)
        self.assertEqual(len(jobs), 1)                      # (the scan: a JPEG, cut by Qt)
        cutting = capture.start_cut(data, box)
        threaded = cutting.result()
        here = capture._finish_cut(planned, box, plan, {})  # (cut by MuPDF, here)
        (w, h), = pictures(threaded)
        self.assertEqual(pictures(here), [(w, h)])
        self.assertLess(w * h, 1300 * 1100)

        def pixels(d):
            doc = pymupdf.open("pdf", d)
            try:
                return doc[0].get_pixmap(dpi=150, alpha=False).samples
            finally:
                doc.close()
        self.assertEqual(pixels(threaded), pixels(here))
        self.assertIs(cutting.result(), threaded)          # (made once)

    def test_a_jpeg_keeps_its_color_space(self):
        d = pymupdf.open()
        page = d.new_page(width=600, height=800)
        pm = pymupdf.Pixmap(pymupdf.csGRAY, pymupdf.IRect(0, 0, 1000, 1000), False)
        pm.clear_with(120)
        page.insert_image(R(0, 0, 600, 800), stream=pm.tobytes("jpg"))
        data, box = capture.snapshot(page, R(10, 10, 200, 200))
        out = pymupdf.open("pdf", capture.cut(data, box))
        (x, *_rest), = [it for it in out[0].get_images(full=True)]
        self.assertEqual(out.xref_get_key(x, "Filter")[1], "/DCTDecode")
        pix = pymupdf.Pixmap(out, x)
        self.assertEqual((pix.n, pix.alpha), (1, 0))       # (gray, as it was)
        self.assertLess(pix.width, 400)                      # (cut)
        out.close()
        del page
        d.close()


if __name__ == "__main__":
    unittest.main()
