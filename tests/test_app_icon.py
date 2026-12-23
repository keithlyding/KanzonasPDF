"""The program's and the installer's .ico files, and the program's icon as Windows shows it (#247).

Every size below 256 px is a 32-bit bitmap with its mask, only 256 px is PNG (as Microsoft's
icon guidelines do it); the pictures are the app's artwork. On Windows, Windows' own shell
reads every size as the artwork (tools/check_exe_icon.py, which the Windows build also runs on
the built program and its running window).
"""
import io
import os
import struct
import sys
import tempfile
import unittest

from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import ico_file  # noqa: E402

ICONS = [os.path.join(ROOT, "assets", n) for n in ("kanzonas.ico", "kanzonas-setup.ico")]
SIZES = [16, 20, 24, 32, 40, 48, 64, 128, 256]


def entries(path):
    """(size, bytes) of every picture in an .ico file, as the file has them."""
    with open(path, "rb") as f:
        data = f.read()
    reserved, kind, n = struct.unpack("<HHH", data[:6])
    assert (reserved, kind) == (0, 1), path
    out = []
    for i in range(n):
        w, h, _c, _r, planes, bpp, size, offset = struct.unpack(
            "<BBBBHHII", data[6 + 16 * i:22 + 16 * i])
        out.append((w or 256, h or 256, planes, bpp, data[offset:offset + size]))
    return out


class IconFiles(unittest.TestCase):
    def test_small_sizes_are_bitmaps_and_256_is_png(self):
        for path in ICONS:
            got = entries(path)
            self.assertEqual([e[0] for e in got], SIZES, path)
            for w, h, planes, bpp, data in got:
                self.assertEqual((w, h, planes, bpp), (w, w, 1, 32), path)
                if w == 256:
                    self.assertEqual(data[:8], b"\x89PNG\r\n\x1a\n")
                    continue
                self.assertNotEqual(data[:4], b"\x89PNG", "%s %d px" % (path, w))
                head = struct.unpack("<IiiHHI", data[:20])
                self.assertEqual(head, (40, w, 2 * w, 1, 32, 0))
                mask_row = (w + 31) // 32 * 4
                self.assertEqual(len(data), 40 + w * w * 4 + mask_row * w)

    def test_the_pictures_are_the_artwork(self):
        # (each size made from the artwork as tools_make_assets.py makes it)
        big = Image.open(os.path.join(ROOT, "assets", "kanzonas-icon-source.png")).convert("RGBA")
        small = Image.open(os.path.join(ROOT, "assets",
                                        "kanzonas-icon-small-source.png")).convert("RGBA")
        frames = ico_file.read_ico(ICONS[0])
        for img in frames:
            s = img.size[0]
            ref = (small if s <= 32 else big).resize((s, s), Image.LANCZOS)
            a, b = img.tobytes(), ref.tobytes()
            diff = sum(abs(x - y) for x, y in zip(a, b)) / len(a)
            self.assertLess(diff, 3, "%d px" % s)

    def test_written_as_read(self):
        img = Image.new("RGBA", (24, 24), (0, 0, 0, 0))
        for x in range(24):
            for y in range(24):
                if (x + y) % 3:
                    img.putpixel((x, y), (x * 10, y * 10, 200, 40 + x * 8))
        big = img.resize((256, 256))
        out = os.path.join(tempfile.mkdtemp(), "t.ico")
        ico_file.write_ico([big, img], out)
        back = ico_file.read_ico(out)
        self.assertEqual([b.size[0] for b in back], [24, 256])
        self.assertEqual(back[0].tobytes(), img.tobytes())
        self.assertEqual(back[1].tobytes(), big.tobytes())
        # the mask: 1 exactly where it's fully see-through (bottom row first)
        data = entries(out)[0][4]
        mask = data[40 + 24 * 24 * 4:]
        bit = lambda x, y: mask[(23 - y) * 4 + x // 8] >> (7 - x % 8) & 1  # noqa: E731
        for x in range(24):
            for y in range(24):
                self.assertEqual(bit(x, y), 1 if (x + y) % 3 == 0 else 0)

    def test_the_artwork_script_writes_them_this_way(self):
        with open(os.path.join(ROOT, "tools_make_assets.py"), encoding="utf-8") as f:
            text = f.read()
        self.assertIn('write_ico([frames[s] for s in sizes], "assets/kanzonas.ico")', text)
        self.assertIn('write_ico([setup[s] for s in sizes], "assets/kanzonas-setup.ico")', text)
        self.assertNotIn('.ico", sizes=', text)        # (Pillow's own .ico: all PNG)


@unittest.skipUnless(sys.platform == "win32", "Windows' own icon reading")
class AsWindowsShowsThem(unittest.TestCase):
    def test_windows_reads_every_size_as_the_artwork(self):
        import check_exe_icon
        check_exe_icon.API = check_exe_icon._api()
        buf = io.StringIO()
        real, sys.stdout = sys.stdout, buf
        try:
            bad = check_exe_icon.check(ICONS[0], ICONS[0])
        finally:
            sys.stdout = real
        self.assertEqual(bad, [], buf.getvalue())


if __name__ == "__main__":
    unittest.main()
