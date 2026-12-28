"""Alt+wheel sizes a signature, initials or stamp before it's placed (the owner, 28 Dec 2026:
"When placing my signature, is there a way to change the size of it before I place it? I feel
like I should be able to hold a hot key and scroll my mouse wheel").

The see-through preview under the pointer grows or shrinks 10% a notch (25% to 400% of the
usual size), the click places it at that size, and the size is kept for every document until
KanzonasPDF closes. Without Alt the wheel does what it did; letting go of Alt after resizing
doesn't open the menus (Qt's menu bar opens them when Alt is let go with only a wheel turn
between).

    QT_QPA_PLATFORM=offscreen python -m unittest tests.test_alt_wheel_size
"""
import os
import tempfile
import unittest

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import pymupdf  # noqa: E402
from PySide6.QtCore import QEvent, QPoint, QPointF, Qt  # noqa: E402
from PySide6.QtGui import QKeyEvent, QMouseEvent, QWheelEvent  # noqa: E402
from PySide6.QtTest import QTest  # noqa: E402
from PySide6.QtWidgets import QApplication  # noqa: E402

APP = QApplication.instance() or QApplication([])

from kanzonas.document_view import DocumentView  # noqa: E402


def png():
    pix = pymupdf.Pixmap(pymupdf.csRGB, pymupdf.IRect(0, 0, 60, 20), 0)
    pix.set_rect(pix.irect, (200, 0, 0))
    return pix.tobytes("png")


def pump(n=5):
    for _ in range(n):
        APP.processEvents()


def wheel(widget, at, notches=1, alt=True, pixels=0):
    """A wheel turn over widget at local point at (notches of 120, or pixels for a trackpad)."""
    mods = Qt.AltModifier if alt else Qt.NoModifier
    angle = QPoint(0, 120 * notches) if not pixels else QPoint(0, 0)
    ev = QWheelEvent(QPointF(at), QPointF(widget.mapToGlobal(at)), QPoint(0, pixels), angle,
                     Qt.NoButton, mods, Qt.NoScrollPhase, False)
    QApplication.sendEvent(widget, ev)


def move(widget, at):
    QApplication.sendEvent(widget, QMouseEvent(QEvent.MouseMove, QPointF(at),
                                               QPointF(widget.mapToGlobal(at)), Qt.NoButton,
                                               Qt.NoButton, Qt.NoModifier))


class AltWheelSize(unittest.TestCase):
    def setUp(self):
        saved = dict(DocumentView.PREVIEW_SCALE)
        self.addCleanup(lambda: DocumentView.PREVIEW_SCALE.update(saved))
        for k in DocumentView.PREVIEW_SCALE:
            DocumentView.PREVIEW_SCALE[k] = 1.0
        d = pymupdf.open()
        d.new_page(width=612, height=792)
        path = os.path.join(tempfile.mkdtemp(), "d.pdf")
        d.save(path)
        self.v = v = DocumentView(path)
        self.addCleanup(self.close)
        v.resize(900, 900)
        v.show()
        pump()
        v.set_sig_image("signature", png())
        v.set_sig_image("initials", png())
        self.messages = []
        v.statusMessage.connect(self.messages.append)

    def close(self):
        self.v.dirty = False
        self.v.close_doc()
        self.v.close()

    def tool(self, name):
        self.v.set_tool(name)
        pw = self.v.pages[0]
        self.at = QPoint(200, 300)
        move(pw, self.at)
        pump()
        self.assertEqual(pw._ghost, self.at)
        return pw

    def placed_width(self):
        info = self.v.doc[0].get_image_info()
        self.assertEqual(len(info), 1)
        return pymupdf.Rect(info[0]["bbox"]).width

    def test_the_signature_grows_before_the_click_and_is_placed_at_that_size(self):
        pw = self.tool("signature")
        before = pw.grab().toImage()
        usual = self.v.sig_display_rect(0, "signature", pw.to_pdf(self.at)).width
        self.assertAlmostEqual(usual, 144, places=3)
        wheel(self.v.viewport(), self.v.viewport().mapFromGlobal(pw.mapToGlobal(self.at)), 2)
        pump()
        self.assertAlmostEqual(DocumentView.PREVIEW_SCALE["signature"], 1.21, places=6)
        shown = self.v.sig_display_rect(0, "signature", pw.to_pdf(self.at)).width
        self.assertAlmostEqual(shown, 144 * 1.21, places=3)
        self.assertNotEqual(pw.grab().toImage(), before)            # drawn again, bigger
        self.assertIn("Signature: 121% of its usual size (Alt+wheel changes it)",
                      self.messages)
        self.assertEqual(self.v.doc[0].get_image_info(), [])        # nothing placed yet
        QTest.mouseClick(pw, Qt.LeftButton, pos=self.at)
        pump()
        self.assertAlmostEqual(self.placed_width(), 144 * 1.21, delta=0.5)

    def test_it_shrinks_and_stays_between_a_quarter_and_four_times(self):
        self.tool("initials")
        vp = self.v.viewport()
        wheel(vp, QPoint(200, 300), -1)
        self.assertAlmostEqual(DocumentView.PREVIEW_SCALE["initials"], 1 / 1.1, places=6)
        wheel(vp, QPoint(200, 300), 1)
        self.assertEqual(DocumentView.PREVIEW_SCALE["initials"], 1.0)  # back exactly
        for _ in range(40):
            wheel(vp, QPoint(200, 300), -1)
        self.assertEqual(DocumentView.PREVIEW_SCALE["initials"], DocumentView.SCALE_MIN)
        for _ in range(60):
            wheel(vp, QPoint(200, 300), 1)
        self.assertEqual(DocumentView.PREVIEW_SCALE["initials"], DocumentView.SCALE_MAX)
        self.assertEqual(DocumentView.PREVIEW_SCALE["signature"], 1.0)  # each its own

    def test_a_trackpads_small_steps_add_up(self):
        self.tool("signature")
        vp = self.v.viewport()
        for _ in range(3):
            wheel(vp, QPoint(200, 300), pixels=30)
        self.assertEqual(DocumentView.PREVIEW_SCALE["signature"], 1.0)
        wheel(vp, QPoint(200, 300), pixels=30)                      # 120 in all: one notch
        self.assertAlmostEqual(DocumentView.PREVIEW_SCALE["signature"], 1.1, places=6)

    def test_the_stamp_too(self):
        self.tool("stamp")
        pw = self.v.pages[0]
        usual = self.v.stamp_rect(0, pw.to_pdf(self.at)).width
        wheel(self.v.viewport(), QPoint(200, 300), 3)
        self.assertAlmostEqual(self.v.stamp_rect(0, pw.to_pdf(self.at)).width,
                               usual * 1.1 ** 3, places=3)
        self.v.place_stamp(0, pw.to_pdf(self.at))
        page = self.v.doc[0]            # (kept alive while its markups are read)
        widths = [a.rect.width for a in page.annots()]
        self.assertEqual(len(widths), 1)
        self.assertAlmostEqual(widths[0], usual * 1.1 ** 3, delta=0.5)

    def test_without_alt_or_another_tool_the_wheel_does_what_it_did(self):
        self.tool("signature")
        vp = self.v.viewport()
        bar = self.v.verticalScrollBar()
        self.assertGreater(bar.maximum(), 0)
        wheel(vp, QPoint(200, 300), -1, alt=False)
        pump()
        self.assertGreater(bar.value(), 0)                          # scrolled
        self.assertEqual(DocumentView.PREVIEW_SCALE["signature"], 1.0)
        self.v.set_tool("select")
        self.assertFalse(self.v.resize_preview(120))
        self.assertEqual(DocumentView.PREVIEW_SCALE, {"signature": 1.0, "initials": 1.0,
                                                      "stamp": 1.0})

    def test_kept_for_the_next_document(self):
        self.tool("signature")
        wheel(self.v.viewport(), QPoint(200, 300), 1)
        other = DocumentView(self.v.path)
        try:
            other.set_sig_image("signature", png())
            r = other.sig_display_rect(0, "signature", pymupdf.Point(100, 100))
            self.assertAlmostEqual(r.width, 144 * 1.1, places=3)
        finally:
            other.dirty = False
            other.close_doc()
            other.close()


class AltLetGo(unittest.TestCase):
    """Letting go of Alt after Alt+wheel doesn't open the menus."""

    def test_the_menus_stay_closed(self):
        from kanzonas.main_window import MainWindow
        saved = dict(DocumentView.PREVIEW_SCALE)
        self.addCleanup(lambda: DocumentView.PREVIEW_SCALE.update(saved))
        d = pymupdf.open()
        d.new_page()
        path = os.path.join(tempfile.mkdtemp(), "m.pdf")
        d.save(path)
        w = MainWindow()
        self.addCleanup(lambda: (setattr(w, "_close_confirmed", True), w.close(), pump()))
        w.resize(1100, 800)
        w.show()
        w.menuBar().setVisible(True)
        pump()
        w.open_file(path)
        pump()
        v = w.view()
        v.set_sig_image("signature", png())
        v.set_tool("signature")
        mb = w.menuBar()
        self.assertTrue(mb.isVisible())

        def alt(kind):
            ev = QKeyEvent(kind, Qt.Key_Alt, Qt.AltModifier if kind != QEvent.KeyRelease
                           else Qt.NoModifier)
            QApplication.sendEvent(v.viewport(), ev)
        alt(QEvent.ShortcutOverride)
        alt(QEvent.KeyPress)
        wheel(v.viewport(), QPoint(200, 300), 1)
        alt(QEvent.KeyRelease)
        pump()
        self.assertAlmostEqual(DocumentView.PREVIEW_SCALE["signature"], 1.1, places=6)
        self.assertIsNone(mb.activeAction())                        # no menu title lit
        self.assertFalse(mb.hasFocus())


if __name__ == "__main__":
    unittest.main()
