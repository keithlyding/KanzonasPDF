"""OCR: recognize text on page images and add it as an invisible, searchable text layer.

Uses RapidOCR (Apache-2.0) on ONNX Runtime (MIT), so it works offline with nothing else to
install. The text is read with PP-OCRv6 small (REC_MODEL, fetched by tools/ocr_model.py and
bundled with the app), which reads Chinese, English and the accented letters of Spanish,
French, German, Portuguese and the Nordic languages; the model that comes with RapidOCR's
package (PP-OCRv3) has no ñ, ç, ê, œ, ö, ß, ø or å, and is used only when running from source
without the new one. RapidOCR's own models find the lines and turn them.

Rendering and PDF edits must happen on the GUI thread (PyMuPDF is not thread-safe):
recognize() renders each tile in the thread that calls it and hands it to a worker thread to
read (the engine, ONNX Runtime, no PyMuPDF).
"""

import math
import os
import sys
import threading
import time

import pymupdf

from .i18n import tr

OCR_DPI = 300
MAX_SIDE_PX = 13000     # 42x30in sheets still get ~300 dpi; the image is grayscale (1 byte/px)
TILE_PX = 1600          # OCR runs on overlapping tiles so small text keeps full resolution
OVERLAP_PX = 200        #   (and memory stays small) on big drawings
MIN_CONFIDENCE = 0.5
# Accuracy levels: the engine has no quality dial, so accuracy = how sharp the page image is.
ACCURACY_DPI = {"fast": 150, "normal": 300, "high": 400}
ACCURACY_LABELS = {"auto": tr("Auto (fast, redo sharper if needed)"),
                   "fast": tr("Fast (150 dpi: clean scans, normal-size text)"),
                   "normal": tr("Normal (300 dpi)"),
                   "high": tr("High (400 dpi, checks every orientation: small print, poor "
                              "scans)")}

# how much surer (the recognizer's confidence, 0..1) a line must read turned upside down to be
# taken as upside down on a page that reads the right way up (see _watch_turns)
_TURN_MARGIN = 0.1

ENGINE_IDLE_S = 120     # the engine (~65 MB) is let go this long after the last OCR job

REC_MODEL = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ocr_models",
                         "PP-OCRv6_rec_small.onnx")

_engine = None
_lock = threading.Lock()
_last_used = 0.0


def _get_engine():
    global _engine, _last_used
    with _lock:
        _last_used = time.monotonic()
        if _engine is None:
            import onnxruntime
            onnxruntime.disable_telemetry_events()
            _lean_sessions()
            from rapidocr_onnxruntime import RapidOCR
            _engine = RapidOCR(**engine_options())
            _watch_turns(_engine)
        return _engine


def engine_options():
    """RapidOCR's options: the text-reading model (REC_MODEL) when it's there."""
    return {"rec_model_path": REC_MODEL} if os.path.isfile(REC_MODEL) else {}


def session_module():
    """RapidOCR's module that makes ONNX Runtime's session options (None without RapidOCR):
    utils.infer_engine from RapidOCR 1.3 on, utils (one file) in 1.2."""
    try:
        from rapidocr_onnxruntime.utils import infer_engine
        return infer_engine
    except Exception:
        pass  # (a RapidOCR without it: the other place is tried)
    try:
        from rapidocr_onnxruntime import utils
    except Exception:
        return None
    return utils if hasattr(utils, "SessionOptions") else None


def _lean_sessions():
    """ONNX Runtime's sessions without the memory they keep between runs: RapidOCR already
    turns its memory arena off; the memory pattern (buffers planned and kept for each size
    of picture seen, and the pages' tiles and lines come in many sizes) goes off too."""
    module = session_module()
    if module is None:
        return
    base = module.SessionOptions
    if getattr(base, "kz_lean", False):
        return

    def lean():
        options = base()
        options.enable_cpu_mem_arena = False
        options.enable_mem_pattern = False
        return options
    lean.kz_lean = True
    module.SessionOptions = lean


def release_engine(idle=0.0):
    """Let the engine go (it's loaded again, in about a second, by the next job) once it has
    been unused for idle seconds; give the memory freed back to the system. True if let go."""
    global _engine
    with _lock:
        if _engine is None or time.monotonic() - _last_used < idle:
            return False
        _engine = None
    import gc
    gc.collect()
    trim_memory()
    return True


def trim_memory():
    """Give the memory OCR freed back to the system. On Linux the C library keeps what a
    thread freed for later (hundreds of MB after a big sheet's tiles); Windows and macOS give
    big blocks back by themselves."""
    if sys.platform.startswith("linux"):
        try:
            import ctypes
            ctypes.CDLL("libc.so.6").malloc_trim(0)
        except (OSError, AttributeError):
            pass  # (not glibc: memory goes back to the system on its own terms)


def _watch_turns(engine):
    """Note which lines the engine turned to read them. RapidOCR reads a line that is upside
    down (its angle classifier turns the line's picture) or standing up (a tall line is
    turned a quarter), but returns its corners as they lie in the picture, so the text layer
    would run the wrong way over it: see _reading_order."""
    crop, classify = getattr(engine, "get_crop_img_list", None), getattr(engine, "text_cls", None)
    if crop is None or classify is None:
        return

    def crop_list(img, dt_boxes):
        engine.kz_boxes = list(dt_boxes)
        return crop(img, dt_boxes)

    def classify_turns(img_list):
        out = classify(img_list)
        least = getattr(classify, "cls_thresh", 0.9)
        flips = ["180" in str(label) and float(conf) > least for label, conf in out[1]]
        engine.kz_flips = flips
        read = getattr(engine, "text_recognizer", None)
        turned = [i for i, f in enumerate(flips) if f]
        upright = getattr(engine, "kz_upright", None)
        if upright is None:
            upright = len(turned) * 2 < len(flips)
        if turned and read is not None and upright:
            # on a picture read mostly the right way up, a line it turned is read both ways
            # and stays upright unless turned reads clearly better: the classifier alone
            # takes a short word that still looks like letters upside down ("pump" for
            # "dwnd") for one, and the recognizer then reads both about as surely; a line
            # really upside down reads as nonsense the wrong way. (A picture mostly upside
            # down is read turned whole: read_page.)
            try:
                both, _t = read([img_list[i] for i in turned] + [out[0][i] for i in turned])
                for j, i in enumerate(turned):
                    if float(both[len(turned) + j][1]) < float(both[j][1]) + _TURN_MARGIN:
                        out[0][i] = img_list[i]
                        flips[i] = False
            except Exception:
                pass    # (the classifier's word stands)
        return out
    engine.get_crop_img_list = crop_list
    engine.text_cls = classify_turns


def _key(box):
    return tuple(round(float(v), 1) for p in box for v in p)


def _reading_order(box, flipped):
    """The line's corners in reading order (top-left, top-right, bottom-right, bottom-left
    of the text) from the picture's order, the way the engine read it: turned a quarter
    when it is tall (as RapidOCR does), and half a turn more when its classifier found it
    upside down."""
    box = [list(p) for p in box]
    w = int(max(math.dist(box[0], box[1]), math.dist(box[2], box[3])))
    h = int(max(math.dist(box[0], box[3]), math.dist(box[1], box[2])))
    k = (1 if w and h / w >= 1.5 else 0) + (2 if flipped else 0)
    return box[k:] + box[:k]


def _read(image, upright=None):
    """Run the engine on one image: [(box in reading order, text, confidence), ...]. upright:
    True when the image is known to read the right way up as a whole (a strip of one line
    cut from a page read already): a line the classifier turns stays upright unless it reads
    clearly better turned (see _watch_turns); None: judged from the image's own lines."""
    engine = _get_engine()
    engine.kz_boxes = engine.kz_flips = None
    engine.kz_upright = upright
    try:
        result, _ = engine(image)
    finally:
        engine.kz_upright = None
    boxes, flips = getattr(engine, "kz_boxes", None), getattr(engine, "kz_flips", None)
    turned = {}
    if boxes and flips and len(boxes) == len(flips):
        turned = {_key(b): f for b, f in zip(boxes, flips)}
    return [(_reading_order(box, turned.get(_key(box), False)), text, conf)
            for box, text, conf in result or []]


class Rendering:
    """A page to read, tile by tile, plus the mapping from image pixels back to displayed page
    coordinates. Only the page's display list is kept (made once): each tile is rendered from
    it when it's read (tile()), so a big sheet never sits in memory as one picture (an ARCH E
    sheet at 300 dpi is over 100 MB in gray). Rendering is PyMuPDF work: make it and call
    tile() on the GUI thread (see recognize)."""

    def __init__(self, page, extra_rotation=0, dpi=OCR_DPI, displaylist=None):
        r = page.rect                                   # displayed (rotated) page size
        scale = min(dpi / 72, MAX_SIDE_PX / max(r.width, r.height))
        self.dpi = dpi
        m = pymupdf.Matrix(scale, scale) * pymupdf.Matrix(extra_rotation)
        # the display list holds the page with its own rotation applied (as get_pixmap does),
        # then our matrix
        box = (r * m).irect                              # the whole image, transformed space
        self.width, self.height = box.width, box.height
        self._m = m
        self._dl = displaylist if displaylist is not None else \
            page.get_displaylist(annots=False)
        self._to_display = ~m
        self._shift = pymupdf.Point(box.tl)              # image origin in transformed space
        self.scale = scale

    def to_display(self, x, y):
        return (pymupdf.Point(x, y) + self._shift) * self._to_display

    def tile(self, x0, y0, w=TILE_PX, h=TILE_PX):
        """The image's pixels x0..x0+w, y0..y0+h (cut at its edges), gray, as a numpy array:
        those of the whole page's image (a scan's exactly; a drawn line's edge pixels can be a
        few gray levels off, as MuPDF antialiases a line cut at the tile's edge)."""
        import numpy as np
        w, h = min(w, self.width - x0), min(h, self.height - y0)
        sx, sy = int(self._shift.x), int(self._shift.y)
        want = pymupdf.IRect(sx + x0, sy + y0, sx + x0 + w, sy + y0 + h)
        pm = self._dl.get_pixmap(matrix=self._m, colorspace=pymupdf.csGRAY, alpha=False,
                                 clip=pymupdf.Rect(want) * self._to_display)
        got = np.frombuffer(pm.samples_mv, np.uint8).reshape(pm.height, pm.stride)[:, :pm.width]
        if (pm.x, pm.y, pm.width, pm.height) == (want.x0, want.y0, w, h):
            return got.copy()
        # (the clip, rounded to pixels, may reach a pixel further: the wanted ones out of it)
        out = np.full((h, w), 255, np.uint8)
        dx, dy = pm.x - want.x0, pm.y - want.y0
        ax, ay = max(0, dx), max(0, dy)
        bx, by = min(w, dx + pm.width), min(h, dy + pm.height)
        if bx > ax and by > ay:
            out[ay:by, ax:bx] = got[ay - dy:by - dy, ax - dx:bx - dx]
        return out

    @property
    def image(self):
        """The whole page's image (small pages, tests); None once released."""
        if self._dl is None:
            return None
        return self.tile(0, 0, self.width, self.height)

    def release(self):
        """Drop the page's display list once it's been read: only the coordinate mapping is
        needed to place the text, so a long batch doesn't keep every page in memory."""
        self._dl = None

    @property
    def png(self):
        """Whole image as PNG (small pages / tests)."""
        img = self.image
        pm = pymupdf.Pixmap(pymupdf.csGRAY, img.shape[1], img.shape[0], img.tobytes(), False)
        return pm.tobytes("png")


def _starts(length):
    step = TILE_PX - OVERLAP_PX
    starts = list(range(0, max(1, length - OVERLAP_PX), step)) or [0]
    return starts


# The standard PDF fonts' letters, Helvetica, Times and Courier (thousandths of the type size),
# ASCII space to tilde: their widths, and the blank on their left and right (side bearings),
# to tell where the gaps seen between words fall in the text and how wide a gap two letters
# leave without a space ("1:" leaves a wide one). A line is matched with the one whose
# proportions fit it best (Courier's letters are all as wide). (Tables, not PyMuPDF: tiles
# are read on worker threads.)
_HELV = [278, 278, 355, 556, 556, 889, 667, 191, 333, 333, 389, 584, 278, 333, 278, 278,
         556, 556, 556, 556, 556, 556, 556, 556, 556, 556, 278, 278, 584, 584, 584, 556,
         1015, 667, 667, 722, 722, 667, 611, 778, 722, 278, 500, 667, 556, 833, 722, 778,
         667, 778, 722, 667, 611, 722, 667, 944, 667, 667, 611, 278, 278, 278, 469, 556,
         333, 556, 556, 500, 556, 556, 278, 556, 556, 222, 222, 500, 222, 833, 556, 556,
         556, 556, 333, 500, 278, 556, 500, 722, 500, 500, 500, 334, 260, 334, 584]
_HELV_LEFT = [0, 124, 52, 14, 33, 29, 52, 48, 73, 38, 40, 50, 87, 46, 87, -8, 43, 102, 34, 32,
              28, 35, 43, 46, 37, 38, 110, 110, 45, 50, 50, 77, 34, 17, 79, 48, 89, 90, 90,
              44, 83, 100, 17, 79, 80, 75, 76, 38, 91, 38, 93, 48, 21, 85, 30, 22, 22, 13,
              28, 64, -8, 23, 44, -22, 22, 42, 54, 31, 26, 40, 18, 35, 70, 66, -18, 58, 68,
              70, 70, 36, 54, 26, 69, 34, 14, 65, 10, 6, 17, 20, 31, 43, 100, 29, 75]
_HELV_RIGHT = [0, 70, 50, 14, 31, 30, 30, 49, 42, 77, 46, 50, 86, 49, 87, -6, 49, 209, 45, 50,
               36, 43, 43, 36, 43, 47, 64, 63, 50, 50, 45, 47, 64, 14, 44, 45, 55, 54, 32, 69,
               78, 84, 74, 9, 23, 72, 76, 36, 50, 36, 43, 46, 18, 77, 22, 15, 18, 6, 28, 28,
               -6, 69, 44, -22, 102, 21, 33, 23, 61, 43, 20, 75, 70, 72, 69, -2, 70, 71, 69,
               46, 33, 61, 12, 41, 24, 74, 14, 14, 27, 22, 43, 58, 100, 72, 76]

_TIRO = [250, 333, 408, 500, 500, 833, 778, 180, 333, 333, 500, 564, 250, 333, 250, 278, 500,
        500, 500, 500, 500, 500, 500, 500, 500, 500, 278, 278, 564, 564, 564, 444, 921,
        722, 667, 667, 722, 611, 556, 722, 722, 333, 389, 722, 611, 889, 722, 722, 556,
        722, 667, 556, 611, 722, 722, 944, 722, 722, 611, 333, 278, 333, 469, 500, 333,
        444, 500, 444, 500, 444, 333, 500, 500, 278, 278, 500, 278, 778, 500, 500, 500,
        500, 333, 389, 278, 500, 500, 722, 500, 500, 444, 480, 200, 480, 541]
_TIRO_LEFT = [0, 130, 77, 5, 44, 61, 42, 48, 48, 29, 69, 30, 56, 39, 70, -9, 24, 111, 30, 43,
             12, 32, 34, 20, 56, 30, 81, 80, 76, 30, 76, 68, 116, 15, 17, 28, 16,
             12, 12, 32, 19, 18, 10, 34, 12, 12, 12, 34, 16, 34, 17, 42, 17, 14,
             16, 5, 10, 22, 9, 88, -9, 34, 25, 2, 19, 37, 3, 25, 27, 25, 20, 28, 9,
             16, -70, 7, 19, 16, 16, 29, 5, 24, 5, 51, 13, 9, 19, 21, 17, 14, 27,
             100, 67, 130, 42]
_TIRO_RIGHT = [0, 95, 77, 4, 43, 61, 28, 47, 29, 48, 68, 30, 55, 48, 69, -9, 24, 106, 25, 69,
              28, 62, 32, 51, 55, 41, 86, 59, 76, 30, 76, 30, 112, 16, 74, 34, 37,
              14, 10, 13, 20, 18, 19, -1, 13, 26, 15, 34, 14, 21, 8, 65, 18, 17,
              25, 12, 18, 19, 14, 34, -9, 88, 25, 1, 91, 2, 32, 32, 9, 20, -50,
              30, 13, 25, 84, -5, 21, 3, 15, 30, 30, 12, -2, 41, -1, 21, 23, 28,
              21, 25, 26, 130, 67, 100, 40]
_COUR = [600, 600, 600, 600, 600, 600, 600, 600, 600, 600, 600, 600, 600, 600, 600, 600, 600,
        600, 600, 600, 600, 600, 600, 600, 600, 600, 600, 600, 600, 600, 600, 600, 600,
        600, 600, 600, 600, 600, 600, 600, 600, 600, 600, 600, 600, 600, 600, 600, 600,
        600, 600, 600, 600, 600, 600, 600, 600, 600, 600, 600, 600, 600, 600, 600, 600,
        600, 600, 600, 600, 600, 600, 600, 600, 600, 600, 600, 600, 600, 600, 600, 600,
        600, 600, 600, 600, 600, 600, 600, 600, 600, 600, 600, 600, 600, 600]
_COUR_LEFT = [0, 235, 140, 87, 108, 84, 100, 230, 289, 142, 108, 67, 130, 67, 221, 108, 108,
             108, 79, 91, 100, 91, 131, 100, 108, 131, 221, 134, 60, 46, 66, 129,
             100, 4, 38, 58, 38, 38, 38, 58, 48, 108, 79, 38, 58, 6, 17, 46, 38,
             46, 38, 87, 67, 35, 4, 15, 35, 46, 98, 275, 108, 150, 108, -17, 150,
             67, 17, 79, 58, 58, 100, 58, 38, 87, 142, 58, 87, 6, 48, 67, 17, 58,
             79, 98, 38, 38, 25, 25, 46, 46, 110, 192, 275, 192, 87]
_COUR_RIGHT = [0, 234, 140, 86, 107, 85, 116, 230, 136, 283, 107, 66, 251, 66, 220, 107, 107,
              107, 116, 96, 116, 95, 84, 116, 107, 84, 220, 244, 72, 45, 66, 107,
              116, 3, 53, 60, 74, 74, 74, 32, 44, 107, 11, 22, 53, 1, 32, 45, 95,
              45, 5, 86, 66, 34, 3, 14, 34, 45, 97, 149, 107, 274, 107, -18, 274,
              53, 53, 59, 11, 74, 53, 32, 43, 86, 134, 53, 86, 1, 54, 66, 53, 11,
              53, 97, 95, 53, 24, 24, 45, 45, 105, 191, 274, 191, 86]
# (name: widths, left and right bearings, a space's width)
_MODELS = (("helv", _HELV, _HELV_LEFT, _HELV_RIGHT), ("tiro", _TIRO, _TIRO_LEFT, _TIRO_RIGHT),
           ("cour", _COUR, _COUR_LEFT, _COUR_RIGHT))


def _width(c):
    o = ord(c)
    return _HELV[o - 32] if 32 <= o <= 126 else 556


def _metrics(c, widths, left, right):
    o = ord(c)
    if 32 <= o <= 126:
        return widths[o - 32], left[o - 32], right[o - 32]
    return widths[16], 40, 40                  # (another letter: as wide as a digit)


def _despeckled(ink, most, letters):
    """ink without the specks no more than most pixels across when it sits on a shaded
    (halftone) background, whose dots fill the gaps between words: many more specks than
    the line has letters (any thread). On paper it's left as it is: the bits of letters a
    poor copy breaks up are specks too, and the gaps between them aren't spaces."""
    try:
        import cv2
    except ImportError:
        return ink                           # (without OpenCV: the gaps as they are)
    import numpy as np
    count, labels, stats, _c = cv2.connectedComponentsWithStats(ink.astype(np.uint8), 8)
    if count <= 1:
        return ink
    small = (stats[:, cv2.CC_STAT_WIDTH] <= most) & (stats[:, cv2.CC_STAT_HEIGHT] <= most)
    small[0] = False
    if small.sum() < 2 * letters:
        return ink
    return ink & ~small[labels]


def _cut_rule(ink):
    """ink without the end of a line drawn under the text that the box's left or right edge
    takes in ("Name: ____": a sliver of the line after the colon, which would be a piece of
    a word of its own, and the gap before it a space: "Name :"): low and thin ink at the
    box's side, below the letters' baseline (any thread)."""
    try:
        import cv2
    except ImportError:
        return ink
    import numpy as np
    h, w = ink.shape
    count, labels, stats, _c = cv2.connectedComponentsWithStats(ink.astype(np.uint8), 8)
    cut = np.zeros(count, bool)
    for k in range(1, count):
        x, y, cw, ch, _area = stats[k]
        if (x == 0 or x + cw >= w) and y >= 0.75 * h and ch <= 0.15 * h:
            cut[k] = True
    return ink & ~cut[labels] if cut.any() else ink


def _spaced(gray, box, text):
    """text with the spaces between words that the engine dropped put back ("GENERALNOTES"
    for "GENERAL NOTES": it often reads a line of English that way), from the gaps seen
    between the words in the picture. gray: the pixels the box is in (any thread: numpy
    only). Spaces it read are kept; a line it spaced as the picture shows is left alone."""
    import numpy as np
    (ax, ay), (bx, by) = box[0], box[1]                  # top edge, in reading order
    if abs(by - ay) > 0.1 * abs(bx - ax) or bx == ax:
        return text                    # (only lines running level: across or upside down)
    words = text.split()
    if not words or not any(c.isalnum() for c in text):
        return text
    xs, ys = [p[0] for p in box], [p[1] for p in box]
    left, right = max(0, int(min(xs))), min(gray.shape[1], int(np.ceil(max(xs))))
    top, bottom = max(0, int(min(ys))), min(gray.shape[0], int(np.ceil(max(ys))))
    tall = bottom - top
    if tall < 6 or right - left < 2 * tall:
        return text
    g = gray[top:bottom, left:right]
    if bx < ax:
        g = g[::-1, ::-1]                      # (upside down: turned to read)
    paper, dark = float(np.percentile(g, 90)), float(np.percentile(g, 2))
    if paper - dark < 40:
        return text
    ink = _cut_rule(_despeckled(g < (paper + dark) / 2, max(2, int(0.15 * tall)),
                                sum(len(w) for w in words)))
    rows = np.nonzero(ink.any(axis=1))[0]
    if not len(rows):
        return text
    cols = ink.any(axis=0)
    inked = np.nonzero(cols)[0]
    if len(inked) < 2:
        return text
    cols = cols[inked[0]:inked[-1] + 1]
    tall = rows[-1] - rows[0] + 1             # the letters' own height, not the box's
    runs, start = [], None                     # blank runs inside the line: [start, end)
    for i, v in enumerate(cols):
        if not v and start is None:
            start = i
        elif v and start is not None:
            runs.append((start, i))
            start = None
    if not runs:
        return text
    # gaps that may be between words: well wider than the gaps between letters, and a fair
    # part of the letters' height (a space is about a quarter of an em; capitals are 0.7 em
    # tall, a line with ascenders and descenders 0.9)
    letter_gap = float(np.median([b - a for a, b in runs]))
    gaps = [(a, b) for a, b in runs if b - a >= max(0.2 * tall, 2.5 * letter_gap)]
    if len(gaps) <= len(words) - 1:
        return text
    edges = [0] + [x for gap in gaps for x in gap] + [len(cols)]
    pieces = np.array([edges[i + 1] - edges[i] for i in range(0, len(edges), 2)], float)
    letters = "".join(words)
    n = len(letters)
    if n < len(pieces):
        return text
    read, k = set(), 0
    for w in words[:-1]:                       # the spaces it read
        k += len(w)
        read.add(k)
    ok = np.triu(np.ones((n + 1, n + 1), bool), 1)
    # not starting a piece where it read a space costs a little: a near tie goes its way
    off = np.array([0.0 if a in read else 1.0 for a in range(n + 1)])

    def fit(units, scale, nudge):
        """Each piece of ink gets a run of letters as wide as it is, all fitted at once (a
        running total would carry one word's error into the next): (the letters before
        each gap, in order; how far off the fit is)."""
        run = units * scale
        cost = np.full(n + 1, np.inf)
        cost[0] = 0.0
        back = []
        for j, piece in enumerate(pieces):
            step = np.where(ok, cost[:, None] + (run - piece) ** 2 +
                            (nudge * off[:, None] if j else 0.0), np.inf)
            back.append(np.argmin(step, axis=0))
            cost = step[back[-1], np.arange(n + 1)]
        cuts, b = [], n
        for j in range(len(pieces) - 1, 0, -1):
            b = int(back[j][b])
            cuts.append(b)
        return cuts[::-1], float(cost[n])

    best = None
    for _name, widths, left, right in _MODELS:
        adv, lsb, rsb = (np.array(v, float) for v in
                         zip(*(_metrics(c, widths, left, right) for c in letters)))
        at = np.concatenate([[0], np.cumsum(adv)])
        # units[a, b]: how wide the ink of letters a..b-1 is (thousandths of the type size)
        units = at[None, :] - at[:, None] - np.concatenate([lsb, [0]])[:, None] - \
            np.concatenate([[0], rsb])[None, :]
        scale = pieces.sum() / max(1.0, units[0, n])
        for _again in range(2):                # (the scale again from the letters' runs)
            cuts, cost = fit(units, scale, (0.3 * float(adv.mean()) * scale) ** 2)
            bounds = [0] + cuts + [n]
            drawn = sum(units[bounds[i], bounds[i + 1]] for i in range(len(pieces)))
            scale = pieces.sum() / max(1.0, drawn)       # pixels per thousandth of the size
        # (Helvetica's proportions unless another font's fit better by more than chance:
        # on a short line a wrong one can fit about as well)
        if best is None or cost < 0.85 * best[0]:
            best = (cost, cuts, scale, lsb, rsb, widths[0])
    _cost, cuts, scale, lsb, rsb, space = best
    # a gap is a space when it's clearly wider than the two letters leave without one (their
    # side bearings) and half a space more; on a line it spaced, also nearly as wide as the
    # narrowest space it read
    spaced = [b - a for (a, b), k in zip(gaps, cuts) if k in read]
    least = 0.8 * min(spaced) if spaced else 0
    out = set(read)
    for (a, b), k in zip(gaps, cuts):
        if 0 < k < n and b - a >= max(least, (rsb[k - 1] + lsb[k] + 0.5 * space) * scale):
            out.add(k)
    out = sorted(out)
    return " ".join(letters[a:b] for a, b in zip([0] + out, out + [None]))


EDGE_PX = 6             # a line this close to a tile's inner edge (or a third of its height, if
                        # more: the engine's box stops short of the ink) was cut by it


def _read_tile(tile, tx, ty, x0, y0, xs, ys):
    """Read one tile (any thread: no PyMuPDF here): (its lines, the pieces of lines its inner
    edges cut), in whole-image pixels. Each whole line once: the tile that holds its centre
    outside the shared overlap keeps it. A line longer than the overlap is cut by a tile's
    edge, and each tile reads its piece ("December 1, 202" and "ber 1, 2026"): those are read
    again whole (_rejoin)."""
    import numpy as np
    result = _read(np.ascontiguousarray(np.stack([tile] * 3, axis=-1)))
    h, w = tile.shape[:2]
    lo_x = x0 + (OVERLAP_PX / 2 if tx > 0 else 0)
    hi_x = x0 + TILE_PX - (OVERLAP_PX / 2 if tx < len(xs) - 1 else 0)
    lo_y = y0 + (OVERLAP_PX / 2 if ty > 0 else 0)
    hi_y = y0 + TILE_PX - (OVERLAP_PX / 2 if ty < len(ys) - 1 else 0)
    out, cut = [], []
    for box, text, conf in result:
        bx = [p[0] for p in box]
        by = [p[1] for p in box]
        near = max(EDGE_PX, (min(max(bx) - min(bx), max(by) - min(by))) / 3)
        across = (tx > 0 and min(bx) <= near) or (tx < len(xs) - 1 and max(bx) >= w - near)
        down = (ty > 0 and min(by) <= near) or (ty < len(ys) - 1 and max(by) >= h - near)
        try:
            text = _spaced(tile, box, text)
        except Exception:
            pass        # (spaces are a nicety: the line as the engine read it)
        box = [[p[0] + x0, p[1] + y0] for p in box]
        cx = sum(p[0] for p in box) / 4
        cy = sum(p[1] for p in box) / 4
        mine = lo_x <= cx < hi_x and lo_y <= cy < hi_y
        if across or down:
            # (kept with its piece of the line: what's written if it can't be read whole)
            cut.append((min(bx) + x0, min(by) + y0, max(bx) + x0, max(by) + y0, across,
                        (box, text, conf) if mine else None))
        elif mine:
            out.append((box, text, conf))
    return out, cut


def _rejoin(cut, lines):
    """The places to read again whole: the pieces tiles' edges cut, those of one line joined
    (side by side on a row, or its top and bottom halves), less those a tile read whole
    already (a line cut by one tile's edge lies whole in its neighbour's overlap). Rectangles
    (x0, y0, x1, y1, the pieces' own readings to keep if it can't be read whole) in
    whole-image pixels."""
    # [x0, y0, x1, y1, cut by a side edge, readings]
    groups = [list(r[:5]) + [[r[5]] if r[5] else []] for r in cut]
    joined = True
    while joined:
        joined = False
        for i in range(len(groups)):
            for j in range(i + 1, len(groups)):
                a, b = groups[i], groups[j]
                tall = max(a[3] - a[1], b[3] - b[1])
                over_y = min(a[3], b[3]) - max(a[1], b[1])
                over_x = min(a[2], b[2]) - max(a[0], b[0])
                # pieces side by side on one row, or (cut by a top or bottom edge) a line's
                # top and bottom halves
                row = over_y >= 0.5 * min(a[3] - a[1], b[3] - b[1]) and over_x >= -tall
                halves = not (a[4] and b[4]) and \
                    over_x >= 0.5 * min(a[2] - a[0], b[2] - b[0]) and over_y >= -0.5 * tall
                if row or halves:
                    groups[i] = [min(a[0], b[0]), min(a[1], b[1]), max(a[2], b[2]),
                                 max(a[3], b[3]), a[4] and b[4], a[5] + b[5]]
                    del groups[j]
                    joined = True
                    break
            if joined:
                break

    return [tuple(g[:4]) + (g[5],) for g in groups if not _covered(g, lines)]


def _covered(g, lines):
    """True when a line in lines covers most of the rectangle g (x0, y0, x1, y1...)."""
    area = max(1.0, (g[2] - g[0]) * (g[3] - g[1]))
    for box, _text, _conf in lines:
        xs, ys = [p[0] for p in box], [p[1] for p in box]
        ox = min(g[2], max(xs)) - max(g[0], min(xs))
        oy = min(g[3], max(ys)) - max(g[1], min(ys))
        if ox > 0 and oy > 0 and ox * oy >= 0.6 * area:
            return True
    return False


def _read_strip(strip, x0, y0, where):
    """The line in where (x0, y0, x1, y1: whole-image pixels) read again from strip, its pixels
    (no more above and below than the line's box: a neighbour's letters in it spoil the
    reading), as one line (any thread: no PyMuPDF here): [(box, text, confidence)], or []."""
    import numpy as np
    h, w = strip.shape[:2]
    if h < 4 or w < 4:
        return []
    # paper added on the right until it's much wider than tall: the engine then reads it as
    # one line (otherwise it looks for lines in it, and on a short one finds its words)
    paper = int(np.percentile(strip, 90))
    wide = max(w, int(9 * h))
    padded = np.full((h, wide), paper, np.uint8)
    padded[:, :w] = strip
    try:
        result = _read(np.ascontiguousarray(np.stack([padded] * 3, axis=-1)), upright=True)
    except Exception:
        return []        # (the line stays as the tiles read it, in pieces: not lost)
    if len(result) != 1:
        return []
    box, text, conf = result[0]
    text = text.strip()
    gx0, gy0, gx1, gy1 = where[0] - x0, where[1] - y0, where[2] - x0, where[3] - y0
    corners = ((gx0, gy0), (gx1, gy0), (gx1, gy1), (gx0, gy1))
    if box[0][0] > box[1][0]:                  # (read turned upside down)
        corners = corners[2:] + corners[:2]
    box = [list(c) for c in corners]
    try:
        text = _spaced(strip, box, text)
    except Exception:
        pass        # (as in _read_tile)
    return [([[p[0] + x0, p[1] + y0] for p in box], text, conf)]


def recognize(rendering, cancelled=lambda: False, executor=None, wait=None):
    """OCR the page tile by tile and merge the results: [(box, text, confidence), ...] in
    whole-image pixel coordinates. Each tile is rendered here, in the calling thread (the GUI
    thread: PyMuPDF), and read in executor (a worker thread; none: here) while the next one
    is rendered; wait(future) waits for a tile's reading (default: future.result()), e.g.
    keeping the window responsive. Only a tile or two are in memory at a time."""
    if not isinstance(rendering, Rendering):          # PNG bytes (older callers)
        return _read(rendering)
    return drive(recognize_steps(rendering, cancelled, executor), wait)


def drive(steps, wait=None, show=None):
    """Run a recognize_steps or read_page generator to its end here: wait(future) for each
    future it yields (default: future.result()), show(text) for each text. Returns what it
    returns."""
    try:
        ev = next(steps)
        while True:
            if isinstance(ev, str):
                if show is not None:
                    show(ev)
            else:
                (wait or (lambda f: f.result()))(ev)
            ev = next(steps)
    except StopIteration as done:
        return done.value


def recognize_steps(rendering, cancelled=lambda: False, executor=None):
    """recognize() as a generator, for a caller that keeps its window alive its own way
    (Batch processing's slices): each tile is rendered in the thread running the generator
    (PyMuPDF) and read in executor (none: right here, yielding nothing); while a reading isn't
    done its future is yielded (come back in a moment). Returns the lines, as recognize(): what
    was read so far when cancelled() says so."""
    xs, ys = _starts(rendering.width), _starts(rendering.height)
    out, cut = [], []
    pending = None

    def result(fut):
        while not fut.done():
            if cancelled():
                return None
            yield fut
        return fut.result()
    for ty, y0 in enumerate(ys):
        for tx, x0 in enumerate(xs):
            if cancelled():
                return out
            tile = rendering.tile(x0, y0)
            if tile.min() > 200:                      # blank paper: nothing to read
                continue
            args = (tile, tx, ty, x0, y0, xs, ys)
            if executor is None:
                got, pieces = _read_tile(*args)
                out += got
                cut += pieces
                continue
            fut = executor.submit(_read_tile, *args)
            if pending is not None:                   # (read while this one was rendered)
                got = yield from result(pending)
                if got is None:
                    return out
                out += got[0]
                cut += got[1]
            pending = fut
    if pending is not None:
        got = yield from result(pending)
        if got is None:
            return out
        out += got[0]
        cut += got[1]
    # lines the tiles' edges cut: each read again whole, from a strip around it
    for g in _rejoin(cut, out):
        if cancelled():
            return out
        tall = g[3] - g[1]
        sx0, sy0 = max(0, int(g[0] - 0.3 * tall)), max(0, int(g[1]))
        sx1 = min(rendering.width, int(g[2] + 0.3 * tall) + 1)
        sy1 = min(rendering.height, int(g[3]) + 1)
        strip = rendering.tile(sx0, sy0, sx1 - sx0, sy1 - sy0)
        if executor is None:
            got = _read_strip(strip, sx0, sy0, g[:4])
        else:
            got = yield from result(executor.submit(_read_strip, strip, sx0, sy0, g[:4]))
            if got is None:
                return out
        if not got:
            got = sorted(g[4], key=lambda r: (r[0][0][1], r[0][0][0]))   # (its pieces, then)
        for box, text, conf in got:          # (a line a tile read whole isn't read twice)
            xs, ys = [p[0] for p in box], [p[1] for p in box]
            if not _covered((min(xs), min(ys), max(xs), max(ys)), out):
                out.append((box, text, conf))
    return out


def read_page(doc, i, accuracy="auto", cancelled=lambda: False, executor=None):
    """Read page i of doc the way Recognize text (OCR) does, for it and for Batch
    processing: at the accuracy's resolution (never above the scan's own); with Auto, again
    sharper when the text came out small or unclear; turned when it reads upside down or
    sideways (High: every turn tried), keeping the better reading. A generator (see
    recognize_steps): yields a reading's future while it's being read and a text saying what
    it does next; returns (results, rendering) for add_text_layer, or None when cancelled.
    Every reading of the page is drawn from one display list, made here and let go at the
    end (the rendering returned keeps only its coordinates)."""
    lists = []

    def to_read(dpi, turn=0):
        if not lists:
            lists.append(doc[i].get_displaylist(annots=False))
        return Rendering(doc[i], turn, dpi=dpi, displaylist=lists[0])

    def read(rendering):
        res = yield from recognize_steps(rendering, cancelled, executor)
        return None if cancelled() else res
    try:
        dpi = page_dpi(doc[i], ACCURACY_DPI.get(accuracy, ACCURACY_DPI["fast"]))
        best = to_read(dpi)
        res = yield from read(best)
        if res is None:
            return None
        sharper = page_dpi(doc[i], ACCURACY_DPI["high"])
        if accuracy == "auto" and sharper > dpi and needs_sharper(res, best):
            yield tr("Page {page}: small or unclear text, recognizing again at higher "
                     "resolution...").format(page=i + 1)
            dpi = sharper
            best = to_read(dpi)
            res = yield from read(best)
            if res is None:
                return None
        turn = 0
        if upside_down(res):
            # scanned upside down: read it turned upright too (lines the engine wasn't sure
            # about read right then), keep the better reading
            yield tr("Page {page}: upside down, recognizing it turned...").format(page=i + 1)
            r = to_read(dpi, 180)
            alt = yield from read(r)
            if alt is None:
                return None
            if score(alt) >= score(res):
                best, res, turn = r, alt, 180
        turns = (90, 180, 270) if accuracy == "high" else \
            ((90, 270) if mostly_vertical(res) else ())
        if turns:
            # sideways or upside-down text: try other turns, keep the best
            yield tr("Page {page}: checking other orientations...").format(page=i + 1)
            for extra in turns:
                if extra == turn:
                    continue
                r = to_read(dpi, extra)
                alt = yield from read(r)
                if alt is None:
                    return None
                # switch only for a clear win: the engine already reads turned text, so
                # near-equal scores are noise and the upright layout is better
                if score(alt) > 1.25 * score(res) + 5:
                    best, res = r, alt
        best.release()                  # keep the text, not the page
        return res, best
    finally:
        lists.clear()


def job_done():
    """After an OCR job (Recognize text, a batch): the memory the tiles took back to the
    system now, the engine's once it's been unused a while (the next job soon after reuses
    it)."""
    trim_memory()
    try:
        from PySide6.QtCore import QCoreApplication, QTimer
        if QCoreApplication.instance() is not None:
            QTimer.singleShot(int(ENGINE_IDLE_S * 1000) + 1000,
                              lambda: release_engine(ENGINE_IDLE_S))
    except Exception:
        pass  # (no timer here: the engine stays loaded until the program ends)


def _good(results):
    return [r for r in results if r[1].strip() and float(r[2]) >= MIN_CONFIDENCE]


def mostly_vertical(results):
    """True if most recognized lines are taller than wide, i.e. the text is sideways."""
    tall = wide = 0
    for box, text, _ in _good(results):
        if len(text.strip()) < 3:
            continue
        w = max(p[0] for p in box) - min(p[0] for p in box)
        h = max(p[1] for p in box) - min(p[1] for p in box)
        if h > 1.5 * w:
            tall += 1
        else:
            wide += 1
    return tall > wide


def upside_down(results):
    """True if most recognized lines run right to left in the image: the page was scanned
    upside down."""
    turned = upright = 0
    for box, text, _ in _good(results):
        if len(text.strip()) < 3:
            continue
        dx, dy = box[1][0] - box[0][0], box[1][1] - box[0][1]
        if abs(dx) > abs(dy):
            if dx < 0:
                turned += 1
            else:
                upright += 1
    return turned > upright


def native_dpi(page):
    """Resolution of the scan on a page (its largest image), or None for pages without one.
    Rendering above it adds no detail, only blur, and makes OCR worse."""
    best = None
    try:
        for info in page.get_image_info():
            bbox = pymupdf.Rect(info["bbox"])
            if bbox.is_empty or not info.get("width"):
                continue
            area = bbox.width * bbox.height
            if best is None or area > best[0]:
                dpi = min(info["width"] * 72 / bbox.width, info["height"] * 72 / bbox.height)
                best = (area, dpi)
    except Exception:
        return None
    if best is None or best[0] < 0.5 * page.rect.width * page.rect.height:
        return None                       # no scan covering most of the page
    return best[1]


def page_dpi(page, wanted):
    """The resolution to render at: the wanted one, but never above the scan's own."""
    native = native_dpi(page)
    return min(wanted, max(150, round(native))) if native else wanted


def needs_sharper(results, rendering):
    """Auto accuracy: after a fast pass, is a sharper pass worth it? Yes when the text came
    out small (about 7 pt or less) or the engine was unsure."""
    good = _good(results)
    if not results:
        return True
    if len(good) < 0.7 * len(results):
        return True
    heights = sorted(min(math.dist(b[0], b[3]), math.dist(b[0], b[1])) for b, _, _ in good)
    # 15 px at 150 dpi is ~7 pt text: below that, a sharper image reads it better
    if heights and heights[len(heights) // 2] < 15 * rendering.dpi / 150:
        return True
    conf = [float(c) for _, _, c in good]
    return bool(conf) and sum(conf) / len(conf) < 0.85


def score(results):
    return sum(float(c) * len(t.strip()) for _, t, c in _good(results))


def _gbk_ok(text):
    """MuPDF's built-in Chinese font (china-s) writes text in the GBK character set: Chinese,
    Japanese kana, Greek and Russian letters, pinyin's accented letters; anything else is
    lost."""
    try:
        text.encode("gbk")
        return True
    except UnicodeEncodeError:
        return False


def _layer_font(page, text, embedded):
    """(font name, Font or None) to write a line of the text layer with. Helvetica writes only
    Western letters (anything else comes out as dots), and MuPDF's built-in Chinese font
    (not embedded: the text is never shown) only GBK's (_gbk_ok), without most letters of
    Polish, Czech, Hungarian or Turkish (Ł, ę, ř, ů, ő, ş, ğ...) or Greek's accented vowels:
    such a line goes in with an installed font that has them all (text_edit.BROAD_FONTS),
    embedded, and its name added to embedded (Save then keeps only the glyphs used)."""
    from .text_edit import _broad_font, _winansi_ok
    if _winansi_ok(text):
        return "helv", None
    if _gbk_ok(text):
        return "china-s", None
    got = _broad_font(page, text)
    if got is None:
        return "china-s", None          # (no installed font has them all: the most it can)
    name, font, _source = got
    embedded.append(name)
    return name, font


def add_text_layer(page, results, rendering, embedded=None):
    """Insert recognized lines as invisible text (render mode 3) exactly where they appear.
    embedded: a list that gets the name of each font embedded for letters the built-in fonts
    don't have (the caller then has Save cut the fonts down: DocumentView._fonts_added)."""
    if embedded is None:
        embedded = []
    prot = page.rotation
    derot = page.derotation_matrix
    added = 0
    for box, text, conf in _good(results):
        text = text.strip()
        (tlx, tly), (trx, try_), (brx, bry), (blx, bly) = box[:4]
        # Baseline runs bottom-left -> bottom-right of the text (the box is in reading order,
        # see _reading_order); map both ends to the display.
        bl = rendering.to_display(blx, bly)
        br = rendering.to_display(brx, bry)
        tl = rendering.to_display(tlx, tly)
        length = abs(br - bl)
        height = abs(tl - bl)
        if length <= 1 or height <= 1:
            continue
        # Direction of the text on screen, snapped to 0/90/180/270 (clockwise, y down).
        angle = math.degrees(math.atan2(br.y - bl.y, br.x - bl.x))
        disp = int(round(angle / 90.0)) % 4 * 90
        fontsize = height * 0.8
        font, face = _layer_font(page, text, embedded)
        natural = (face.text_length(text, fontsize=fontsize) if face is not None else
                   pymupdf.get_text_length(text, fontname=font, fontsize=fontsize))
        if natural <= 0:
            continue
        stretch = length / natural
        # Raise the baseline slightly off the box bottom (descenders), toward the box top.
        up = (tl - bl) * (0.2 / 1.0) if height else pymupdf.Point(0, 0)
        origin = (bl + up) * derot
        rot = (prot - disp) % 360          # insert_text rotation in unrotated page space
        morph_m = pymupdf.Matrix(stretch, 1) if rot in (0, 180) else pymupdf.Matrix(1, stretch)
        page.insert_text(origin, text, fontsize=fontsize, fontname=font, render_mode=3,
                         rotate=rot, morph=(origin, morph_m))
        added += 1
    return added
