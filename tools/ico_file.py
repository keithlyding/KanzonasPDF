"""Windows .ico files for the app and its installer, written the way Windows reads best.

Each size below 256 px is a 32-bit bitmap (with its 1-bit mask), and only 256 px is PNG
(as Microsoft's icon guidelines do it: https://learn.microsoft.com/en-us/windows/win32/
uxguide/vis-icons). (All PNG, as Pillow writes them, was a suspect in issue #247, a blank
taskbar icon; Windows read that as the artwork too, tools/check_exe_icon.py --png-copy.)

  python tools/ico_file.py assets/kanzonas.ico assets/kanzonas-setup.ico
rewrites existing .ico files that way, keeping every picture exactly as it is.
"""

import io
import struct
import sys

from PIL import Image


def _bitmap(img):
    """One size as an icon bitmap: the header, the colors bottom row first (blue, green,
    red, alpha) and the mask (1 where it's fully see-through), each row a whole number of
    4-byte words."""
    img = img.convert("RGBA")
    w, h = img.size
    px = img.load()
    colors = bytearray()
    mask = bytearray()
    mask_row = (w + 31) // 32 * 4
    for y in range(h - 1, -1, -1):
        bits = bytearray(mask_row)
        for x in range(w):
            r, g, b, a = px[x, y]
            colors += bytes((b, g, r, a))
            if a == 0:
                bits[x // 8] |= 0x80 >> (x % 8)
        mask += bits
    header = struct.pack("<IiiHHIIiiII", 40, w, h * 2, 1, 32, 0, len(colors) + len(mask),
                         0, 0, 0, 0)
    return header + bytes(colors) + bytes(mask)


def _png(img):
    buf = io.BytesIO()
    img.convert("RGBA").save(buf, "PNG", optimize=True)
    return buf.getvalue()


def write_ico(images, path):
    """images: square RGBA pictures, one per size (256 px at most)."""
    images = sorted(images, key=lambda im: im.size[0])
    data = [_png(im) if im.size[0] >= 256 else _bitmap(im) for im in images]
    out = bytearray(struct.pack("<HHH", 0, 1, len(images)))
    offset = 6 + 16 * len(images)
    for im, d in zip(images, data):
        w, h = im.size
        out += struct.pack("<BBBBHHII", w % 256, h % 256, 0, 0, 1, 32, len(d), offset)
        offset += len(d)
    for d in data:
        out += d
    with open(path, "wb") as f:
        f.write(out)


def read_ico(path):
    """Every size in an .ico file, as RGBA pictures, smallest first."""
    ico = Image.open(path)
    return [ico.ico.getimage(s).convert("RGBA") for s in sorted(ico.ico.sizes())]


if __name__ == "__main__":
    for p in sys.argv[1:]:
        write_ico(read_ico(p), p)
