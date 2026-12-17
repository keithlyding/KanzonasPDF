"""The user manual in Simplified Chinese (kanzonas/manual_zh_CN.py, 1.21; the owner, 17 Dec
2026): Help > User manual shows it when the interface is in Chinese, it has the same chapters
and topics as the English manual, and the check that every menu command is in the manual also
passes in Chinese (a Chinese menu's access key, "页面大小(&Z)...", left out).

    QT_QPA_PLATFORM=offscreen python -m unittest tests.test_manual_chinese
"""
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PySide6.QtWidgets import QApplication  # noqa: E402

APP = QApplication.instance() or QApplication([])

from kanzonas import manual, manual_zh_CN  # noqa: E402


TITLE = re.search(r"<h1>(.*?)</h1>", manual_zh_CN.MANUAL).group(1)
FIRST_CHAPTER = re.search(r'<h2 id="start">(.*?)</h2>', manual_zh_CN.MANUAL).group(1)


def ids(html):
    return re.findall(r'<h2 id="([^"]+)">', html)


class SameShape(unittest.TestCase):
    def test_in_chinese(self):
        self.assertEqual(TITLE, "KanzonasPDF 用户手册")      # (as the window's title: zh_CN.po)
        han = len(re.findall(r"[\u4e00-\u9fff]", manual_zh_CN.MANUAL))
        self.assertGreater(han, 50000)

    def test_topics_have_the_english_ids(self):
        self.assertEqual(re.findall(r'<h3 id="([^"]+)"', manual_zh_CN.MANUAL),
                         re.findall(r'<h3 id="([^"]+)"', manual.MANUAL))

    """Guards against a chapter, a table or a list being dropped from the translation."""

    def test_same_chapters_in_the_same_order(self):
        self.assertEqual(ids(manual_zh_CN.MANUAL), ids(manual.MANUAL))

    def test_same_tables_and_rows(self):
        for tag in ("<table", "<tr>", "<ul>"):
            self.assertEqual(manual_zh_CN.MANUAL.count(tag), manual.MANUAL.count(tag), tag)

    def test_list_items_and_paragraphs_within_two_percent(self):
        for tag in ("<li>", "<p>", "<b>"):
            en, zh = manual.MANUAL.count(tag), manual_zh_CN.MANUAL.count(tag)
            self.assertLessEqual(abs(zh - en), max(1, round(en * 0.02)),
                                 "%s: %d vs %d" % (tag, zh, en))

    def test_links_and_anchors_kept(self):
        for pattern in (r'<a [^>]*>', r'id="[^"]+"', r'href="[^"]+"'):
            self.assertEqual(sorted(re.findall(pattern, manual_zh_CN.MANUAL)),
                             sorted(re.findall(pattern, manual.MANUAL)), pattern)

    def test_no_untranslated_chapter_title(self):
        english = dict(re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', manual.MANUAL))
        chinese = dict(re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', manual_zh_CN.MANUAL))
        same = [k for k in english if english[k] == chinese.get(k) and
                english[k] not in ("macOS", "CAD", "OCR")]
        self.assertEqual(same, [])


# Builds the main window with the interface in Chinese (the language is fixed per process at
# the first tr(), hence a separate process) and reports what the manual checks find. Settings
# go to a fresh folder so the developer's own are never read or written.
CHILD = r"""
import json, os, sys
sys.path.insert(0, os.environ["KZ_ROOT"])
from PySide6.QtCore import QSettings
for fmt in (QSettings.NativeFormat, QSettings.IniFormat):
    QSettings.setPath(fmt, QSettings.UserScope, os.environ["KZ_SETTINGS"])
from PySide6.QtWidgets import QApplication
app = QApplication([])
from kanzonas import help, i18n, manual, manual_zh_CN
from kanzonas.main_window import MainWindow
win = MainWindow()
dlg = help.manual_dialog(win)
out = {"lang": i18n.language(), "missing": manual.missing_from_manual(win),
       "sections": [a for a, _ in manual.sections()],
       "chinese_html": (manual.manual_html() is manual_zh_CN.MANUAL) if sys.platform != "darwin"
                       else manual.manual_html() == manual.for_mac(manual_zh_CN.MANUAL, "zh_CN"),
       "title": dlg.windowTitle(),
       # (the contents tree: "Contents", then "2. Chapter"...; its names without the numbers)
       "contents": [dlg.contents.topLevelItem(i).text(0).split(". ", 1)[-1]
                    for i in range(dlg.contents.topLevelItemCount())],
       "found": dlg.find.setText("暗") or dlg.find_next()}
# F1 with a tool picked opens at its topic, also where the tool's name is one word inside a
# Chinese title ("删除线" in "高亮、下划线和删除线")
out["f1"] = {}
for tool in ("strikeout", "m_perimeter", "note", "rect"):
    win.set_tool(tool)
    win.show_manual()
    m = win._manual
    out["f1"][tool] = [m.chapters[m.current].id, win.action_name(win.tool_actions[tool])]
    m.close()
sys.stdout.write("RESULT " + json.dumps(out) + "\n")
sys.stdout.flush()
os._exit(0)
"""


class InChinese(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        env = dict(os.environ, KANZONAS_LANG="zh_CN", QT_QPA_PLATFORM="offscreen", KZ_ROOT=ROOT,
                   KZ_SETTINGS=tempfile.mkdtemp(prefix="kanzonas-test-zh-"))
        proc = subprocess.run([sys.executable, "-c", CHILD], env=env, cwd=ROOT,
                              capture_output=True, text=True, timeout=180)
        line = [ln for ln in proc.stdout.splitlines() if ln.startswith("RESULT ")]
        if not line:
            raise AssertionError("the Chinese run failed:\n" + proc.stdout + proc.stderr)
        cls.result = json.loads(line[-1][len("RESULT "):])

    def test_runs_in_chinese_and_shows_the_chinese_manual(self):
        self.assertEqual(self.result["lang"], "zh_CN")
        self.assertTrue(self.result["chinese_html"])
        self.assertEqual(self.result["title"], TITLE)
        self.assertIn(FIRST_CHAPTER, self.result["contents"])
        self.assertIn("所有命令", self.result["contents"])        # (made from the commands)
        self.assertTrue(self.result["found"])

    def test_every_menu_command_is_in_the_chinese_manual(self):
        self.assertEqual(self.result["missing"], [])

    def test_f1_opens_the_topic_of_the_tool_in_use(self):
        f1 = self.result["f1"]
        self.assertEqual(f1["strikeout"][0], "markup")
        self.assertEqual(f1["m_perimeter"][0], "measure")
        self.assertEqual(f1["note"][0], "markup")
        self.assertEqual(f1["rect"][0], "shapes")            # (main_window.TOOL_TOPICS)
        for _chapter, name in f1.values():
            self.assertNotIn("(&", name)            # (the menu's access key left out)

    def test_same_chapter_ids_as_the_english_manual(self):
        self.assertEqual(self.result["sections"], ids(manual.MANUAL))


if __name__ == "__main__":
    unittest.main()
