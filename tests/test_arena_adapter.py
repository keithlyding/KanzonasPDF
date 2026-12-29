"""tools/arena_adapter.py, KanzonasPDF's adapter for PDF Editor Arena: each kind of task it
takes is done through the app's own steps and saved, and a kind it doesn't know gives 3
(the arena's N/A), so the arena keeps working as it adds tasks.

    QT_QPA_PLATFORM=offscreen python -m unittest discover -s tests -p "test_arena_adapter.py" -t .
"""
import json
import os
import tempfile
import unittest

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import pymupdf  # noqa: E402

from tools import arena_adapter  # noqa: E402

SECRET = "ZOBEKALIT"


class ArenaAdapter(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.src = os.path.join(self.tmp.name, "in.pdf")
        d = pymupdf.open()
        p = d.new_page(width=595, height=842)
        p.insert_text((60, 100), "Kept line one", fontsize=12)
        p.insert_text((60, 200), "%s in a line" % SECRET, fontsize=12)
        p.insert_text((60, 300), "Kept line two", fontsize=12)
        d.set_metadata({"title": "About %s" % SECRET})
        d.save(self.src)
        d.close()

    def tearDown(self):
        self.tmp.cleanup()

    def run_task(self, action, params=None):
        out = os.path.join(self.tmp.name, "out-%s.pdf" % action)
        task = os.path.join(self.tmp.name, "%s.json" % action)
        with open(task, "w") as f:
            json.dump({"id": "T", "action": action, "input": self.src, "output": out,
                       "params": params or {}}, f)
        return arena_adapter.main(task), out

    def text(self, path):
        with pymupdf.open(path) as d:
            return d[0].get_text(), d.metadata.get("title", "")

    def test_open_and_save(self):
        code, out = self.run_task("open_save")
        self.assertEqual(code, 0)
        self.assertIn(SECRET, self.text(out)[0])

    def test_redact_text_takes_the_word_out_everywhere(self):
        code, out = self.run_task("redact_text", {"text": SECRET})
        self.assertEqual(code, 0)
        text, title = self.text(out)
        self.assertNotIn(SECRET, text)
        self.assertNotIn(SECRET, title)
        self.assertIn("Kept line one", text)
        self.assertIn("Kept line two", text)
        with open(out, "rb") as f:
            self.assertNotIn(SECRET.encode(), f.read())

    def test_redact_area_reads_the_box_from_the_bottom_left(self):
        # (the arena's box is in PDF points from the page's bottom left: the line at 200
        # from the top is 642 from the bottom)
        code, out = self.run_task("redact_area", {"page": 0, "rect": [50, 636, 300, 656]})
        self.assertEqual(code, 0)
        text = self.text(out)[0]
        self.assertNotIn(SECRET, text)
        self.assertIn("Kept line one", text)
        self.assertIn("Kept line two", text)

    def test_a_task_it_does_not_know_is_not_applicable(self):
        code, out = self.run_task("fill_form")
        self.assertEqual(code, arena_adapter.NOT_SUPPORTED)
        self.assertFalse(os.path.exists(out))


if __name__ == "__main__":
    unittest.main()
