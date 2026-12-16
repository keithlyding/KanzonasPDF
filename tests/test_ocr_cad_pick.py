"""A scanned page's recognized text (OCR: invisible text over the picture) is the page's text
for Edit objects and CAD mode: the pointer over its words highlights them, a click selects
them, a box or lasso takes them (the owner, 10 Dec 2026: on a scanned and OCR'd document,
hover, click and lasso found nothing; only a double-click did). Taken without the picture,
moving or deleting it changes what you see, as Edit text does on a scan: the words in the
picture are covered with the paper's color and, moved, written again to match. Taken with the
picture, it goes along as it is. Its color, font and size aren't changed here. Invisible text
lying on no picture (a CAD program's searchable copy of text it drew as lines) is still left
out.

    QT_QPA_PLATFORM=offscreen python -m unittest tests.test_ocr_cad_pick
"""
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import pymupdf  # noqa: E402
from PySide6.QtCore import QEvent, QPointF, Qt  # noqa: E402
from PySide6.QtGui import QMouseEvent  # noqa: E402
from PySide6.QtWidgets import QApplication  # noqa: E402

APP = QApplication.instance() or QApplication([])

from kanzonas import ocr  # noqa: E402
from kanzonas.document_view import DocumentView  # noqa: E402

WORDS = pymupdf.Rect(72, 80, 300, 104)     # where the scan shows "Hello scanned world"
DPI = 150


class _Rendering:
    """The scan's pixels -> page points (ocr.add_text_layer's rendering)."""
    def to_display(self, x, y):
        return pymupdf.Point(x * 72 / DPI, y * 72 / DPI)


def scanned():
    """A scanned page: a picture of a sheet with a line of words and a box, filling the page,
    with the words recognized (an OCR layer, as Recognize text writes it)."""
    src = pymupdf.open()
    p = src.new_page()
    p.insert_text((72, 100), "Hello scanned world", fontsize=20)
    p.draw_rect((100, 300, 300, 400), color=(0, 0, 0), width=2)
    png = p.get_pixmap(dpi=DPI).tobytes("png")
    d = pymupdf.open()
    page = d.new_page()
    page.insert_image(page.rect, stream=png)
    k = DPI / 72
    box = [[WORDS.x0 * k, WORDS.y0 * k], [WORDS.x1 * k, WORDS.y0 * k],
           [WORDS.x1 * k, WORDS.y1 * k], [WORDS.x0 * k, WORDS.y1 * k]]
    assert ocr.add_text_layer(page, [(box, "Hello scanned world", 0.99)], _Rendering())
    path = os.path.join(tempfile.mkdtemp(), "scan.pdf")
    d.save(path)
    return path


def shx_like():
    """A born-digital sheet: letters drawn as lines, with an invisible copy of the text over
    them (as CAD programs write their line fonts, so the words can be found)."""
    d = pymupdf.open()
    p = d.new_page()
    for x in range(72, 300, 12):
        p.draw_line((x, 84), (x + 8, 102))
    p.insert_text((72, 100), "Hello drawn world", fontsize=20, render_mode=3)
    path = os.path.join(tempfile.mkdtemp(), "shx.pdf")
    d.save(path)
    return path


def ink(page, rect):
    """Dark pixels in rect, as the page looks."""
    pix = page.get_pixmap(dpi=72, clip=rect, colorspace=pymupdf.csGRAY)
    return sum(1 for b in pix.samples if b < 128)


def spans(page):
    return [s for b in page.get_text("dict")["blocks"] for ln in b.get("lines", [])
            for s in ln["spans"] if s["text"].strip()]


class _Mouse:
    def setUp(self):
        for key in ("cad_select", "plus_cursor", "click_click", "lasso"):
            self.addCleanup(setattr, DocumentView, key, getattr(DocumentView, key))
        DocumentView.cad_select = DocumentView.plus_cursor = True
        DocumentView.click_click = DocumentView.lasso = False     # (press, drag, release: a box)

    def view(self, path):
        v = DocumentView(path)
        self.addCleanup(v.close_doc)
        v.resize(1000, 1100)
        v.show()
        v.set_zoom(1.0)
        APP.processEvents()
        v.set_tool("editobjects")
        return v

    def mouse(self, v, kind, pt, held=True):
        w = v.pages[0]
        pos = QPointF(w.to_screen_pt(pymupdf.Point(pt)))
        t = {"press": QEvent.MouseButtonPress, "move": QEvent.MouseMove,
             "release": QEvent.MouseButtonRelease}[kind]
        buttons = Qt.NoButton if kind == "release" or not held else Qt.LeftButton
        ev = QMouseEvent(t, pos, w.mapToGlobal(pos), Qt.LeftButton, buttons, Qt.NoModifier)
        {"press": w.mousePressEvent, "move": w.mouseMoveEvent,
         "release": w.mouseReleaseEvent}[kind](ev)
        APP.processEvents()

    def drag(self, v, a, b):
        self.mouse(v, "press", a)
        self.mouse(v, "move", ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2))
        self.mouse(v, "move", b)
        self.mouse(v, "release", b)

    def kinds(self, v):
        return sorted(it["kind"] for it in v.selected_objects())


class OcrText(_Mouse, unittest.TestCase):

    def test_hover_click_and_box_find_the_recognized_words(self):
        v = self.view(scanned())
        w = v.pages[0]
        self.mouse(v, "move", (150, 95), held=False)
        hover = getattr(w, "_cad_hover", None)
        self.assertIsNotNone(hover, "nothing highlighted over the scan's words")
        self.assertEqual(hover["kind"], "object")
        self.assertEqual(hover["target"]["kind"], "text")
        self.mouse(v, "press", (150, 95))
        self.mouse(v, "release", (150, 95))
        self.assertEqual(self.kinds(v), ["text"])
        v.clear_object_selection()
        self.drag(v, (320, 110), (200, 90))                     # crossing: touches the words
        self.assertEqual(self.kinds(v), ["text"])
        v.clear_object_selection()
        self.drag(v, (60, 70), (320, 115))                      # window around them
        self.assertEqual(self.kinds(v), ["text"])

    def test_invisible_text_on_no_picture_is_still_left_out(self):
        v = self.view(shx_like())
        hit = v.object_at(0, pymupdf.Point(150, 95))
        self.assertTrue(hit is None or hit["kind"] != "text", hit)
        self.assertEqual([it for it in v.text_objects(0)], [])

    def test_moved_alone_the_words_move_in_the_scan(self):
        v = self.view(scanned())
        before = ink(v.doc[0], WORDS)
        self.assertGreater(before, 50)
        v.select_objects(0, [v.object_at(0, pymupdf.Point(150, 95))])
        v.cad_apply("Moved", pymupdf.Matrix(1, 0, 0, 1, 0, 400))
        page = v.doc[0]
        self.assertLess(ink(page, WORDS), before / 10, "the old words still show")
        self.assertGreater(ink(page, WORDS + (0, 400, 0, 400)), before / 3)
        moved = [s for s in spans(page) if "scanned" in s["text"]]
        self.assertEqual(len(moved), 1)
        self.assertEqual(moved[0]["alpha"], 255)                # written to show
        self.assertGreater(moved[0]["bbox"][1], 400)
        v.undo()
        self.assertEqual(ink(v.doc[0], WORDS), before)
        self.assertEqual([s["alpha"] for s in spans(v.doc[0])], [0])

    def test_moved_with_the_picture_it_goes_along_unseen(self):
        v = self.view(scanned())
        self.drag(v, (-20, -20), (620, 860))                    # a window around the sheet
        self.assertEqual(self.kinds(v), ["picture", "text"])
        v.cad_apply("Moved", pymupdf.Matrix(1, 0, 0, 1, 30, 40))
        got = spans(v.doc[0])
        self.assertEqual([s["alpha"] for s in got], [0])        # still the invisible layer
        self.assertAlmostEqual(got[0]["bbox"][0], WORDS.x0 + 30, delta=2)
        self.assertGreater(ink(v.doc[0], WORDS + (30, 40, 30, 40)), 50)

    def test_deleted_alone_the_words_go_from_the_scan(self):
        v = self.view(scanned())
        before = ink(v.doc[0], WORDS)
        v.select_objects(0, [v.object_at(0, pymupdf.Point(150, 95))])
        v.delete_objects()
        self.assertLess(ink(v.doc[0], WORDS), before / 10)
        self.assertEqual(spans(v.doc[0]), [])
        # the box drawn in the scan is still there
        self.assertGreater(ink(v.doc[0], pymupdf.Rect(95, 295, 305, 305)), 50)

    def test_its_look_is_not_changed_here(self):
        v = self.view(scanned())
        v.select_objects(0, [v.object_at(0, pymupdf.Point(150, 95))])
        said = []
        v.statusMessage.connect(said.append)
        rev = v.revision
        v.recolor_objects(text=(1, 0, 0))
        v.style_text_objects({"bold": True})
        self.assertEqual(v.revision, rev)
        self.assertTrue(said and "Edit text" in said[-1], said)


class EditTextClicks(_Mouse, unittest.TestCase):
    """The Edit text tool with the ordinary mouse on a scanned page (the owner, 10 Dec 2026: a
    click on the recognized words added new text there; it must select them, a double-click
    types in them, and only a click on blank paper adds text)."""
    def setUp(self):
        super().setUp()
        DocumentView.cad_select = DocumentView.plus_cursor = False

    def view(self, path):
        v = super().view(path)
        v.set_tool("edittext")
        self.calls = []
        for name in ("add_text_at", "edit_text_at"):
            setattr(v, name, lambda *a, _n=name, **k: self.calls.append(_n))
        return v

    def double(self, v, pt):
        w = v.pages[0]
        pos = QPointF(w.to_screen_pt(pymupdf.Point(pt)))
        ev = QMouseEvent(QEvent.MouseButtonDblClick, pos, w.mapToGlobal(pos), Qt.LeftButton,
                         Qt.LeftButton, Qt.NoModifier)
        w.mouseDoubleClickEvent(ev)
        APP.processEvents()

    def test_a_click_selects_a_double_click_types_and_blank_paper_adds(self):
        v = self.view(scanned())
        self.mouse(v, "press", (150, 95))
        self.mouse(v, "release", (150, 95))
        self.assertEqual(self.kinds(v), ["text"])
        self.assertEqual(self.calls, [])
        self.double(v, (150, 95))
        self.assertEqual(self.calls, ["edit_text_at"])
        v.clear_object_selection()
        self.calls.clear()
        self.mouse(v, "press", (400, 700))
        self.mouse(v, "release", (400, 700))
        self.assertEqual(self.kinds(v), [])
        self.assertEqual(self.calls, ["add_text_at"])


if __name__ == "__main__":
    unittest.main()
