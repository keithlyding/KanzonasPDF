"""Help > User manual (F1), the owner (10 Dec 2026): "Difficult to navigate, hard to read,
can't press enter to cycle through search, and search generally sucks"; then "do the help
window next, one chapter at a time" and template A (blue numbered headings, a tip box with a
colored "Tip:"). One chapter shown at a time, numbered, its topics numbered under it in the
contents; Enter goes to the next place found and Shift+Enter to the one before, through every
one in order (Enter used to run twice and skip every other one); a list of the places found;
a word found without its accents or capitals; the text size remembered; F1 with a tool picked
opens its topic; and the last chapter lists every command with what it does.

    QT_QPA_PLATFORM=offscreen python -m unittest tests.test_help_window
"""
import os
import re
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PySide6.QtCore import QEvent, Qt, QUrl  # noqa: E402
from PySide6.QtGui import QKeyEvent  # noqa: E402
from PySide6.QtWidgets import QApplication, QPushButton  # noqa: E402

APP = QApplication.instance() or QApplication([])

from kanzonas import (help_window, manual, manual_de, manual_es, manual_fr,  # noqa: E402
                      manual_it, manual_zh_CN)
from kanzonas.help import manual_dialog as ManualDialog  # noqa: E402
from kanzonas.help_window import HOME, fold  # noqa: E402


def key(k, mods=Qt.NoModifier):
    return QKeyEvent(QEvent.KeyPress, k, mods)


class TheText(unittest.TestCase):
    """The manual's HTML, in the six languages."""

    def test_topics_have_ids_and_the_same_ones_in_every_language(self):
        # (F1 and links between chapters go to a topic by its id, in any language)
        def ids(html):
            return re.findall(r'<h3 id="([^"]+)"', html)
        en = ids(manual.MANUAL)
        self.assertGreater(len(en), 250)
        self.assertEqual(len(en), len(set(en)), "a topic id used twice")
        for other in (manual_es.MANUAL, manual_it.MANUAL, manual_zh_CN.MANUAL, manual_de.MANUAL,
                      manual_fr.MANUAL):
            self.assertEqual(ids(other), en)
            self.assertEqual(len(re.findall(r"<h3>", other)), 0, "a topic without an id")
        self.assertEqual(len(re.findall(r"<h3>", manual.MANUAL)), 0, "a topic without an id")

    def test_chapters_and_their_topics(self):
        title, intro, chs = help_window.chapters(manual.MANUAL)
        self.assertEqual(title, "KanzonasPDF user manual")
        self.assertEqual([c.id for c in chs], [a for a, _ in manual.sections()])
        markup = next(c for c in chs if c.id == "markup")
        self.assertIn("Comment", [name for _id, name in markup.topics])

    def test_fold_keeps_one_character_for_each(self):
        for text in ("Página Ñandú", "İstanbul ß", "Ctrl+Shift+Z\u00a0x"):
            self.assertEqual(len(fold(text)), len(text))
        self.assertEqual(fold("Página"), "pagina")


class Window(unittest.TestCase):
    def setUp(self):
        from kanzonas.main_window import MainWindow
        self.w = MainWindow()
        self.addCleanup(lambda: (setattr(self.w, "_close_confirmed", True), self.w.close()))
        old = self.w.settings.value("manual_size")
        self.addCleanup(lambda: self.w.settings.setValue("manual_size", old)
                        if old is not None else self.w.settings.remove("manual_size"))
        self.d = ManualDialog(self.w)
        self.addCleanup(self.d.deleteLater)
        self.d.resize(1000, 700)
        self.d.show()
        APP.processEvents()

    def index(self, cid):
        return next(i for i, c in enumerate(self.d.chapters) if c.id == cid)

    def enter(self, shift=False):
        self.d.eventFilter(self.d.find, key(Qt.Key_Return,
                                            Qt.ShiftModifier if shift else Qt.NoModifier))

    def test_it_opens_on_the_contents(self):
        self.assertEqual(self.d.current, HOME)
        html = self.d.text.toPlainText()
        for ch in self.d.chapters[:5]:
            self.assertIn(ch.title, html)

    def test_one_chapter_at_a_time_numbered(self):
        i = self.index("markup")
        self.d.go(i)
        text = self.d.text.toPlainText()
        self.assertIn("%d. Text markup and comments" % (i + 1), text)
        self.assertIn("%d.2" % (i + 1), text)
        self.assertIn("Tip:", text)
        self.assertIn("Shortcut:", text)
        other = self.d.chapters[self.index("measure")]
        self.assertNotIn(other.topics[0][1], text)
        top = self.d.contents.topLevelItem(i + 1)
        self.assertEqual(top.text(0), "%d. Text markup and comments" % (i + 1))
        subs = [top.child(k).text(0) for k in range(top.childCount())]
        self.assertEqual(subs[0], "%d.1 Highlight, Underline and Strike" % (i + 1))
        self.assertIn("%d.%d Comment" % (i + 1, subs.index(next(t for t in subs if t.endswith(
            " Comment"))) + 1), subs)

    def test_next_and_previous_chapter(self):
        self.d.go(3)
        self.d.next_btn.click()
        self.assertEqual(self.d.current, 4)
        self.d.prev_btn.click()
        self.assertEqual(self.d.current, 3)
        self.d.back()
        self.assertEqual(self.d.current, 4)
        self.d.forward()
        self.assertEqual(self.d.current, 3)

    def test_no_button_takes_enter(self):
        # Enter in the search box ran Find and pressed the default button too: every other
        # place found was skipped
        for b in self.d.findChildren(QPushButton):
            self.assertFalse(b.autoDefault() or b.isDefault(), b.text())

    def test_enter_goes_through_every_place_in_order(self):
        self.d.find.setText("comment box")
        self.enter()
        n = len(self.d.matches)
        self.assertGreater(n, 3)
        seen = [self.d.at]
        for _ in range(n - 1):
            self.enter()
            seen.append(self.d.at)
        self.assertEqual(sorted(seen), list(range(n)))
        self.assertEqual([(a - seen[0]) % n for a in seen], list(range(n)))     # in order
        self.assertEqual(self.d.count.text(), "%d of %d" % (seen[-1] + 1, n))
        self.assertEqual(fold(self.d.text.textCursor().selectedText()), "comment box")
        self.enter(shift=True)
        self.assertEqual(self.d.at, seen[-2])

    def test_the_places_found_are_listed(self):
        self.d.find.setText("sticky note")
        self.d.find_next()
        self.assertIs(self.d.side.currentWidget(), self.d.results)
        self.assertEqual(self.d.results.count(), len(self.d.matches))
        first = self.d.results.item(0).text()
        self.assertRegex(first.split("\n")[0], r"^\d+(\.\d+|\.) ")      # 12.3 Name, 12. Chapter
        self.assertNotIn("\ufffc", first)
        self.d.results.itemClicked.emit(self.d.results.item(2))
        self.assertEqual(self.d.at, 2)
        self.d.find.clear()
        self.d._search()
        self.assertIs(self.d.side.currentWidget(), self.d.contents)

    def test_accents_capitals_and_words_in_any_order(self):
        self.d.find.setText("STICKY NOTE")
        self.assertTrue(self.d.find_next())
        self.d.find.setText("boxes comment")        # not together anywhere: each, together
        self.assertTrue(self.d.find_next())
        self.assertIn(fold(self.d.text.textCursor().selectedText()), ("boxes", "comment"))

    def test_a_word_not_found_keeps_the_place(self):
        self.d.find.setText("Combine files")
        self.assertTrue(self.d.find_next())
        pos = self.d.text.textCursor().position()
        top = self.d.text.verticalScrollBar().value()
        self.d.find.setText("xyzzyplugh")
        self.assertFalse(self.d.find_next())
        self.assertEqual(self.d.not_found.text(), "Not found")
        self.assertEqual(self.d.text.textCursor().position(), pos)
        self.assertEqual(self.d.text.verticalScrollBar().value(), top)

    def test_links_between_chapters(self):
        self.d.go(0)
        self.d._link(QUrl("#kinds"))
        self.assertEqual(self.d.chapters[self.d.current].id, "kinds")
        self.d._link(QUrl("kzchapter:-1"))
        self.assertEqual(self.d.current, HOME)

    def test_text_size_is_remembered(self):
        self.d.go(2)
        size = self.d.size
        self.d.text_size(1)
        self.assertGreater(self.d.size, size)
        self.assertEqual(int(self.w.settings.value("manual_size")), self.d.size)
        again = ManualDialog(self.w)
        self.addCleanup(again.deleteLater)
        self.assertEqual(again.size, self.d.size)

    def test_a_plus_makes_the_text_larger(self):
        # the owner (12 Dec 2026): "A+ and A- don't change the text size. They only change the
        # margin size". Qt took the text's size from the document's font, not the style sheet.
        from PySide6.QtGui import QFontMetricsF
        self.d.go(2)
        self.d.text_size(-99)
        small = self.d.text.document().defaultFont().pointSizeF()
        line = QFontMetricsF(self.d.text.document().defaultFont()).height()
        self.d.text_size(99)
        big = self.d.text.document().defaultFont().pointSizeF()
        self.assertEqual((small, big), (help_window.SIZES[0], help_window.SIZES[-1]))
        self.assertGreater(QFontMetricsF(self.d.text.document().defaultFont()).height(),
                           line * 1.8)
        # (a paragraph's own block: drawn at the document's size)
        block = self.d.text.document().firstBlock()
        while block.isValid() and not block.text().strip():
            block = block.next()
        self.assertAlmostEqual(QFontMetricsF(block.charFormat().font()).height(),
                               QFontMetricsF(self.d.text.document().defaultFont()).height(),
                               delta=8)
        self.d.text_size(-99)
        self.d.text_size(help_window.SIZES.index(help_window.DEFAULT_SIZE))

    def test_f1_opens_the_topic_of_the_tool_in_use(self):
        self.w.set_tool("note")                 # (Note: the Sticky note topic)
        self.w.show_manual()
        self.addCleanup(self.w._manual.close)
        m = self.w._manual
        self.assertEqual(m.chapters[m.current].id, "markup")

    def test_f1_finds_a_topic_about_every_tool(self):
        """Every tool's F1 opens a topic (or chapter) that names it: none opens the contents,
        and none a topic about something else ("Line": not Line width, in Edit objects)."""
        from kanzonas import main_window as mw
        html = manual.MANUAL
        places = []
        self.d.go = lambda index, anchor=None, *a, **k: places.append((index, anchor))
        for tool, act in self.w.tool_actions.items():
            if tool in ("select", "hand"):
                continue
            name = self.w.action_name(act)
            places.clear()
            self.assertTrue(mw.show_tool_topic(self.d, tool, name), name)
            index, anchor = places[-1]
            tid = anchor or self.d.chapters[index].id
            start = html.index('id="%s"' % tid)
            end = min(i for i in (html.find("<h3", start + 1), html.find("<h2", start + 1),
                                  len(html)) if i > 0)
            text = re.sub(r"<[^>]+>", "", html[start:end]).lower()
            self.assertIn(name.lower(), text, "%s: %s" % (tool, tid))
            # (tools whose name is also in another chapter's title: "Line width", "Area
            # highlight", "Underline and strikethrough lines" in Edit text)
            chapter = {"line": "shapes", "arrow": "shapes", "d_line": "drawing",
                       "underline": "markup", "m_area": "measure", "edittext": "edittext",
                       "signature": "sign", "link": "navigate"}.get(tool)
            if chapter:
                self.assertEqual(self.d.chapters[index].id, chapter, tool)

    def test_pictures(self):
        for name in ("page/markup", "icon/highlight", "ribbon/Home/Mark up text"):
            img = self.d.picture(name)
            self.assertTrue(img is not None and not img.isNull(), name)
        self.assertIsNone(self.d.picture("page/nothing"))

    def test_opening_a_chapter_marks_that_chapter_in_the_contents(self):
        """Right after a chapter was opened, its text wasn't all laid out yet, and the
        contents marked a topic far down it (12.7 instead of 12)."""
        for i in range(len(self.d.chapters)):
            self.d.go(i)
            self.assertIs(self.d.contents.currentItem(), self.d.contents.topLevelItem(i + 1),
                          self.d.chapters[i].id)

    def test_a_sample_pages_edge_shows_on_a_screen_at_100_percent(self):
        """Drawn on the page's edge, each side was 1 pixel wide, and shown at half size (a
        screen at 100%) the right and bottom sides were lost."""
        from PySide6.QtCore import Qt as _Qt
        from kanzonas import help_pictures
        img = help_pictures.page("markup")
        half = img.scaled(img.width() // 2, img.height() // 2, _Qt.IgnoreAspectRatio,
                          _Qt.FastTransformation)
        w, h = half.width(), half.height()
        for x, y in ((0, h // 2), (w - 1, h // 2), (w // 2, 0), (w // 2, h - 1)):
            self.assertLess(half.pixelColor(x, y).lightness(), 230, (x, y))

    def test_a_ribbon_group_on_a_tab_not_shown_is_drawn(self):
        """A tab never shown has no layout: its group came out as a blank gray box."""
        from kanzonas.main_window import MainWindow
        w = MainWindow()
        self.addCleanup(lambda: (setattr(w, "_close_confirmed", True), w.close()))
        rib = w.ribbon
        home = next(i for i in range(rib.count()) if rib.tabText(i).replace("&", "") == "Home")
        rib.setCurrentIndex((home + 1) % rib.count())
        w.show()
        APP.processEvents()
        d = ManualDialog(w)
        self.addCleanup(d.deleteLater)
        self.assertFalse(rib.widget(home).isVisible())
        img = d.picture("ribbon/Home/Mark up text")
        self.assertGreater(img.width(), 60)
        colors = {img.pixel(x, y) for x in range(0, img.width(), 2)
                  for y in range(0, img.height(), 2)}
        self.assertGreater(len(colors), 5, "the group was drawn blank")
        self.assertNotEqual(rib.currentIndex(), home, "the ribbon's tab was switched")


class AllCommands(unittest.TestCase):
    def test_every_command_is_listed_with_what_it_does(self):
        from kanzonas import command_help
        from kanzonas.main_window import MainWindow
        from kanzonas.palette import Finder
        w = MainWindow()
        self.addCleanup(lambda: (setattr(w, "_close_confirmed", True), w.close()))
        groups = command_help.commands(w)
        rows = [r for _g, rs in groups for r in rs]
        self.assertEqual(len(rows), len(Finder(w).actions))
        self.assertEqual([r[0] for r in rows if not r[3]], [], "no description")
        names = [r[0] for r in rows]
        self.assertIn("Header & footer, page numbers, Bates", names)
        cad = command_help.cad_commands(w)
        self.assertEqual(len(cad), 9)
        self.assertTrue(all(tip for _n, _s, tip in cad))
        self.assertIn(("Copy", "CO, CP"), [(n, s) for n, s, _t in cad])
        d = ManualDialog(w)
        self.addCleanup(d.deleteLater)
        self.assertEqual(d.chapters[-1].id, "commands")

    def test_a_command_named_differently_on_each_system_has_a_description_everywhere(self):
        """View > Theme's first command is Match Windows on Windows, Match system elsewhere:
        the Windows build found Match Windows with no description."""
        from kanzonas import command_help
        known = command_help._descriptions()
        for name in ("Match Windows", "Match system"):
            self.assertTrue(known.get(name), name)



class SharedTemplate(unittest.TestCase):
    """help_window.py is the Kanzonas help template, shared by the apps from Kanzonas-Site:
    nothing of KanzonasPDF's in it."""

    def test_it_takes_nothing_from_the_app(self):
        import ast
        path = help_window.__file__
        with open(path, encoding="utf-8") as f:
            text = f.read()
        for node in ast.walk(ast.parse(text)):
            if isinstance(node, ast.ImportFrom):
                self.assertEqual(node.level, 0, "an import from the app")
                self.assertTrue(node.module.split(".")[0] in ("PySide6",) or
                                node.module in sys.stdlib_module_names, node.module)
            elif isinstance(node, ast.Import):
                for a in node.names:
                    self.assertIn(a.name.split(".")[0], sys.stdlib_module_names, a.name)
        self.assertNotIn("KanzonasPDF", text)

    def test_it_works_on_its_own(self):
        manual = ('<h1>Manual</h1><p>Intro.</p><h2 id="one">One</h2><h3 id="one-a">First</h3>'
                  '<p class="shortcut">Ctrl+K</p><p class="tip">Press it twice.</p>'
                  '<p><img src="kz:page/x"></p><h2 id="two">Two</h2><p>Second words.</p>')
        d = help_window.ManualDialog(manual, title="Test", extra=[("more", "More", "<p>x</p>")])
        self.addCleanup(d.deleteLater)
        d.show()
        APP.processEvents()
        self.assertEqual([c.id for c in d.chapters], ["one", "two", "more"])
        self.assertIsNone(d.picture("page/x"))              # (no pictures= given)
        self.assertFalse(d.back_btn.icon().isNull())        # (the style's own icons)
        d.go(0)
        shown = d.text.toPlainText()
        self.assertIn("1.1", shown)
        self.assertIn("Tip:", shown)
        d.find.setText("second")
        d._search()
        self.assertEqual(len(d.matches), 1)

if __name__ == "__main__":
    unittest.main()
