"""The Tools menu (the owner, 3 Dec 2026: "The tools file menu is incredibly huge. Can we add
some file menu drop downs and organize the tools better? It's almost overwhelming"): the
everyday tools first, the rest in submenus by kind, and every tool still in it once.

    QT_QPA_PLATFORM=offscreen python -m unittest tests.test_tools_menu
"""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PySide6.QtWidgets import QApplication  # noqa: E402

APP = QApplication.instance() or QApplication([])

from kanzonas.main_window import MainWindow  # noqa: E402


class ToolsMenu(unittest.TestCase):
    def setUp(self):
        self.w = MainWindow()
        self.addCleanup(self.w.deleteLater)
        self.menu = [m for m in self.w.menuBar().actions() if m.text() == "&Tools"][0].menu()

    def test_everyday_tools_first_then_submenus(self):
        top = [a for a in self.menu.actions() if not a.isSeparator()]
        self.assertLessEqual(len(top), 20)
        # (Add text is Edit text's click on an empty spot since the owner's 8 Dec 2026 "just
        # one option instead of two")
        self.assertEqual([a.text().replace("&", "") for a in top[:4]],
                         ["Select", "Hand", "Edit text", "Edit objects"])
        subs = [a.text() for a in top if a.menu() is not None]
        self.assertEqual(subs, ["&Markup", "&Shapes", "M&easure", "S&ign", "Fo&rm fields",
                                "Pa&ge tools", "&Drawing"])

    def test_letters_unique_in_each_language(self):
        # (Alt+T, then one letter: each one leads to one place, in every language;
        # the menu is built in English here, so each text is looked up in the catalogs)
        from kanzonas import i18n

        def menus(menu):
            yield menu
            for a in menu.actions():
                if a.menu() is not None:
                    yield from menus(a.menu())
        for lang in ("en", "es", "it", "zh_CN", "de", "fr"):
            catalog = {} if lang == "en" else i18n.load(lang)
            for menu in menus(self.menu):
                texts = [catalog.get(a.text(), a.text()) for a in menu.actions()
                         if not a.isSeparator()]
                keys = [t.replace("&&", "")[t.replace("&&", "").index("&") + 1].lower()
                        for t in texts if "&" in t.replace("&&", "")]
                self.assertEqual(len(keys), len(set(keys)), (lang, menu.title(), texts))

    def test_menu_bar_letters_unique_in_each_language(self):
        # (Protect and Pages both had P in English and Chinese: Alt+P only went back and forth
        # between them; Jlin-7, issue #175)
        from kanzonas import i18n
        titles = [a.text() for a in self.w.menuBar().actions() if a.menu() is not None]
        for lang in ("en", "es", "it", "zh_CN", "de", "fr"):
            catalog = {} if lang == "en" else i18n.load(lang)
            texts = [catalog.get(t, t).replace("&&", "") for t in titles]
            keys = [t[t.index("&") + 1].lower() for t in texts if "&" in t]
            self.assertEqual(len(keys), len(titles), (lang, texts))
            self.assertEqual(len(keys), len(set(keys)), (lang, texts))

    def test_every_tool_once(self):
        seen = []

        def walk(menu):
            for a in menu.actions():
                if a.menu() is not None:
                    walk(a.menu())
                elif not a.isSeparator():
                    seen.append(a)
        walk(self.menu)
        from kanzonas.main_window import HIDDEN_TOOLS
        for tid, a in self.w.tool_actions.items():
            self.assertEqual(seen.count(a), 0 if tid in HIDDEN_TOOLS else 1, tid)

    def test_where_some_are(self):
        def sub(name):
            return [a for a in self.menu.actions() if a.text() == name][0].menu().actions()
        t = self.w.tool_actions
        self.assertIn(t["legend"], sub("&Markup"))
        self.assertIn(t["m_area"], sub("M&easure"))
        self.assertIn(t["signature"], sub("S&ign"))
        self.assertIn(t["f_check"], sub("Fo&rm fields"))
        self.assertIn(t["crop"], sub("Pa&ge tools"))
        self.assertIn(t["d_line"], sub("&Drawing"))


if __name__ == "__main__":
    unittest.main()
