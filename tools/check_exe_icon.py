"""Windows: does Windows show the program's own icon (issue #247)?

    python tools/check_exe_icon.py dist\\KanzonasPDF\\KanzonasPDF.exe assets\\kanzonas.ico
reads the icon of the program (or of an .ico file) the ways Windows itself does: the shell's
(SHGetFileInfo: Explorer, the Start menu and the taskbar) and from the program's resources
at each size (PrivateExtractIcons), and compares every picture with the same size in the
.ico file. It exits 1 when one isn't the icon (a blank page, or Windows' icon for a file it
doesn't know).

    python tools/check_exe_icon.py --png-copy assets\\kanzonas.ico
does the same for a copy of the .ico with every size as PNG (as it was before #247) and only
reports what Windows showed for it.

    python tools/check_exe_icon.py --window PID assets\\kanzonas.ico
checks the icons of the running program's main window (the title bar's, and the one the
taskbar can show for it).
"""

import ctypes
import os
import sys
import tempfile
from ctypes import wintypes

from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ico_file import read_ico  # noqa: E402

WM_GETICON, ICON_BIG, ICON_SMALL2, SMTO_ABORTIFHUNG = 0x7F, 1, 2, 2
SHGFI_ICON, SHGFI_LARGEICON, SHGFI_SMALLICON, SHGFI_USEFILEATTRIBUTES = 0x100, 0, 1, 0x10
FILE_ATTRIBUTE_NORMAL = 0x80
LIMIT = 24          # (largest mean difference per color channel, out of 255, still the icon)


class SHFILEINFOW(ctypes.Structure):
    _fields_ = [("hIcon", wintypes.HICON), ("iIcon", ctypes.c_int),
                ("dwAttributes", wintypes.DWORD), ("szDisplayName", wintypes.WCHAR * 260),
                ("szTypeName", wintypes.WCHAR * 80)]


class ICONINFO(ctypes.Structure):
    _fields_ = [("fIcon", wintypes.BOOL), ("xHotspot", wintypes.DWORD),
                ("yHotspot", wintypes.DWORD), ("hbmMask", wintypes.HBITMAP),
                ("hbmColor", wintypes.HBITMAP)]


class BITMAP(ctypes.Structure):
    _fields_ = [("bmType", ctypes.c_long), ("bmWidth", ctypes.c_long),
                ("bmHeight", ctypes.c_long), ("bmWidthBytes", ctypes.c_long),
                ("bmPlanes", wintypes.WORD), ("bmBitsPixel", wintypes.WORD),
                ("bmBits", ctypes.c_void_p)]


class BITMAPINFOHEADER(ctypes.Structure):
    _fields_ = [("biSize", wintypes.DWORD), ("biWidth", ctypes.c_long),
                ("biHeight", ctypes.c_long), ("biPlanes", wintypes.WORD),
                ("biBitCount", wintypes.WORD), ("biCompression", wintypes.DWORD),
                ("biSizeImage", wintypes.DWORD), ("biXPelsPerMeter", ctypes.c_long),
                ("biYPelsPerMeter", ctypes.c_long), ("biClrUsed", wintypes.DWORD),
                ("biClrImportant", wintypes.DWORD)]


def _api():
    shell32, user32, gdi32 = ctypes.windll.shell32, ctypes.windll.user32, ctypes.windll.gdi32
    shell32.SHGetFileInfoW.argtypes = [wintypes.LPCWSTR, wintypes.DWORD,
                                       ctypes.POINTER(SHFILEINFOW), wintypes.UINT,
                                       wintypes.UINT]
    shell32.SHGetFileInfoW.restype = ctypes.c_size_t
    user32.PrivateExtractIconsW.argtypes = [wintypes.LPCWSTR, ctypes.c_int, ctypes.c_int,
                                            ctypes.c_int, ctypes.POINTER(wintypes.HICON),
                                            ctypes.POINTER(wintypes.UINT), wintypes.UINT,
                                            wintypes.UINT]
    user32.GetIconInfo.argtypes = [wintypes.HICON, ctypes.POINTER(ICONINFO)]
    user32.DestroyIcon.argtypes = [wintypes.HICON]
    user32.GetDC.restype = wintypes.HDC
    user32.ReleaseDC.argtypes = [wintypes.HWND, wintypes.HDC]
    user32.SendMessageTimeoutW.argtypes = [wintypes.HWND, wintypes.UINT, wintypes.WPARAM,
                                           wintypes.LPARAM, wintypes.UINT, wintypes.UINT,
                                           ctypes.POINTER(ctypes.c_size_t)]
    user32.GetWindowThreadProcessId.argtypes = [wintypes.HWND, ctypes.POINTER(wintypes.DWORD)]
    user32.IsWindowVisible.argtypes = [wintypes.HWND]
    user32.GetWindow.argtypes = [wintypes.HWND, wintypes.UINT]
    user32.GetWindow.restype = wintypes.HWND
    gdi32.GetObjectW.argtypes = [wintypes.HANDLE, ctypes.c_int, ctypes.c_void_p]
    gdi32.GetDIBits.argtypes = [wintypes.HDC, wintypes.HBITMAP, wintypes.UINT, wintypes.UINT,
                                ctypes.c_void_p, ctypes.c_void_p, wintypes.UINT]
    gdi32.DeleteObject.argtypes = [wintypes.HANDLE]
    ctypes.windll.ole32.CoInitialize(None)
    return shell32, user32, gdi32


def _picture(hicon, own=True):
    """An icon handle as an RGBA picture (and the handle destroyed when it's ours)."""
    _, user32, gdi32 = API
    info = ICONINFO()
    if not user32.GetIconInfo(hicon, ctypes.byref(info)):
        raise OSError("GetIconInfo failed")
    try:
        bm = BITMAP()
        gdi32.GetObjectW(info.hbmColor or info.hbmMask, ctypes.sizeof(bm), ctypes.byref(bm))
        w, h = bm.bmWidth, bm.bmHeight if info.hbmColor else bm.bmHeight // 2
        head = BITMAPINFOHEADER(ctypes.sizeof(BITMAPINFOHEADER), w, -h, 1, 32, 0, 0, 0, 0, 0, 0)
        buf = ctypes.create_string_buffer(w * h * 4)
        dc = user32.GetDC(None)
        try:
            gdi32.GetDIBits(dc, info.hbmColor, 0, h, buf, ctypes.byref(head), 0)
        finally:
            user32.ReleaseDC(None, dc)
        img = Image.frombuffer("RGBA", (w, h), buf.raw, "raw", "BGRA", 0, 1)
        if img.getextrema()[3][1] == 0:         # (no alpha: an old-style icon, use the mask)
            img.putalpha(255)
        return img.copy()
    finally:
        for b in (info.hbmColor, info.hbmMask):
            if b:
                gdi32.DeleteObject(b)
        if own:
            user32.DestroyIcon(hicon)


def shell_icon(path, small, known=True):
    """The icon the shell shows for a file (small 16 px or large 32 px at 100%)."""
    shell32 = API[0]
    info = SHFILEINFOW()
    flags = SHGFI_ICON | (SHGFI_SMALLICON if small else SHGFI_LARGEICON)
    if not known:
        flags |= SHGFI_USEFILEATTRIBUTES
    if not shell32.SHGetFileInfoW(path, FILE_ATTRIBUTE_NORMAL, ctypes.byref(info),
                                  ctypes.sizeof(info), flags) or not info.hIcon:
        raise OSError("SHGetFileInfo found no icon for " + path)
    return _picture(info.hIcon)


def resource_icon(path, size):
    """The program's first icon at one size, as Windows reads it from the file."""
    hicon, got = wintypes.HICON(), wintypes.UINT()
    n = API[1].PrivateExtractIconsW(path, 0, size, size, ctypes.byref(hicon),
                                    ctypes.byref(got), 1, 0)
    if n < 1 or not hicon:
        raise OSError("no %d px icon in %s" % (size, path))
    return _picture(hicon)


def main_window(pid):
    """The running program's visible top-level window that has no owner."""
    user32 = API[1]
    found = []
    proc = ctypes.WINFUNCTYPE(wintypes.BOOL, wintypes.HWND, wintypes.LPARAM)

    def each(hwnd, _):
        owner = wintypes.DWORD()
        user32.GetWindowThreadProcessId(hwnd, ctypes.byref(owner))
        if owner.value == pid and user32.IsWindowVisible(hwnd) and not user32.GetWindow(hwnd, 4):
            found.append(hwnd)
        return True
    user32.EnumWindows(proc(each), 0)
    if not found:
        raise OSError("no window of process %d" % pid)
    return found[0]


def window_icons(pid):
    """The window's big and small icons (handles owned by the program: not destroyed)."""
    hwnd = main_window(pid)
    out = []
    for name, kind in (("window, big", ICON_BIG), ("window, small", ICON_SMALL2)):
        got = ctypes.c_size_t()
        user32 = API[1]
        user32.SendMessageTimeoutW(hwnd, WM_GETICON, kind, 0, SMTO_ABORTIFHUNG, 5000,
                                   ctypes.byref(got))
        if not got.value:
            raise OSError("the window has no %s icon" % name.split(", ")[1])
        out.append((name, _picture(wintypes.HICON(got.value), own=False)))
    return out


def difference(img, ref):
    """Mean difference per color channel (0-255) of two pictures over white, as shown."""
    ref = ref.resize(img.size, Image.LANCZOS) if ref.size != img.size else ref
    a = Image.alpha_composite(Image.new("RGBA", img.size, "white"), img).convert("RGB")
    b = Image.alpha_composite(Image.new("RGBA", img.size, "white"), ref).convert("RGB")
    pa, pb = a.tobytes(), b.tobytes()
    return sum(abs(x - y) for x, y in zip(pa, pb)) / len(pa)


def check(path, ico, report_only=False, pid=None):
    frames = {im.size[0]: im for im in read_ico(ico)}
    unknown = shell_icon(os.path.join(tempfile.gettempdir(), "x.kz-no-such-type"), True,
                         known=False)
    if pid is not None:
        pictures = window_icons(pid)
    else:
        pictures = [("shell, small", shell_icon(path, True)),
                    ("shell, large", shell_icon(path, False))]
        pictures += [("%d px" % s, resource_icon(path, s)) for s in (16, 24, 32, 48)]
    bad = []
    for name, img in pictures:
        ref = frames.get(img.size[0]) or frames[max(frames)]
        d = difference(img, ref)
        blank = difference(img, unknown) < LIMIT if img.size == unknown.size else False
        ok = d < LIMIT and not blank
        sys.stdout.write("%-14s %3d px  difference %5.1f%s  %s\n" % (
            name, img.size[0], d, "  (Windows' icon for an unknown file)" if blank else "",
            "OK" if ok else ("differs" if report_only else "FAIL")))
        if not ok:
            bad.append(name)
    return bad


if __name__ == "__main__":
    if sys.platform != "win32":
        sys.exit("Windows only")
    API = _api()
    args = sys.argv[1:]
    if args[:1] == ["--png-copy"]:
        tmp = os.path.join(tempfile.mkdtemp(), "png-only.ico")
        frames = read_ico(args[1])
        frames[-1].save(tmp, sizes=[im.size for im in frames], append_images=frames[:-1])
        sys.stdout.write("Every size as PNG (before #247):\n")
        check(tmp, args[1], report_only=True)
        sys.exit(0)
    if args[:1] == ["--window"] and len(args) == 3:
        sys.stdout.write("The window of process %s:\n" % args[1])
        sys.exit(1 if check(None, args[2], pid=int(args[1])) else 0)
    if len(args) != 2:
        sys.exit(__doc__)
    sys.stdout.write("%s:\n" % args[0])
    if check(args[0], args[1]):
        sys.exit(1)
