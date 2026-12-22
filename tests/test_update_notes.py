"""What changed since your version: each release's text carries short notes from
RELEASE_NOTES.md (tools/release_notes.py, run by the Windows build), and the update box shows
the notes of every release newer than the running copy, newest first, in its language when
the notes have it. The automatic check follows the shared rule (the first start of the day, and
8 AM while KanzonasPDF is open), an automatic check that finds nothing newer says so quietly in
the status bar, and one that can't reach GitHub says so in a notice with Try again.

    QT_QPA_PLATFORM=offscreen python -m unittest tests.test_update_notes
"""
import os
import re
import sys
import unittest
from unittest import mock
from pathlib import Path

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PySide6.QtWidgets import QApplication, QDialog, QTextBrowser  # noqa: E402

APP = QApplication.instance() or QApplication([])

from kanzonas import __version__, updates  # noqa: E402
from tools import release_notes  # noqa: E402

NOTES = """# Release notes

## 2.1

**New**
- Rockets.

## 2.1 (es)

**Novedades**
- Cohetes.

## 2.0

**Fixed**
- Wheels.
"""


def release(version, body="", draft=False):
    return {"tag_name": "v" + version, "draft": draft, "body": body,
            "html_url": "https://github.com/x/releases/tag/v" + version}


class Notes(unittest.TestCase):
    def test_every_version_has_notes_in_english_and_spanish(self):
        with open(os.path.join(ROOT, "RELEASE_NOTES.md"), encoding="utf-8") as f:
            found = release_notes.sections(f.read())
        self.assertTrue(found.get((__version__, "en")), "RELEASE_NOTES.md: ## " + __version__)
        self.assertTrue(found.get((__version__, "es")), "RELEASE_NOTES.md: ## %s (es)"
                        % __version__)

    def test_the_block_a_release_carries(self):
        block = release_notes.block(NOTES, "2.1")
        self.assertIn("<!-- kanzonas-notes -->\n**New**\n- Rockets.\n<!-- /kanzonas-notes -->",
                      block)
        self.assertIn("<!-- kanzonas-notes lang=es -->", block)
        self.assertIsNone(release_notes.block(NOTES, "3.0"))
        # the translations folded under their names; the marks outside the folds' tags
        self.assertIn("<details><summary>Español</summary>\n\n<!-- kanzonas-notes lang=es "
                      "-->\n**Novedades**\n- Cohetes.\n<!-- /kanzonas-notes -->\n\n</details>",
                      block)
        self.assertNotIn("<details>", block.split("<!-- /kanzonas-notes -->")[0])
        self.assertEqual(updates.release_notes({"body": block}, "es"), "**Novedades**\n- Cohetes.")
        self.assertEqual(updates.release_notes({"body": block}), "**New**\n- Rockets.")
        # the website's "What's new" (Kanzonas-Site pdf/download.js) takes the first marked
        # part: the English
        site = re.search(r"<!--\s*([a-z]+-)?notes(?:\s[^>]*)?-->([\s\S]*?)<!--\s*\/\s*"
                         r"([a-z]+-)?notes\s*-->", block)
        self.assertEqual(site.group(2).strip(), "**New**\n- Rockets.")
        self.assertNotIn("Cohetes", release_notes.block(NOTES, "2.0"))

    def test_notes_since_your_version(self):
        rels = [release("2.0", release_notes.block(NOTES, "2.0")),
                release("2.1", release_notes.block(NOTES, "2.1")),
                release("2.2", draft=True),
                release("1.9", "old"),
                release("2.0.1")]                                # before notes existed
        got = updates.notes_since(rels, current="1.9")
        self.assertEqual([v for v, _n, _u in got], ["2.1", "2.0.1", "2.0"])
        self.assertIn("Rockets", got[0][1])
        self.assertIsNone(got[1][1])
        self.assertIn("Wheels", got[2][1])
        es = updates.notes_since(rels, current="1.9", lang="es")
        self.assertIn("Cohetes", es[0][1])
        self.assertIn("Wheels", es[2][1])                        # no Spanish: English
        self.assertEqual(updates.notes_since(rels, current="2.1"), [])


class SkippedVersions(unittest.TestCase):
    """A version never published (1.13.1 on 12 Nov 2026: its Mac build found no machine, and
    1.13.2 was merged before it) has its notes carried in the next release (owner, 12 Nov:
    carry them automatically)."""
    TEXT = NOTES.replace("## 2.0\n", "## 2.0.2\n\n**Fixed**\n- Brakes.\n\n## 2.0.2 (es)\n\n"
                         "**Correcciones**\n- Frenos.\n\n## 2.0.1\n\n**Fixed**\n- Horn.\n\n"
                         "## 2.0\n")

    def test_which_versions_were_skipped(self):
        self.assertEqual(release_notes.skipped(self.TEXT, "2.1", ["v2.0", "v1.9"]),
                         ["2.0.1", "2.0.2"])
        self.assertEqual(release_notes.skipped(self.TEXT, "2.1", ["v2.0.2", "v2.0"]), [])
        self.assertEqual(release_notes.skipped(self.TEXT, "2.0.2", ["v2.0"]), ["2.0.1"])
        # nothing known published (gh failed): nothing taken as skipped
        self.assertEqual(release_notes.skipped(self.TEXT, "2.1", []), [])
        self.assertEqual(release_notes.skipped(self.TEXT, "2.1", ["", "junk"]), [])

    def test_the_release_carries_them_and_old_copies_ignore_them(self):
        body = release_notes.with_skipped(self.TEXT, "2.1", ["v2.0"])
        self.assertIn("Also in this release: 2.0.1", body)
        self.assertIn("<!-- kanzonas-notes v=2.0.2 -->", body)
        self.assertIn("<!-- kanzonas-notes lang=es v=2.0.2 -->", body)
        self.assertTrue(body.startswith(release_notes.block(self.TEXT, "2.1")))
        # its own notes are the first block of each language, as copies before 1.15 read them
        old = re.compile(r"(?: lang=(\w+))? -->")
        own = {}
        at = body.find("<!-- kanzonas-notes")
        while at >= 0:
            m = old.match(body, at + len("<!-- kanzonas-notes"))
            if m:
                own.setdefault(m.group(1) or "en", body[m.end():body.find("<!--", m.end())])
            at = body.find("<!-- kanzonas-notes", at + 1)
        self.assertIn("Rockets", own["en"])
        self.assertIn("Cohetes", own["es"])
        self.assertNotIn("Brakes", "".join(own.values()))
        self.assertEqual(updates.release_notes({"body": body}), updates.release_notes(
            {"body": release_notes.block(self.TEXT, "2.1")}))

    def test_the_update_box_lists_each_skipped_version(self):
        body = release_notes.with_skipped(self.TEXT, "2.1", ["v2.0"])
        rels = [release("2.0", release_notes.block(self.TEXT, "2.0")), release("2.1", body)]
        got = updates.notes_since(rels, current="1.9")
        self.assertEqual([v for v, _n, _u in got], ["2.1", "2.0.2", "2.0.1", "2.0"])
        self.assertIn("Rockets", got[0][1])
        self.assertIn("Brakes", got[1][1])
        self.assertNotIn("Rockets", got[1][1])
        self.assertIn("Horn", got[2][1])
        self.assertEqual(got[1][2], rels[1]["html_url"])     # (its page: the release with it)
        es = updates.notes_since(rels, current="1.9", lang="es")
        self.assertIn("Frenos", es[1][1])
        self.assertIn("Horn", es[2][1])                      # (no Spanish: English)
        # someone on 2.0.1 sees 2.0.2 and 2.1, not 2.0.1 again
        self.assertEqual([v for v, _n, _u in updates.notes_since(rels, current="2.0.1")],
                         ["2.1", "2.0.2"])
        # a carried version that was published after all is listed once, with its own notes
        rels.append(release("2.0.2", "<!-- kanzonas-notes -->\nOwn brakes\n<!-- /kanzonas-notes -->"))
        got = updates.notes_since(rels, current="1.9")
        self.assertEqual([v for v, _n, _u in got].count("2.0.2"), 1)
        self.assertIn("Own brakes", [n for v, n, _u in got if v == "2.0.2"][0])

    def test_the_tool_reads_the_published_list(self):
        import tempfile
        d = tempfile.mkdtemp()
        lst = os.path.join(d, "published.txt")
        with open(lst, "w") as f:
            f.write("v1.13\nv1.12.2\n")
        out = os.path.join(d, "out")
        with mock.patch.dict(os.environ, {"GITHUB_OUTPUT": out}):
            self.assertEqual(release_notes.main(["x", "1.13.2", "--published", lst,
                                                 "--github-output"]), 0)
        got = Path(out).read_text(encoding="utf-8")
        self.assertIn("<!-- kanzonas-notes v=1.13.1 -->", got)    # (the real skipped one)
        with mock.patch.dict(os.environ, {"GITHUB_OUTPUT": out + "2"}):
            release_notes.main(["x", "1.13.2", "--published", os.path.join(d, "none"),
                                "--github-output"])
        self.assertNotIn("v=1.13.1", Path(out + "2").read_text(encoding="utf-8"))


class OddAnswers(unittest.TestCase):
    """A release's text and GitHub's answer are anyone's: odd ones must not hang or fail."""

    def test_long_runs_of_spaces_are_quick(self):
        import time
        body = "<!-- kanzonas-notes -->" + " " * 300000 + "x" + " " * 300000
        t = time.monotonic()
        self.assertEqual(updates.release_notes({"body": body}), "x")
        self.assertLess(time.monotonic() - t, 0.5)
        two = "<!-- kanzonas-notes -->A<!-- kanzonas-notes lang=es -->B"
        self.assertEqual(updates.release_notes({"body": two}, "es"), "B")
        self.assertEqual(updates.release_notes({"body": two}), "A")

    def test_assets_that_are_not_entries(self):
        self.assertIsNone(updates.asset_url({"assets": [1, "x", None, []]}))
        self.assertIsNone(updates.asset_digest({"assets": [1, "x", None, []]}))

    def test_the_first_start_of_the_day_checks(self):
        from datetime import datetime
        saved = {"update_check": "true"}
        settings = mock.Mock()
        settings.value.side_effect = lambda k, d=None: saved.get(k, d)
        settings.setValue.side_effect = saved.__setitem__
        checker = updates.UpdateChecker(settings)
        morning = datetime(2026, 12, 10, 9, 0).timestamp()
        self.assertTrue(checker.start_check_due(morning))
        self.assertEqual(saved["update_day"], "2026-12-10")
        self.assertFalse(checker.start_check_due(morning + 4 * 3600))      # (again that day)
        self.assertTrue(checker.start_check_due(morning + 24 * 3600))      # (the next day)
        saved["update_day"] = "2026-12-12"                                 # (clock set back)
        self.assertTrue(checker.start_check_due(morning))
        saved["update_check"] = "false"                                    # (turned off)
        self.assertFalse(checker.start_check_due(morning + 48 * 3600))
        self.assertEqual(saved["update_day"], "2026-12-12")

    def test_one_download_at_a_time_and_none_left_when_abandoned(self):
        import tempfile
        from PySide6.QtCore import QObject
        app_dir = tempfile.mkdtemp()
        holder = QObject()
        dl = updates.PortableUpdater("https://127.0.0.1:9/z.zip", app_dir, holder,
                                     expected_sha256="c" * 64)
        with mock.patch.object(dl.net, "get", return_value=mock.MagicMock()):
            dl.start()
        self.assertTrue(updates.downloading())
        self.assertTrue(os.listdir(app_dir))
        holder.deleteLater()
        QApplication.sendPostedEvents(None, 0)
        from PySide6.QtCore import QEvent
        QApplication.sendPostedEvents(None, QEvent.DeferredDelete)
        self.assertFalse(updates.downloading())
        self.assertEqual(os.listdir(app_dir), [])


class UpdateBox(unittest.TestCase):
    def window(self):
        from kanzonas.main_window import MainWindow
        w = MainWindow()
        self.addCleanup(lambda: (setattr(w, "_close_confirmed", True), w.close()))
        return w

    def test_the_box_lists_what_changed_since_your_version(self):
        w = self.window()
        w._updater()
        w._upd.releases = [release("98.0", release_notes.block(NOTES, "2.0")),
                           release("99.0", release_notes.block(NOTES, "2.1"))]
        w._upd.release = w._upd.releases[1]
        shown = []

        def look(dlg):
            shown.append(dlg.findChild(QTextBrowser).toPlainText())
            return 0
        with mock.patch.object(QDialog, "exec", look):
            w._update_box("99.0", "https://github.com/x")
        self.assertIn("99.0", shown[0])
        self.assertIn("Rockets", shown[0])
        self.assertIn("Wheels", shown[0])
        self.assertLess(shown[0].index("99.0"), shown[0].index("98.0"))     # newest first

    def test_checked_while_open_and_said_quietly(self):
        w = self.window()
        with mock.patch.object(updates.UpdateChecker, "start_check_due", return_value=True), \
                mock.patch.object(updates.UpdateChecker, "check") as check:
            w.start_update_check()
        check.assert_called_once_with(manual=False)
        self.assertTrue(w._update_timer.isSingleShot())
        self.assertTrue(w._update_timer.isActive())
        self.assertLessEqual(w._update_timer.interval(), 3600 * 1000)
        w._upd.checked.emit("You have the latest version (1.5).")
        self.assertIn("latest version", w.statusBar().currentMessage())

    def test_not_the_first_start_today_no_check(self):
        w = self.window()
        with mock.patch.object(updates.UpdateChecker, "start_check_due", return_value=False), \
                mock.patch.object(updates.UpdateChecker, "check") as check:
            w.start_update_check()
        self.assertFalse(check.called)
        self.assertTrue(w._update_timer.isActive())

    def test_at_eight_and_not_before(self):
        import time
        w = self.window()
        with mock.patch.object(updates.UpdateChecker, "start_check_due", return_value=False):
            w.start_update_check()
        target = w._update_target
        with mock.patch.object(updates.UpdateChecker, "check") as check, \
                mock.patch.object(updates.UpdateChecker, "enabled", return_value=True), \
                mock.patch.object(time, "time", return_value=target - 60):
            w._update_timer_fired()             # (looked at the clock early: nothing)
        self.assertFalse(check.called)
        self.assertEqual(w._update_target, target)
        with mock.patch.object(updates.UpdateChecker, "check") as check, \
                mock.patch.object(updates.UpdateChecker, "enabled", return_value=True), \
                mock.patch.object(time, "time", return_value=target + 1):
            w._update_timer_fired()
        check.assert_called_once_with(manual=False)
        self.assertGreater(w._update_target, target + 23 * 3600)          # (tomorrow's 8 AM)
        with mock.patch.object(updates.UpdateChecker, "check") as check, \
                mock.patch.object(updates.UpdateChecker, "enabled", return_value=False), \
                mock.patch.object(time, "time", return_value=w._update_target + 1):
            w._update_timer_fired()             # (the automatic check turned off)
        self.assertFalse(check.called)

    def test_a_check_that_fails_says_so_with_try_again(self):
        from PySide6.QtWidgets import QLabel, QPushButton
        w = self.window()
        w._updater().failed.emit("Couldn't check for updates: no connection to GitHub.")
        bar = w._update_problem
        self.assertIsNotNone(bar)
        self.assertIn("no connection", bar.findChild(QLabel).text())
        again = [b for b in bar.findChildren(QPushButton) if b.text() == "Try again"]
        self.assertEqual(len(again), 1)
        with mock.patch.object(updates.UpdateChecker, "check") as check:
            again[0].click()
        check.assert_called_once_with(manual=False)
        self.assertIsNone(w._update_problem)
        w._upd.failed.emit("Couldn't check for updates: GitHub didn't answer.")
        w._upd.checked.emit("You have the latest version (1.5).")       # (a check that worked)
        self.assertIsNone(w._update_problem)

    def test_failures_in_plain_words(self):
        # a real QNetworkReply (not a mock taking anything): its rawHeader refuses a name
        # of the wrong type, as in the app (GitHub's limit raised a TypeError)
        from PySide6.QtCore import QByteArray
        from PySide6.QtNetwork import QNetworkReply, QNetworkRequest

        class Reply(QNetworkReply):
            def abort(self):
                pass

            def readData(self, size):
                return b""

        cases = ((QNetworkReply.HostNotFoundError, None, b"", "no connection"),
                 (QNetworkReply.OperationCanceledError, None, b"", "didn't answer"),
                 (QNetworkReply.ContentAccessDenied, 403, b"0", "limit"),
                 (QNetworkReply.ContentAccessDenied, 403, b"12", "unexpected"),
                 (QNetworkReply.ContentAccessDenied, 403, None, "unexpected"),
                 (QNetworkReply.UnknownContentError, 429, b"", "limit"),
                 (QNetworkReply.InternalServerError, 502, b"", "unexpected"))
        for error, status, left, words in cases:
            reply = Reply()
            reply.setError(error, "")
            if status is not None:
                reply.setAttribute(QNetworkRequest.HttpStatusCodeAttribute, status)
            if left is not None:
                reply.setRawHeader(QByteArray(b"x-ratelimit-remaining"), QByteArray(left))
            text = updates.failure_text(reply)
            self.assertIn(words, text, (error, status))
            self.assertNotRegex(text, r"\d{3}|Error")


class MacWithoutDiskImage(unittest.TestCase):
    """A release can go out without the Mac disk image when GitHub has no Mac free to build
    it on (the owner, 23 Nov 2026): a Mac neither offers it nor counts it as the newest."""

    DMG = "KanzonasPDF-macos-arm64.dmg"

    def with_dmg(self, version):
        r = release(version)
        r["assets"] = [{"name": self.DMG}, {"name": "KanzonasPDF-x86_64.AppImage"}]
        return r

    def without_dmg(self, version):
        r = release(version)
        r["assets"] = [{"name": "KanzonasPDF-x86_64.AppImage"}]
        return r

    def test_only_up_to_the_newest_with_the_disk_image(self):
        rels = [self.without_dmg("2.2"), self.with_dmg("2.1"), self.without_dmg("2.0.1"),
                self.with_dmg("2.0"), self.with_dmg("2.3"), release("9.0", draft=True)]
        rels[4]["draft"] = True                       # (a draft with one doesn't count)
        kept = [r["tag_name"] for r in updates.up_to_one_with(rels, self.DMG)]
        self.assertEqual(kept, ["v2.1", "v2.0.1", "v2.0"])
        self.assertEqual(updates.newest(updates.up_to_one_with(rels, self.DMG), "2.0")[0], "2.1")
        self.assertEqual(updates.up_to_one_with([self.without_dmg("2.2"), "odd"], self.DMG), [])
        self.assertEqual(updates.up_to_one_with(None, self.DMG), [])

    def answer(self, rels, platform):
        import json
        from PySide6.QtNetwork import QNetworkReply
        reply = mock.Mock()
        reply.error.return_value = QNetworkReply.NoError
        reply.readAll.return_value = json.dumps(rels).encode()
        c = updates.UpdateChecker(mock.Mock(value=lambda *a: "", setValue=lambda *a: None))
        found, said = [], []
        c.found.connect(lambda v, url: found.append(v))
        c.result.connect(said.append)
        with mock.patch.object(updates, "__version__", "2.0"), \
                mock.patch.object(updates.sys, "platform", platform):
            c._done(reply, manual=True)
        return c, found, said

    def test_the_check_on_a_mac(self):
        rels = [self.without_dmg("2.2"), self.with_dmg("2.1"), self.with_dmg("2.0")]
        c, found, _said = self.answer(rels, "darwin")
        self.assertEqual(found, ["2.1"])
        self.assertEqual([r["tag_name"] for r in c.releases], ["v2.1", "v2.0"])
        # Windows and Linux are offered the newest release, Mac file or not
        _c, found, _said = self.answer(rels, "linux")
        self.assertEqual(found, ["2.2"])
        # a Mac with only a newer release without the disk image has the latest it can get
        _c, found, said = self.answer([self.without_dmg("2.2"), self.with_dmg("2.0")], "darwin")
        self.assertEqual(found, [])
        self.assertIn("latest version", said[0])


if __name__ == "__main__":
    unittest.main()
