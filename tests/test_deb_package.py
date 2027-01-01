"""The Linux .deb package: packaging/linux/make_deb.py (the package's files, its menu entry
and metadata, the Depends line), and KanzonasPDF installed from it: recognized, its menu
entry's name for Wayland, Preferences' "Open PDFs with KanzonasPDF", Update now (download,
check, apt-get through pkexec once KanzonasPDF has closed, then start again) and what's said
when the install didn't take; and the build workflow that makes, tests and publishes it.

    python -m unittest discover -s tests -p "test_deb_package.py" -t .
"""
import hashlib
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PySide6.QtCore import QEventLoop, QObject, QSettings, QTimer, QUrl, Signal  # noqa: E402
from PySide6.QtWidgets import QApplication, QMessageBox  # noqa: E402

APP = QApplication.instance() or QApplication([])

from kanzonas import linux_desktop, updates  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LINUX_DIR = os.path.join(ROOT, "packaging", "linux")
WORKFLOW = os.path.join(ROOT, ".github", "workflows", "build-windows.yml")
LINUX = sys.platform.startswith("linux")
DPKG = LINUX and shutil.which("dpkg-deb") is not None and shutil.which("dpkg") is not None
# a pretend Debian package: an ar archive whose first member is debian-binary
DEB_BYTES = b"!<arch>\ndebian-binary   0           0     0     100644  4         `\n2.0\n" \
    + b"rest of the package " * 500

try:
    import yaml
except ImportError:             # (PyMuPDF brings PyYAML; without it the workflow isn't read)
    yaml = None


def make_appdir(tmp):
    """A small AppDir as make_appimage.py makes it (an ELF program, licenses)."""
    dist = os.path.join(tmp, "KanzonasPDF")
    os.makedirs(os.path.join(dist, "_internal"))
    shutil.copy2(shutil.which("true"), os.path.join(dist, "KanzonasPDF"))
    for n in ("LICENSE.txt", "NOTICE.txt"):
        with open(os.path.join(dist, n), "w") as f:
            f.write(n)
    appdir = os.path.join(tmp, "AppDir")
    r = subprocess.run([sys.executable, os.path.join(LINUX_DIR, "make_appimage.py"), dist,
                        appdir, "--version", "9.9"], capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr
    return appdir


@unittest.skipUnless(DPKG, "dpkg-deb (a Debian or Ubuntu machine)")
class Package(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp()
        appdir = make_appdir(cls.tmp)
        cls.deb = os.path.join(cls.tmp, "kanzonaspdf_9.9_amd64.deb")
        r = subprocess.run([sys.executable, os.path.join(LINUX_DIR, "make_deb.py"), appdir,
                            "--version", "9.9", "--output", cls.deb],
                           capture_output=True, text=True)
        assert r.returncode == 0, r.stdout + r.stderr
        cls.x = os.path.join(cls.tmp, "x")
        subprocess.run(["dpkg-deb", "-x", cls.deb, cls.x], check=True)

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp, True)

    def field(self, name):
        return subprocess.run(["dpkg-deb", "--field", self.deb, name], capture_output=True,
                              text=True, check=True).stdout.strip()

    def read(self, rel):
        with open(os.path.join(self.x, rel), encoding="utf-8") as f:
            return f.read()

    def test_control(self):
        self.assertEqual(self.field("Package"), "kanzonaspdf")
        self.assertEqual(self.field("Version"), "9.9")
        self.assertEqual(self.field("Architecture"), "amd64")
        # (the program, /bin/true here, needs the C library: at least the version it uses)
        self.assertRegex(self.field("Depends"), r"\blibc6 \(>= 2\.\d+\)")
        self.assertTrue(self.field("Maintainer").endswith(">"))
        self.assertGreater(int(self.field("Installed-Size")), 0)
        for line in self.field("Description").splitlines():
            self.assertLessEqual(len(line), 80, line)

    def test_files_where_a_package_puts_them(self):
        self.assertTrue(updates.is_deb_file(self.deb))
        for rel in ("usr/lib/kanzonaspdf/KanzonasPDF", "usr/bin/kanzonaspdf",
                    "usr/share/applications/io.github.keithlyding.kanzonaspdf.desktop",
                    "usr/share/icons/hicolor/256x256/apps/kanzonaspdf.png",
                    "usr/share/metainfo/io.github.keithlyding.kanzonaspdf.metainfo.xml",
                    "usr/share/doc/kanzonaspdf/copyright",
                    "usr/share/doc/kanzonaspdf/LICENSE.txt"):
            self.assertTrue(os.path.exists(os.path.join(self.x, rel)), rel)
        self.assertTrue(os.access(os.path.join(self.x, "usr/bin/kanzonaspdf"), os.X_OK))
        self.assertIn("exec /usr/lib/kanzonaspdf/KanzonasPDF \"$@\"",
                      self.read("usr/bin/kanzonaspdf"))
        self.assertIn("unset QT_PLUGIN_PATH", self.read("usr/bin/kanzonaspdf"))
        # the paths the app looks for when it was installed this way
        self.assertEqual(linux_desktop.DEB_DIR, "/usr/lib/kanzonaspdf")
        self.assertEqual(updates.DEB_LAUNCHER, "/usr/bin/kanzonaspdf")
        self.assertEqual(updates.deb_name("9.9"), os.path.basename(self.deb))

    def test_menu_entry_and_metadata(self):
        entry = self.read("usr/share/applications/io.github.keithlyding.kanzonaspdf.desktop")
        self.assertIn("\nExec=kanzonaspdf %F\n", entry)
        self.assertIn("\nTryExec=kanzonaspdf\n", entry)
        self.assertIn("\nMimeType=application/pdf;\n", entry)
        self.assertIn("\nIcon=kanzonaspdf\n", entry)
        meta = self.read("usr/share/metainfo/io.github.keithlyding.kanzonaspdf.metainfo.xml")
        self.assertIn('<launchable type="desktop-id">%s</launchable>'
                      % linux_desktop.DEB_DESKTOP_ID, meta)
        self.assertIn("<binary>kanzonaspdf</binary>", meta)
        if shutil.which("desktop-file-validate"):
            r = subprocess.run(["desktop-file-validate", os.path.join(
                self.x, "usr/share/applications/io.github.keithlyding.kanzonaspdf.desktop")],
                capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stdout)

    def test_not_an_appdir_no_package(self):
        r = subprocess.run([sys.executable, os.path.join(LINUX_DIR, "make_deb.py"), self.tmp,
                            "--version", "9.9", "--output", os.path.join(self.tmp, "no.deb")],
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 1)
        self.assertIn("isn't an AppDir", r.stderr)


class Installed(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.listed = os.path.join(self.tmp, "kanzonaspdf.list")
        with open(self.listed, "w") as f:
            f.write("/usr/lib/kanzonaspdf\n")

    @unittest.skipUnless(LINUX, "Linux")
    def test_recognized_only_when_installed_there_and_listed_by_dpkg(self):
        env = {k: v for k, v in os.environ.items() if k != "APPIMAGE"}
        with mock.patch.dict(os.environ, env, clear=True):
            self.assertTrue(linux_desktop.installed_package(
                "/usr/lib/kanzonaspdf/KanzonasPDF", self.listed))
            self.assertFalse(linux_desktop.installed_package(
                "/usr/lib/kanzonaspdf/KanzonasPDF", os.path.join(self.tmp, "none.list")))
            self.assertFalse(linux_desktop.installed_package(
                "/opt/other/KanzonasPDF", self.listed))
            self.assertFalse(linux_desktop.installed_package())     # (run from source)
            self.assertEqual(linux_desktop.desktop_file_name(), "kanzonaspdf")
        with mock.patch.dict(os.environ, {"APPIMAGE": "/x/KanzonasPDF-x86_64.AppImage"}):
            self.assertFalse(linux_desktop.installed_package(
                "/usr/lib/kanzonaspdf/KanzonasPDF", self.listed))
        with mock.patch.object(linux_desktop, "installed_package", lambda: True):
            self.assertEqual(linux_desktop.desktop_file_name(),
                             "io.github.keithlyding.kanzonaspdf")

    def test_not_linux_never_the_package(self):
        with mock.patch.object(linux_desktop, "available", lambda: False):
            self.assertFalse(linux_desktop.installed_package(
                "/usr/lib/kanzonaspdf/KanzonasPDF", self.listed))

    def test_update_now_needs_pkexec_and_apt_get(self):
        with mock.patch.object(sys, "platform", "linux"), \
                mock.patch.object(linux_desktop, "installed_package", lambda: True), \
                mock.patch.object(updates.os.path, "isfile", lambda p: p == updates.APT_GET):
            with mock.patch.object(updates.shutil, "which", lambda n: "/usr/bin/" + n):
                self.assertTrue(updates.can_update_deb())
            with mock.patch.object(updates.shutil, "which", lambda n: None):
                self.assertFalse(updates.can_update_deb())
        with mock.patch.object(linux_desktop, "installed_package", lambda: False):
            self.assertFalse(updates.can_update_deb())

    def test_a_debian_package_is_recognized(self):
        path = os.path.join(self.tmp, "x.deb")
        with open(path, "wb") as f:
            f.write(DEB_BYTES)
        self.assertTrue(updates.is_deb_file(path))
        with open(path, "wb") as f:
            f.write(b"!<arch>\nsomething else ")
        self.assertFalse(updates.is_deb_file(path))
        self.assertFalse(updates.is_deb_file(os.path.join(self.tmp, "none")))

    @unittest.skipUnless(LINUX, "Linux (a shell, kill -0)")
    def test_the_install_waits_asks_pkexec_and_starts_kanzonaspdf_again(self):
        bin_dir = os.path.join(self.tmp, "bin")
        os.makedirs(bin_dir)
        said = os.path.join(self.tmp, "said")
        with open(os.path.join(bin_dir, "pkexec"), "w") as f:
            f.write('#!/bin/sh\necho "$@" > "%s"\necho installed\n' % said)
        started = os.path.join(self.tmp, "started")
        launcher = os.path.join(self.tmp, "kanzonaspdf")
        with open(launcher, "w") as f:
            f.write('#!/bin/sh\necho yes > "%s"\n' % started)
        for p in (launcher, os.path.join(bin_dir, "pkexec")):
            os.chmod(p, 0o755)
        deb = os.path.join(self.tmp, "kzsetup1", updates.deb_name("9.9"))
        os.makedirs(os.path.dirname(deb))
        ended = subprocess.Popen(["true"])
        ended.wait()                    # (a process that has ended: nothing to wait for)
        cmd = updates.deb_install_command(deb, ended.pid, launcher)
        env = dict(os.environ, PATH=bin_dir + os.pathsep + os.environ.get("PATH", ""))
        subprocess.run(cmd, env=env, timeout=60, check=True)
        with open(said) as f:
            self.assertEqual(f.read().split(), [updates.APT_GET, "install", "-y", deb])
        with open(updates.setup_log(deb)) as f:
            self.assertIn("installed", f.read())
        with open(started) as f:
            self.assertEqual(f.read().strip(), "yes")

    def test_the_outcome_is_told_and_a_finished_update_tidied(self):
        s = QSettings(os.path.join(self.tmp, "s.ini"), QSettings.IniFormat)
        deb = os.path.join(self.tmp, "kzsetupA", updates.deb_name("99.0"))
        os.makedirs(os.path.dirname(deb))
        open(deb, "wb").close()
        updates.remember_update(s, "99.0", deb)
        out = updates.update_outcome(s, running="1.0")
        self.assertFalse(out["ok"])
        self.assertEqual(out["setup"], deb)
        self.assertTrue(os.path.exists(deb))            # (kept: to install it by hand)
        updates.remember_update(s, "99.0", deb)
        self.assertTrue(updates.update_outcome(s, running="99.0")["ok"])
        self.assertFalse(os.path.exists(os.path.dirname(deb)))


class Download(unittest.TestCase):
    def fetch(self, data, digest):
        src = os.path.join(tempfile.mkdtemp(), "download")
        self.addCleanup(shutil.rmtree, os.path.dirname(src), True)
        with open(src, "wb") as f:
            f.write(data)
        holder = QObject()
        self.addCleanup(lambda: (holder.deleteLater(), APP.processEvents()))
        dl = updates.DebUpdater(QUrl.fromLocalFile(src).toString(), "9.9", holder,
                                expected_sha256=digest)
        out = {}
        loop = QEventLoop()
        dl.ready.connect(lambda p: (out.setdefault("ready", p), loop.quit()))
        dl.failed.connect(lambda m: (out.setdefault("failed", m), loop.quit()))
        QTimer.singleShot(10000, loop.quit)
        dl.start()
        if not out:
            loop.exec()
        return out

    def test_a_checked_package_is_kept_for_installing(self):
        out = self.fetch(DEB_BYTES, hashlib.sha256(DEB_BYTES).hexdigest())
        path = out.get("ready")
        self.assertTrue(path, out)
        self.addCleanup(shutil.rmtree, os.path.dirname(path), True)
        self.assertEqual(os.path.basename(path), updates.deb_name("9.9"))
        self.assertTrue(os.path.basename(os.path.dirname(path)).startswith("kzsetup"))
        with open(path, "rb") as f:
            self.assertEqual(f.read(), DEB_BYTES)

    def test_a_wrong_or_other_download_is_refused(self):
        out = self.fetch(DEB_BYTES, "0" * 64)
        self.assertIn("failed", out)
        data = b"not a package " * 100
        out = self.fetch(data, hashlib.sha256(data).hexdigest())
        self.assertIn(".deb", out.get("failed", ""))


def release(version="9.9", data=DEB_BYTES):
    name = updates.deb_name(version)
    return {"tag_name": "v" + version, "html_url": "https://github.com/x/releases/tag/v" + version,
            "assets": [{"name": name, "browser_download_url":
                        "https://github.com/x/releases/download/v%s/%s" % (version, name),
                        "digest": "sha256:" + hashlib.sha256(data).hexdigest()}]}


class FakeDownload:
    made = []

    def __init__(self, url, version, parent=None, expected_sha256=None):
        FakeDownload.args = (url, version, expected_sha256)

        class S(QObject):
            progress = Signal(int, int)
            ready = Signal(str)
            failed = Signal(str)
        self.s = S()
        self.progress, self.ready, self.failed = (self.s.progress, self.s.ready,
                                                  self.s.failed)

    def start(self):
        folder = tempfile.mkdtemp(prefix="kzsetup")
        FakeDownload.made.append(folder)
        path = os.path.join(folder, updates.deb_name("9.9"))
        with open(path, "wb") as f:
            f.write(DEB_BYTES)
        self.ready.emit(path)

    def cancel(self):
        pass


class UpdateNow(unittest.TestCase):
    def window(self):
        from kanzonas.main_window import MainWindow
        w = MainWindow()
        self.addCleanup(lambda: (setattr(w, "_close_confirmed", True), w.close()))
        w._upd = mock.Mock(release=release())
        return w

    def setUp(self):
        p = mock.patch.object(updates, "can_update_deb", lambda: True)
        p.start()
        self.addCleanup(p.stop)
        for ask in ("can_self_update", "can_install_update"):
            p = mock.patch.object(updates, ask, lambda *a: False)
            p.start()
            self.addCleanup(p.stop)
        self.addCleanup(lambda: [shutil.rmtree(f, True) for f in FakeDownload.made])

    def test_update_now_downloads_closes_and_installs(self):
        w = self.window()
        with mock.patch.object(updates, "DebUpdater", FakeDownload), \
                mock.patch.object(w, "close", lambda: True), \
                mock.patch("subprocess.Popen") as popen, \
                mock.patch.object(QApplication, "quit") as quit_:
            self.assertTrue(w._self_update_url().endswith("/kanzonaspdf_9.9_amd64.deb"))
            self.assertIn("password", w._update_now_text())
            w.update_now()
        self.assertEqual(FakeDownload.args[1:], ("9.9", hashlib.sha256(DEB_BYTES).hexdigest()))
        cmd = popen.call_args[0][0]
        self.assertEqual(cmd[:2], ["/bin/sh", "-c"])
        self.assertIn("pkexec", cmd[2])
        self.assertEqual(cmd[4], str(os.getpid()))
        self.assertTrue(cmd[6].endswith("kanzonaspdf_9.9_amd64.deb"))
        self.assertEqual(cmd[-1], updates.DEB_LAUNCHER)
        self.assertTrue(popen.call_args[1]["start_new_session"])
        self.assertTrue(quit_.called)
        self.assertTrue(w.settings.value(updates.PENDING_KEY))
        w.settings.remove(updates.PENDING_KEY)

    def test_a_document_kept_open_installs_nothing(self):
        w = self.window()
        with mock.patch.object(updates, "DebUpdater", FakeDownload), \
                mock.patch.object(w, "_close_all_for_update", lambda: False), \
                mock.patch("subprocess.Popen") as popen, \
                mock.patch.object(QApplication, "quit") as quit_:
            w.update_now()
        self.assertFalse(popen.called)
        self.assertFalse(quit_.called)
        self.assertFalse(os.path.exists(FakeDownload.made[-1]))     # (the download went)

    @unittest.skipUnless(LINUX, "the Linux notice")
    def test_an_install_that_didnt_take_says_how_to_do_it(self):
        w = self.window()
        deb = os.path.join(tempfile.mkdtemp(prefix="kzsetup"), updates.deb_name("99.0"))
        self.addCleanup(shutil.rmtree, os.path.dirname(deb), True)
        open(deb, "wb").close()
        updates.remember_update(w.settings, "99.0", deb)
        shown = {}

        def exec_(box):
            shown["text"], shown["more"] = box.text(), box.informativeText()
            return 0
        with mock.patch.object(QMessageBox, "exec", exec_):
            w._update_outcome()
        self.assertIn("99.0", shown["text"])
        self.assertIn("password", shown["text"])
        self.assertIn("sudo apt install " + deb, shown["more"])


class Preferences(unittest.TestCase):
    def setUp(self):
        self.home = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.home, True)
        env = mock.patch.dict(os.environ, {"XDG_CONFIG_HOME": os.path.join(self.home, "c"),
                                           "XDG_DATA_HOME": os.path.join(self.home, "d")})
        env.start()
        self.addCleanup(env.stop)

    def test_the_default_pdf_app_without_xdg_mime(self):
        with mock.patch.object(linux_desktop.shutil, "which", lambda name: None):
            self.assertFalse(linux_desktop.is_default_pdf_app())
            linux_desktop.set_default_pdf_app(True)
            self.assertTrue(linux_desktop.is_default_pdf_app())
            with open(linux_desktop.mimeapps_path()) as f:
                self.assertIn("application/pdf=%s;" % linux_desktop.DEB_DESKTOP_ID, f.read())
            linux_desktop.set_default_pdf_app(False)
            self.assertFalse(linux_desktop.is_default_pdf_app())

    def test_the_default_pdf_app_as_xdg_mime_tells(self):
        with mock.patch.object(linux_desktop.shutil, "which", lambda name: "/usr/bin/" + name):
            yes = mock.Mock(return_value=mock.Mock(returncode=0,
                                                   stdout=linux_desktop.DEB_DESKTOP_ID + "\n"))
            self.assertTrue(linux_desktop.is_default_pdf_app(yes))
            no = mock.Mock(return_value=mock.Mock(returncode=0, stdout="org.gnome.Evince.desktop\n"))
            self.assertFalse(linux_desktop.is_default_pdf_app(no))
            ran = []
            linux_desktop.set_default_pdf_app(True, lambda a, **k: (ran.append(a),
                                                                  mock.Mock(returncode=0))[1])
            self.assertEqual(ran, [["xdg-mime", "default", linux_desktop.DEB_DESKTOP_ID,
                                    "application/pdf"]])

    def test_preferences_offers_only_the_default_pdf_app(self):
        from kanzonas.main_window import MainWindow
        from kanzonas.preferences import PreferencesDialog
        w = MainWindow()
        self.addCleanup(lambda: (setattr(w, "_close_confirmed", True), w.close()))
        with mock.patch.object(linux_desktop, "installed_package", lambda: True), \
                mock.patch.object(linux_desktop.shutil, "which", lambda name: None):
            dlg = PreferencesDialog(w)
            self.assertEqual(dlg.desktop.text(), "Open PDFs with KanzonasPDF")
            self.assertFalse(dlg.desktop.isChecked())
            dlg.desktop.setChecked(True)
            dlg._apply()
            self.assertTrue(linux_desktop.is_default_pdf_app())
            self.assertFalse(linux_desktop.is_added())      # (no menu entry of this user's)
            dlg.deleteLater()
            dlg = PreferencesDialog(w)
            self.assertTrue(dlg.desktop.isChecked())
            dlg.desktop.setChecked(False)
            dlg._apply()
            self.assertFalse(linux_desktop.is_default_pdf_app())
            dlg.deleteLater()


@unittest.skipIf(yaml is None, "PyYAML isn't installed")
class Workflow(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with open(WORKFLOW, encoding="utf-8") as f:
            cls.jobs = yaml.safe_load(f)["jobs"]

    def step(self, job, name):
        return [s for s in self.jobs[job]["steps"] if s.get("name") == name][0]

    def test_made_installed_started_and_removed_before_it_can_be_published(self):
        make = self.step("linux", "Make the .deb package")["run"]
        self.assertIn("packaging/linux/make_deb.py AppDir", make)
        inst = self.step("linux", "Install the .deb, start it, remove it")["run"]
        for part in ("sudo apt-get install", "check_installed.sh", "smoke_test.sh kanzonaspdf",
                     "apt-get remove"):
            self.assertIn(part, inst)
        other = self.step("linux", "The .deb installs on Debian 12, Debian 13 and Ubuntu 24.04")
        for image in ("debian:12", "debian:13", "ubuntu:24.04"):
            self.assertIn(image, other["run"])
        names = [s.get("name") for s in self.jobs["linux"]["steps"]]
        self.assertLess(names.index("Smoke test (the AppImage starts and opens a PDF)"),
                        names.index("Make the .deb package"))

    def test_the_release_carries_the_package(self):
        up = [s for s in self.jobs["linux"]["steps"]
              if s.get("uses", "").startswith("actions/upload-artifact")][0]
        self.assertIn("kanzonaspdf_${{ steps.ver.outputs.version }}_amd64.deb", up["with"]["path"])
        sums = self.step("publish", "Checksums (SHA-256) of the downloads")["run"]
        self.assertIn('"kanzonaspdf_${VERSION}_amd64.deb"', sums)
        for name in ("Publish release", "Attest the release files (build provenance)"):
            w = self.step("publish", name)["with"]
            self.assertIn("release/kanzonaspdf_${{ env.VERSION }}_amd64.deb",
                          w.get("files") or w.get("subject-path"))


if __name__ == "__main__":
    unittest.main()
