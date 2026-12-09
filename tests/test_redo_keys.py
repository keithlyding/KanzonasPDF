"""Redo with Ctrl+Shift+Z as well as Ctrl+Y (the owner, 8 Dec 2026: "can ctrl + shift + z redo
(in addition to ctrl +y)?").

    QT_QPA_PLATFORM=offscreen python -m unittest tests.test_redo_keys
"""
import json
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import pymupdf  # noqa: E402
from PySide6.QtCore import Qt  # noqa: E402
from PySide6.QtGui import QKeySequence  # noqa: E402
from PySide6.QtTest import QTest  # noqa: E402
from PySide6.QtWidgets import QApplication  # noqa: E402

APP = QApplication.instance() or QApplication([])

from kanzonas.main_window import MainWindow  # noqa: E402

CSZ = QKeySequence("Ctrl+Shift+Z")


def pump(n=5):
    for _ in range(n):
        APP.processEvents()


class RedoKeys(unittest.TestCase):
    def setUp(self):
        self.w = w = MainWindow()
        self.saved = w.settings.value("shortcuts")
        self.addCleanup(self.close)
        w.resize(1100, 800)
        w.show()
        pump()

    def close(self):
        if self.saved is None:
            self.w.settings.remove("shortcuts")
        else:
            self.w.settings.setValue("shortcuts", self.saved)
        v = self.w.view()
        if v is not None:
            v.dirty = False
        self.w._close_confirmed = True
        self.w.close()
        pump()

    def save_keys(self, keys):
        self.w.settings.setValue("shortcuts", json.dumps(keys))
        self.w._apply_saved_shortcuts()

    def test_redo_has_both_keys(self):
        keys = self.w.a_redo.shortcuts()
        self.assertEqual(keys[0], QKeySequence(QKeySequence.Redo))
        self.assertIn(CSZ, keys)
        self.assertEqual(self.w.a_undo.shortcuts(), [QKeySequence(QKeySequence.Undo)])

    def test_ctrl_shift_z_redoes(self):
        d = pymupdf.open()
        d.new_page()
        path = os.path.join(tempfile.mkdtemp(), "redo.pdf")
        d.save(path)
        self.w.open_file(path)
        pump()
        v = self.w.view()
        v.modify(lambda: v.doc[0].insert_text((100, 100), "words"), [0])
        pump()
        self.assertIn("words", v.doc[0].get_text())
        QTest.keyClick(self.w, Qt.Key_Z, Qt.ControlModifier)
        pump()
        self.assertNotIn("words", v.doc[0].get_text())
        QTest.keyClick(self.w, Qt.Key_Z, Qt.ControlModifier | Qt.ShiftModifier)
        pump()
        self.assertIn("words", v.doc[0].get_text())

    def test_not_when_another_command_has_it_or_redo_has_its_own_key(self):
        name = next(n for n, a in self.w._shortcut_actions().items() if a is self.w.a_find)
        self.save_keys({name: "Ctrl+Shift+Z"})
        self.assertNotIn(CSZ, self.w.a_redo.shortcuts())
        self.assertEqual(self.w.a_find.shortcut(), CSZ)
        redo = next(n for n, a in self.w._shortcut_actions().items() if a is self.w.a_redo)
        self.save_keys({redo: "Ctrl+Alt+R"})
        self.assertEqual(self.w.a_redo.shortcuts(), [QKeySequence("Ctrl+Alt+R")])
        self.save_keys({})
        self.assertIn(CSZ, self.w.a_redo.shortcuts())


if __name__ == "__main__":
    unittest.main()
