"""The window's tabs, keys and bottom bar (MrWorldAr, #217 and #218; the owner, 15 Dec 2026):
Ctrl+Tab and Ctrl+Shift+Tab go round the tabs, from a text box too; every tab is one width;
the bottom bar hides its least needed parts in a narrow window, so it can be snapped to half a
laptop's screen, and shows them again; the fit commands are at the end of the zoom box's list;
Zoom in answers Ctrl+= and Full screen Ctrl+Shift+L besides F11; a key saved for a fit
command under its old name stays on it.

    QT_QPA_PLATFORM=offscreen python -m unittest tests.test_tabs_and_bottom_bar
"""
import json
import os
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import pymupdf  # noqa: E402
from PySide6.QtCore import Qt  # noqa: E402
from PySide6.QtTest import QTest  # noqa: E402
from PySide6.QtWidgets import QApplication  # noqa: E402

APP = QApplication.instance() or QApplication([])

from kanzonas.main_window import MainWindow  # noqa: E402

NAMES = ("a", "a long file name for the quarterly engineering review of the pumps rev C",
         "short")


def pump(n=3):
    for _ in range(n):
        APP.processEvents()


class Window(unittest.TestCase):
    def setUp(self):
        self.w = MainWindow()
        self.w._close_confirmed = True          # (closing asks nothing)
        self.addCleanup(self.close)
        self.w.resize(1300, 800)
        self.w.show()
        tmp = tempfile.mkdtemp()
        for name in NAMES:
            d = pymupdf.open()
            d.new_page()
            path = os.path.join(tmp, name + ".pdf")
            d.save(path)
            d.close()
            self.w.open_file(path)
        pump()

    def close(self):
        self.w.settings.remove("shortcuts")
        self.w.settings.remove("file_states")
        self.w.close()
        self.w.deleteLater()
        pump()

    def key(self, key, mods):
        QTest.keyClick(self.w.windowHandle(), key, mods)
        pump()

    def test_ctrl_tab_goes_round_the_tabs_from_anywhere(self):
        tabs = self.w.tabs
        self.assertEqual(tabs.currentIndex(), 2)
        self.w.view().setFocus()
        self.key(Qt.Key_Tab, Qt.ControlModifier)
        self.assertEqual(tabs.currentIndex(), 0, "from the last round to the first")
        self.key(Qt.Key_Backtab, Qt.ControlModifier | Qt.ShiftModifier)
        self.assertEqual(tabs.currentIndex(), 2)
        self.w.search.setFocus()                    # (typing in the Find box)
        pump()
        self.key(Qt.Key_Tab, Qt.ControlModifier)
        self.assertEqual(tabs.currentIndex(), 0)

    def test_every_tab_is_one_width(self):
        bar = self.w.tabs.tabBar()
        widths = {bar.tabRect(i).width() for i in range(bar.count())}
        self.assertEqual(len(widths), 1, widths)
        self.assertEqual(bar.elideMode(), Qt.ElideMiddle)
        self.assertIn("quarterly", bar.tabToolTip(1))       # (all of it on hover)

    def test_edit_objects_on_the_classic_tools_bar(self):
        """(The owner, 19 Dec 2026; MrWorldAr, #217.) With the classic toolbars, Edit objects
        is on the Tools bar right after Edit text, as on the ribbon's Home tab."""
        acts = [a for a in self.w.tools_tb.actions() if not a.isSeparator()]
        t = self.w.tool_actions
        i = acts.index(t["edittext"])
        self.assertIs(acts[i + 1], t["editobjects"])

    def test_tab_names_leave_out_pdf(self):
        """(The owner, 18 Dec 2026.) A tab shows the name without ".pdf" (any case), so more
        of it fits; the title bar and the tab's tooltip keep all of it."""
        tabs = self.w.tabs
        for i, name in enumerate(NAMES):
            self.assertEqual(tabs.tabText(i), name)
            self.assertTrue(tabs.tabToolTip(i).endswith(name + ".pdf"))
        self.assertTrue(self.w.windowTitle().startswith(NAMES[2] + ".pdf - "))
        tmp = tempfile.mkdtemp()
        d = pymupdf.open()
        d.new_page()
        path = os.path.join(tmp, "Scan.PDF")
        d.save(path)
        d.close()
        self.w.open_file(path)
        pump()
        self.assertEqual(tabs.tabText(tabs.currentIndex()), "Scan")
        self.w.view().dirty = True
        self.w._update_ui()
        self.assertEqual(tabs.tabText(tabs.currentIndex()), "*Scan")
        self.w.view().dirty = False

    def test_the_tabs_shrink_to_fit_before_the_arrows_show(self):
        """(The owner, 18 Dec 2026.) Few tabs: each the full width. More than fit: all
        narrower alike, filling the room, with no scroll arrows; the arrows only once every
        tab is at the narrowest. A wider window gives them their width back."""
        from PySide6.QtWidgets import QToolButton
        bar = self.w.tabs.tabBar()
        full, narrowest = bar._chars_width(bar.TAB_CHARS), bar._chars_width(bar.MIN_CHARS)

        def state():
            pump()
            widths = {bar.tabRect(i).width() for i in range(bar.count())}
            self.assertEqual(len(widths), 1, widths)
            arrows = any(b.isVisible() for b in bar.findChildren(QToolButton))
            return widths.pop(), arrows

        self.assertEqual(state(), (full, False), "three tabs in a wide window: the full width")
        tmp = tempfile.mkdtemp()
        for i in range(3):
            d = pymupdf.open()
            d.new_page()
            path = os.path.join(tmp, "more %d.pdf" % i)
            d.save(path)
            d.close()
            self.w.open_file(path)
        width, arrows = state()
        self.assertLess(width, full, "six tabs that don't fit at the full width shrink")
        self.assertGreater(width, narrowest)
        self.assertFalse(arrows, "no arrows while the tabs can still shrink")
        self.assertLessEqual(bar.tabRect(bar.count() - 1).right(), bar.width())
        self.assertGreater(width * bar.count(), bar.width() - bar.count(),
                           "the tabs fill the room")
        self.w.resize(700, 800)
        width, arrows = state()
        self.assertEqual(width, narrowest)
        self.assertTrue(arrows, "the arrows once every tab is at the narrowest")
        self.w.resize(1300, 800)
        width, arrows = state()
        self.assertGreater(width, narrowest, "a wider window: wider tabs again")
        self.assertFalse(arrows)
        for _ in range(3):
            self.w.close_tab(0)
        self.assertEqual(state(), (full, False), "back to three: the full width again")

    def test_the_bottom_bar_hides_parts_to_fit_a_narrow_window(self):
        w, sb = self.w, self.w.statusBar()
        self.assertLess(w.minimumSizeHint().width(), 600)
        w.resize(660, 800)                          # (half of a 1366-pixel screen, less)
        pump()
        self.assertEqual(w.width(), 660)
        self.assertTrue(w.nav_group.isVisible() and w.zoom_group.isVisible())
        self.assertFalse(w.pointer_label.isVisible())
        right = max(c.geometry().right() for c in sb._controls())
        self.assertLessEqual(right, sb.width())
        w.resize(1300, 800)
        pump()
        for part in (w.pointer_label, w.zoom_slider, w.view_group, w.reuse_btn, w.scale_label):
            self.assertTrue(part.isVisible())

    def test_the_bottom_bar_after_its_controls_are_gone(self):
        # a closing window's labels can be deleted before its bar is resized or fitted
        # (seen in the Linux build: "Internal C++ object (QLabel) already deleted")
        # An error in a Qt callback is only printed (PySide6 hands it to sys.excepthook),
        # so the test passed while a view's zoom signal hit the deleted slider: collect them.
        import shiboken6
        raised = []
        with mock.patch.object(sys, "excepthook", lambda t, e, tb: raised.append(e)):
            sb = self.w.statusBar()
            shiboken6.delete(self.w.pointer_label)
            shiboken6.delete(self.w.zoom_slider)
            sb.fit()
            self.w.resize(500, 600)
            self.w.view().zoomChanged.emit(2.0)     # (what a resize sends when fitting)
            pump()
        self.assertTrue(all(shiboken6.isValid(c) for c in sb.squeeze))
        self.assertEqual(raised, [])

    def test_the_fit_commands_in_the_zoom_boxs_list(self):
        box = self.w.zoom_box
        items = [box.itemText(i) for i in range(box.count())]
        self.assertEqual(items[-4:], ["Fit to width", "Fit to content", "Fit to page",
                                      "Fit to page and markups"])
        v = self.w.view()
        box.setCurrentIndex(box.count() - 2)
        self.w._zoom_from_box()
        self.assertEqual(v.fit_mode, "page")
        box.setCurrentIndex(box.count() - 4)
        self.w._zoom_from_box()
        self.assertEqual(v.fit_mode, "width")

    def test_second_keys(self):
        w = self.w
        self.assertEqual([k.toString() for k in w.a_zoom_in.shortcuts()], ["Ctrl++", "Ctrl+="])
        self.assertEqual([k.toString() for k in w.a_full_screen.shortcuts()],
                         ["F11", "Ctrl+Shift+L"])
        self.assertEqual(w.a_cad_mouse.shortcut().toString(), "F2")
        # a key given to another command: the second key isn't put on two
        w.settings.setValue("shortcuts", json.dumps({"Rulers": "Ctrl+="}))
        w._apply_saved_shortcuts()
        self.assertEqual([k.toString() for k in w.a_zoom_in.shortcuts()], ["Ctrl++"])

    def test_a_key_saved_under_a_fit_commands_old_name_stays(self):
        w = self.w
        w.settings.setValue("shortcuts", json.dumps({"Fit width": "Ctrl+Alt+W",
                                                     "Fit content": "Ctrl+Alt+C"}))
        w._apply_saved_shortcuts()
        self.assertEqual(w.a_fit_width.shortcut().toString(), "Ctrl+Alt+W")
        self.assertEqual(w.a_fit_content.shortcut().toString(), "Ctrl+Alt+C")


if __name__ == "__main__":
    unittest.main()
