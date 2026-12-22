"""KanzonasPDF's help window is Kanzonas-Site's, its single source of truth.

The window (help/help_window.py there) is brought in unchanged with tools/update_help.py,
which records the site commit and the file's SHA-256 in kanzonas/HELP_SOURCE.txt. A window
edited here by hand fails this test. No download: it checks the copy.

    python -m unittest tests.test_help_source
"""
import importlib.util
import io
import os
import unittest
from pathlib import Path

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _tool():
    spec = importlib.util.spec_from_file_location(
        "update_help", os.path.join(ROOT, "tools", "update_help.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class HelpSource(unittest.TestCase):
    def test_the_window_is_the_sites(self):
        tool = _tool()
        self.assertEqual(tool.check(), [])
        rec = tool.read_record()
        self.assertEqual(rec["repo"], "https://github.com/keithlyding/Kanzonas-Site")
        self.assertRegex(rec["commit"], r"^[0-9a-f]{40}$")
        self.assertEqual(rec["path"], "help/help_window.py")

    def test_a_window_edited_here_is_caught(self):
        tool = _tool()
        data = Path(tool.WINDOW).read_bytes().replace(b"150%", b"140%")
        real_open = open

        def fake_open(path, mode="r", *a, **k):
            if path == tool.WINDOW and "b" in mode:
                return io.BytesIO(data)
            return real_open(path, mode, *a, **k)
        tool.open = fake_open           # (the module's own open: nothing on disk changes)
        found = tool.check()
        self.assertTrue(any("Kanzonas-Site" in p for p in found), found)

    def test_a_file_that_isnt_the_window_is_refused(self):
        tool = _tool()
        self.assertEqual(tool.usable(Path(tool.WINDOW).read_bytes()), [])
        self.assertTrue(tool.usable(b"def f(:\n"))
        self.assertTrue(tool.usable(b"class ManualDialog:\n    pass\n"))   # (no version)


if __name__ == "__main__":
    unittest.main()
