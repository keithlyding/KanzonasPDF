"""The Date tool shows today's date see-through under the pointer before the click, as the
Signature tool shows the signature, and the click writes it exactly there (the owner, 22 Dec
2026: "it's hard to put the date in right where I want it": nothing showed where it would
land, the click being the start of its baseline).

    QT_QPA_PLATFORM=offscreen python -m unittest tests.test_date_preview
"""
import os
import tempfile
import unittest

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import pymupdf  # noqa: E402
from PySide6.QtCore import QEvent, QPoint, QPointF, Qt  # noqa: E402
from PySide6.QtGui import QMouseEvent  # noqa: E402
from PySide6.QtTest import QTest  # noqa: E402
from PySide6.QtWidgets import QApplication  # noqa: E402

from kanzonas import signatures  # noqa: E402
from kanzonas.document_view import DocumentView  # noqa: E402

APP = QApplication.instance() or QApplication([])


class DatePreview(unittest.TestCase):
    def view(self, rotation=0):
        d = pymupdf.open()
        d.new_page(width=400, height=300).set_rotation(rotation)
        path = os.path.join(tempfile.mkdtemp(), "date.pdf")
        d.save(path)
        d.close()
        v = DocumentView(path)
        v.resize(900, 900)
        v.show()
        QApplication.processEvents()
        self.addCleanup(lambda: (setattr(v, "dirty", False), v.close_doc(), v.close()))
        return v

    def written(self, v):
        """The displayed (turned) box of the date the tool wrote on page 1."""
        page = v.doc[0]
        hits = page.search_for(signatures.date_text())
        self.assertEqual(len(hits), 1)
        return hits[0] * page.rotation_matrix

    def test_the_click_writes_the_date_where_the_preview_showed_it(self):
        for rotation in (0, 90, 180, 270):
            with self.subTest(rotation=rotation):
                v = self.view(rotation)
                pt = v.pages[0].to_pdf(QPoint(120, 90))
                pm, shown = v.date_preview(0, pt)
                self.assertFalse(pm.isNull())
                v.place_date(0, pt)
                got = self.written(v)
                # (the text's box lies in the preview's, which is no more than a little bigger)
                self.assertTrue((shown + (-0.5, -0.5, 0.5, 0.5)).contains(got), (shown, got))
                self.assertLess(abs(shown.x0 - got.x0), 1.5)
                self.assertLess(shown.width - got.width, 3)
                self.assertLess(shown.height - got.height, 6)

    def test_the_date_follows_the_pointer_see_through(self):
        v = self.view()
        v.set_tool("date")
        pw = v.pages[0]
        before = pw.grab().toImage()
        at = QPoint(100, 120)
        # (sent to the page straight: QTest.mouseMove moves the pointer through the window
        # system, and sends nothing when an earlier test left the pointer at that spot)
        QApplication.sendEvent(pw, QMouseEvent(QEvent.MouseMove, QPointF(at),
                                               QPointF(pw.mapToGlobal(at)), Qt.NoButton,
                                               Qt.NoButton, Qt.NoModifier))
        QApplication.processEvents()
        self.assertEqual(pw._ghost, at)
        after = pw.grab().toImage()
        # (drawn to the right of the pointer and above it, the baseline at the pointer)
        changed = [(x, y) for x in range(at.x(), at.x() + 60) for y in range(at.y() - 12, at.y())
                   if before.pixel(x, y) != after.pixel(x, y)]
        self.assertGreater(len(changed), 20)
        # (see-through: no pixel as dark as the written date's)
        dark = min(after.pixelColor(x, y).value() for x, y in changed)
        self.assertGreater(dark, 70)
        # nothing is written until the click
        self.assertEqual(v.doc[0].search_for(signatures.date_text()), [])
        QTest.mouseClick(pw, Qt.LeftButton, pos=at)
        QApplication.processEvents()
        self.assertEqual(len(v.doc[0].search_for(signatures.date_text())), 1)

    def test_the_preview_is_made_once_a_day(self):
        v = self.view()
        a = v.date_preview(0, pymupdf.Point(10, 10))[0]
        b = v.date_preview(0, pymupdf.Point(50, 80))[0]
        self.assertEqual(a.cacheKey(), b.cacheKey())


if __name__ == "__main__":
    unittest.main()
