"""The Scan window lists each printer once, with a dropdown of the ways to reach it (the
owner, 2 Dec 2026: his Dell Color MFP E525w was listed three times, "eSCL (AirScan)", "WSD"
and "WIA"; "a dropdown for each printer found and then a recommended in parentheses next to
the one that's the best"). The way a scan went through is recommended next time; an error
says another way may work; a slow page shows how long it has been going.

    QT_QPA_PLATFORM=offscreen python -m unittest discover -s tests -p test_scan_routes.py -t .
"""
import json
import os
import sys
import time
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PySide6.QtCore import Qt  # noqa: E402
from PySide6.QtWidgets import QApplication  # noqa: E402

APP = QApplication.instance() or QApplication([])

from kanzonas import scan_dialog, scanners  # noqa: E402
from kanzonas.scan_net import Device, ScanError  # noqa: E402
from kanzonas.main_window import MainWindow  # noqa: E402
from tests.test_scanning import FakeScanner, picture, wait_for  # noqa: E402

IP = "192.168.68.138"
ESCL = Device("Dell Color MFP E525w", "escl", "http://%s/eSCL" % IP, IP)
WSD = Device("DELL0DC721", "wsd", "http://%s:80/wsd/scan" % IP, IP)
WIA = Device("Dell Color MFP E525w (0D:C7:21)", "wia", "{6BDD1FC6-810F}\\0001")
CANON = Device("Canon LiDE 300", "wia", "{6BDD1FC6-810F}\\0002")


class Grouping(unittest.TestCase):
    def test_the_three_ways_to_the_dell_are_one_printer(self):
        groups = scanners.printer_groups([WIA, WSD, CANON, ESCL])
        self.assertEqual([[d.protocol for d in g] for g in groups],
                         [["escl", "wsd", "wia"], ["wia"]])
        self.assertEqual(groups[1][0].name, "Canon LiDE 300")
        self.assertEqual(scanners.group_id(groups[0]), "host " + IP)

    def test_a_driver_matching_two_printers_of_one_model_stays_on_its_own(self):
        other = Device("Dell Color MFP E525w", "escl", "http://10.0.0.5/eSCL", "10.0.0.5")
        plain = Device("Dell Color MFP E525w", "wia", "{x}\\0003")
        groups = scanners.printer_groups([ESCL, other, plain])
        self.assertEqual([len(g) for g in groups], [1, 1, 1])
        # (its hardware address still tells which one it is)
        groups = scanners.printer_groups([ESCL, WSD, other, WIA])
        self.assertEqual([[d.protocol for d in g] for g in groups],
                         [["escl", "wsd", "wia"], ["escl"]])

    def test_sane_joins_by_the_ip_address_in_its_name(self):
        sane = Device("Dell E525w", "sane", "escl:http://%s:80" % IP)
        near = Device("Other", "sane", "escl:http://%s1:80" % IP)
        groups = scanners.printer_groups([ESCL, sane, near])
        self.assertEqual([[d.protocol for d in g] for g in groups], [["escl", "sane"], ["sane"]])


class RoutingFake(FakeScanner):
    """A scanner whose capabilities fail through the ways in `broken`."""
    def __init__(self, device, batches, broken):
        super().__init__(device, batches)
        self.broken = broken

    def capabilities(self):
        if self.device.protocol in self.broken:
            raise ScanError("The scanner didn't answer.")
        return super().capabilities()


class Window(unittest.TestCase):
    def setUp(self):
        self.w = MainWindow()
        self.w.show()
        self.addCleanup(lambda: (setattr(self.w, "_close_confirmed", True), self.w.close()))
        s = self.w.settings
        for k in ("scan_device", "scan_into", "scan_ocr", "scan_source", "scan_worked"):
            s.remove(k)
        s.setValue("scan_dpi", "100")
        s.setValue("scan_size", "letter")
        self.opened = []
        self.broken = set()

    def dialog(self, devices):
        def open_scanner(d):
            self.opened.append(d.protocol)
            return RoutingFake(d, [[picture(850, 1100)], [picture(850, 1100)]], self.broken)
        dlg = scan_dialog.ScanDialog(self.w, discover=lambda cancel=None, log=None:
                                     (list(devices), []), open_scanner=open_scanner)
        self.addCleanup(lambda: (dlg._stop(), dlg.deleteLater()))
        wait_for(lambda: "find" not in dlg._busy and "caps" not in dlg._busy and
                 dlg.list.count() > 0)
        return dlg

    def texts(self, box):
        return [box.itemText(i) for i in range(box.count())]

    def test_one_row_per_printer_with_its_ways_and_the_best_recommended(self):
        dlg = self.dialog([ESCL, WSD, WIA, CANON])
        self.assertEqual(dlg.list.count(), 2)
        box = dlg.route_box(0)
        self.assertEqual(self.texts(box), ["Network: AirScan (eSCL) (recommended)",
                                           "Network: Windows (WSD)", "Windows driver (WIA)"])
        self.assertIsNone(dlg.route_box(1))             # (found one way: no dropdown)
        self.assertIn("Windows driver (WIA)", dlg.list.item(1).data(Qt.AccessibleTextRole))
        self.assertEqual(dlg.device().key(), ESCL.key())
        self.assertEqual(self.opened, ["escl"])

    def test_picking_a_way_selects_its_printer_and_asks_through_it(self):
        dlg = self.dialog([CANON, ESCL, WSD, WIA])
        self.assertEqual(dlg.device().key(), CANON.key())
        box = dlg.route_box(1)
        box.setCurrentIndex(box.findData(WSD.key()))
        box.activated.emit(box.currentIndex())
        wait_for(lambda: "caps" not in dlg._busy and dlg.b_scan.isEnabled())
        self.assertEqual(dlg.list.currentRow(), 1)
        self.assertEqual(dlg.device().key(), WSD.key())
        self.assertEqual(self.opened[-1], "wsd")

    def test_the_way_a_scan_went_through_is_recommended_next_time(self):
        dlg = self.dialog([ESCL, WSD, WIA])
        box = dlg.route_box(0)
        box.setCurrentIndex(box.findData(WIA.key()))
        box.activated.emit(box.currentIndex())
        wait_for(lambda: "caps" not in dlg._busy and dlg.b_scan.isEnabled())
        dlg.b_scan.click()
        wait_for(lambda: "scan" not in dlg._busy)
        self.assertEqual(len(dlg.pages), 1)
        self.assertEqual(json.loads(self.w.settings.value("scan_worked")),
                         {"host " + IP: WIA.key()})
        self.w.settings.remove("scan_device")
        again = self.dialog([ESCL, WSD, WIA])
        self.assertEqual(self.texts(again.route_box(0)),
                         ["Network: AirScan (eSCL)", "Network: Windows (WSD)",
                          "Windows driver (WIA) (recommended)"])
        self.assertEqual(again.device().key(), WIA.key())

    def test_an_error_says_another_way_may_work(self):
        self.broken = {"escl"}
        dlg = self.dialog([ESCL, WSD])
        wait_for(lambda: "caps" not in dlg._busy and "didn't answer" in dlg.status.text())
        self.assertIn("Another way to this printer may work", dlg.status.text())
        alone = self.dialog([CANON])
        self.broken.add("wia")
        alone.refresh()
        wait_for(lambda: "find" not in alone._busy)
        self.assertNotIn("Another way", alone.status.text())

    def test_a_slow_page_shows_how_long_it_has_been_going(self):
        dlg = self.dialog([ESCL])
        dlg._busy.add("scan")
        dlg._say("Scanning page 2...")
        dlg._said = ("Scanning page 2...", time.monotonic() - 80)
        dlg._tick()
        self.assertEqual(dlg.status.text(), "Scanning page 2...  1:20")
        dlg._busy.discard("scan")


if __name__ == "__main__":
    unittest.main()
