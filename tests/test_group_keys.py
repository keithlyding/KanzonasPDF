"""Group, Ungroup and Go to page's keys (the owner, 18 Dec 2026, from MrWorldAr's #217): Ctrl+G
groups and Ctrl+Shift+G ungroups, as in PowerPoint, Inkscape and Bluebeam Revu; Go to page
moved to Ctrl+Alt+G. Find next and Find previous are F3 and Shift+F3 on every system (Qt's
own are Ctrl+G and Ctrl+Shift+G on a Mac and on GNOME). No key is on two commands, and a
key a user saved on another command before keeps it there.

    QT_QPA_PLATFORM=offscreen python -m unittest tests.test_group_keys
"""
import json
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PySide6.QtWidgets import QApplication  # noqa: E402

APP = QApplication.instance() or QApplication([])

from kanzonas.main_window import MainWindow  # noqa: E402


def pump(n=3):
    for _ in range(n):
        APP.processEvents()


class Keys(unittest.TestCase):
    def setUp(self):
        self.w = MainWindow()
        self.w._close_confirmed = True
        self.addCleanup(self.close)
        self.w.settings.remove("shortcuts")
        self.w._apply_saved_shortcuts()
        pump()

    def close(self):
        self.w.settings.remove("shortcuts")
        self.w.close()
        self.w.deleteLater()
        pump()

    def key(self, action):
        return action.shortcut().toString()

    def test_the_keys(self):
        w = self.w
        self.assertEqual(self.key(w.a_group), "Ctrl+G")
        self.assertEqual(self.key(w.a_ungroup), "Ctrl+Shift+G")
        self.assertEqual(self.key(w.a_goto_page), "Ctrl+Alt+G")
        self.assertEqual(self.key(w.a_find_next), "F3")
        self.assertEqual(self.key(w.a_find_prev), "Shift+F3")
        shown = lambda keys: keys      # noqa: E731  (the tooltips write a Mac's keys as ⌘G)
        if sys.platform == "darwin":
            from kanzonas.macos import mac_keys as shown
        self.assertIn(shown("(Ctrl+G)"), w.a_group.toolTip())
        self.assertIn(shown("(Ctrl+Shift+G)"), w.a_ungroup.toolTip())

    def test_no_key_on_two_commands(self):
        seen = {}
        for name, a in self.w._shortcut_actions().items():
            for seq in a.shortcuts():
                k = seq.toString()
                if k:
                    self.assertNotIn(k, seen, "%s: %s and %s" % (k, seen.get(k), name))
                    seen[k] = name

    def test_a_key_a_user_saved_stays_theirs(self):
        """Group on Ctrl+Shift+G saved before 1.23.1 (it was its default then, so only a user
        who also changed it saved it; here as if they had): it stays on Group, and Ungroup's
        new default is left off rather than put on two commands."""
        w = self.w
        w.settings.setValue("shortcuts", json.dumps({"Group": "Ctrl+Shift+G"}))
        w._apply_saved_shortcuts()
        self.assertEqual(self.key(w.a_group), "Ctrl+Shift+G")
        self.assertEqual(self.key(w.a_ungroup), "")
        self.assertEqual(self.key(w.a_goto_page), "Ctrl+Alt+G")


if __name__ == "__main__":
    unittest.main()
