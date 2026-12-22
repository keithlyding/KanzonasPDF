"""When KanzonasPDF checks for updates is Kanzonas-Site's rule, its single source of truth.

The rule (updates/update_schedule.py there) is brought in unchanged with
tools/update_schedule_source.py, which records the site commit and the file's SHA-256 in
kanzonas/UPDATES_SOURCE.txt. A copy edited here by hand fails this test. No download: it
checks the copy.

    python -m unittest tests.test_update_source
"""
import importlib.util
import io
import os
import unittest
from pathlib import Path

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _tool():
    spec = importlib.util.spec_from_file_location(
        "update_schedule_source", os.path.join(ROOT, "tools", "update_schedule_source.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class UpdateScheduleSource(unittest.TestCase):
    def test_the_schedule_is_the_sites(self):
        tool = _tool()
        self.assertEqual(tool.check(), [])
        rec = tool.read_record()
        self.assertEqual(rec["repo"], "https://github.com/keithlyding/Kanzonas-Site")
        self.assertRegex(rec["commit"], r"^[0-9a-f]{40}$")
        self.assertEqual(rec["path"], "updates/update_schedule.py")

    def test_a_schedule_edited_here_is_caught(self):
        tool = _tool()
        data = Path(tool.SCHEDULE).read_bytes().replace(b"CHECK_HOUR = 8", b"CHECK_HOUR = 9")
        real_open = open

        def fake_open(path, mode="r", *a, **k):
            if path == tool.SCHEDULE and "b" in mode:
                return io.BytesIO(data)
            return real_open(path, mode, *a, **k)
        tool.open = fake_open           # (the module's own open: nothing on disk changes)
        found = tool.check()
        self.assertTrue(any("Kanzonas-Site" in p for p in found), found)

    def test_a_file_that_isnt_the_schedule_is_refused(self):
        tool = _tool()
        self.assertEqual(tool.usable(Path(tool.SCHEDULE).read_bytes()), [])
        self.assertTrue(tool.usable(b"def f(:\n"))
        self.assertTrue(tool.usable(b"def next_eight(now):\n    pass\n"))


if __name__ == "__main__":
    unittest.main()
