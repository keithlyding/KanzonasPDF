"""Pages > Page size: pages given a paper size or a custom one with nothing on them scaled
(a bigger page gets space around the drawing, a smaller one is cropped), the drawing kept
where chosen; File > New PDF's custom size.

    QT_QPA_PLATFORM=offscreen python -m unittest tests.test_page_size
"""
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import pymupdf as F  # noqa: E402
from PySide6.QtCore import QSettings  # noqa: E402
from PySide6.QtWidgets import QApplication  # noqa: E402

APP = QApplication.instance() or QApplication([])

from kanzonas import new_pdf, page_space  # noqa: E402
from kanzonas.document_view import DocumentView  # noqa: E402

BOX = F.Rect(100, 100, 200, 160)        # the drawing, on a 612 x 792 page
NOTE = F.Rect(300, 400, 360, 440)       # a markup


def drawn(page):
    """The drawing's box and the markup's box, in page coordinates as shown."""
    d = [x["rect"] for x in page.get_drawings()]
    annot = next(iter(page.annots()))
    return F.Rect(d[0]) * page.rotation_matrix, annot.rect * page.rotation_matrix


class PageSize(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.views = []
        self.addCleanup(lambda: [v.close_doc() for v in self.views])

    def view(self, rotate=0):
        d = F.open()
        page = d.new_page(width=612, height=792)
        page.draw_rect(BOX, color=(0, 0, 0), width=1)
        page.add_rect_annot(NOTE)
        if rotate:
            page.set_rotation(rotate)
        path = os.path.join(self.tmp, "d%d.pdf" % len(self.views))
        d.save(path)
        d.close()
        v = DocumentView(path)
        self.views.append(v)
        return v

    def assertRect(self, got, want, delta=0.6):
        for a, b in zip(got, want):
            self.assertAlmostEqual(a, b, delta=delta, msg="%s != %s" % (got, want))

    def test_bigger_centered(self):
        v = self.view()
        _b, note0 = drawn(v.doc[0])
        v.resize_pages([0], (1224, 1584), (0.5, 0.5))
        page = v.doc[0]
        self.assertRect(page.rect, (0, 0, 1224, 1584))
        box, note = drawn(page)
        self.assertRect(box, BOX + (306, 396, 306, 396))
        self.assertRect(note, note0 + (306, 396, 306, 396))
        self.assertEqual((v.page_rects[0].width, v.page_rects[0].height), (1224, 1584))

    def test_smaller_top_left_crops(self):
        v = self.view()
        v.resize_pages([0], (300, 300), (0.0, 0.0))
        page = v.doc[0]
        self.assertRect(page.rect, (0, 0, 300, 300))
        box, _note = drawn(page)
        self.assertRect(box, BOX)
        self.assertNotEqual(page.cropbox, page.mediabox, "cropped: Remove crop shows it all")

    def test_wider_and_shorter_bottom_right(self):
        v = self.view()
        _b, note0 = drawn(v.doc[0])
        v.resize_pages([0], (800, 500), (1.0, 1.0))
        page = v.doc[0]
        self.assertRect(page.rect, (0, 0, 800, 500))
        _box, note = drawn(page)
        # 188 points added on the left; the top 292 points cut off
        self.assertRect(note, note0 + (188, -292, 188, -292))

    def test_turned_page(self):
        v = self.view(rotate=90)
        self.assertEqual((v.doc[0].rect.width, v.doc[0].rect.height), (792, 612))
        before, _n = drawn(v.doc[0])
        v.resize_pages([0], (1000, 700), (0.0, 0.0))
        page = v.doc[0]
        self.assertRect(page.rect, (0, 0, 1000, 700))
        after, _n = drawn(page)
        self.assertRect(after, before)

    def test_undo(self):
        v = self.view()
        v.resize_pages([0], (1224, 1584), (0.5, 0.5))
        v.undo()
        self.assertRect(v.doc[0].rect, (0, 0, 612, 792))
        self.assertRect(drawn(v.doc[0])[0], BOX)

    def test_refused_sizes(self):
        v = self.view()
        with self.assertRaises(ValueError):
            v.resize_pages([0], (20000, 792), (0.5, 0.5))
        with self.assertRaises(ValueError):
            v.resize_pages([0], (1, 792), (0.5, 0.5))
        self.assertRect(v.doc[0].rect, (0, 0, 612, 792), "nothing changed")


class SizeChoice(unittest.TestCase):
    def test_presets_and_custom(self):
        c = new_pdf.SizeChooser((792, 612))
        self.assertEqual((c.name(), c.landscape()), ("Letter", True))
        c.width.setValue(20)                            # inches
        self.assertEqual(c.name(), new_pdf.CUSTOM)
        self.assertAlmostEqual(c.size()[0], 20 * 72)
        c.size_box.setCurrentIndex(c.size_box.findData("A4"))
        w, h = c.size()
        self.assertGreater(w, h, "A4 turned as the size was")
        self.assertEqual(c.name(), "A4")
        c.orient.setCurrentIndex(0)
        w, h = c.size()
        self.assertLess(w, h)
        c.orient.setCurrentIndex(1)
        c.unit.setCurrentIndex(2)                       # millimeters
        self.assertAlmostEqual(c.width.value(), 297, delta=0.5)

    def test_new_pdf_remembers_custom(self):
        path = os.path.join(tempfile.mkdtemp(), "s.ini")
        s = QSettings(path, QSettings.IniFormat)
        self.assertEqual(new_pdf.remembered_size(s), (612, 792))
        s.setValue("new_pdf_size", new_pdf.CUSTOM)
        self.assertEqual(new_pdf.remembered_size(s), (612, 792), "no custom size kept yet")
        s.setValue("new_pdf_custom_w", 1000.0)
        s.setValue("new_pdf_custom_h", 500.0)
        s.setValue("new_pdf_landscape", "true")
        self.assertEqual(new_pdf.remembered_size(s), (1000, 500), "used as typed")
        box = new_pdf.size_combo(with_ask=True, custom=new_pdf.custom_size(s))
        self.assertEqual(box.itemData(box.count() - 1), new_pdf.CUSTOM)

    def test_anchor_names(self):
        self.assertEqual(set(page_space._anchor_names()), {k for k, _a in page_space.ANCHORS})


if __name__ == "__main__":
    unittest.main()
