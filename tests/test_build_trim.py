"""packaging/trim_build.py: what the built app never uses (Qt's multimedia backends and
PySide6's FFmpeg, which QtTextToSpeech's QtMultimedia brings along, and what
kanzonas/build_contents.py lists: PyMuPDF's layout models and MuPDF's headers, OpenCV's video
plugin, Qt's software OpenGL, ezdxf's C sources, Qt's translations into other languages) leaves
the Windows exe folder, the Linux app folder and the macOS app, in each one's own layout;
OpenCV's FFmpeg on Linux and the Mac, the text-to-speech plugins, the compiled modules and
Qt's translations into the app's languages stay; every build job runs it right after
PyInstaller; and the self-test's "no FFmpeg in the build" and "nothing unused in the build"
find what's left.

    python -m unittest tests.test_build_trim
"""
import os
import re
import sys
import tempfile
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "packaging"))

import trim_build  # noqa: E402

WORKFLOW = os.path.join(ROOT, ".github", "workflows", "build-windows.yml")

# each platform's PyInstaller layout (a trailing "->" is a link to the path after it)
LAYOUTS = {
    "windows": [
        "KanzonasPDF.exe",
        "_internal/PySide6/avcodec-61.dll", "_internal/PySide6/avformat-61.dll",
        "_internal/PySide6/avutil-59.dll", "_internal/PySide6/swresample-5.dll",
        "_internal/PySide6/swscale-8.dll",
        "_internal/PySide6/Qt6Multimedia.dll", "_internal/PySide6/Qt6TextToSpeech.dll",
        "_internal/PySide6/plugins/multimedia/ffmpegmediaplugin.dll",
        "_internal/PySide6/plugins/multimedia/windowsmediaplugin.dll",
        "_internal/PySide6/plugins/texttospeech/qtexttospeech_sapi.dll",
        "_internal/PySide6/plugins/texttospeech/qtexttospeech_winrt.dll",
        "_internal/cv2/opencv_videoio_ffmpeg4110_64.dll", "_internal/cv2/cv2.pyd",
        "_internal/PySide6/opengl32sw.dll", "_internal/PySide6/Qt6Gui.dll",
        "_internal/PySide6/translations/qtbase_es.qm",
        "_internal/PySide6/translations/qtbase_zh_CN.qm",
        "_internal/PySide6/translations/qtbase_de.qm",
        "_internal/PySide6/translations/qtbase_ko.qm",
        "_internal/PySide6/translations/qt_es.qm",
        "_internal/PySide6/translations/qtmultimedia_it.qm",
        "_internal/pymupdf/mupdfcpp64.dll", "_internal/pymupdf/_mupdf.pyd",
        "_internal/pymupdf/layout/resources/onnx/layout_imf1.onnx",
        "_internal/pymupdf/mupdf-devel/include/mupdf/classes.h",
        "_internal/pymupdf/mupdf-devel/lib/mupdfcpp64.lib",
        "_internal/ezdxf/acc/vector.c", "_internal/ezdxf/acc/vector.pyx",
        "_internal/ezdxf/acc/constants.h", "_internal/ezdxf/acc/vector.cp312-win_amd64.pyd",
        "_internal/ezdxf/fonts/font_manager_cache.json",
        "_internal/rapidocr_onnxruntime/models/ch_PP-OCRv3_rec_infer.onnx",
        "_internal/rapidocr_onnxruntime/models/ch_PP-OCRv3_det_infer.onnx",
        "_internal/rapidocr_onnxruntime/models/ch_ppocr_mobile_v2.0_cls_infer.onnx",
        "_internal/kanzonas/ocr_models/PP-OCRv6_rec_small.onnx",
    ],
    "linux": [
        "KanzonasPDF",
        "_internal/PySide6/Qt/lib/libavcodec.so.63", "_internal/PySide6/Qt/lib/libswscale.so.10",
        "_internal/PySide6/Qt/lib/libQt6Multimedia.so.6",
        "_internal/PySide6/Qt/plugins/multimedia/libffmpegmediaplugin.so",
        "_internal/PySide6/Qt/plugins/texttospeech/libqtexttospeech_speechd.so",
        "_internal/libavcodec.so.63 -> PySide6/Qt/lib/libavcodec.so.63",
        "_internal/libQt6Multimedia.so.6 -> PySide6/Qt/lib/libQt6Multimedia.so.6",
        "_internal/opencv_python_headless.libs/libavcodec-c4204469.so.62.28.101",
        "_internal/PySide6/Qt/translations/qtbase_it.qm",
        "_internal/PySide6/Qt/translations/qtbase_fr.qm",
        "_internal/PySide6/Qt/translations/qtbase_pt_BR.qm",
        "_internal/pymupdf/libmupdf.so.28.6",
        "_internal/pymupdf/layout/resources/onnx/feature_imf1.onnx",
        "_internal/pymupdf/mupdf-devel/include/mupdf/fitz.h",
        "_internal/ezdxf/acc/bspline.c", "_internal/ezdxf/acc/bspline.cpython-312-x86_64-linux-gnu.so",
    ],
    "macos": [
        "Contents/MacOS/KanzonasPDF",
        "Contents/Frameworks/PySide6/Qt/lib/libavcodec.62.dylib",
        "Contents/Frameworks/PySide6/Qt/lib/QtMultimedia.framework/QtMultimedia",
        "Contents/Frameworks/PySide6/Qt/plugins/multimedia/libffmpegmediaplugin.dylib",
        "Contents/Frameworks/PySide6/Qt/plugins/multimedia/libdarwinmediaplugin.dylib",
        "Contents/Frameworks/PySide6/Qt/plugins/texttospeech/libqtexttospeech_darwin.dylib",
        "Contents/Frameworks/libavcodec.62.dylib -> PySide6/Qt/lib/libavcodec.62.dylib",
        "Contents/Resources/PySide6/Qt/plugins/multimedia -> "
        "../../../../Frameworks/PySide6/Qt/plugins/multimedia",
        "Contents/Frameworks/cv2/.dylibs/libavcodec.61.19.100.dylib",
        "Contents/Resources/pymupdf/layout/resources/onnx/layout_imf1.onnx",
        "Contents/Frameworks/pymupdf/layout -> ../../Resources/pymupdf/layout",
        "Contents/Frameworks/pymupdf/_mupdf.so",
        "Contents/Resources/PySide6/Qt/translations/qtbase_zh_CN.qm",
        "Contents/Resources/PySide6/Qt/translations/qtbase_ja.qm",
        "Contents/Frameworks/PySide6/Qt/translations -> ../../../Resources/PySide6/Qt/translations",
    ],
}
GONE = {
    "windows": ["_internal/PySide6/avcodec-61.dll", "_internal/PySide6/avformat-61.dll",
                "_internal/PySide6/avutil-59.dll", "_internal/PySide6/swresample-5.dll",
                "_internal/PySide6/swscale-8.dll", "_internal/PySide6/plugins/multimedia",
                "_internal/cv2/opencv_videoio_ffmpeg4110_64.dll",
                "_internal/PySide6/opengl32sw.dll",
                "_internal/PySide6/translations/qtbase_ko.qm",
                "_internal/PySide6/translations/qt_es.qm",
                "_internal/PySide6/translations/qtmultimedia_it.qm",
                "_internal/pymupdf/layout", "_internal/pymupdf/mupdf-devel",
                "_internal/ezdxf/acc/vector.c", "_internal/ezdxf/acc/vector.pyx",
                "_internal/ezdxf/acc/constants.h",
                "_internal/rapidocr_onnxruntime/models/ch_PP-OCRv3_rec_infer.onnx"],
    "linux": ["_internal/PySide6/Qt/lib/libavcodec.so.63",
              "_internal/PySide6/Qt/lib/libswscale.so.10",
              "_internal/PySide6/Qt/plugins/multimedia", "_internal/libavcodec.so.63",
              "_internal/PySide6/Qt/translations/qtbase_pt_BR.qm",
              "_internal/pymupdf/layout", "_internal/pymupdf/mupdf-devel",
              "_internal/ezdxf/acc/bspline.c"],
    "macos": ["Contents/Frameworks/PySide6/Qt/lib/libavcodec.62.dylib",
              "Contents/Frameworks/PySide6/Qt/plugins/multimedia",
              "Contents/Frameworks/libavcodec.62.dylib",
              "Contents/Resources/PySide6/Qt/plugins/multimedia",
              "Contents/Resources/pymupdf/layout", "Contents/Frameworks/pymupdf/layout",
              "Contents/Resources/PySide6/Qt/translations/qtbase_ja.qm"],
}


def make(top, entries):
    for e in entries:
        path, _, target = e.partition(" -> ")
        full = os.path.join(top, path)
        os.makedirs(os.path.dirname(full), exist_ok=True)
        if target:
            os.symlink(target, full)
        else:
            with open(full, "wb") as f:
                f.write(b"x" * 1000)


def listed(top):
    out = set()
    for d, dirs, files in os.walk(top):
        for n in files + dirs:
            out.add(os.path.relpath(os.path.join(d, n), top).replace(os.sep, "/"))
    return out


@unittest.skipIf(sys.platform == "win32", "makes symbolic links")
class Trim(unittest.TestCase):
    def check(self, kind):
        top = tempfile.mkdtemp(prefix="kz-trim-")
        make(top, LAYOUTS[kind])
        before = listed(top)
        freed = trim_build.trim(top, log=lambda *_: None)
        after = listed(top)
        for p in GONE[kind]:
            self.assertIn(p, before)
            self.assertNotIn(p, after)
        kept = {e.partition(" -> ")[0] for e in LAYOUTS[kind]} - set(GONE[kind])
        kept -= {p for p in kept if p.startswith(tuple(g + "/" for g in GONE[kind]))}
        for p in kept:
            self.assertIn(p, after)             # (OpenCV's FFmpeg, speech, QtMultimedia)
        self.assertGreater(freed, 0)
        self.assertFalse(trim_build.dangling(top))
        return top

    def test_windows(self):
        self.check("windows")

    def test_linux(self):
        self.check("linux")

    def test_macos_app(self):
        self.check("macos")

    def test_the_speech_plugins_must_be_there(self):
        top = tempfile.mkdtemp(prefix="kz-trim-")
        make(top, [e for e in LAYOUTS["linux"] if "texttospeech" not in e])
        with self.assertRaises(SystemExit):
            trim_build.trim(top, log=lambda *_: None)

    def test_not_a_build(self):
        with self.assertRaises(SystemExit):
            trim_build.trim(tempfile.mkdtemp(), log=lambda *_: None)

    def test_the_self_test_finds_what_is_left(self):
        from kanzonas import read_aloud
        for kind in ("linux", "macos"):
            top = tempfile.mkdtemp(prefix="kz-trim-")
            make(top, LAYOUTS[kind])
            internal = os.path.join(top, "_internal" if kind == "linux" else
                                    "Contents/Frameworks")
            with mock.patch.object(sys, "frozen", True, create=True), \
                    mock.patch.object(sys, "_MEIPASS", internal, create=True):
                with self.assertRaises(AssertionError):
                    read_aloud.build_media_check()
                trim_build.trim(top, log=lambda *_: None)
                self.assertEqual(read_aloud.build_media_check(), "")
        self.assertEqual(read_aloud.build_media_check(), "(not a build)")

    def test_the_self_test_finds_unused_files(self):
        from kanzonas import build_contents
        for kind in ("windows", "linux", "macos"):
            top = tempfile.mkdtemp(prefix="kz-trim-")
            make(top, LAYOUTS[kind])
            internal = os.path.join(top, "Contents/Frameworks" if kind == "macos" else
                                    "_internal")
            platform = {"windows": "win32", "linux": "linux", "macos": "darwin"}[kind]
            with mock.patch.object(sys, "frozen", True, create=True), \
                    mock.patch.object(sys, "_MEIPASS", internal, create=True), \
                    mock.patch.object(sys, "platform", platform):
                with self.assertRaises(AssertionError):
                    build_contents.selftest_check()
                trim_build.trim(top, log=lambda *_: None)
                self.assertEqual(build_contents.selftest_check(), "", kind)
        self.assertEqual(build_contents.selftest_check(), "(not a build)")

    def test_languages_are_the_apps(self):
        from kanzonas import i18n
        self.assertEqual(set(trim_build.languages()), set(i18n.LANGUAGES))


class Workflow(unittest.TestCase):
    def test_every_build_job_trims_right_after_pyinstaller(self):
        with open(WORKFLOW, encoding="utf-8") as f:
            text = f.read()
        jobs = re.split(r"\n  (?=[a-z]+:\n)", text)
        found = {}
        for job in jobs:
            name = job.split(":", 1)[0].strip()
            steps = job.split("\n      - ")
            for i, step in enumerate(steps):
                if "python -m PyInstaller" in step:
                    found[name] = steps[i + 1]
        self.assertEqual(set(found), {"build", "linux", "macos"})
        self.assertIn(r"packaging/trim_build.py dist\KanzonasPDF", found["build"])
        self.assertIn("packaging/trim_build.py dist/KanzonasPDF\n", found["linux"])
        self.assertIn("packaging/trim_build.py dist/KanzonasPDF.app", found["macos"])

    def test_the_patterns_agree(self):
        from kanzonas import read_aloud
        self.assertEqual(read_aloud.FFMPEG.pattern, trim_build.FFMPEG.pattern)
        for name in ("avcodec-61.dll", "libavcodec.so.63", "libavcodec.62.dylib",
                     "swscale-8.dll", "libswresample.so.7"):
            self.assertTrue(trim_build.FFMPEG.match(name), name)
        for name in ("libavif.so.16", "Qt6Multimedia.dll", "libavahi-client.so.3",
                     "opencv_videoio_ffmpeg4110_64.dll"):
            self.assertFalse(trim_build.FFMPEG.match(name), name)


if __name__ == "__main__":
    unittest.main()
