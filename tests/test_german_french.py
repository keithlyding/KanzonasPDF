"""KanzonasPDF in German and French (1.22; the owner, 17 Dec 2026: "we need to add German and
French"): the menus and messages in German and French, with the user manual in English for now,
and F1 with a tool picked opening the same topic as in English.

Each language runs in its own process (the language is set once per process), with settings in
a fresh folder.

    QT_QPA_PLATFORM=offscreen python -m unittest tests.test_german_french
"""
import json
import os
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

CHILD = r"""
import json, os, sys
sys.path.insert(0, os.environ["KZ_ROOT"])
from PySide6.QtCore import QSettings
for fmt in (QSettings.NativeFormat, QSettings.IniFormat):
    QSettings.setPath(fmt, QSettings.UserScope, os.environ["KZ_SETTINGS"])
from PySide6.QtWidgets import QApplication
app = QApplication([])
from kanzonas import help, i18n, manual
from kanzonas.main_window import HIDDEN_TOOLS, MainWindow
win = MainWindow()
html = manual.manual_html()
out = {"lang": i18n.language(), "manual_language": manual.manual_language(),
       "english_manual": (html is manual.MANUAL) if sys.platform != "darwin"
                         else html == manual.for_mac(manual.MANUAL, "en"),
       "menus": [a.text() for a in win.menuBar().actions() if a.menu() is not None],
       "f1": {}}
# F1 with each tool picked: the chapter the manual opens at
for tool, a in sorted(win.tool_actions.items()):
    if tool in ("select", "hand") or tool in HIDDEN_TOOLS:
        continue
    win.set_tool(tool)
    win.show_manual()
    m = win._manual
    out["f1"][tool] = m.chapters[m.current].id
    m.close()
sys.stdout.write("RESULT " + json.dumps(out) + "\n")
sys.stdout.flush()
os._exit(0)
"""


def run(lang):
    env = dict(os.environ, KANZONAS_LANG=lang, QT_QPA_PLATFORM="offscreen", KZ_ROOT=ROOT,
               KZ_SETTINGS=tempfile.mkdtemp(prefix="kanzonas-test-%s-" % lang))
    return subprocess.Popen([sys.executable, "-c", CHILD], env=env, cwd=ROOT,
                            stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)


class GermanAndFrench(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        procs = {lang: run(lang) for lang in ("en", "de", "fr")}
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

    def test_the_manual_is_the_english_one_for_now(self):
        for lang in ("de", "fr"):
            self.assertEqual(self.result[lang]["manual_language"], "en")
            self.assertTrue(self.result[lang]["english_manual"], lang)

    def test_f1_opens_the_same_topic_as_in_english(self):
        # (the tool's English name is looked up in the English manual, not its German or
        # French name, which the manual doesn't have)
        en = self.result["en"]["f1"]
        self.assertGreater(len(en), 40)
        for lang in ("de", "fr"):
            self.assertEqual(self.result[lang]["f1"], en, lang)


if __name__ == "__main__":
    unittest.main()
