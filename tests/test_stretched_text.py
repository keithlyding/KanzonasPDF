"""Text drawn stretched (a CAD program's width factor, a PDF's horizontal scaling Tz, an OCR
layer fitted to the words read) keeps its stretch when it's written again: moved, recolored or
restyled in Edit objects, dragged or edited with Edit text. It came out as the font has it,
at another size (16 points drawn half as wide again came back 19.6 points, unstretched: MuPDF
gives a stretched letter's size as the square root of its two scales). Its size reads as the
letters' height. Found while fixing scanned pages in CAD mode (10 Dec 2026).

    QT_QPA_PLATFORM=offscreen python -m unittest tests.test_stretched_text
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

from kanzonas import annotations, text_edit, text_styles  # noqa: E402
from kanzonas.document_view import DocumentView  # noqa: E402

ORIGIN = pymupdf.Point(72, 200)


def made(kind):
    """A page with "Hello stretched" at 16 points: morph, 1.5 times as wide (a matrix);
    tz, 80% as wide (Tz); sideways, turned a quarter and 1.5 times as long (Tz); plain."""
    d = pymupdf.open()
    p = d.new_page()
    if kind == "morph":
        p.insert_text(ORIGIN, "Hello stretched", fontsize=16,
                      morph=(ORIGIN, pymupdf.Matrix(1.5, 1)))
    else:
        p.insert_text(ORIGIN, "Hello stretched", fontsize=16,
                      rotate=90 if kind == "sideways" else 0)
        tz = {"tz": b"80", "sideways": b"150"}.get(kind)
        if tz:
            x = p.get_contents()[0]
            d.update_stream(x, d.xref_stream(x).replace(b"Tf", b"Tf " + tz + b" Tz"))
    path = os.path.join(tempfile.mkdtemp(), kind + ".pdf")
    d.save(path)
    return path


def hello(page):
    """(width, height) of the word "Hello" as drawn."""
    w = [x for x in page.get_text("words") if x[4] == "Hello"][0]
    return round(w[2] - w[0], 1), round(w[3] - w[1], 1)


class Reading(unittest.TestCase):
    def test_the_stretch_and_the_letters_height(self):
        for kind, want in (("morph", 1.5), ("tz", 0.8), ("sideways", 1.5), ("plain", 1.0)):
            with self.subTest(kind):
                doc = pymupdf.open(made(kind))
                line = text_edit.text_lines(doc[0])[0][1]
                st = text_styles.read_line(doc[0], line)
                self.assertEqual({k.stretch for k in st.keys}, {want})
                self.assertEqual({k.size for k in st.keys}, {16.0})


class Rewritten(unittest.TestCase):
    def view(self, kind, tool="editobjects"):
        v = DocumentView(made(kind))
        self.addCleanup(v.close_doc)
        v.resize(900, 900)
        v.show()
        APP.processEvents()
        v.set_tool(tool)
        return v

    def check(self, kind, do, grows=1.0):
        v = self.view(kind)
        before = hello(v.doc[0])
        item = v.text_objects(0)[0]
        v.select_objects(0, [item])
        do(v, item)
        APP.processEvents()
        after = hello(v.doc[0])
        for a, b in zip(after, before):
            self.assertAlmostEqual(a, b * grows, delta=0.6 + 0.08 * b * (grows - 1),
                                   msg="%s: %s -> %s" % (kind, before, after))
        return v

    def test_moved(self):
        for kind in ("morph", "tz", "sideways"):
            with self.subTest(kind):
                v = self.check(kind, lambda v, it: v.move_objects(
                    v.selected_objects_rect() + (10, 10, 10, 10)))
                v.undo()
                self.assertEqual(len(text_edit.text_lines(v.doc[0])), 1)

    def test_recolored_and_restyled(self):
        for kind in ("morph", "tz", "sideways"):
            with self.subTest(kind):
                self.check(kind, lambda v, it: v.recolor_objects(text=(1, 0, 0)))
                # (bold letters are a little wider, as without stretch)
                v = self.check(kind, lambda v, it: v.style_text_objects({"underline": True}))
                self.assertEqual(v.object_text_style()["fontsize"], 16.0)

    def test_a_new_size_keeps_the_stretch(self):
        for kind in ("morph", "tz"):
            with self.subTest(kind):
                self.check(kind, lambda v, it: v.style_text_objects({"fontsize": 20}),
                           grows=1.25)

    def test_edit_text_drag_and_new_words(self):
        for kind in ("morph", "tz", "sideways"):
            with self.subTest(kind):
                v = self.view(kind, "edittext")
                before = hello(v.doc[0])
                w = [x for x in v.doc[0].get_text("words") if x[4] == "Hello"][0]
                pt = pymupdf.Point((w[0] + w[2]) / 2, (w[1] + w[3]) / 2)
                v.move_text_line(0, pt, (5, 5))
                self.assertEqual(hello(v.doc[0]), before)
                w = [x for x in v.doc[0].get_text("words") if x[4] == "Hello"][0]
                v.edit_text_at(0, pymupdf.Point((w[0] + w[2]) / 2, (w[1] + w[3]) / 2))
                self.assertEqual(annotations.tool_props("edittext").get("fontsize"), 16.0)
                ed = v._inline
                ed.committed.emit(ed.text.toPlainText().replace("stretched", "wider"), 0, 0, 0)
                APP.processEvents()
                self.assertEqual(hello(v.doc[0]), before)
                self.assertIn("Hello wider", v.doc[0].get_text())


if __name__ == "__main__":
    unittest.main()
