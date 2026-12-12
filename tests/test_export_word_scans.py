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

    def test_the_logo_is_whole(self):
        # (the strip of its disc between its letters isn't a table's line: cut out of the
        # picture and drawn again thinner, it left white slits through the logo)
        out = pymupdf.open()
        export._rebuilt_scan(scanned()[0], out)
        logo = pymupdf.Rect(66, 46, 114, 94)
        self.assertEqual([d["rect"] for d in out[0].get_drawings() if d["rect"].intersects(logo)],
                         [])
        pix = out[0].get_pixmap(dpi=144, clip=pymupdf.Rect(84, 52, 100, 62))
        light = np.frombuffer(pix.samples, np.uint8).reshape(pix.height, pix.width, 3).min(axis=2)
        self.assertLess((light > 200).mean(), 0.02)        # (all of it the disc's blue)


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


def scan_of(src, lines, hollow=(), dots=()):
    """src's first page as a scanner gives it (200 dpi, soft letters, grain), with an OCR
    text layer: lines [(text, (x0, baseline), x1)], invisible Helvetica stretched from x0 to
    x1. The letters in the rects hollow (points) come out as a poor copier prints bold ones:
    their outline, hatched inside; the rects dots are shaded with dots (one in every 5 by 5
    pixels, every other row shifted, as on the citation)."""
    pix = src[0].get_pixmap(dpi=200)
    a = np.frombuffer(pix.samples, np.uint8).reshape(pix.height, pix.width, 3).astype(float)
    for r in dots:
        k = 200 / 72
        x0, y0, x1, y1 = (int(r[0] * k), int(r[1] * k), int(r[2] * k), int(r[3] * k))
        for dy, dx in ((0, 0), (5, 2)):        # (every other row shifted, as a screen is)
            a[y0 + dy:y1:10, x0 + dx:x1:5] = np.minimum(a[y0 + dy:y1:10, x0 + dx:x1:5], 60)
    for r in hollow:
        k = 200 / 72
        x0, y0, x1, y1 = (int(r[0] * k), int(r[1] * k), int(r[2] * k) + 1, int(r[3] * k) + 1)
        ink = a[y0:y1, x0:x1].mean(axis=2) < 128
        inside = ink.copy()
        for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            inside &= np.roll(ink, (dy, dx), (0, 1))
        yy, xx = np.mgrid[y0:y1, x0:x1]
        a[y0:y1, x0:x1][inside & ((xx + yy) % 3 != 0)] = 255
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


class UnderlinedHeadings(unittest.TestCase):
    """Scanned headings drawn with a line under them stay bold and underlined in Word, at the
    size they are (the underline crosses the descenders: the letters aren't cut short by it),
    each their own paragraph above the body text."""

    HEADS = (("POST THIS CITATION", "tibo"), ("CORRECT THE VIOLATIONS", "tibo"),
             ("Employer Rights", "hebo"))

    @classmethod
    def setUpClass(cls):
        from docx import Document
        src = pymupdf.open()
        p = src.new_page()
        lines = []
        y = 100
        body = "The employer must post this citation near each place where the violation occurred."
        for head, font in cls.HEADS:
            w = pymupdf.get_text_length(head, font, 11)
            p.insert_text((72, y), head, fontname=font, fontsize=11)
            p.draw_line((72, y + 1.8), (72 + w, y + 1.8), width=0.8)
            lines.append((head, (72, y), 72 + w))
            for k in range(2):
                p.insert_text((72, y + 18 + 13 * k), body, fontname="tiro", fontsize=10)
                lines.append((body, (72, y + 18 + 13 * k),
                              72 + pymupdf.get_text_length(body, "tiro", 10)))
            y += 70
        out = os.path.join(tempfile.mkdtemp(), "out.docx")
        scan = scan_of(src, lines)
        rebuilt = pymupdf.open()
        export._rebuilt_scan(scan[0], rebuilt)
        # (the lines as written for pdf2docx, to tell why a failure happens: the fonts
        # matched depend on the computer's)
        cls.written = [(ln["spans"][0]["text"][:14], ln["spans"][0]["font"],
                        round(ln["spans"][0]["size"], 1), [round(v, 1) for v in ln["bbox"]])
                       for b in rebuilt[0].get_text("dict")["blocks"]
                       for ln in b.get("lines", [])]
        try:
            cls.got = export.to_word(scan.tobytes(), out)
            cls.paras = [[(r.text, bool(r.bold), bool(r.underline),
                           r.font.size.pt if r.font.size else None)
                          for r in para.runs if r.text.strip()]
                         for para in Document(out).paragraphs if para.text.strip()]
            # (to tell why a heading isn't apart: its paragraph's markup, and what tidying
            # the file again says; to_word passes over an error there)
            cls.markup = [para._p.xml for para in Document(out).paragraphs
                          if cls.HEADS[0][0] in para.text][:1]
            try:
                export._tidy_word(out, scans=True)
                cls.tidied = "tidied again without an error"
            except Exception:
                import traceback
                cls.tidied = traceback.format_exc()
        finally:
            os.remove(out)
            os.rmdir(os.path.dirname(out))

    def test_bold_and_underlined_paragraphs_of_their_own(self):
        why = (self.paras, self.written, self.tidied, self.markup)
        for head, _font in self.HEADS:
            para = [runs for runs in self.paras if head in "".join(r[0] for r in runs)]
            self.assertEqual(len(para), 1, why)
            self.assertEqual("".join(r[0] for r in para[0]).strip(), head, why)
            for text, bold, underline, _size in para[0]:
                self.assertTrue(bold and underline, (text, self.paras))

    def test_their_size(self):
        for head, _font in self.HEADS:
            sizes = [r[3] for runs in self.paras for r in runs if head.split()[0] in r[0]]
            self.assertTrue(sizes, self.paras)
            for size in sizes:
                self.assertAlmostEqual(size, 11, delta=0.6, msg=self.paras)

    def test_the_body_text_plain(self):
        body = [r for runs in self.paras for r in runs if "employer must" in r[0]]
        self.assertTrue(body, self.paras)
        for text, bold, underline, _size in body:
            self.assertFalse(bold or underline, (text, self.paras))


class HeadingRunIn(unittest.TestCase):
    """A heading pdf2docx ran into the paragraph under it (on Windows: "POST THIS CITATION
    The employer must post...", one paragraph) is split off again when the file holds
    rebuilt scanned pages; words set apart within a line are left alone."""

    def para(self, runs):
        from docx import Document
        from docx.shared import Pt
        doc = Document()
        p = doc.add_paragraph()
        for text, size, bold, underline in runs:
            r = p.add_run(text)
            r.font.size, r.bold, r.underline = Pt(size), bold, underline
        out = os.path.join(tempfile.mkdtemp(), "t.docx")
        doc.save(out)
        self.addCleanup(os.rmdir, os.path.dirname(out))
        self.addCleanup(os.remove, out)
        return out

    def texts(self, path):
        from docx import Document
        return [p.text for p in Document(path).paragraphs if p.text.strip()]

    def test_split_off(self):
        path = self.para([("POST THIS CITATION ", 11, True, True),
                          ("The employer must post it. ", 10, False, False),
                          ("Near each place.", 10, False, False)])
        export._tidy_word(path, scans=True)
        self.assertEqual(self.texts(path), ["POST THIS CITATION ",
                                            "The employer must post it. Near each place."])

    def test_split_off_at_a_line_end_of_its_own(self):
        """The line's end in a run between the heading and its text: a space, a line break."""
        from docx import Document
        from docx.oxml import OxmlElement
        path = self.para([("POST THIS CITATION", 11, True, True), (" ", 10, False, False),
                          ("The employer must post it.", 10, False, False)])
        export._tidy_word(path, scans=True)
        self.assertEqual(self.texts(path), ["POST THIS CITATION ", "The employer must post it."])
        path = self.para([("POST THIS CITATION", 11, True, True), ("", 10, False, False),
                          ("The employer must post it.", 10, False, False)])
        doc = Document(path)
        doc.paragraphs[-1].runs[1]._r.append(OxmlElement("w:br"))
        doc.save(path)
        export._tidy_word(path, scans=True)
        self.assertEqual([t.strip() for t in self.texts(path)],
                         ["POST THIS CITATION", "The employer must post it."])

    def test_left_alone(self):
        runs = [("Total: ", 11, True, False), ("$5,350.00", 11, False, False)]
        path = self.para(runs)                        # (one size: words of one line)
        export._tidy_word(path, scans=True)
        self.assertEqual(self.texts(path), ["Total: $5,350.00"])
        path = self.para([("POST THIS CITATION ", 11, True, True),
                          ("The employer must post it.", 10, False, False)])
        export._tidy_word(path)                       # (no scanned page in it)
        self.assertEqual(len(self.texts(path)), 1)


class HollowHeadings(unittest.TestCase):
    """Bold headings a poor copier printed hollow, their outline hatched inside (as on a
    scanned state citation, 10 Dec 2026), stay bold in Word: their strokes measured as the
    outline's thickness made them regular."""

    HEADS = ("POST THIS CITATION", "CORRECT THE VIOLATIONS")

    @classmethod
    def setUpClass(cls):
        from docx import Document
        src = pymupdf.open()
        p = src.new_page()
        lines, hollow = [], []
        y = 100
        body = "The employer must post this citation near each place where the violation occurred."
        for head in cls.HEADS:
            w = pymupdf.get_text_length(head, "tibo", 13)
            p.insert_text((72, y), head, fontname="tibo", fontsize=13)
            lines.append((head, (72, y), 72 + w))
            hollow.append((70, y - 12, 74 + w, y + 4))
            for k in range(2):
                p.insert_text((72, y + 18 + 13 * k), body, fontname="tiro", fontsize=10)
                lines.append((body, (72, y + 18 + 13 * k),
                              72 + pymupdf.get_text_length(body, "tiro", 10)))
            y += 70
        out = os.path.join(tempfile.mkdtemp(), "out.docx")
        try:
            export.to_word(scan_of(src, lines, hollow).tobytes(), out)
            cls.paras = [[(r.text, bool(r.bold)) for r in para.runs if r.text.strip()]
                         for para in Document(out).paragraphs if para.text.strip()]
        finally:
            os.remove(out)
            os.rmdir(os.path.dirname(out))

    def test_strokes_measured_whole(self):
        from kanzonas import scan_text
        mask = np.zeros((40, 200), bool)
        for x in range(10, 190, 24):            # (stems 12 pixels wide, outlined 3 thick,
            mask[:, x:x + 12] = True            # hatched inside every third pixel)
            yy, xx = np.mgrid[0:40, x + 3:x + 9]
            mask[:, x + 3:x + 9] = (xx + yy) % 3 == 0
        self.assertEqual(scan_text._runs(mask), 3)
        self.assertEqual(scan_text._stroke(mask), 12)
        solid = np.zeros((40, 200), bool)
        for x in range(10, 190, 9):             # (solid stems 4 wide, 5 apart: as they are)
            solid[:, x:x + 4] = True
        self.assertEqual(scan_text._stroke(solid), 4)
        self.assertEqual(scan_text._stroke(solid, hollow=True), 4)

    def test_bold(self):
        for head in self.HEADS:
            runs = [r for runs in self.paras for r in runs if r[0].strip() in head]
            self.assertTrue(runs, self.paras)
            for text, bold in runs:
                self.assertTrue(bold, (text, self.paras))

    def test_the_body_text_plain(self):
        body = [r for runs in self.paras for r in runs if "employer must" in r[0]]
        self.assertTrue(body, self.paras)
        for text, bold in body:
            self.assertFalse(bold, (text, self.paras))


class ShadedBox(unittest.TestCase):
    """Lines in a box shaded with dots (as on a scanned state citation, 10 Dec 2026) come out
    at their size in Word, as paragraphs: the dots were taken for the letters' ink, making
    them taller (up to 14.6 points for 11.6), and rows of them for ruled lines."""

    TEXT = ("The violations described in this Citation and Notification",
            "of Penalty are alleged to have occurred on or about the day",
            "the inspection was made unless otherwise indicated within",
            "the description given below.")

    @classmethod
    def setUpClass(cls):
        from docx import Document
        src = pymupdf.open()
        p = src.new_page()
        lines = []
        for k, t in enumerate(cls.TEXT):
            p.insert_text((80, 120 + 14 * k), t, fontname="tiit", fontsize=11)
            lines.append((t, (80, 120 + 14 * k), 80 + pymupdf.get_text_length(t, "tiit", 11)))
        scan = scan_of(src, lines, dots=[(74, 104, 400, 172)])
        rebuilt = pymupdf.open()
        export._rebuilt_scan(scan[0], rebuilt)
        cls.strokes = [d["rect"] for d in rebuilt[0].get_drawings() if d["type"] != "f"]
        out = os.path.join(tempfile.mkdtemp(), "out.docx")
        try:
            export.to_word(scan.tobytes(), out)
            word = Document(out)
            # (a shaded box's lines are in shaded table cells, as pdf2docx makes them)
            paras = list(word.paragraphs) + [para for t in word.tables for row in t.rows
                                             for cell in row.cells for para in cell.paragraphs]
            cls.runs = [(r.text, r.font.size.pt if r.font.size else None)
                        for para in paras for r in para.runs if r.text.strip()]
        finally:
            os.remove(out)
            os.rmdir(os.path.dirname(out))

    def test_at_their_size(self):
        text = " ".join(r[0] for r in self.runs)
        for t in self.TEXT:
            self.assertIn(t.split()[1], text)
        for text, size in self.runs:
            self.assertAlmostEqual(size, 11, delta=1.0, msg=self.runs)

    def test_no_lines_made_of_the_dots(self):
        # (a row of dots left between two lines of text, joined, was taken for a ruled line)
        self.assertEqual(self.strokes, [])

    def test_the_dots_left_out_of_the_letters_ink(self):
        from kanzonas import scan_text
        mask = np.zeros((120, 400), bool)
        for x in range(20, 380, 40):            # (letters: blobs 30 pixels tall)
            mask[40:70, x:x + 6] = True
            mask[64:70, x:x + 20] = True
        mask[78, 30] = mask[78, 31] = True      # (a period)
        self.assertTrue((scan_text._unshaded(mask) == mask).all())
        shaded = mask.copy()
        shaded[::6, ::6] = True                 # (a shading's dots)
        shaded[3::6, 3::6] = True
        clear = scan_text._unshaded(shaded)
        self.assertFalse(clear[:38].any() or clear[72:].any())      # (the dots: gone)
        self.assertTrue((clear >= mask)[:76].all())    # (the letters kept; the period goes)


class SignatureRow(unittest.TestCase):
    """A form's row of lines to sign and date on, each over its label just under it: the
    lines are underscores on one row (not pictures, which Word lays out apart and the labels
    under them cut off), a date's "__/__/__" one line of text with its slashes where they
    stand, and the labels on the row under them."""

    @classmethod
    def setUpClass(cls):
        from docx import Document
        src = pymupdf.open()
        p = src.new_page()
        lines = []
        t = "A COPY OF THE CITATION WAS POSTED AS REQUIRED BY THE CODE."
        p.insert_text((40, 300), t, fontname="tibo", fontsize=9)
        lines.append((t, (40, 300), 40 + pymupdf.get_text_length(t, "tibo", 9)))
        y = 330
        for a, b in ((40, 190), (240, 268), (272, 300), (304, 330), (370, 560)):
            p.draw_line((a, y), (b, y), width=0.6)
        for x in (268, 300):
            p.insert_text((x, y - 1), "/", fontname="tiro", fontsize=10)
        lines.append(("/ /", (268, y - 1), 304))
        for label, cx in (("Employer Official's Signature", 115), ("Date", 285),
                          ("Job Title", 465)):
            w = pymupdf.get_text_length(label, "tibo", 8)
            p.insert_text((cx - w / 2, y + 9), label, fontname="tibo", fontsize=8)
            lines.append((label, (cx - w / 2, y + 9), cx + w / 2))
        out = os.path.join(tempfile.mkdtemp(), "out.docx")
        try:
            cls.got = export.to_word(scan_of(src, lines).tobytes(), out)
            d = Document(out)
            cls.pictures = len(d.inline_shapes) + d.element.body.xml.count("<wp:anchor")
            # (pdf2docx may make the row a table or paragraphs: the text in reading order,
            # a table's row by row)
            cls.rows = [p.text for p in d.paragraphs if p.text.strip()]
            for table in d.tables:
                cls.rows += [" | ".join(c.text.strip() for c in row.cells) for row in table.rows]
        finally:
            os.remove(out)
            os.rmdir(os.path.dirname(out))

    def test_no_pictures(self):
        self.assertEqual(self.got, {"rebuilt": [1], "unread": []})
        self.assertEqual(self.pictures, 0, self.rows)

    def test_the_lines_on_one_row_and_the_labels_on_the_next(self):
        lines = [i for i, r in enumerate(self.rows) if re.search(r"_{10,}", r)]
        labels = [i for i, r in enumerate(self.rows) if "Signature" in r]
        self.assertEqual(len(lines), 1, self.rows)
        self.assertEqual(len(labels), 1, self.rows)
        self.assertEqual(len(re.findall(r"_{10,}", self.rows[lines[0]].replace("/", " "))), 2,
                         self.rows)
        self.assertRegex(self.rows[lines[0]], r"_{4,}/_{4,}/_{4,}", self.rows)
        self.assertEqual(labels[0], lines[0] + 1, self.rows)
        self.assertRegex(self.rows[labels[0]], r"Signature.*Date.*Job Title", self.rows)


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
