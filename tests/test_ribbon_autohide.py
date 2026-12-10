"""The collapsed ribbon opens a tab on a click and closes it again by itself (as Office's
auto-hide): when a command is used, the window is clicked elsewhere or Escape is pressed.
Double-click a tab to collapse the ribbon or to keep it open."""

import os
import unittest

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PySide6.QtCore import Qt, QPoint
from PySide6.QtGui import QAction, QKeySequence
from PySide6.QtTest import QTest
from PySide6.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QToolButton

from kanzonas.ribbon import Ribbon

app = QApplication.instance() or QApplication([])


class _Page(QWidget):
    def __init__(self):
        super().__init__()
        self.presses = 0
        self.releases = 0

    def mousePressEvent(self, e):
        self.presses += 1

    def mouseReleaseEvent(self, e):
        self.releases += 1


class RibbonAutoHide(unittest.TestCase):
    def setUp(self):
        self.win = QMainWindow()
        self.used = []
        self.cmd = QAction("Pen", self.win)
        self.cmd.triggered.connect(lambda: self.used.append("pen"))
        self.esc = QAction("Cancel", self.win)
        self.esc.setShortcut(QKeySequence(Qt.Key_Escape))
        self.esc.triggered.connect(lambda: self.used.append("escape"))
        self.win.addAction(self.esc)
        central = QWidget()
        lay = QVBoxLayout(central)
        self.ribbon = Ribbon()
        self.ribbon.add_tab("Home", [("Draw", "small", [self.cmd])])
        self.ribbon.add_tab("View", [("Show", "small", [])])
        self.page = _Page()
        self.page.setMinimumSize(400, 300)
        lay.addWidget(self.ribbon)
        lay.addWidget(self.page, 1)
        self.win.setCentralWidget(central)
        self.win.show()
        self.win.activateWindow()
        app.processEvents()
        self.changed = []
        self.ribbon.collapsedChanged.connect(self.changed.append)

    def tearDown(self):
        self.ribbon.set_collapsed(False)
        self.win.close()
        self.win.deleteLater()
        app.processEvents()

    def click_tab(self, i):
        bar = self.ribbon.tabBar()
        QTest.mouseClick(bar, Qt.LeftButton, pos=bar.tabRect(i).center())
        app.processEvents()

    def double_click_tab(self, i):
        bar = self.ribbon.tabBar()
        QTest.mouseDClick(bar, Qt.LeftButton, pos=bar.tabRect(i).center())
        app.processEvents()

    def collapsed_height(self):
        return self.ribbon.tabBar().sizeHint().height()

    def test_double_click_collapses_and_expands(self):
        self.double_click_tab(0)
        self.assertTrue(self.ribbon._collapsed, "a double-click on a tab collapses the ribbon")
        self.assertEqual(self.ribbon.maximumHeight(), self.collapsed_height())
        self.assertFalse(self.ribbon.is_open())
        self.double_click_tab(0)
        self.assertFalse(self.ribbon._collapsed)
        self.assertEqual(self.changed, [True, False])

    def test_click_opens_and_page_click_closes(self):
        self.ribbon.set_collapsed(True)
        self.click_tab(1)
        self.assertTrue(self.ribbon.is_open())
        self.assertEqual(self.ribbon.currentIndex(), 1)
        self.assertEqual(self.ribbon.maximumHeight(), self.ribbon.expanded_height())
        QTest.mouseClick(self.page, Qt.LeftButton, pos=QPoint(50, 50))
        app.processEvents()
        self.assertFalse(self.ribbon.is_open())
        self.assertTrue(self.ribbon._collapsed, "closing the open tab keeps the ribbon collapsed")
        self.assertEqual(self.ribbon.maximumHeight(), self.collapsed_height())
        self.assertEqual((self.page.presses, self.page.releases), (0, 0),
                         "the click that closes the tab goes no further")
        QTest.mouseClick(self.page, Qt.LeftButton, pos=QPoint(50, 50))
        app.processEvents()
        self.assertEqual((self.page.presses, self.page.releases), (1, 1),
                         "later clicks reach the page")
        self.assertEqual(self.changed, [True], "opening a tab doesn't change the setting")

    def test_escape_closes_without_its_shortcut(self):
        self.ribbon.set_collapsed(True)
        self.click_tab(0)
        self.assertTrue(self.ribbon.is_open())
        QTest.keyClick(self.page, Qt.Key_Escape)
        app.processEvents()
        self.assertFalse(self.ribbon.is_open())
        self.assertEqual(self.used, [], "Escape only closed the tab")
        QTest.keyClick(self.page, Qt.Key_Escape)
        app.processEvents()
        self.assertEqual(self.used, ["escape"], "with the tab closed, Escape works as before")

    def test_command_closes(self):
        self.ribbon.set_collapsed(True)
        self.click_tab(0)
        button = next(b for b in self.ribbon.findChildren(QToolButton)
                      if b.defaultAction() is self.cmd)
        QTest.mouseClick(button, Qt.LeftButton)
        app.processEvents()
        self.assertEqual(self.used, ["pen"])
        self.assertFalse(self.ribbon.is_open())
        self.assertTrue(self.ribbon._collapsed)

    def test_click_on_open_tab_closes_and_other_tab_switches(self):
        self.ribbon.set_collapsed(True)
        self.click_tab(0)
        self.click_tab(1)
        self.assertTrue(self.ribbon.is_open(), "another tab switches, staying open")
        self.assertEqual(self.ribbon.currentIndex(), 1)
        self.click_tab(1)
        self.assertFalse(self.ribbon.is_open(), "a click on the open tab closes it")

    def test_double_click_keeps_it_open(self):
        self.ribbon.set_collapsed(True)
        self.double_click_tab(0)
        self.assertFalse(self.ribbon._collapsed)
        self.assertFalse(self.ribbon.is_open())
        self.assertEqual(self.ribbon.maximumHeight(), self.ribbon.expanded_height())
        self.assertEqual(self.changed, [True, False])
        QTest.mouseClick(self.page, Qt.LeftButton, pos=QPoint(50, 50))
        app.processEvents()
        self.assertEqual(self.page.presses, 1, "an expanded ribbon doesn't take page clicks")

    def test_expand_while_open(self):
        self.ribbon.set_collapsed(True)
        self.click_tab(0)
        self.ribbon.set_collapsed(False)        # Ctrl+F1
        self.assertFalse(self.ribbon.is_open())
        QTest.mouseClick(self.page, Qt.LeftButton, pos=QPoint(50, 50))
        app.processEvents()
        self.assertEqual(self.page.presses, 1)


if __name__ == "__main__":
    unittest.main()
