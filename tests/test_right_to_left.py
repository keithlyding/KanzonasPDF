"""Arabic, Persian and Hebrew in Edit text and Add text (1.19; issue #182, items 4 and 7),
and in text boxes and callouts (issue #179, item 5).

Text written right to left was refused (1.9 to 1.18): a page's letters were written left to
right, unshaped, so it came out backwards with Arabic's letters unjoined. Now a row with such
letters is laid out by MuPDF (right_to_left.py): letters joined, words and numbers in the
order Unicode's bidirectional rules give, a right-to-left paragraph right-aligned, and the
letters read back, copied and found as typed.

    QT_QPA_PLATFORM=offscreen python -m unittest tests.test_right_to_left
"""
import os
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import pymupdf  # noqa: E402
from PySide6.QtWidgets import QApplication  # noqa: E402

APP = QApplication.instance() or QApplication([])

from kanzonas import added_text, right_to_left as rtl, text_edit, text_styles  # noqa: E402
from kanzonas.document_view import DocumentView  # noqa: E402

PERSIAN = "زبان فارسی، یکی از ۱۲۳ زبان‌های پرگویشور است."
ARABIC = "اللغة العربية هي أكثر اللغات"
MIXED = "سلام دنیا 123 abc"
HEBREW = "שלום עולם טוב"


def lines_of(page):
    return [(r, ln) for r, ln in text_edit.text_lines(page)]


def texts(page):
    return [text_edit.line_text(ln) for _r, ln in text_edit.text_lines(page)]


def QTextCursorAt(doc, block_no):
    from PySide6.QtGui import QTextCursor
    c = QTextCursor(doc.findBlockByNumber(block_no))
    c.movePosition(QTextCursor.NextCharacter)
    return c


def open_view(doc, test):
    path = os.path.join(tempfile.mkdtemp(), "rtl.pdf")
    doc.save(path)
    v = DocumentView(path)
    v.resize(900, 1100)
    v.show()
    APP.processEvents()
    v.tool = "edittext"
    test.addCleanup(lambda: v.doc.is_closed or v.close_doc())
    return v


class Direction(unittest.TestCase):
    def test_a_paragraph_takes_its_direction_from_its_first_letter_that_has_one(self):
        self.assertTrue(rtl.rtl_paragraph("123 سلام abc"))
        self.assertFalse(rtl.rtl_paragraph("abc سلام"))
        self.assertTrue(rtl.rtl_paragraph(rtl.RLM + "abc سلام"))       # (said otherwise)
        self.assertFalse(rtl.rtl_paragraph(rtl.LRM + "سلام"))
        self.assertFalse(rtl.rtl_paragraph("123"))
        self.assertTrue(rtl.has_rtl("abc " + HEBREW))
        self.assertTrue(rtl.has_rtl("۱۲۳"))                 # (Persian digits: laid out too)
        self.assertFalse(rtl.has_rtl("abc 123 Καλημέρα"))

    def test_presentation_forms_read_as_the_letters_typed(self):
        self.assertEqual(rtl.plain_letters("ﺳﻠﺎﻡ"), "سلام")
        self.assertEqual(rtl.plain_letters("plain"), "plain")


class Writing(unittest.TestCase):
    """text_styles.write_lines (Add text's blocks, Edit text's styled writing)."""

    def write(self, page, text, origin=(100, 200), rotate=0, width=None, **style):
        keys = [text_styles.Style(font="Helvetica", size=14, **style)] * len(text)
        fonts, text, keys = text_styles.resolve_all(page, text, keys)
        fonts = text_styles.reinsert(page, fonts)
        return text_styles.write_lines(page, pymupdf.Point(origin), rotate,
                                       list(zip(text, keys)), fonts, 1.2 * 14, width)

    def test_persian_arabic_and_hebrew_read_back_and_are_found_as_typed(self):
        for text in (PERSIAN, ARABIC, MIXED, HEBREW):
            with self.subTest(text=text):
                d = pymupdf.open()
                p = d.new_page()
                self.write(p, text)
                self.assertEqual(texts(p), [text])
                for word in text.split():
                    if word.isascii() or "‌" in word:
                        continue
                    self.assertTrue(p.search_for(word), word)

    def test_a_right_to_left_line_starts_where_it_is_written_at_every_quarter_turn(self):
        for rot in (0, 90, 180, 270):
            with self.subTest(rotate=rot):
                d = pymupdf.open()
                p = d.new_page()
                rows = self.write(p, MIXED, origin=(300, 400), rotate=rot)
                (r, ln), = lines_of(p)
                self.assertEqual(text_edit.line_text(ln), MIXED)
                self.assertEqual(text_edit.line_rotation(ln), rot)
                start, length = text_edit.line_start(ln)
                self.assertAlmostEqual(start.x, 300, delta=1.0)
                self.assertAlmostEqual(start.y, 400, delta=1.0)
                self.assertAlmostEqual(length, rows[0][3], delta=1.5)

    def test_a_right_to_left_paragraph_is_right_aligned_to_its_width(self):
        d = pymupdf.open()
        p = d.new_page()
        rows = self.write(p, PERSIAN + "\n" + ARABIC + "\nEnglish stays left", width=300)
        got = lines_of(p)
        self.assertEqual(len(got), len(rows))
        self.assertEqual(" ".join(text_edit.line_text(ln) for _r, ln in got[:-1]),
                         PERSIAN + " " + ARABIC)
        for r, ln in got[:-1]:
            self.assertAlmostEqual(r.x1, 400, delta=1.5)
        r, ln = got[-1]
        self.assertEqual(text_edit.line_text(ln), "English stays left")
        self.assertAlmostEqual(r.x0, 100, delta=1.0)
        box = added_text.box_of((100, 200), 0, rows, 14)
        self.assertGreater(box.x1, 399)

    def test_words_keep_their_color_and_strikethrough(self):
        d = pymupdf.open()
        p = d.new_page()
        self.write(p, ARABIC, color=0xC00000, strike=True)
        (_r, ln), = lines_of(p)
        st = text_styles.read_line(p, ln)
        self.assertEqual(st.text, ARABIC)
        self.assertTrue(all(k.color == 0xC00000 for c, k in zip(st.text, st.keys)
                            if not c.isspace()))
        self.assertEqual([c for c, k in zip(st.text, st.keys) if not k.strike and not c.isspace()], [])

    def test_bold_italic_and_hidden_words_read_back(self):
        d = pymupdf.open()
        p = d.new_page()
        text = "سلام دنیا خوب abc"
        base = text_styles.Style(font="Helvetica", size=14)
        keys = [base] * 5 + [base._replace(bold=True, color=0xC00000)] * 4 + [base] + \
            [base._replace(italic=True)] * 3 + [base._replace(alpha=0)] * 4
        fonts, text, keys = text_styles.resolve_all(p, text, keys)
        fonts = text_styles.reinsert(p, fonts)
        text_styles.write_lines(p, pymupdf.Point(100, 200), 0, list(zip(text, keys)), fonts,
                                16.8)
        (_r, ln), = lines_of(p)
        st = text_styles.read_line(p, ln)
        self.assertEqual(st.text, text)
        got = {c: (k.bold, k.italic, k.alpha, k.color) for c, k in zip(st.text, st.keys)}
        self.assertEqual(got["د"], (True, False, 255, 0xC00000))
        self.assertEqual(got["خ"], (False, True, 255, 0))
        self.assertEqual(got["س"], (False, False, 255, 0))
        self.assertEqual(got["a"][2], 0)                # (still hidden)

    def test_a_mark_saying_the_direction_is_read_back(self):
        for text in (rtl.RLM + "abc سلام", rtl.LRM + "سلام abc"):
            with self.subTest(text=text):
                d = pymupdf.open()
                p = d.new_page()
                self.write(p, text)
                self.assertEqual(texts(p), [text])

    def test_marks_are_kept_with_fonts_that_lack_them(self):
        # macOS's fonts have no RLM or LRM (a paragraph starting with one was refused: "No
        # font on this computer can write these characters") and some no non-joiner (it was
        # taken out, joining the letters it keeps apart); the layout writes them itself
        has_glyph = pymupdf.Font.has_glyph

        def without_marks(font, c, *args, **kw):
            return 0 if c in (0x200C, 0x200E, 0x200F) else has_glyph(font, c, *args, **kw)

        with mock.patch.object(pymupdf.Font, "has_glyph", without_marks):
            for text in (rtl.RLM + "abc سلام", rtl.LRM + "سلام abc",
                         "می" + rtl.ZWNJ + "خواهم کتاب"):
                with self.subTest(text=text):
                    d = pymupdf.open()
                    p = d.new_page()
                    self.write(p, text)
                    self.assertEqual(texts(p), [text])

    def test_the_font_is_kept_once_however_many_rows_use_it(self):
        d = pymupdf.open()
        for _k in range(6):
            p = d.new_page()
            self.write(p, PERSIAN + "\n" + ARABIC)
        rtl.prune(d)
        names = {f[3] for p in d for f in p.get_fonts()}
        self.assertFalse(any(n.startswith("DejaVu") for n in names), names)
        # (one font file; a font's character map can differ between rows: a shape two
        # letters share reads as the one a row has)
        files = {ff for p in d for f in p.get_fonts() if "Naskh" in f[3]
                 for _fd, _k, ff in rtl._font_files(d, f[0])}
        self.assertEqual(len(files), 1)
        data = d.tobytes(garbage=3, deflate=True)
        self.assertLess(len(data), 400_000)


class Editing(unittest.TestCase):
    """Edit text on right-to-left lines: replaced in, moved, recolored, a paragraph rewritten."""

    def hebrew_page(self):
        d = pymupdf.open()
        p = d.new_page()
        p.insert_htmlbox(pymupdf.Rect(72, 80, 500, 120),
                         "<p dir='rtl' style='font-size:14px'>%s</p>" % HEBREW)
        p.insert_text((72, 200), "Plain words on a line", fontsize=12)
        return d

    def test_a_line_edited_keeps_its_right_end(self):
        d = self.hebrew_page()
        p = d[0]
        (r, ln), = [(r, ln) for r, ln in lines_of(p) if r.y1 < 150]
        new = HEBREW.replace("טוב", "רע")
        text_edit.replace_line(p, ln, new)
        (r2, ln2), = [(r, ln) for r, ln in lines_of(p) if r.y1 < 150]
        self.assertEqual(text_edit.line_text(ln2), new)
        self.assertAlmostEqual(r2.x1, r.x1, delta=1.5)
        self.assertAlmostEqual(ln2["spans"][0]["origin"][1], ln["spans"][0]["origin"][1],
                               delta=0.5)

    def test_an_english_line_takes_persian(self):
        d = self.hebrew_page()
        p = d[0]
        (r, en), = [(r, ln) for r, ln in lines_of(p) if r.y0 > 150]
        text_edit.replace_line(p, en, "Plain " + PERSIAN)
        (r2, ln2), = [(r, ln) for r, ln in lines_of(p) if r.y0 > 150]
        self.assertEqual(text_edit.line_text(ln2), "Plain " + PERSIAN)
        self.assertAlmostEqual(r2.x0, r.x0, delta=1.5)

    def test_lines_moved_and_recolored_read_as_before(self):
        d = self.hebrew_page()
        p = d[0]
        (r, ln), = [(r, ln) for r, ln in lines_of(p) if r.y1 < 150]
        text_edit.move_lines(p, [ln], pymupdf.Point(10, 30))
        (r2, ln2), = [(r, ln) for r, ln in lines_of(p) if r.y1 < 150]
        self.assertEqual(text_edit.line_text(ln2), HEBREW)
        self.assertAlmostEqual(r2.x1, r.x1 + 10, delta=1.5)
        text_edit.recolor_lines(p, [ln2], (0, 0, 1))
        (r3, ln3), = [(r, ln) for r, ln in lines_of(p) if r.y1 < 150]
        self.assertEqual(text_edit.line_text(ln3), HEBREW)
        self.assertEqual(ln3["spans"][0]["color"], 0x0000FF)
        self.assertAlmostEqual(r3.x1, r2.x1, delta=1.5)

    def test_a_paragraph_rewritten_in_persian(self):
        d = pymupdf.open()
        p = d.new_page()
        p.insert_htmlbox(pymupdf.Rect(72, 80, 400, 300),
                         "<p dir='rtl' style='font-size:12px'>%s</p>" % ((ARABIC + " ") * 4))
        lines = [ln for _r, ln in lines_of(p)]
        self.assertGreater(len(lines), 1)
        right = max(ln["bbox"][2] for ln in lines)
        text_edit.replace_paragraph(p, lines, PERSIAN + " " + PERSIAN)
        got = lines_of(p)
        self.assertEqual(" ".join(text_edit.line_text(ln) for _r, ln in got),
                         PERSIAN + " " + PERSIAN)
        for r, _ln in got:
            self.assertAlmostEqual(r.x1, right, delta=2.0)

    def test_add_text_writes_persian(self):
        d = pymupdf.open()
        p = d.new_page()
        text_edit.add_text(p, (100, 300), PERSIAN, size=16)
        self.assertEqual(texts(p), [PERSIAN])
        self.assertTrue(p.search_for("پرگویشور"))


class InTheApp(unittest.TestCase):
    def test_edit_text_opens_on_a_right_to_left_line_and_writes_it(self):
        d = pymupdf.open()
        p = d.new_page()
        p.insert_htmlbox(pymupdf.Rect(72, 80, 500, 120),
                         "<p dir='rtl' style='font-size:14px'>%s</p>" % HEBREW)
        v = open_view(d, self)
        (_r, ln), = lines_of(v.doc[0])
        pt = pymupdf.Point(ln["bbox"][0] + 5, (ln["bbox"][1] + ln["bbox"][3]) / 2)
        with mock.patch("kanzonas.document_view.QMessageBox") as box:
            v.edit_text_at(0, pt)
            self.assertFalse(box.information.called)
            self.assertIsNotNone(v._inline)
            v.move_text_line(0, pt, (10, 20))
            self.assertFalse(box.warning.called)
        v.commit_pending()
        self.assertEqual(texts(v.doc[0]), [HEBREW])
        v.undo()
        self.assertEqual(texts(v.doc[0]), [HEBREW])

    def test_a_wrapped_persian_block_opens_whole_and_stays_one_block(self):
        # (each of its lines opened as a box of its own, and they couldn't be made one
        # again: MrWorldAr, #179, 12 Dec 2026)
        d = pymupdf.open()
        p = d.new_page()
        text_edit.add_text(p, pymupdf.Point(100, 100), PERSIAN + " " + ARABIC, size=14,
                           wrap_width=150)
        v = open_view(d, self)
        self.assertGreater(len(lines_of(v.doc[0])), 2)
        for rnd in range(2):
            lines = lines_of(v.doc[0])
            blocks = added_text.find(v.doc[0], lines)
            self.assertEqual([len(b.lines) for b in blocks], [len(lines)], rnd)
            r, ln = lines[1]
            pt = pymupdf.Point((r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2)
            v.edit_text_at(0, pt)
            ed = v._inline
            self.assertIsNotNone(ed)
            self.assertEqual(ed.text.toPlainText().replace("\n", " "),
                             PERSIAN + " " + ARABIC + (" " + HEBREW) * rnd)
            ed.text.moveCursor(ed.text.textCursor().MoveOperation.End)
            ed.text.insertPlainText(" " + HEBREW)
            v.commit_pending()
        lines = lines_of(v.doc[0])
        blocks = added_text.find(v.doc[0], lines)
        self.assertEqual([len(b.lines) for b in blocks], [len(lines)])
        self.assertEqual(added_text.contents(v.doc[0], blocks[0])[0].text,
                         PERSIAN + " " + ARABIC + " " + HEBREW + " " + HEBREW)

    def test_right_to_left_shows_in_the_editor_menu_only_for_such_text(self):
        from kanzonas.inline_editor import InlineEditor
        from PySide6.QtCore import QRectF
        from PySide6.QtWidgets import QMenu, QWidget
        host = QWidget()
        host.resize(600, 400)
        self.addCleanup(host.deleteLater)
        host.show()
        ed = InlineEditor(host, QRectF(20, 20, 300, 20), "English\n" + PERSIAN, "sans", 14)
        self.addCleanup(ed.deleteLater)
        APP.processEvents()
        doc = ed.text.document()

        def items(block_no):
            menu = QMenu()
            pos = ed.text.cursorRect(QTextCursorAt(doc, block_no)).center()
            ed._direction_item(menu, pos)
            return [(a.text(), a.isChecked()) for a in menu.actions() if a.text()]
        self.assertEqual(items(0), [])                          # (English: nothing)
        self.assertEqual(items(1), [("Right to left", True)])
        ed.set_direction(doc.findBlockByNumber(1), False)       # (left to right, said so)
        self.assertEqual(doc.findBlockByNumber(1).text(), rtl.LRM + PERSIAN)
        self.assertEqual(items(1), [("Right to left", False)])
        ed.set_direction(doc.findBlockByNumber(1), True)        # (back: the mark taken off)
        self.assertEqual(doc.findBlockByNumber(1).text(), PERSIAN)

    def editor(self, text, rect=None):
        from kanzonas.inline_editor import InlineEditor
        from PySide6.QtCore import QRectF
        from PySide6.QtWidgets import QWidget
        host = QWidget()
        host.resize(800, 400)
        self.addCleanup(host.deleteLater)
        host.show()
        ed = InlineEditor(host, rect or QRectF(400, 20, 120, 20), text, "sans", 14)
        self.addCleanup(ed.deleteLater)
        APP.processEvents()
        return ed

    def test_the_editor_grows_to_the_left_for_persian(self):
        # (it grew to the right, the left side fixed: MrWorldAr, #179, 10 Dec 2026)
        ed = self.editor("فارسی")
        right, x = ed.x() + ed.width(), ed.x()
        ed.text.moveCursor(ed.text.textCursor().MoveOperation.End)
        ed.text.insertPlainText(" " + PERSIAN)
        APP.processEvents()
        self.assertEqual(ed.x() + ed.width(), right)        # the right side stays
        self.assertLess(ed.x(), x)                          # and it grew to the left
        got = []
        ed.committed.connect(lambda *a: got.append(a))
        ed.commit()
        self.assertEqual(got[0][1:3], (0.0, 0.0))           # (grown, not moved)

    def test_the_editor_grows_to_the_right_for_english(self):
        ed = self.editor("English")
        x = ed.x()
        ed.text.moveCursor(ed.text.textCursor().MoveOperation.End)
        ed.text.insertPlainText(" and a good deal more text after it")
        APP.processEvents()
        self.assertEqual(ed.x(), x)
        got = []
        ed.committed.connect(lambda *a: got.append(a))
        ed.commit()
        self.assertEqual(got[0][1:3], (0.0, 0.0))

    def test_a_persian_box_dragged_still_moves_its_text(self):
        ed = self.editor("فارسی")
        ed.text.insertPlainText(PERSIAN)
        APP.processEvents()
        ed.move(ed.x() + 30, ed.y() + 10)                   # (a drag of the outline)
        got = []
        ed.committed.connect(lambda *a: got.append(a))
        ed.commit()
        self.assertEqual(got[0][1:3], (30.0, 10.0))

    def test_note_and_text_box_windows_start_persian_on_the_right(self):
        # (they kept every paragraph on the left: MrWorldAr, #179, 10 Dec 2026)
        from kanzonas.dialogs import TextDialog
        from PySide6.QtGui import QTextCursor
        dlg = TextDialog(None, "Sticky note", "Note:", PERSIAN + "\nEnglish")
        self.addCleanup(dlg.deleteLater)
        dlg.show()
        APP.processEvents()
        box = dlg.edit
        starts = []
        for n in range(2):
            c = QTextCursor(box.document().findBlockByNumber(n))
            box.setTextCursor(c)
            starts.append(box.cursorRect().x())
        width = box.viewport().width()
        self.assertGreater(starts[0], width * 0.8)          # Persian from the right
        self.assertLess(starts[1], width * 0.2)             # English from the left
        self.assertEqual(box.toPlainText(), PERSIAN + "\nEnglish")
        box.clear()
        from PySide6.QtCore import QMimeData
        m = QMimeData()
        m.setHtml("<b>bold</b> words")
        m.setText("bold words")
        box.insertFromMimeData(m)
        self.assertEqual(box.toPlainText(), "bold words")
        self.assertNotIn("font-weight:700", box.toHtml())   # (pasted in plain)

    def test_persian_in_a_pasted_capture_is_edited(self):
        # (issue #182, item 7: a capture keeps its text, and its Persian was refused too)
        d = pymupdf.open()
        d.new_page()
        d.new_page()
        text_edit.add_text(d[0], (100, 150), PERSIAN, size=14)
        v = open_view(d, self)
        v.capture_area(0, pymupdf.Rect(60, 100, 560, 200))
        with mock.patch.object(v, "paste_target", lambda: (1, pymupdf.Point(60, 300))):
            self.assertEqual(v.paste(), "capture")
        page = v.doc[1]
        (_r, ln), = lines_of(page)
        self.assertEqual(text_edit.line_text(ln), PERSIAN)
        new = PERSIAN.replace("پرگویشور", "زیبا")
        v.modify(lambda: text_edit.replace_line(v.doc[1], ln, new), [1])
        self.assertEqual(texts(v.doc[1]), [new])

    def test_replace_text_in_hebrew(self):
        d = pymupdf.open()
        p = d.new_page()
        p.insert_htmlbox(pymupdf.Rect(72, 80, 500, 120),
                         "<p dir='rtl' style='font-size:14px'>%s</p>" % HEBREW)
        v = open_view(d, self)
        with mock.patch("kanzonas.document_view.QMessageBox"):
            v.replace_text("טוב", "רע")
        self.assertEqual(texts(v.doc[0]), [HEBREW.replace("טוב", "רע")])


def baked(page, as_flatten=True):
    """A copy of page's document with its markups burned in, as Flatten does (as_flatten
    False: without the text each box says it holds, to see where its lines are)."""
    from kanzonas import annotations
    d = pymupdf.open("pdf", page.parent.tobytes())
    if as_flatten:
        annotations.text_for_flatten(d)
    d.bake(annots=True)
    return d


class TextBoxes(unittest.TestCase):
    """Text boxes and callouts lay each paragraph out in its own direction (issue #179,
    item 5): a plain text box's layout read every line left to right."""

    def box(self, page, text, kind="textbox", rect=(100, 100, 400, 200), **props):
        from kanzonas import annotations
        p = dict(annotations.DEFAULTS[kind], **props)
        model = {"kind": kind, "rect": pymupdf.Rect(rect), "text": text, "props": p}
        if kind == "callout":
            model["points"] = [pymupdf.Point(rect[2] + 80, rect[3] + 80)]
        return annotations.write(page, model)

    def test_a_persian_paragraph_is_right_aligned_and_its_text_stays_plain(self):
        d = pymupdf.open()
        p = d.new_page()
        a = self.box(p, PERSIAN + "\nHello world")
        self.assertEqual(a.info["content"], PERSIAN + "\nHello world")
        self.assertEqual(d.xref_get_key(a.xref, "RC")[0], "null")
        lines = [ln for b in baked(p, False)[0].get_text("dict")["blocks"]
                 for ln in b.get("lines", ())]
        english = [ln for ln in lines if "Hello" in "".join(s["text"] for s in ln["spans"])]
        persian = [ln for ln in lines if ln not in english]
        self.assertTrue(english and persian)
        self.assertGreater(max(ln["bbox"][2] for ln in persian), 390)  # (at the right side)
        self.assertGreater(min(ln["bbox"][0] for ln in persian), 140)
        self.assertLess(min(ln["bbox"][0] for ln in english), 110)    # (English: left)

    def test_flattened_it_reads_and_is_found_as_typed(self):
        d = pymupdf.open()
        p = d.new_page()
        self.box(p, ARABIC, fontsize=14)
        flat = baked(p)[0]
        self.assertIn(ARABIC, flat.get_text().replace("\n", " "))

    def test_a_callout_on_a_turned_page_keeps_its_leader_border_and_opacity(self):
        from kanzonas import annotations
        d = pymupdf.open()
        p = d.new_page()
        p.set_rotation(90)
        a = self.box(p, MIXED, kind="callout", opacity=0.5, stroke="#0000ff")
        model = annotations.read(a)
        self.assertEqual(model["text"], MIXED)
        look = d.xref_stream(int(d.xref_get_key(a.xref, "AP/N")[1].split()[0]))
        self.assertIn(b"0 0 1 RG", look)                   # (its border in its own color)
        self.assertIn(b"/CA", d.xref_object(a.xref).encode() + look +
                      str(d.xref_get_key(int(d.xref_get_key(a.xref, "AP/N")[1].split()[0]),
                                         "Resources")).encode())
        flat = baked(p)[0]
        self.assertTrue(any(it[0] == "l" for dr in flat.get_drawings()
                            for it in dr["items"]))      # (the leader)

    def test_english_boxes_are_written_as_before(self):
        d = pymupdf.open()
        p = d.new_page()
        a = self.box(p, "Hello world")
        self.assertEqual([f[2] for f in p.get_fonts()], [])
        look = int(d.xref_get_key(a.xref, "AP/N")[1].split()[0])
        self.assertNotIn("Type0", str(d.xref_object(look)) +
                         str([d.xref_object(int(x)) for x in
                              __import__("re").findall(r"(\d+) 0 R", d.xref_object(look))]))

    def test_the_fonts_are_kept_once_for_many_boxes(self):
        d = pymupdf.open()
        p = d.new_page()
        for k in range(6):
            self.box(p, PERSIAN, rect=(100, 60 + k * 110, 400, 150 + k * 110))
        data = d.tobytes(garbage=3)
        d2 = pymupdf.open("pdf", data)
        files = {d2.xref_get_key(x, k)[1] for x in range(1, d2.xref_length())
                 for k in ("FontFile", "FontFile2", "FontFile3")
                 if d2.xref_get_key(x, k)[0] == "xref"}
        self.assertLessEqual(len(files), 2)            # (Arabic's and the Latin font)
        one = pymupdf.open()
        self.box(one.new_page(), PERSIAN)
        self.assertLess(len(data) - len(one.tobytes(garbage=3)), 5 * 4000)


if __name__ == "__main__":
    unittest.main()
