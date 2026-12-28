"""What the built app leaves out besides Qt's multimedia backends (read_aloud.FFMPEG): files
that PyInstaller brings along with the packages and that KanzonasPDF never uses. They were
about 110 MB of the 506 MB Windows folder of 1.20.4.

packaging/trim_build.py takes them out of every build right after PyInstaller (it loads this
file on its own, without the kanzonas package), and the self-test check "nothing unused in the
build" finds any left. Each rule matches the end of a path, so it holds in the Windows and
Linux layout (_internal/...) and in the Mac's (Contents/Frameworks and Contents/Resources).
"""
import os
import re

# folders that go whole, by the end of their path
DIRS = (
    # PyMuPDF's layout analyzer: AI models for pymupdf4llm, 49 MB. PyMuPDF 2.1 put it in its
    # own package (the build leaves its code out with --exclude-module pymupdf.layout, and
    # kanzonas/__init__.py keeps PyMuPDF from loading it), so only its models were left.
    "pymupdf/layout",
    # MuPDF's C headers and import library, for compiling against MuPDF: shell_ext/build.ps1
    # reads them from the installed PyMuPDF, not from the build.
    "pymupdf/mupdf-devel",
)

# files that go, as (the end of their folder's path, a pattern for the file's name)
FILES = (
    # OpenCV's video plugin (Windows), loaded only to read or write video files; OCR and Find
    # similar read pictures, which OpenCV does without it.
    ("cv2", re.compile(r"^opencv_videoio_ffmpeg\d*_64\.dll$", re.I)),
    # ezdxf's C and Cython sources; the modules compiled from them stay.
    ("ezdxf/acc", re.compile(r".+\.(c|cpp|h|hpp|pyx|pxd)$", re.I)),
    # Qt's software OpenGL (Windows), for OpenGL on a computer without a graphics driver:
    # KanzonasPDF draws with Qt's own raster engine and never asks for OpenGL.
    ("PySide6", re.compile(r"^opengl32sw\.dll$", re.I)),
    # RapidOCR's own text-reading model (PP-OCRv3, 11 MB): the build reads text with
    # PP-OCRv6 small (ocr.REC_MODEL, which reads accented letters), and the self-test fails a
    # build without that one. RapidOCR's models that find and turn the lines stay.
    ("rapidocr_onnxruntime/models", re.compile(r"^ch_PP-OCRv3_rec_infer\.onnx$", re.I)),
)

# Qt's own translations: only the standard buttons' and dialogs' words are used
# (i18n.install_qt loads qtbase_<language>), in the app's languages.
TRANSLATIONS = re.compile(r".+\.qm$", re.I)


def _parts(path):
    return path.replace(os.sep, "/").split("/")


def _ends(path, tail):
    want = tail.split("/")
    return _parts(path)[-len(want):] == want


def _kept_translation(name, languages):
    return any(name == "qtbase_%s.qm" % lang for lang in languages if lang != "en")


def unused(top, languages):
    """[(path, is a folder)] of what goes, inside top. languages: the app's languages
    ("es", "zh_CN"...), whose Qt translation stays."""
    out = []
    for d, dirs, files in os.walk(top):
        for name in list(dirs):
            if any(_ends(os.path.join(d, name), t) for t in DIRS):
                out.append((os.path.join(d, name), True))
                dirs.remove(name)
        # (a link to a folder is listed with the folders)
        names = files + [n for n in dirs if os.path.islink(os.path.join(d, n))]
        for name in names:
            if any(_ends(d, where) and pattern.match(name) for where, pattern in FILES):
                out.append((os.path.join(d, name), False))
            elif (os.path.basename(d) == "translations" and "PySide6" in _parts(d)
                  and TRANSLATIONS.match(name) and not _kept_translation(name, languages)):
                out.append((os.path.join(d, name), False))
    return out


def tops():
    """The folders of the running build to look in (the Mac's app keeps its packages in
    Contents/Frameworks and their files in Contents/Resources); [] outside a build."""
    import sys
    top = getattr(sys, "_MEIPASS", None)
    if not getattr(sys, "frozen", False) or not top:
        return []
    if sys.platform == "darwin":
        return [os.path.dirname(os.path.abspath(top))]
    return [top]


def selftest_check():
    """Self-test "nothing unused in the build": nothing above is left in the build, and Qt's
    translations of the app's languages are there and load."""
    found = []
    where = tops()
    if not where:
        return "(not a build)"
    from PySide6.QtCore import QLibraryInfo, QTranslator
    from . import i18n
    for top in where:
        found += [p for p, _is_dir in unused(top, i18n.LANGUAGES)]
    assert not found, "unused files in the build: %s" % ", ".join(
        os.path.relpath(p, where[0]) for p in found[:6])
    path = QLibraryInfo.path(QLibraryInfo.TranslationsPath)
    for lang in i18n.LANGUAGES:
        if lang == "en":
            continue
        t = QTranslator()
        assert t.load("qtbase_" + lang, path) and not t.isEmpty(), \
            "Qt's %s translation isn't in %s" % (lang, path)
    return ""
