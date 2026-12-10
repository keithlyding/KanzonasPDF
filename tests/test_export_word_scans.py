"""Export to Word of scanned pages (the owner, 10 Dec 2026: "export to word only exports it as
pictures of each page"): pdf2docx reads only text that shows, so a scan's recognized text
(written invisibly over the picture) was left out and the page became one picture. Such pages
are rebuilt first: the text written to show, the table's ruled lines as lines, a logo and a
signature as pictures."""
import os
import re
import tempfile
import unittest
from unittest import mock

import numpy as np
import pymupdf

from kanzonas import export

ROWS = [("Item", "Qty", "Amount"), ("Pump inspection", "1", "$450.00"),
        ("Seal kit", "2", "$180.00"), ("Labor (hours)", "6", "$720.00"),
        ("Total", "", "$1350.00")]
XS = [72, 300, 380, 520]
TOP = 220


def printed():
    """A made-up invoice as printed: [(text, font, size, (x, y))] and the page drawn."""
    doc = pymupdf.open()
    p = doc.new_page()
    p.draw_circle((90, 70), 22, color=(0.1, 0.3, 0.6), fill=(0.1, 0.3, 0.6))
    p.insert_text((80, 76), "AC", fontsize=14, fontname="hebo", color=(1, 1, 1))
    lines = [("Acme Pump Service", "hebo", 20, (130, 70)),
             ("1200 River Road, Springfield", "helv", 10, (130, 88)),
             ("INVOICE 2026-117", "hebo", 16, (72, 140)),
             ("Thank you for your business. Payment is due within thirty days.", "tiro", 11,
              (72, 170)),
             ("Authorized signature", "tiit", 9, (400, 455))]
    for r, row in enumerate(ROWS):
        for c, cell in enumerate(row):
            rect = pymupdf.Rect(XS[c], TOP + r * 24, XS[c + 1], TOP + (r + 1) * 24)
            p.draw_rect(rect, width=1)
            if cell:
                lines.append((cell, "hebo" if r == 0 or row[0] == "Total" else "helv", 11,
                              (rect.x0 + 6, rect.y1 - 8)))
    p.draw_polyline([(380 + i * 4, 420 + 10 * np.sin(i / 2.0)) for i in range(30)], width=1.5)
    p.draw_line((370, 440), (520, 440), width=0.8)
    for t, f, s, at in lines:
        p.insert_text(at, t, fontsize=s, fontname=f)
    return doc, lines


def scanned(with_text=True, tilt=0.0):
    """The invoice as a scanner gives it (200 dpi, grain, soft letters), with an OCR text
    layer (invisible Helvetica stretched over each line) unless with_text is False; tilt:
    degrees the paper lay turned (counterclockwise) on the scanner."""
    import cv2
    src, lines = printed()
    pix = src[0].get_pixmap(dpi=200)
    a = np.frombuffer(pix.samples, np.uint8).reshape(pix.height, pix.width, 3).astype(float)
    if tilt:
        turn = cv2.getRotationMatrix2D((pix.width / 2, pix.height / 2), tilt, 1.0)
        a = cv2.warpAffine(a, turn, (pix.width, pix.height), borderValue=(255, 255, 255))
        k = pix.width / src[0].rect.width
        lines = [(t, f, s, tuple(float(v) / k for v in turn @ np.array([x * k, y * k, 1.0])))
                 for t, f, s, (x, y) in lines]
    a = (a + np.roll(a, 1, 0) + np.roll(a, 1, 1)) / 3
    a = a * 0.92 + 12 + np.random.default_rng(5).normal(0, 5, a.shape)
    pic = pymupdf.Pixmap(pymupdf.csRGB, pix.width, pix.height,
                         np.clip(a, 0, 255).astype(np.uint8).tobytes(), False)
    doc = pymupdf.open()
    page = doc.new_page()
    page.insert_image(page.rect, pixmap=pic)
    if with_text:
        for t, f, s, (x, y) in lines:
            o = pymupdf.Point(x, y)
            k = pymupdf.get_text_length(t, f, s) / pymupdf.get_text_length(t, "helv", s)
            page.insert_text(o, t, fontsize=s, fontname="helv", render_mode=3,
                             morph=(o, pymupdf.Matrix(k, 1)))
    return doc


def word(doc):
    """(to_word's answer, the Word document's paragraphs' text, its tables' cells, its
    pictures)."""
    from docx import Document
    out = os.path.join(tempfile.mkdtemp(), "out.docx")
    try:
        got = export.to_word(doc.tobytes(), out)
        d = Document(out)
        paras = [p.text for p in d.paragraphs]
        cells = list({c._tc: c.text.strip() for t in d.tables for row in t.rows
                      for c in row.cells}.values())    # (a merged cell once)
        pictures = len(d.inline_shapes) + d.element.body.xml.count("<wp:anchor")
        return got, paras, cells, pictures
    finally:
        if os.path.exists(out):
            os.remove(out)
        os.rmdir(os.path.dirname(out))


class ScannedPages(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.got, cls.paras, cls.cells, cls.pictures = word(scanned())

    def test_rebuilt(self):
        self.assertEqual(self.got, {"rebuilt": [1], "unread": []})

    def test_its_text_is_text(self):
        text = "\n".join(self.paras + self.cells)
        for t in ("Acme Pump Service", "INVOICE 2026-117", "Thank you for your business",
                  "Authorized signature"):
            self.assertIn(t, text)

    def test_its_table_is_a_table(self):
        for t in ("Item", "Pump inspection", "$450.00", "Seal kit", "Total", "$1350.00"):
            self.assertIn(t, self.cells)

    def test_the_logo_and_the_signature_are_pictures(self):
        self.assertGreaterEqual(self.pictures, 2)
        # (the logo's white letters stay in its picture, not written over it as text)
        self.assertNotIn("AC", [p.strip() for p in self.paras])


class OtherPages(unittest.TestCase):
    def test_a_scan_not_yet_recognized_is_a_picture_and_said_so(self):
        got, paras, cells, pictures = word(scanned(with_text=False))
        self.assertEqual(got, {"rebuilt": [], "unread": [1]})
        self.assertFalse("".join(paras + cells).strip())
        self.assertEqual(pictures, 1)

    def test_a_printed_page_as_before(self):
        doc, _lines = printed()
        got, paras, cells, _pictures = word(doc)
        self.assertEqual(got, {"rebuilt": [], "unread": []})
        self.assertIn("$450.00", cells)
        self.assertIn("INVOICE 2026-117", "\n".join(paras))

    def test_turned_pages(self):
        """Pages stored sideways and turned upright with Rotate pages (pdf2docx leaves out a
        turned page's text, a printed one's too): exported as they're shown."""
        side = pymupdf.open()
        for doc in (scanned(), printed()[0]):
            page = side.new_page(width=doc[0].rect.height, height=doc[0].rect.width)
            page.show_pdf_page(page.rect, doc, 0, rotate=90)
            page.set_rotation(90)              # (shown upright again)
        got, paras, cells, _pictures = word(side)
        self.assertEqual(got, {"rebuilt": [1], "unread": []})
        text = "\n".join(paras + cells)
        self.assertEqual(text.count("INVOICE 2026-117"), 2, text)
        self.assertEqual(cells.count("Pump inspection"), 2, cells)

    def test_a_scan_a_little_turned_keeps_its_table(self):
        """A page that lay a little turned on the scanner is straightened: its table's lines,
        written straight across and down, would otherwise cut through its rows (at this
        turn, without straightening, the table loses every row)."""
        from docx import Document
        out = os.path.join(tempfile.mkdtemp(), "out.docx")
        self.addCleanup(lambda: (os.remove(out), os.rmdir(os.path.dirname(out))))
        self.assertEqual(export.to_word(scanned(tilt=2.75).tobytes(), out),
                         {"rebuilt": [1], "unread": []})
        d = Document(out)
        rows = [[c.text.strip() for c in r.cells] for t in d.tables for r in t.rows]
        for want in ROWS:
            # each row of the invoice is a row of the table, its cells in order
            self.assertTrue(any([c for c in row if c] == [c for c in want if c] for row in rows),
                            (want, rows))
        # and its lines are lines (the table's borders), not pictures of them
        self.assertGreaterEqual(d.element.body.xml.count("<w:top "), 3)

    def test_a_bold_label_and_its_regular_value_keep_their_weights(self):
        """A form's "Inspection Number: 1926666" is one line to the OCR: the label stays
        bold and the number regular in Word, in one paragraph, on one line."""
        from docx import Document
        from tests.test_scan_edit import scan_runs
        doc = scan_runs([("Inspection Number: ", "hebo"), ("1926666", "helv")])
        out = os.path.join(tempfile.mkdtemp(), "out.docx")
        self.addCleanup(lambda: (os.remove(out), os.rmdir(os.path.dirname(out))))
        self.assertEqual(export.to_word(doc.tobytes(), out), {"rebuilt": [1], "unread": []})
        paras = [p for p in Document(out).paragraphs if "1926666" in p.text]
        self.assertEqual(len(paras), 1, [p.text for p in Document(out).paragraphs])
        runs = [(r.text, bool(r.bold)) for r in paras[0].runs if r.text.strip()]
        self.assertEqual([b for t, b in runs if "Number" in t], [True], runs)
        self.assertEqual([b for t, b in runs if "1926666" in t], [False], runs)

    def test_bold_italic_lines_stay_bold_italic(self):
        from docx import Document
        from tests.test_scan_edit import scan_runs
        doc = scan_runs([("I certify that a copy of this request was posted", "tibi")])
        out = os.path.join(tempfile.mkdtemp(), "out.docx")
        self.addCleanup(lambda: (os.remove(out), os.rmdir(os.path.dirname(out))))
        export.to_word(doc.tobytes(), out)
        runs = [r for p in Document(out).paragraphs for r in p.runs if "certify" in r.text]
        self.assertEqual([(bool(r.bold), bool(r.italic)) for r in runs], [(True, True)])

    def test_only_the_pages_asked_for(self):
        doc = scanned()
        doc.insert_pdf(printed()[0])
        from docx import Document
        out = os.path.join(tempfile.mkdtemp(), "out.docx")
        try:
            self.assertEqual(export.to_word(doc.tobytes(), out, pages=[1]),
                             {"rebuilt": [], "unread": []})
            self.assertEqual(export.to_word(doc.tobytes(), out, pages=[0]),
                             {"rebuilt": [1], "unread": []})
            self.assertIn("Pump inspection", [c.text.strip() for t in Document(out).tables
                                              for row in t.rows for c in row.cells])
        finally:
            os.remove(out)
            os.rmdir(os.path.dirname(out))


def scan_of(src, lines):
    """src's first page as a scanner gives it (200 dpi, soft letters, grain), with an OCR
    text layer: lines [(text, (x0, baseline), x1)], invisible Helvetica stretched from x0 to
    x1."""
    pix = src[0].get_pixmap(dpi=200)
    a = np.frombuffer(pix.samples, np.uint8).reshape(pix.height, pix.width, 3).astype(float)
    a = (a + np.roll(a, 1, 0) + np.roll(a, 1, 1)) / 3
    a = a * 0.92 + 12 + np.random.default_rng(7).normal(0, 5, a.shape)
    pic = pymupdf.Pixmap(pymupdf.csRGB, pix.width, pix.height,
                         np.clip(a, 0, 255).astype(np.uint8).tobytes(), False)
    doc = pymupdf.open()
    page = doc.new_page(width=src[0].rect.width, height=src[0].rect.height)
    page.insert_image(page.rect, pixmap=pic)
    for t, (x, y), x1 in lines:
        o = pymupdf.Point(x, y)
        k = (x1 - x) / pymupdf.get_text_length(t, "helv", 11)
        page.insert_text(o, t, fontsize=11, fontname="helv", render_mode=3,
                         morph=(o, pymupdf.Matrix(k, 1)))
    return doc


class Forms(unittest.TestCase):
    """A scanned form: its lines to write on, beside a label, are underscores after the label
    (on its line in Word, not a picture apart or a line Word drops), and its check boxes are
    box characters before their words, which keep their places (the OCR reads "[ ] Good
    [ ] Fair [x] Poor" as one line "Good Fair Poor", its boxes taken for letters)."""

    @classmethod
    def setUpClass(cls):
        from docx import Document
        src = pymupdf.open()
        p = src.new_page()
        lines = []
        for label, y in (("Inspector name:", 100), ("Signature:", 140)):
            p.insert_text((72, y), label, fontname="helv", fontsize=11)
            end = 72 + pymupdf.get_text_length(label, "helv", 11)
            p.draw_line((end + 4, y + 2), (end + 220, y + 2), width=0.8)
            lines.append((label, (72, y), end + 5))        # (the box takes in a bit of it)
        for k, (x, word) in enumerate(((72, "Good"), (140, "Fair"), (200, "Poor"))):
            p.draw_rect((x, 170, x + 8, 178), width=0.7)
            if k == 2:
                p.draw_line((x + 1.5, 171.5), (x + 6.5, 176.5), width=0.7)
                p.draw_line((x + 6.5, 171.5), (x + 1.5, 176.5), width=0.7)
            p.insert_text((x + 12, 178), word, fontname="helv", fontsize=11)
        lines.append(("Good Fair Poor", (72, 178),
                      212 + pymupdf.get_text_length("Poor", "helv", 11)))
        out = os.path.join(tempfile.mkdtemp(), "out.docx")
        try:
            cls.got = export.to_word(scan_of(src, lines).tobytes(), out)
            d = Document(out)
            cls.paras = [p.text for p in d.paragraphs if p.text.strip()]
            cls.pictures = len(d.inline_shapes) + d.element.body.xml.count("<wp:anchor")
        finally:
            os.remove(out)
            os.rmdir(os.path.dirname(out))

    def test_rebuilt_with_no_pictures(self):
        self.assertEqual(self.got, {"rebuilt": [1], "unread": []})
        self.assertEqual(self.pictures, 0, self.paras)

    def test_lines_to_write_on_are_underscores_after_their_labels(self):
        for label in ("Inspector name:", "Signature:"):
            para = [t for t in self.paras if label in t]
            self.assertEqual(len(para), 1, self.paras)
            self.assertRegex(para[0], re.escape(label) + r"\s*_{25,}", self.paras)

    def test_check_boxes_before_their_words(self):
        para = [t for t in self.paras if "Good" in t]
        self.assertEqual(len(para), 1, self.paras)
        text = para[0]
        self.assertRegex(text, r"Good\s+\S*\s*Fair\s+\S*\s*Poor")   # (words apart)
        if export._box_face() is None:
            self.skipTest("no font with box characters on this computer")
        self.assertRegex(text, "\u2610\\s*Good\\s+\u2610\\s*Fair\\s+\u2612\\s*Poor")


class TheMessage(unittest.TestCase):
    """File > Export to > Word says which scanned pages were written from their recognized
    text (to be checked against the scan) and which had none to write (Recognize text first)."""

    def test_it_names_the_pages(self):
        from PySide6.QtWidgets import QFileDialog, QInputDialog, QMessageBox
        from tests.test_battery_15 import APP, Window
        doc = scanned()
        doc.insert_pdf(scanned(with_text=False))
        folder = tempfile.mkdtemp()
        src = os.path.join(folder, "invoice.pdf")
        doc.save(src)
        case = Window()
        case.setUp()
        try:
            w = case.w
            w.open_file(src)
            APP.processEvents()
            target = os.path.join(folder, "invoice.docx")
            with mock.patch.object(QFileDialog, "getSaveFileName", return_value=(target, "")), \
                    mock.patch.object(QInputDialog, "getItem", return_value=("All pages", True)), \
                    mock.patch.object(QMessageBox, "information") as said:
                w.export_as("word")
            msg = said.call_args[0][2]
            self.assertIn("Scanned pages (1) were written from their recognized text", msg)
            self.assertIn("Scanned pages without recognized text (2)", msg)
            self.assertIn("Recognize text (OCR)...", msg)
            self.assertTrue(os.path.getsize(target))
        finally:
            case.doCleanups()


if __name__ == "__main__":
    unittest.main()
