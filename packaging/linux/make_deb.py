"""Makes the Linux .deb package (Debian, Ubuntu, Linux Mint...) from the AppDir that
make_appimage.py made and checked (the Linux job of .github/workflows/build-windows.yml runs
it after the AppImage; it runs the same way on any Debian or Ubuntu machine with dpkg-deb).

    python packaging/linux/make_deb.py AppDir --version 1.25 [--output kanzonaspdf_1.25_amd64.deb]

The package holds the same program files as the AppImage (the libraries in excludelist are
the computer's, as for the AppImage), put where a package's belong:
  /usr/lib/kanzonaspdf/                     the program (the PyInstaller folder)
  /usr/bin/kanzonaspdf                      starts it (as the AppImage's AppRun does)
  /usr/share/applications/io.github.keithlyding.kanzonaspdf.desktop   the menu entry
  /usr/share/icons/hicolor/256x256/apps/kanzonaspdf.png, /usr/share/metainfo/..., the licenses
The menu entry has the AppStream id for its name, not the AppImage's kanzonaspdf.desktop: a
kanzonaspdf.desktop the AppImage wrote in a user's own folder (the menu entry, or the hidden
one that gives the window its icon) would hide an installed entry of the same name.

Depends lists the package of every library the program takes from the computer (found with
ldd and dpkg -S on the build machine, the oldest system supported), libc6 and libstdc++6 at
least the versions the program needs. apt installs what's missing. Exits with 1 (and says
why) when a library the program needs belongs to no package.
"""
import argparse
import os
import re
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import make_appimage as mk          # noqa: E402  (the AppImage's checks and names)

PACKAGE = "kanzonaspdf"
DEB_ID = "io.github.keithlyding.kanzonaspdf"     # the menu entry's name (AppStream id)
LIB_DIR = "/usr/lib/" + PACKAGE                  # kanzonas/updates.py DEB_DIR
HOMEPAGE = "https://github.com/keithlyding/KanzonasPDF"
# the Maintainer field needs an address; GitHub's no-reply one for the repository's owner
# (issues go to the issue tracker, as the description says)
MAINTAINER = "KanzonasPDF <keithlyding@users.noreply.github.com>"
PACKAGE_NAME = re.compile(r"[a-z0-9][a-z0-9+.-]+(:[a-z0-9]+)?")
# libstdc++'s GLIBCXX_3.4.N: the GCC (and Debian's libstdc++6 version) that brought it
GLIBCXX_GCC = {29: 11, 30: 12, 31: 13, 32: 14, 33: 15, 34: 16}
LAUNCHER = """#!/bin/sh
# Starts KanzonasPDF (installed from its .deb package: the program is in {lib}).
# Qt and QML plugins the desktop points at (KDE sets QT_PLUGIN_PATH to its own Qt 6 plugins)
# were built for another Qt: loaded into the bundled Qt they can crash it. Use only the
# plugins that came with KanzonasPDF.
unset QT_PLUGIN_PATH QML_IMPORT_PATH QML2_IMPORT_PATH QT_QPA_PLATFORM_PLUGIN_PATH
exec {lib}/KanzonasPDF "$@"
"""
COPYRIGHT = """Format: https://www.debian.org/doc/packaging-manuals/copyright-format/1.0/
Upstream-Name: KanzonasPDF
Source: {home}

Files: *
Copyright: KanzonasPDF contributors
License: AGPL-3.0-only
 KanzonasPDF is free software: you can redistribute it and/or modify it under the terms of
 the GNU Affero General Public License version 3 (LICENSE-AGPL-3.0.txt in this folder).
 It is built on PyMuPDF / MuPDF (Artifex, AGPL 3.0), Qt for Python (LGPL 3.0) and other
 open-source libraries, which are in /usr/lib/kanzonaspdf with their own licenses.
 Complete source code: {home}
"""
DESCRIPTION = """View, edit, annotate and sign PDF files
 A free, open-source PDF viewer and editor: comments and markups, editing the
 PDF's own text and pictures, filling in and signing forms, digital signatures,
 OCR, redaction, page tools, compare, and export to Word, Excel and PowerPoint.
 For drawings and plans it also measures lengths, areas and volumes to scale.
 .
 No account and no telemetry. Problems and ideas:
 {home}/issues"""


def fail(msg):
    print("ERROR: " + msg, file=sys.stderr)
    sys.exit(1)


def deb_name(version):
    """The release file: kanzonaspdf_1.25_amd64.deb (kanzonas/updates.py deb_name)."""
    return "%s_%s_amd64.deb" % (PACKAGE, version)


def desktop_text(src):
    """The AppImage's desktop file, starting the installed launcher."""
    with open(src, encoding="utf-8") as f:
        text = f.read()
    text = re.sub(r"^Exec=.*$", "Exec=%s %%F" % PACKAGE, text, flags=re.M)
    return re.sub(r"^(Exec=.*)$", r"TryExec=%s\n\1" % PACKAGE, text, count=1, flags=re.M)


def metainfo_text(appdir):
    with open(os.path.join(appdir, "usr", "share", "metainfo", mk.METAINFO),
              encoding="utf-8") as f:
        meta = f.read()
    meta = meta.replace("<launchable type=\"desktop-id\">%s.desktop</launchable>" % mk.ID,
                        "<launchable type=\"desktop-id\">%s.desktop</launchable>" % DEB_ID)
    return meta.replace("<binary>%s</binary>" % mk.APP, "<binary>%s</binary>" % PACKAGE)


def _package_of(path):
    """The installed package a file belongs to (dpkg -S), or None."""
    tried = [path, os.path.realpath(path)]
    for p in list(tried):               # (merged /usr: dpkg may know it by the other name)
        if p.startswith("/usr/lib/"):
            tried.append(p[len("/usr"):])
        elif p.startswith("/lib/"):
            tried.append("/usr" + p)
    for p in tried:
        r = subprocess.run(["dpkg", "-S", p], capture_output=True, text=True)
        if r.returncode == 0:
            for line in r.stdout.splitlines():
                # ("package:arch: path"; "diversion by ... from: path" lines aren't packages)
                pkg, _sep, rest = line.partition(": ")
                if rest.strip() == p and PACKAGE_NAME.fullmatch(pkg):
                    return pkg.split(":")[0]
    return None


def host_libraries(lib):
    """{soname: path on this machine} of the libraries the program takes from the computer
    (not the optional plugins'), and the newest GLIBC and GLIBCXX versions it needs."""
    internal = os.path.join(lib, "_internal")
    env = dict(os.environ, LD_LIBRARY_PATH=internal)
    host, newest = {}, {"GLIBC": "0", "GLIBCXX": "0"}
    for f in mk.elf_files(lib):
        rel = os.path.relpath(f, lib)
        out = subprocess.run(["objdump", "-p", f], capture_output=True, text=True).stdout
        for kind, v in mk.VERSION_NEED.findall(out):
            if kind in newest and mk.version_key(v) > mk.version_key(newest[kind]):
                newest[kind] = v
        if any(o in rel for o in mk.OPTIONAL_PLUGINS):
            continue
        r = subprocess.run(["ldd", f], capture_output=True, text=True, env=env)
        for line in r.stdout.splitlines():
            m = re.match(r"\s*(\S+) => (\S+)", line)
            if m and m.group(2) != "not" and not os.path.realpath(m.group(2)).startswith(
                    os.path.realpath(lib) + os.sep):
                host.setdefault(m.group(1), m.group(2))
    return host, newest


def depends(lib):
    """The Depends field: one package per library from the computer, sorted."""
    host, newest = host_libraries(lib)
    pkgs, missing = set(), []
    for soname, path in sorted(host.items()):
        pkg = _package_of(path)
        if pkg is None:
            missing.append("%s (%s)" % (soname, path))
        else:
            pkgs.add(pkg)
    if missing:
        fail("libraries the program needs that belong to no package: " + ", ".join(missing))
    out = []
    for pkg in sorted(pkgs):
        if pkg == "libc6" and newest["GLIBC"] != "0":
            out.append("libc6 (>= %s)" % newest["GLIBC"])
        elif pkg == "libstdc++6" and newest["GLIBCXX"] != "0":
            n = int(newest["GLIBCXX"].split(".")[-1])
            gcc = GLIBCXX_GCC.get(n)
            out.append("libstdc++6 (>= %d)" % gcc if gcc else pkg)
        else:
            out.append(pkg)
    return ", ".join(out)


def _normalize(root):
    """Owner-only write, readable by all: directories and programs 755, other files 644."""
    for d, dirs, files in os.walk(root):
        os.chmod(d, 0o755)
        for n in files:
            p = os.path.join(d, n)
            if os.path.islink(p):
                continue
            os.chmod(p, 0o755 if os.stat(p).st_mode & 0o111 else 0o644)


def _size_kib(root):
    total = 0
    for d, _dirs, files in os.walk(root):
        for n in files:
            p = os.path.join(d, n)
            total += os.lstat(p).st_size if os.path.islink(p) else os.path.getsize(p)
    return (total + 1023) // 1024


def make_tree(appdir, root, version, depends_field=None):
    """The package's files under root (and root/DEBIAN/control). depends_field: the Depends
    line (worked out from the program when None)."""
    if not re.fullmatch(r"\d+(\.\d+)*", version):
        fail("not a version number: " + version)
    src = os.path.join(appdir, "usr", "lib", mk.APP)
    if not os.path.isfile(os.path.join(src, mk.APP)):
        fail("%s isn't an AppDir made by make_appimage.py (no usr/lib/%s/%s)"
             % (appdir, mk.APP, mk.APP))
    if os.path.exists(root):
        shutil.rmtree(root)
    lib = os.path.join(root, LIB_DIR.lstrip("/"))
    shutil.copytree(src, lib, symlinks=True)
    share = os.path.join(root, "usr", "share")
    for d in ("applications", "icons/hicolor/256x256/apps", "metainfo", "doc/" + PACKAGE):
        os.makedirs(os.path.join(share, d), exist_ok=True)
    os.makedirs(os.path.join(root, "usr", "bin"))
    launcher = os.path.join(root, "usr", "bin", PACKAGE)
    with open(launcher, "w", encoding="utf-8") as f:
        f.write(LAUNCHER.format(lib=LIB_DIR))
    os.chmod(launcher, 0o755)
    with open(os.path.join(share, "applications", DEB_ID + ".desktop"), "w",
              encoding="utf-8") as f:
        f.write(desktop_text(os.path.join(HERE, mk.ID + ".desktop")))
    shutil.copy2(os.path.join(appdir, "usr", "share", "icons/hicolor/256x256/apps",
                              mk.ID + ".png"),
                 os.path.join(share, "icons/hicolor/256x256/apps", mk.ID + ".png"))
    with open(os.path.join(share, "metainfo", mk.METAINFO), "w", encoding="utf-8") as f:
        f.write(metainfo_text(appdir))
    doc = os.path.join(share, "doc", PACKAGE)
    with open(os.path.join(doc, "copyright"), "w", encoding="utf-8") as f:
        f.write(COPYRIGHT.format(home=HOMEPAGE))
    for n in mk.LICENSES:
        if os.path.isfile(os.path.join(lib, n)):
            shutil.copy2(os.path.join(lib, n), os.path.join(doc, n))
    _normalize(root)
    if depends_field is None:
        depends_field = depends(lib)
    os.makedirs(os.path.join(root, "DEBIAN"))
    control = [
        "Package: " + PACKAGE,
        "Version: " + version,
        "Architecture: amd64",
        "Maintainer: " + MAINTAINER,
        "Installed-Size: %d" % _size_kib(root),
        "Depends: " + depends_field,
        "Suggests: speech-dispatcher",
        "Section: graphics",
        "Priority: optional",
        "Homepage: " + HOMEPAGE,
        "Description: " + DESCRIPTION.format(home=HOMEPAGE),
    ]
    with open(os.path.join(root, "DEBIAN", "control"), "w", encoding="utf-8") as f:
        f.write("\n".join(control) + "\n")
    os.chmod(os.path.join(root, "DEBIAN", "control"), 0o644)
    os.chmod(os.path.join(root, "DEBIAN"), 0o755)
    return control


def build(root, output):
    """Pack the tree (files owned by root, xz: every dpkg reads it)."""
    if shutil.which("dpkg-deb") is None:
        fail("dpkg-deb isn't installed")
    cmd = ["dpkg-deb", "--root-owner-group", "-Zxz", "--build", root, output]
    print("+ " + " ".join(cmd), flush=True)
    r = subprocess.run(cmd)
    if r.returncode != 0 or not os.path.isfile(output):
        fail("dpkg-deb failed (%d)" % r.returncode)
    print("%s: %.1f MB" % (output, os.path.getsize(output) / 1e6))


def main(argv=None):
    a = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    a.add_argument("appdir", help="the AppDir make_appimage.py made")
    a.add_argument("--version", required=True)
    a.add_argument("--output", help="the .deb to write (default: kanzonaspdf_VERSION_amd64.deb)")
    a.add_argument("--depends", help="use this Depends line instead of working it out")
    args = a.parse_args(argv)
    work = tempfile.mkdtemp(prefix="kzdeb")
    try:
        root = os.path.join(work, PACKAGE)
        control = make_tree(args.appdir, root, args.version, args.depends)
        print("\n".join(control))
        build(root, args.output or deb_name(args.version))
    finally:
        shutil.rmtree(work, ignore_errors=True)


if __name__ == "__main__":
    main()
