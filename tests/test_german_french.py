"""KanzonasPDF in German and French (1.22; the owner, 17 Dec 2026: "we need to add German and
French"): the menus and messages in German and French; the user manual in German and French too
(kanzonas/manual_de.py, manual_fr.py, 1.23; the owner, 18 Dec 2026: "I want the manual too in
both German and French"), with the English manual's chapters, topics, tables and links, every
menu command in it under its German or French name, and F1 with a tool picked opening the same
topic as in English; and every command keeping its English name in every language.

Each language runs in its own process (the language is set once per process), with settings in
a fresh folder.

    QT_QPA_PLATFORM=offscreen python -m unittest tests.test_german_french
"""
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from kanzonas import manual, manual_de, manual_fr  # noqa: E402

MANUALS = {"de": manual_de.MANUAL, "fr": manual_fr.MANUAL}

CHILD = r"""
import json, os, sys
sys.path.insert(0, os.environ["KZ_ROOT"])
from PySide6.QtCore import QSettings
for fmt in (QSettings.NativeFormat, QSettings.IniFormat):
    QSettings.setPath(fmt, QSettings.UserScope, os.environ["KZ_SETTINGS"])
from PySide6.QtWidgets import QApplication
app = QApplication([])
import importlib
from kanzonas import help, i18n, manual
from PySide6.QtGui import QAction
from kanzonas.main_window import MainWindow, action_english
win = MainWindow()
html = manual.manual_html()
lang = manual.manual_language()
own = manual.MANUAL if lang == "en" else importlib.import_module("kanzonas.manual_" + lang).MANUAL
dlg = help.manual_dialog(win)
out = {"lang": i18n.language(), "manual_language": lang,
       "own_manual": (html is own) if sys.platform != "darwin"
                     else html == manual.for_mac(own, lang),
       "missing": manual.missing_from_manual(win),
       "title": dlg.windowTitle(),
       "menus": [a.text() for a in win.menuBar().actions() if a.menu() is not None],
       "f1": {},
       # every command's English name, as saved shortcuts, the palette and F1 know it (in
       # English, the name itself)
       "english": [action_english(a) for a in win.findChildren(QAction)
                   if a.parent() is win and a.text()]}
# F1 with a tool picked: the chapter the manual opens at (tools found through
# main_window.TOOL_TOPICS and tools found by their name; none that opens a window when picked,
# as Image, Attach file or Sign do)
for tool in json.loads(os.environ["KZ_TOOLS"]) if i18n.language() in ("en", "de", "fr") else ():
    win.set_tool(tool)
    win.show_manual()
    m = win._manual
    out["f1"][tool] = m.chapters[m.current].id
    m.close()
sys.stdout.write("RESULT " + json.dumps(out) + "\n")
sys.stdout.flush()
os._exit(0)
"""


TOOLS = ["rect", "line", "arrow", "cloud", "underline", "m_area", "edittext", "link", "redact",
         "f_text", "strikeout", "highlight", "note", "textbox", "callout", "m_length",
         "m_perimeter", "m_count", "polygon", "eraser", "editobjects", "d_line", "space"]


def run(lang):
    env = dict(os.environ, KANZONAS_LANG=lang, QT_QPA_PLATFORM="offscreen", KZ_ROOT=ROOT,
               KZ_TOOLS=json.dumps(TOOLS),
               KZ_SETTINGS=tempfile.mkdtemp(prefix="kanzonas-test-%s-" % lang))
    return subprocess.Popen([sys.executable, "-c", CHILD], env=env, cwd=ROOT,
                            stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)


class GermanAndFrench(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        procs = {lang: run(lang) for lang in ("en", "es", "it", "zh_CN", "de", "fr")}
        cls.result = {}
        for lang, p in procs.items():
            stdout, stderr = p.communicate(timeout=300)
            line = [ln for ln in stdout.splitlines() if ln.startswith("RESULT ")]
            if not line:
                raise AssertionError("the %s run failed:\n%s%s" % (lang, stdout, stderr))
            cls.result[lang] = json.loads(line[-1][len("RESULT "):])

    def test_menus_in_german_and_french(self):
        self.assertEqual(self.result["de"]["lang"], "de")
        self.assertEqual(self.result["fr"]["lang"], "fr")
        en = self.result["en"]["menus"]
        self.assertEqual(en[:3], ["&File", "&Edit", "&View"])
        self.assertEqual([t.replace("&", "") for t in self.result["de"]["menus"][:3]],
                         ["Datei", "Bearbeiten", "Ansicht"])
        self.assertEqual([t.replace("&", "") for t in self.result["fr"]["menus"][:3]],
                         ["Fichier", "Édition", "Affichage"])
        for lang in ("de", "fr"):
            self.assertEqual(len(self.result[lang]["menus"]), len(en))

    def test_every_manual_imported_by_its_own_name(self):
        """PyInstaller bundles only the modules it sees imported: 1.23 imported the manuals
        by a name made at run time, and the built app had none of them (F1 showed nothing in
        five languages; R. Frisch, 18 Dec 2026). The self-test check "every language's manual
        in the build" reads them in the built app; this catches it before a build."""
        src = Path(manual.__file__).read_text(encoding="utf-8")
        self.assertNotIn("import_module", src)
        for lang in manual.TRANSLATED:
            self.assertIn("from . import manual_%s as m" % lang, src)
            self.assertGreater(manual.translated_manual(lang).count("<h2 "), 10, lang)

    def test_the_manual_in_german_and_french(self):
        for lang, title in (("de", "KanzonasPDF-Benutzerhandbuch"),
                            ("fr", "Manuel d'utilisation de KanzonasPDF")):
            self.assertEqual(self.result[lang]["manual_language"], lang)
            self.assertTrue(self.result[lang]["own_manual"], lang)
            self.assertEqual(re.search(r"<h1>(.*?)</h1>", MANUALS[lang]).group(1), title)
            self.assertEqual(self.result[lang]["title"], title)

    def test_every_menu_command_is_in_the_manual_by_its_name(self):
        # (manual.missing_from_manual, the build's check, with the German and French menus)
        for lang in ("en", "es", "it", "zh_CN", "de", "fr"):
            self.assertEqual(self.result[lang]["missing"], [], lang)

    def test_every_command_keeps_its_english_name_in_every_language(self):
        # (it was looked up from the translation, and two English texts translated alike gave
        # the wrong one: Strike and Strikeout, both Tachado in Spanish, Durchstreichen in
        # German; a saved shortcut then went to another command, and F1 to another topic)
        en = self.result["en"]["english"]
        self.assertGreater(len(en), 250)
        for lang in ("es", "it", "zh_CN", "de", "fr"):
            self.assertEqual(self.result[lang]["english"], en, lang)

    def test_f1_opens_the_same_topic_as_in_english(self):
        # (the tool's German or French name looked up in the German or French manual's titles)
        en = self.result["en"]["f1"]
        self.assertEqual(sorted(en), sorted(TOOLS))
        self.assertEqual(en["rect"], "shapes")
        self.assertEqual(en["m_count"], "measure")
        for lang in ("de", "fr"):
            self.assertEqual(self.result[lang]["f1"], en, lang)


def ids(html, level):
    return re.findall(r'<h%d id="([^"]+)"' % level, html)


class SameShapeAsTheEnglish(unittest.TestCase):
    """Guards against a chapter, a topic, a table, a list or a link being dropped from the
    translation (as tests/test_manual_chinese.py does for the Chinese manual)."""

    def test_same_chapters_and_topics_in_the_same_order(self):
        for lang, html in MANUALS.items():
            self.assertEqual(ids(html, 2), ids(manual.MANUAL, 2), lang)
            self.assertEqual(ids(html, 3), ids(manual.MANUAL, 3), lang)

    def test_same_tables_rows_lists_and_where_lines(self):
        for lang, html in MANUALS.items():
            for tag in ("<table", "<tr>", "<ul>", "<ol>", '<p class="where">',
                        '<p class="shortcut">', '<p class="tip">', "<img "):
                self.assertEqual(html.count(tag), manual.MANUAL.count(tag), (lang, tag))

    def test_list_items_paragraphs_and_bold_within_two_percent(self):
        for lang, html in MANUALS.items():
            for tag in ("<li>", "<p>", "<b>"):
                en, other = manual.MANUAL.count(tag), html.count(tag)
                self.assertLessEqual(abs(other - en), max(1, round(en * 0.02)),
                                     "%s %s: %d vs %d" % (lang, tag, other, en))

    def test_links_and_anchors_kept(self):
        for lang, html in MANUALS.items():
            for pattern in (r'<a [^>]*>', r'id="[^"]+"', r'href="[^"]+"'):
                self.assertEqual(re.findall(pattern, html), re.findall(pattern, manual.MANUAL),
                                 (lang, pattern))

    def test_no_untranslated_chapter_title(self):
        english = dict(re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', manual.MANUAL))
        for lang, html in MANUALS.items():
            other = dict(re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', html))
            same = [k for k in english if english[k] == other.get(k) and
                    english[k] not in ("macOS", "Linux", "CAD", "OCR", "Pages")]
            self.assertEqual(same, [], lang)

    def test_key_names_as_the_menus_show_them(self):
        # (German keyboards and Qt's German say Strg and Umschalt; French ones Maj)
        plain = {lang: re.sub(r"<[^>]+>", " ", html) for lang, html in MANUALS.items()}
        self.assertNotRegex(plain["de"], r"\bCtrl\+")
        self.assertNotRegex(plain["de"], r"\bShift\+")
        self.assertIn("Strg+Umschalt+", plain["de"])
        self.assertNotRegex(plain["fr"], r"\bShift\+")
        self.assertIn("Ctrl+Maj+", plain["fr"])


if __name__ == "__main__":
    unittest.main()
