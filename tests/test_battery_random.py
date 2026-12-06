"""The randomized editing battery (tests/battery_random.py), short, in every build; and the
bugs it found, each checked on its own.

    QT_QPA_PLATFORM=offscreen python -m unittest tests.test_battery_random
"""
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import pymupdf  # noqa: E402

from tests import battery_random  # noqa: E402
from tests.test_undo_journal import Quiet  # noqa: E402

APP = battery_random.APP
m = pymupdf.mupdf


def chain(page):
    """The xrefs of a loaded page's markups in the order MuPDF draws them."""
    out = []
    a = m.pdf_first_annot(pymupdf._as_pdf_page(page))
    while a.m_internal:
        out.append(m.pdf_to_num(m.pdf_annot_obj(a)))
        a = m.pdf_next_annot(a)
    return out


class RandomEditing(unittest.TestCase):
    def test_short_battery(self):
        # (a few hundred random steps with undo, redo and saves mixed in: the long runs are
        # done by hand, python tests/battery_random.py OUT --ops 2000 --seed S)
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as out:
            log = []
            failures, stats = battery_random.run(out, 200, 11, log=log.append)
            self.assertEqual(failures, [], "\n".join(log))
            self.assertIn("200 steps", stats)

    def test_short_battery_on_a_tagged_document(self):
        # (the document opened tagged: after every step its tags agree with its pages, see
        # tag_upkeep.problems; by hand: battery_random.py OUT --ops 2000 --seed S --tagged)
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as out:
            log = []
            failures, stats = battery_random.run(out, 120, 12, log=log.append, tagged=True)
            self.assertEqual(failures, [], "\n".join(log))
            self.assertIn("120 steps on a tagged document", stats)


class FoundByTheBattery(Quiet):
    def test_copying_pages_leaves_the_document_as_it_was(self):
        # PyMuPDF takes /P and /Popup out of the markups it copies (and /P out of the form
        # fields), in the document copied from: Duplicate pages, Copy pages, Extract pages
        # and the Capture tool changed the open document, notes lost their pop-ups, and an
        # undo of the next edit didn't give the document as it was before it
        v = self.view()
        page = v.doc[0]
        note = page.add_text_annot((300, 300), "a note")
        note.set_popup(pymupdf.Rect(320, 300, 480, 380))
        note.update()
        del note, page

        def objects():
            return [v.doc.xref_object(x) for x in range(1, v.doc.xref_length())]
        before = objects()
        v.pages_bytes([0, 1, 2])
        v.extract_pages(0, 1, self.path("out.pdf"))
        self.assertEqual(objects(), before)
        from tests.test_undo_journal import canon
        start = canon(v.doc)
        v.duplicate_pages([1])
        self.assertEqual(v.doc.page_count, 5)
        v.undo()
        self.assertEqual(canon(v.doc), start)
        page = v.doc[0]
        self.assertTrue(any(a.popup_xref for a in page.annots()))     # (the note's pop-up)
        v.dirty = False

    def test_copied_markups_stay_apart(self):
        # copies of a markup came without /P (the page it is on), so two copies were equal
        # objects, and a write that merges those (Apply redactions cleans the file so, Copy
        # pages and Extract pages write so) made them one markup on two pages: moving or
        # deleting it on one page did it on the other too
        v = self.view()
        v.duplicate_pages([0])
        v.duplicate_pages([0])
        v.mark_redactions(3, [pymupdf.Rect(70, 55, 200, 80)])
        v.apply_redactions(scrub=True)

        def owners(doc):
            seen = {}
            for i in range(doc.page_count):
                for x, *_ in doc[i].annot_xrefs():
                    self.assertNotIn(x, seen, "markup %d on pages %s and %d" % (
                        x, seen.get(x), i))
                    seen[x] = i
            return seen
        self.assertEqual(len(owners(v.doc)), 6 + 2)     # (6 pages, the form field, the link)
        with pymupdf.open("pdf", v.pages_bytes([0, 1, 2])) as copy:
            owners(copy)
        v.dirty = False

    def test_an_edited_markup_is_drawn_in_its_place(self):
        # an edited markup is written anew and put back in its place in /Annots; MuPDF kept
        # its own list of the loaded page's markups, and drew the new one on top of the
        # others until the page was freed or the file saved
        from kanzonas import annotations as A
        v = self.view()
        page = v.doc[0]
        held = page.first_annot             # (the page stays loaded, as the view keeps it)
        first = v._create(0, {"kind": "rect", "props": dict(A.DEFAULTS["rect"], fill="#ff0000"),
                              "rect": pymupdf.Rect(60, 60, 160, 160)})
        v._create(0, {"kind": "rect", "props": dict(A.DEFAULTS["rect"], fill="#0000ff"),
                      "rect": pymupdf.Rect(100, 100, 200, 200)})
        model = A.read(page.load_annot(first))
        model["props"]["fill"] = "#00ff00"
        v.commit_model(0, first, model)
        order = A.annot_order(page)
        self.assertEqual([x for x in chain(page) if x in order], order)
        self.assertEqual([x for x in chain(v.doc[0]) if x in order], order)
        del held
        v.dirty = False

    def test_redo_offered_after_an_undo(self):
        # an undo told the window of the change before the step was in the list to redo:
        # Redo stayed grayed out (Ctrl+Y did nothing) after undoing a page inserted
        from kanzonas.main_window import MainWindow
        src = self.path("w.pdf")
        battery_random.sample(src)
        w = MainWindow()
        self.addCleanup(w.deleteLater)
        w.open_file(src)
        v = w.view()
        self.addCleanup(lambda: setattr(v, "dirty", False))
        for edit in (lambda: v.insert_blank(1), lambda: v.rotate_page(0, 90)):
            edit()
            APP.processEvents()
            w.a_undo.trigger()
            APP.processEvents()
            self.assertTrue(v.can_redo())
            self.assertTrue(w.a_redo.isEnabled())
            w.a_redo.trigger()
            self.assertFalse(v.can_redo())
            self.assertTrue(w.a_undo.isEnabled())


if __name__ == "__main__":
    unittest.main()


class MarkersReadAsOneLine(Quiet):
    def test_a_deleted_markers_number_isnt_counted_lost(self):
        # (issue #139, seed 2026113003 --tagged step 1495, seen only on GitHub's machines:
        # flattened Count markers side by side read as one line,
        # "17 18 1924"; deleting the 17's group took its "17", which the check counted as
        # text that wasn't picked, since the line isn't inside the group's box)
        v = self.view()
        for k in range(4):
            v.place_count(0, pymupdf.Point(110 + 9 * k, 290))
        v.flatten([0], widgets=False)
        from kanzonas import text_edit
        lines = [text_edit.line_text(ln) for _r, ln in text_edit.text_lines(v.doc[0])]
        self.assertIn("1 2 3 4", lines)                 # (one line)
        groups = sorted((it for it in v.content_objects(0).items if it["kind"] == "group"),
                        key=lambda it: it["rect"].x0)
        b = battery_random.Battery(self.path("out"), 0, 1)
        b.v = v
        picked = [groups[0]]
        others = b.other_letters(0, picked, inside=True)
        self.assertEqual(others["1"], 1)    # ("Page 1"'s, not the deleted group's own number)
        v.select_objects(0, picked)
        v.delete_objects()
        b.check_letters(0, others)                      # (raises Failed when wrong)
        self.assertIn("2 3 4", [text_edit.line_text(ln).strip()
                                for _r, ln in text_edit.text_lines(v.doc[0])])


class TurnedOffThePage(Quiet):
    def test_a_groups_own_text_goes_with_it(self):
        # (issue #162, seed 2026120504 step 848, Windows: a flattened markup's group holding
        # "Initial here" and another group, turned 90 degrees about their middle, left the
        # page with its words; the check counted them as text that wasn't picked, lost)
        v = self.view()
        for rect, text in ((pymupdf.Rect(20, 700, 90, 730), "Initial here"),
                           (pymupdf.Rect(20, 80, 90, 110), "Far")):
            v._create(0, {"kind": "textbox", "props": v.tool_props("textbox"), "text": text,
                          "rect": rect})
        v.flatten([0], widgets=False)
        groups = sorted((it for it in v.content_objects(0).items if it["kind"] == "group"),
                        key=lambda it: it["rect"].y0)
        picked = [groups[0], groups[-1]]
        b = battery_random.Battery(self.path("out"), 0, 1)
        b.v = v
        others = b.other_letters(0, picked, inside=True)
        everything = b.all_letters(0)
        v.select_objects(0, picked)
        v.rotate_objects(90)
        from kanzonas import text_edit
        on_page = " ".join(text_edit.line_text(ln) for _r, ln in text_edit.text_lines(v.doc[0]))
        self.assertNotIn("Initial", on_page)            # (it went past the page's edge)
        self.assertLess(min(it["rect"].x0 for it in v.content_objects(0).items
                            if it["kind"] == "group"), 0)
        b.check_letters(0, others)                      # (raises Failed when wrong)
        b.check_letters(0, everything, anywhere=True)   # (its words are still in the page)


class RefusedEditsKeepRedo(Quiet):
    """1.9 (random battery, seed 5, step 1282): Edit objects on shapes and text together, on a
    page with redaction marks not applied yet. The shapes were deleted (or moved, turned)
    first, then the text's part refused (taking text out applies the page's redaction marks)
    and the edit was taken back: the document was as before, but MuPDF had dropped every step
    to redo at the shapes' change, and Redo was lost. A refused edit refuses before it
    changes anything."""

    def run_refused(self, edit, box=True):
        from unittest import mock
        from PySide6.QtWidgets import QMessageBox
        v = self.view()
        v.mark_redactions(0, [pymupdf.Rect(400, 30, 450, 50)])     # (over nothing)
        v.rotate_page(1, 90)
        v.undo()                            # (a step to redo)
        self.assertEqual(len(v._redo), 1)
        shapes = [it for it in v.content_objects(0).items if it["kind"] != "picture"]
        texts = v.text_objects(0)
        self.assertTrue(shapes and texts)
        from tests.test_undo_journal import canon
        before = canon(v.doc)
        v.select_objects(0, [shapes[0], texts[0]])
        boxes = []
        with mock.patch.object(QMessageBox, "warning",
                               side_effect=lambda *a, **k: boxes.append(a[1:3])):
            edit(v)
        if box:
            self.assertTrue(boxes and "redaction marks" in boxes[0][1], boxes)
        self.assertEqual(canon(v.doc), before)
        self.assertEqual(len(v._redo), 1, "a refused edit lost the steps to redo")
        v.redo()                            # (MuPDF still has it: the page turns)
        self.assertEqual(v.doc[1].rotation, 90)
        v.dirty = False

    def test_delete(self):
        self.run_refused(lambda v: v.delete_objects())

    def test_move(self):
        self.run_refused(lambda v: v.move_objects(v.selected_objects_rect() + (20, 10, 20, 10)))

    def test_turn(self):
        # (text isn't turned: refused before the edit starts, as it always was)
        self.run_refused(lambda v: v.rotate_objects(90), box=False)


class GroupedRedactionMarks(Quiet):
    # (issue #164, seed 2026120604 step 1552: two redaction marks grouped with Arrange >
    # Group, then Flatten current page: "Edit failed: Annot is not bound to a page". A group
    # hangs from its first markup by /IRT, and PyMuPDF's delete takes those for replies,
    # deleting the second mark along with the first)

    def marks(self, v):
        return [x for x, k, *_ in v.doc[0].annot_xrefs() if k == pymupdf.PDF_ANNOT_REDACT]

    def grouped(self, v, xrefs):
        v._set_selection(0, list(xrefs))
        self.assertTrue(v.group_selection())
        v.clear_selection()

    def square(self, v, rect):
        before = {x for x, *_ in v.doc[0].annot_xrefs()}
        v._create(0, {"kind": "rect", "props": v.tool_props("rect"), "rect": rect},
                  select=False)
        (x,) = [x for x, *_ in v.doc[0].annot_xrefs() if x not in before]
        return x

    def test_flatten_keeps_grouped_marks_in_their_group(self):
        from PySide6.QtWidgets import QMessageBox
        from kanzonas import annotations
        v = self.view()
        v.mark_redactions(0, [pymupdf.Rect(100, 300, 200, 340),
                              pymupdf.Rect(100, 400, 200, 440)])
        self.grouped(v, self.marks(v))
        v.flatten([0], widgets=False)
        QMessageBox.warning.assert_not_called()
        first, second = self.marks(v)
        self.assertIsNone(annotations.group_link(v.doc, first))
        self.assertEqual(annotations.group_link(v.doc, second), first)
        page = v.doc[0]
        self.assertEqual(sorted(round(page.load_annot(x).rect.y0) for x in (first, second)),
                         [300, 400])

    def test_flatten_burns_in_a_markup_grouped_with_a_mark(self):
        from PySide6.QtWidgets import QMessageBox
        from kanzonas import annotations
        v = self.view()
        v.mark_redactions(0, [pymupdf.Rect(100, 300, 200, 340)])
        (mark,) = self.marks(v)
        sq = self.square(v, pymupdf.Rect(300, 500, 400, 560))
        self.grouped(v, [mark, sq])                    # (the mark first: it has the group)

        def edge():
            # the page alone, without its markups, where the square's left side is
            page = v.doc[0]
            pix = page.get_pixmap(clip=pymupdf.Rect(296, 520, 304, 540), annots=False)
            return pix.pixel(pix.width // 2, pix.height // 2)
        self.assertEqual(edge(), (255, 255, 255))
        v.flatten([0], widgets=False)
        QMessageBox.warning.assert_not_called()
        # (the square is burned into the page, not deleted with the mark as its "reply")
        r, g, b = edge()
        self.assertTrue(r > 150 and g < 100 and b < 100, (r, g, b))
        (mark,) = self.marks(v)
        self.assertIsNone(annotations.group_link(v.doc, mark))
        self.assertEqual([k for _x, k, *_ in v.doc[0].annot_xrefs()
                          if k == pymupdf.PDF_ANNOT_SQUARE], [])

    def test_apply_selected_keeps_the_other_marks_groups(self):
        from PySide6.QtWidgets import QMessageBox
        from kanzonas import annotations
        v = self.view()
        v.mark_redactions(0, [pymupdf.Rect(100, 300, 200, 340),
                              pymupdf.Rect(100, 400, 200, 440),
                              pymupdf.Rect(100, 500, 200, 540)])
        chosen, a, b = self.marks(v)
        sq = self.square(v, pymupdf.Rect(300, 500, 400, 560))
        self.grouped(v, [a, b, sq])
        v._set_selection(0, [chosen])
        self.assertEqual(v.apply_selected_redactions(), 1)
        QMessageBox.warning.assert_not_called()
        a, b = self.marks(v)
        self.assertIsNone(annotations.group_link(v.doc, a))
        self.assertEqual(annotations.group_link(v.doc, b), a)
        self.assertEqual(annotations.group_link(v.doc, sq), a)
