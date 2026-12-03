"""Form fields that fit what's printed (the owner, 3 Dec 2026): a click with a form tool on a
printed checkbox or blank line makes a field of its size; Detect form fields on a form made
in Word (Wingdings checkboxes, underlined headings, a label cut at an open bracket, lines
with no label of their own); and the mouse wheel leaves dropdowns and number boxes alone.

    QT_QPA_PLATFORM=offscreen python -m unittest tests.test_fit_fields
"""
import os
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import pymupdf  # noqa: E402
from PySide6.QtCore import QPoint, QPointF, Qt  # noqa: E402
from PySide6.QtGui import QWheelEvent  # noqa: E402
from PySide6.QtTest import QTest  # noqa: E402
from PySide6.QtWidgets import (QApplication, QComboBox, QMessageBox, QScrollArea,  # noqa: E402
                               QSpinBox, QVBoxLayout, QWidget)

APP = QApplication.instance() or QApplication([])

from kanzonas import form_detect, wheel_guard  # noqa: E402
from kanzonas import document_view as DV  # noqa: E402
from kanzonas.document_view import DocumentView  # noqa: E402


def wingdings(page, xy, text, size=11):
    """Text in a font named Wingdings (Word's checkboxes are its letters: q draws ❑)."""
    page.insert_text(xy, text, fontsize=size, fontname="cour")
    for xref, _ext, _type, base, _name, _enc in page.get_fonts():
        if base == "Courier":
            page.parent.xref_set_key(xref, "BaseFont", "/Wingdings")


def word_form(d):
    """A page like the owner's Estate Planning Worksheet (made in Word)."""
    p = d.new_page(width=612, height=792)
    # checkboxes as Wingdings q, with their labels
    wingdings(p, (180, 100), "q")
    p.insert_text((192, 100), "Yes", fontsize=11)
    wingdings(p, (230, 100), "q")
    p.insert_text((242, 100), "No", fontsize=11)
    # an underlined heading: Word draws the underline through the letters' tails
    p.insert_text((72, 140), "Client's Agents:", fontsize=11)
    p.draw_line((72, 141.5), (150, 141.5), width=0.6)
    # "Initial" as an adjective, two lines one under the other
    p.insert_text((72, 170), "Name (Initial Sole):", fontsize=11)
    p.insert_text((180, 170), "_" * 40, fontsize=11)
    p.insert_text((72, 190), "Name (Initial Co):", fontsize=11)
    p.insert_text((180, 190), "_" * 40, fontsize=11)
    # an address with a second line that has no label of its own
    p.insert_text((72, 230), "Home Address:", fontsize=11)
    p.insert_text((180, 230), "_" * 40, fontsize=11)
    p.insert_text((180, 254), "_" * 25, fontsize=11)
    # a label running past an open bracket on the line above the blank
    wingdings(p, (72, 300), "q")
    p.insert_text((86, 300), "All to an entity (like a", fontsize=11)
    p.insert_text((210, 300), "_____", fontsize=11)
    return p


class Detect(unittest.TestCase):
    def test_wingdings_q_is_a_checkbox(self):
        d = pymupdf.open()
        found = form_detect.detect(word_form(d))
        checks = [f["name"] for f in found if f["kind"] == "check"]
        self.assertIn("Yes", checks)
        self.assertIn("No", checks)
        # nor is the q in a label any more
        self.assertFalse(any(f["name"].startswith("q ") for f in found))

    def test_an_underlined_heading_is_no_field(self):
        d = pymupdf.open()
        found = form_detect.detect(word_form(d))
        for f in found:
            self.assertFalse(f["rect"].intersects(pymupdf.Rect(72, 128, 150, 142)), f)

    def test_initial_as_a_word_is_a_text_field_and_both_lines_are_found(self):
        d = pymupdf.open()
        found = {f["name"]: f for f in form_detect.detect(word_form(d))}
        self.assertEqual(found["Name (Initial Sole)"]["kind"], "text")
        self.assertEqual(found["Name (Initial Co)"]["kind"], "text")
        self.assertFalse(found["Name (Initial Sole)"]["rect"].intersects(
            found["Name (Initial Co)"]["rect"]))
        self.assertEqual(form_detect._kind("Client Initial:"), "initials")
        self.assertEqual(form_detect._kind("Initials"), "initials")
        self.assertEqual(form_detect._kind("Initial here"), "initials")
        self.assertEqual(form_detect._kind("Initial appointment date"), "date")
        self.assertEqual(form_detect._kind("Initial deposit"), "text")

    def test_a_second_line_under_one_with_a_field_gets_one(self):
        d = pymupdf.open()
        found = form_detect.detect(word_form(d))
        homes = [f for f in found if f["name"] == "Home Address"]
        self.assertEqual(len(homes), 2)
        self.assertGreater(homes[1]["rect"].y0, homes[0]["rect"].y1 - 1)

    def test_a_label_cut_at_an_open_bracket(self):
        self.assertEqual(form_detect.clean_label("All to an entity (like a"), "All to an entity")
        self.assertEqual(form_detect.clean_label("Credit Card ( +3%)"), "Credit Card ( +3%)")
        self.assertEqual(form_detect.clean_label("Total) due"), "Total due")
        self.assertEqual(form_detect.clean_label("9."), "")
        self.assertEqual(form_detect.clean_label("% Child 2"), "Child 2")

    def test_a_row_of_blanks_is_one_height(self):
        d = pymupdf.open()
        p = d.new_page(width=612, height=792)
        p.insert_text((72, 100), "All to children in different shares:", fontsize=11)
        p.insert_text((120, 114), "Child 1 ____%  Child 2 ____%  Child 3 ____%", fontsize=11)
        found = [f for f in form_detect.detect(p) if f["name"].startswith("Child")]
        self.assertEqual(len(found), 3)
        self.assertEqual(len({round(f["rect"].height, 2) for f in found}), 1)


class Quiet(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(self.tmp.cleanup)
        self.boxes = []
        for name in ("information", "critical", "warning"):
            patch = mock.patch.object(QMessageBox, name,
                                      side_effect=lambda *a, **k: self.boxes.append(a[2:3]))
            patch.start()
            self.addCleanup(patch.stop)
        patch = mock.patch.object(DV, "USE_JOURNAL", True)
        patch.start()
        self.addCleanup(patch.stop)

    def open(self, build):
        path = os.path.join(self.tmp.name, "f.pdf")
        d = pymupdf.open()
        build(d)
        d.save(path)
        d.close()
        v = DocumentView(path)

        def close():
            if not v.doc.is_closed:
                v.dirty = False
                v.close_doc()
        self.addCleanup(close)
        return v


class CreateDetected(Quiet):
    def test_every_field_found_on_the_word_form_is_made(self):
        # (the owner's page 5: a name cut at "(like a" stopped Create fields with
        # "code=8: invalid key in dict")
        v = self.open(word_form)
        found = v.detect_fields()
        self.assertEqual(v.create_detected_fields(found), len(found))
        self.assertEqual(self.boxes, [])
        names = [w.field_name for w in v.doc[0].widgets()]
        self.assertEqual(len(names), len(found))
        self.assertTrue(all(n.count("(") == n.count(")") for n in names), names)

    def test_a_name_with_an_open_bracket_is_written(self):
        self.assertEqual(DocumentView._writable("Group (A"), "Group")
        self.assertEqual(DocumentView._writable("a\\b"), "a b")
        self.assertEqual(DocumentView._writable("Phone(s)"), "Phone(s)")


def fit_form(d):
    p = d.new_page(width=612, height=792)
    p.draw_rect((100, 100, 112, 112), width=0.8)            # a printed checkbox
    p.insert_text((118, 110), "Yes", fontsize=11)
    wingdings(p, (100, 140), "q")                           # a Word checkbox
    p.insert_text((114, 140), "No", fontsize=11)
    p.insert_text((72, 200), "Name:", fontsize=11)
    p.draw_line((110, 202), (400, 202), width=0.8)          # a blank line
    p.insert_text((72, 240), "Signature:", fontsize=11)
    p.draw_line((130, 242), (330, 242), width=0.8)
    p.draw_rect((72, 300, 400, 340), width=0.8)             # a box with a label in it
    p.insert_text((75, 309), "Company", fontsize=7)
    return p


class Fit(Quiet):
    def test_fit_finds_boxes_and_lines(self):
        d = pymupdf.open()
        sh = form_detect.Shapes(fit_form(d))
        r = form_detect.fit(sh, (105, 106), "check")
        self.assertEqual([round(v) for v in r], [100, 100, 112, 112])
        r = form_detect.fit(sh, (105, 136), "check")
        self.assertIsNotNone(r)
        self.assertLess(abs(r.width - r.height), 0.5)
        self.assertIsNone(form_detect.fit(sh, (300, 500), "check"))
        r = form_detect.fit(sh, (250, 195), "text")
        self.assertEqual((round(r.x0), round(r.x1), round(r.y1)), (110, 400, 201))
        self.assertTrue(12 <= r.height <= 22, r)
        sig = form_detect.fit(sh, (200, 230), "signature")
        self.assertEqual((round(sig.x0), round(sig.x1)), (130, 330))
        self.assertGreater(sig.height, r.height)
        cell = form_detect.fit(sh, (200, 330), "text")
        self.assertGreater(cell.y0, 309)        # (under the label at the box's top)
        self.assertEqual((round(cell.x0), round(cell.x1)), (74, 398))
        self.assertIsNone(form_detect.fit(sh, (300, 500), "text"))

    def test_a_click_makes_a_field_of_that_size_and_a_drag_what_was_drawn(self):
        v = self.open(fit_form)
        P = pymupdf.Point
        v.create_field(0, "f_check", P(105, 106), P(105, 106), True)
        v.create_field(0, "f_text", P(250, 196), P(250, 196), True)
        v.create_field(0, "f_text", P(150, 400), P(300, 430), False)
        v.create_field(0, "f_text", P(450, 600), P(450, 600), True)     # (nothing printed)
        rects = sorted([w.rect for w in v.doc[0].widgets()], key=lambda r: r.y0)
        self.assertEqual([round(x) for x in rects[0]], [100, 100, 112, 112])
        self.assertEqual((round(rects[1].x0), round(rects[1].x1)), (110, 400))
        self.assertEqual([round(x) for x in rects[2]], [150, 400, 300, 430])
        self.assertEqual([round(x) for x in rects[3]], [450, 600, 610, 620])

    def test_no_fit_over_a_field_already_there(self):
        v = self.open(fit_form)
        P = pymupdf.Point
        v.create_field(0, "f_text", P(250, 196), P(250, 196), True)
        self.assertIsNone(v.fit_field(0, P(250, 196), "f_text"))
        v.undo()
        self.assertIsNotNone(v.fit_field(0, P(250, 196), "f_text"))


def pump(n=8):
    for _ in range(n):
        APP.processEvents()


class WithTheMouse(unittest.TestCase):
    """Through the window, as the owner works: hover shows the box, a click makes it."""

    def setUp(self):
        from kanzonas.main_window import MainWindow
        d = pymupdf.open()
        fit_form(d)
        path = os.path.join(tempfile.mkdtemp(), "fit.pdf")
        d.save(path)
        self.w = w = MainWindow()
        w.resize(1400, 900)
        w.show()
        pump()
        w.open_file(path)
        pump()
        self.v = w.view()
        self.pw = self.v.pages[0]

    def tearDown(self):
        self.w._close_confirmed = True
        self.w.close()
        pump()

    def at(self, x, y):
        return self.pw.to_screen(pymupdf.Rect(x, y, x, y)).topLeft().toPoint()

    def test_hover_shows_what_a_click_makes(self):
        self.w.set_tool("f_check")
        pump()
        QTest.mouseMove(self.pw, self.at(105, 106))
        pump()
        self.assertEqual([round(x) for x in self.pw._fit_hover], [100, 100, 112, 112])
        QTest.mouseMove(self.pw, self.at(300, 500))
        pump()
        self.assertIsNone(self.pw._fit_hover)
        QTest.mouseClick(self.pw, Qt.LeftButton, Qt.NoModifier, self.at(105, 106))
        pump()
        rects = [w.rect for w in self.v.doc[0].widgets()]
        self.assertEqual([[round(x) for x in r] for r in rects], [[100, 100, 112, 112]])
        # over the field just made: no outline (a click there selects it)
        QTest.mouseMove(self.pw, self.at(106, 107))
        pump()
        self.assertIsNone(self.pw._fit_hover)

    def test_the_wheel_over_a_ribbon_dropdown_leaves_it(self):
        combos = [c for c in self.w.findChildren(QComboBox) if c.isVisible() and c.count() > 1]
        self.assertTrue(combos)
        c = combos[0]
        before = c.currentIndex()
        pos = QPointF(c.width() / 2, c.height() / 2)
        ev = QWheelEvent(pos, QPointF(c.mapToGlobal(pos.toPoint())), QPoint(0, 0),
                         QPoint(0, -120), Qt.NoButton, Qt.NoModifier, Qt.NoScrollPhase, False)
        QApplication.sendEvent(c, ev)
        pump()
        self.assertEqual(c.currentIndex(), before)


class Wheel(unittest.TestCase):
    def wheel(self, w, dy=-120):
        pos = QPointF(w.width() / 2, w.height() / 2)
        ev = QWheelEvent(pos, QPointF(w.mapToGlobal(pos.toPoint())), QPoint(0, 0),
                         QPoint(0, dy), Qt.NoButton, Qt.NoModifier, Qt.NoScrollPhase, False)
        QApplication.sendEvent(w, ev)

    def test_the_wheel_scrolls_past_dropdowns_and_number_boxes(self):
        wheel_guard.install()
        area = QScrollArea()
        self.addCleanup(area.deleteLater)
        inner = QWidget()
        lay = QVBoxLayout(inner)
        combo = QComboBox()
        combo.addItems(["one", "two", "three"])
        spin = QSpinBox()
        spin.setValue(5)
        lay.addWidget(combo)
        lay.addWidget(spin)
        lay.addSpacing(3000)
        area.setWidget(inner)
        area.resize(300, 200)
        area.show()
        APP.processEvents()
        bar = area.verticalScrollBar()
        self.wheel(combo)
        self.wheel(spin)
        self.wheel(spin.lineEdit())
        APP.processEvents()
        self.assertEqual(combo.currentIndex(), 0)
        self.assertEqual(spin.value(), 5)
        self.assertGreater(bar.value(), 0)       # (what they're in scrolled instead)
        # the keyboard still changes them
        combo.setFocus()
        spin.stepUp()
        self.assertEqual(spin.value(), 6)


if __name__ == "__main__":
    unittest.main()
