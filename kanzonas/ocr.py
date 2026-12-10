"""OCR: recognize text on page images and add it as an invisible, searchable text layer.

Uses RapidOCR (Apache-2.0) on ONNX Runtime (MIT). Models ship inside the pip package,
so it works offline with nothing else to install.

Rendering and PDF edits must happen on the GUI thread (PyMuPDF is not thread-safe):
recognize() renders each tile in the thread that calls it and hands it to a worker thread to
read (the engine, ONNX Runtime, no PyMuPDF).
"""

import math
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

ENGINE_IDLE_S = 120     # the engine (~45 MB) is let go this long after the last OCR job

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
            _engine = RapidOCR()
            _watch_turns(_engine)
        return _engine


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
        engine.kz_flips = ["180" in str(label) and float(conf) > least for label, conf in out[1]]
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


def _read(image):
    """Run the engine on one image: [(box in reading order, text, confidence), ...]."""
    engine = _get_engine()
    engine.kz_boxes = engine.kz_flips = None
    result, _ = engine(image)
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


# Helvetica's letter widths (thousandths of the type size, Adobe's AFM for the standard PDF
# font), ASCII space to tilde: how wide each letter is next to the others, to tell where the
# gaps seen between words fall in the text. (A table, not PyMuPDF: tiles are read on worker
# threads.)
_HELV = [278, 278, 355, 556, 556, 889, 667, 191, 333, 333, 389, 584, 278, 333, 278, 278,
         556, 556, 556, 556, 556, 556, 556, 556, 556, 556, 278, 278, 584, 584, 584, 556,
         1015, 667, 667, 722, 722, 667, 611, 778, 722, 278, 500, 667, 556, 833, 722, 778,
         667, 778, 722, 667, 611, 722, 667, 944, 667, 667, 611, 278, 278, 278, 469, 556,
         333, 556, 556, 500, 556, 556, 278, 556, 556, 222, 222, 500, 222, 833, 556, 556,
         556, 556, 333, 500, 278, 556, 500, 722, 500, 500, 500, 334, 260, 334, 584]


_NUMBER = set("0123456789.,")


def _width(c):
    o = ord(c)
    return _HELV[o - 32] if 32 <= o <= 126 else 556


def _spaced(gray, box, text):
    """text with the spaces between words that the engine dropped put back ("GENERALNOTES"
    for "GENERAL NOTES": it often reads a line of English that way), from the gaps seen
    between the words in the picture. gray: the pixels the box is in (any thread: numpy
    only). Spaces it read are kept; a line it spaced as the picture shows is left alone."""
    import numpy as np
    (ax, ay), (bx, by) = box[0], box[1]                  # top edge, in reading order
    if bx - ax <= 0 or abs(by - ay) > 0.1 * (bx - ax):
        return text                    # (only lines running level, left to right)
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
    paper, dark = float(np.percentile(g, 90)), float(np.percentile(g, 2))
    if paper - dark < 40:
        return text
    ink = g < (paper + dark) / 2
    rows = np.nonzero(ink.any(axis=1))[0]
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
    # a word gap: well wider than the gaps between letters, and a fair part of the letters'
    # height (a space is about a quarter of an em; capitals are 0.7 em tall, a line with
    # ascenders and descenders 0.9)
    letter_gap = float(np.median([b - a for a, b in runs]))
    gaps = [(a, b) for a, b in runs if b - a >= max(0.2 * tall, 2.5 * letter_gap)]
    if len(gaps) <= len(words) - 1:
        return text
    # the words in the picture: ink between those gaps; the letters shared out among them by
    # their widths (the gaps themselves left out of both)
    edges = [0] + [x for gap in gaps for x in gap] + [len(cols)]
    pieces = [edges[i + 1] - edges[i] for i in range(0, len(edges), 2)]
    letters = "".join(words)
    n = len(letters)
    if n < len(pieces):
        return text
    # each piece of ink gets a run of letters as wide as it is, all fitted at once (a
    # running total would carry one word's error into the next: fonts aren't Helvetica)
    at = np.concatenate([[0], np.cumsum([_width(c) for c in letters])]).astype(float)
    at *= sum(pieces) / at[-1]
    run = at[None, :] - at[:, None]           # run[a, b]: letters a..b-1 drawn this wide
    ok = np.triu(np.ones((n + 1, n + 1), bool), 1)
    cost = np.full(n + 1, np.inf)
    cost[0] = 0.0
    back = []
    for piece in pieces:
        step = np.where(ok, cost[:, None] + (run - piece) ** 2, np.inf)
        back.append(np.argmin(step, axis=0))
        cost = step[back[-1], np.arange(n + 1)]
    found, b = {}, n                           # letters before each gap: the gap's width
    for j in range(len(pieces) - 1, 0, -1):
        b = int(back[j][b])
        found[b] = gaps[j - 1][1] - gaps[j - 1][0]
    read, n = set(), 0
    for w in words[:-1]:                       # the spaces it read
        n += len(w)
        read.add(n)
    # how wide a space is here: the gaps where it read one too, or else most of the gaps; a
    # narrower gap is inside a word ("120" in Helvetica: the 1 stands well clear of the 2)
    seen = [w for k, w in found.items() if k in read] or \
        (list(found.values()) if len(found) > 2 else [])
    least = 0.7 * float(np.median(seen)) if seen else 0
    if not seen:
        # nothing to tell a space's width by: a number isn't split ("$1350.00", the gap
        # after a 1 is almost a space's)
        found = {k: w for k, w in found.items()
                 if not (letters[k - 1] in _NUMBER and letters[k] in _NUMBER)}
    cuts = read | {k for k, w in found.items() if w >= least}
    return " ".join(letters[a:b] for a, b in zip([0] + sorted(cuts), sorted(cuts) + [None]))


def _read_tile(tile, tx, ty, x0, y0, xs, ys):
    """Read one tile (any thread: no PyMuPDF here); its lines in whole-image pixels, each
    line once: the tile that holds its centre outside the shared overlap keeps it."""
    import numpy as np
    result = _read(np.ascontiguousarray(np.stack([tile] * 3, axis=-1)))
    lo_x = x0 + (OVERLAP_PX / 2 if tx > 0 else 0)
    hi_x = x0 + TILE_PX - (OVERLAP_PX / 2 if tx < len(xs) - 1 else 0)
    lo_y = y0 + (OVERLAP_PX / 2 if ty > 0 else 0)
    hi_y = y0 + TILE_PX - (OVERLAP_PX / 2 if ty < len(ys) - 1 else 0)
    out = []
    for box, text, conf in result:
        try:
            text = _spaced(tile, box, text)
        except Exception:
            pass        # (spaces are a nicety: the line as the engine read it)
        box = [[p[0] + x0, p[1] + y0] for p in box]
        cx = sum(p[0] for p in box) / 4
        cy = sum(p[1] for p in box) / 4
        if lo_x <= cx < hi_x and lo_y <= cy < hi_y:
            out.append((box, text, conf))
    return out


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
    out = []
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
                out += _read_tile(*args)
                continue
            fut = executor.submit(_read_tile, *args)
            if pending is not None:                   # (read while this one was rendered)
                got = yield from result(pending)
                if got is None:
                    return out
                out += got
            pending = fut
    if pending is not None:
        got = yield from result(pending)
        out += got or []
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


def add_text_layer(page, results, rendering):
    """Insert recognized lines as invisible text (render mode 3) exactly where they appear."""
    from .text_edit import _winansi_ok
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
        # (Helvetica writes only Western letters, anything else as dots: the Chinese the
        # engine reads goes in with MuPDF's built-in Chinese font, which has Latin, Greek and
        # Cyrillic too; it's never shown, so it isn't embedded)
        font = "helv" if _winansi_ok(text) else "china-s"
        natural = pymupdf.get_text_length(text, fontname=font, fontsize=fontsize)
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
