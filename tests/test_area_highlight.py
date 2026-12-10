"""Area highlight (1.19.1; MrWorldAr, issue #179; the owner, 9 Dec 2026: "Yes on area
highlight"): a box highlighted as with a marker, as Foxit's and Bluebeam's. A rectangle with
no outline whose color is multiplied with the page (the PDF blend mode Multiply), so black
text in it stays black and its color shows on white.

    QT_QPA_PLATFORM=offscreen python -m unittest tests.test_area_highlight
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

from kanzonas import annotations, legend  # noqa: E402
from kanzonas.document_view import DocumentView  # noqa: E402

BOX = pymupdf.Rect(90, 95, 330, 130)


def page_with_text():
    d = pymupdf.open()
    p = d.new_page()
    p.insert_text((100, 120), "IIIIIIIIIIII", fontsize=24)     # (wide black strokes)
    return d, p


def colors(page, rect):
    """{(r, g, b): count} of the pixels inside rect at 72 dpi."""
    pix = page.get_pixmap(dpi=72, clip=rect)
    out = {}
    for y in range(pix.height):
        for x in range(pix.width):
            c = pix.pixel(x, y)[:3]
            out[c] = out.get(c, 0) + 1
    return out


def dark(cols):
    return sum(n for c, n in cols.items() if max(c) < 60)


class Writing(unittest.TestCase):
    def write(self, page, **props):
        p = dict(annotations.DEFAULTS["areahighlight"], **props)
        return annotations.write(page, {"kind": "rect", "props": p, "rect": pymupdf.Rect(BOX)})

    def test_black_text_stays_black_and_white_takes_the_color(self):
        d, p = page_with_text()
        before = dark(colors(p, BOX))
        self.write(p)
        after = colors(p, BOX)
        self.assertGreater(before, 50)
        self.assertGreater(dark(after), before * 0.9)       # (the text isn't covered)
        yellow = sum(n for c, n in after.items() if c[0] > 230 and c[1] > 200 and c[2] < 40)
        self.assertGreater(yellow, sum(after.values()) * 0.5)

    def test_its_appearance_multiplies_and_has_no_outline(self):
        d, p = page_with_text()
        a = self.write(p)
        look = int(d.xref_get_key(a.xref, "AP/N")[1].split()[0])
        self.assertIn("/BM /Multiply", d.xref_object(look))
        self.assertNotIn(b" S\n", d.xref_stream(look))
        self.assertEqual(annotations.read(a)["props"].get("blend"), "multiply")

    def test_a_plain_rectangle_is_drawn_as_before(self):
        d, p = page_with_text()
        a = annotations.write(p, {"kind": "rect", "props": dict(annotations.DEFAULTS["rect"]),
                                  "rect": pymupdf.Rect(BOX)})
        look = int(d.xref_get_key(a.xref, "AP/N")[1].split()[0])
        self.assertNotIn("Multiply", d.xref_object(look))

    def test_it_is_listed_in_legends_as_an_area_highlight(self):
        d, p = page_with_text()
        model = annotations.read(self.write(p))
        self.assertEqual(legend.sample_kind(model), "areahighlight")
        self.assertEqual(legend.label_of(model, ""), annotations.LABELS["areahighlight"])


class InTheApp(unittest.TestCase):
    def test_the_tool_draws_it_and_undo_takes_it_off(self):
        d, _p = page_with_text()
        path = os.path.join(tempfile.mkdtemp(), "area.pdf")
        d.save(path)
        v = DocumentView(path)
        self.addCleanup(lambda: v.doc.is_closed or v.close_doc())
        v.tool = "areahighlight"
        v.apply_drag_tool(0, "areahighlight", BOX.tl, BOX.br, False)
        page = v.doc[0]                 # (kept while its markups are read)
        annots = list(page.annots())
        self.assertEqual(len(annots), 1)
        m = annotations.read(annots[0])
        self.assertEqual(m["kind"], "rect")
        self.assertEqual(m["props"].get("blend"), "multiply")
        self.assertIsNone(m["props"].get("stroke"))
        del annots, page
        saved = os.path.join(tempfile.mkdtemp(), "saved.pdf")
        v.doc.save(saved)
        with pymupdf.open(saved) as again:
            look = int(again.xref_get_key(again[0].first_annot.xref, "AP/N")[1].split()[0])
            self.assertIn("/BM /Multiply", again.xref_object(look))
        from kanzonas.properties import PropertiesPanel
        panel = PropertiesPanel()
        panel.show_target("rect", m["props"], selected=True)
        self.assertIn(annotations.LABELS["areahighlight"], panel.title.text())
        v.undo()
        self.assertEqual(list(v.doc[0].annots()), [])


if __name__ == "__main__":
    unittest.main()
