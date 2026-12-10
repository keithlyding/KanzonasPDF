"""How the user manual looks is Kanzonas-Site's help template, its single source of truth.

The template (help/template.json there) is brought in unchanged with
tools/update_help_template.py, which records the site commit and the file's SHA-256 in
assets/HELP_SOURCE.txt. A template edited here by hand fails this test, and so does a help
window that stops following it. No download: it checks the copy.

    python -m unittest tests.test_help_template
"""
import importlib.util
import io
import json
import os
import string
import unittest

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _tool():
    spec = importlib.util.spec_from_file_location(
        "update_help_template", os.path.join(ROOT, "tools", "update_help_template.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class HelpTemplateSource(unittest.TestCase):
    def test_the_template_is_the_sites(self):
        tool = _tool()
        self.assertEqual(tool.check(), [])
        rec = tool.read_record()
        self.assertEqual(rec["repo"], "https://github.com/keithlyding/Kanzonas-Site")
        self.assertRegex(rec["commit"], r"^[0-9a-f]{40}$")
        self.assertEqual(rec["path"], "help/template.json")

    def test_a_template_edited_here_is_caught(self):
        tool = _tool()
        data = open(tool.TEMPLATE, "rb").read().replace(b"150%", b"140%")
        real_open = open

        def fake_open(path, mode="r", *a, **k):
            if path == tool.TEMPLATE and "b" in mode:
                return io.BytesIO(data)
            return real_open(path, mode, *a, **k)
        tool.open = fake_open           # (the module's own open: nothing on disk changes)
        found = tool.check()
        self.assertTrue(any("Kanzonas-Site" in p for p in found), found)

    def test_a_template_the_window_cant_use_is_refused(self):
        tool = _tool()
        t = json.loads(open(tool.TEMPLATE, "rb").read())
        del t["colors"]["dark"]["accent"]
        t["style_sheet"].append("h4 { color: ${unknown}; }")
        found = tool.usable(json.dumps(t).encode("utf-8"))
        self.assertTrue(any("dark colors" in p for p in found), found)
        self.assertTrue(any("placeholder" in p for p in found), found)
        self.assertTrue(tool.usable(b"not json"))


class TheWindowFollowsIt(unittest.TestCase):
    def setUp(self):
        from kanzonas import help_window
        self.hw = help_window
        with open(os.path.join(ROOT, "kanzonas", "help_template.json"), encoding="utf-8") as f:
            self.t = json.load(f)

    def test_sizes_and_colors(self):
        s = self.t["sizes"]
        self.assertEqual(self.hw.SIZES, tuple(s["steps_pt"]))
        self.assertEqual(self.hw.DEFAULT_SIZE, s["default_pt"])
        self.assertEqual(self.hw.COLUMN, s["column_px"])
        self.assertEqual(self.hw.colors(False), self.t["colors"]["light"])
        self.assertEqual(self.hw.colors(True), self.t["colors"]["dark"])

    def test_the_style_sheet_is_filled_as_the_site_fills_it(self):
        # (as Kanzonas-Site's help/check_template.py: style_sheet(t, dark, size))
        for dark in (False, True):
            for size in self.t["sizes"]["steps_pt"]:
                s = self.t["sizes"]
                values = dict(self.t["colors"]["dark" if dark else "light"])
                values.update(size=size, h1=round(size * s["h1"]), h2=round(size * s["h2"]),
                              h3=round(size * s["h3"]), h3_gap=size * 2, small=size - 1,
                              large=size + 1)
                want = string.Template("\n".join(self.t["style_sheet"])).substitute(values)
                self.assertEqual(self.hw.style_sheet(dark, size), want)
        self.assertIn("line-height: 150%", self.hw.style_sheet(False, 11))


if __name__ == "__main__":
    unittest.main()
