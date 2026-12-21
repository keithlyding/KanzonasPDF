"""Edit objects: move, resize, rotate and delete the pictures and vector shapes that are part
of a page's own content (not markups), like Bluebeam's Edit content / PDF-XChange's Edit
objects.

The page's content stream is read once to find each object with the transformation in effect:
  picture: an image XObject drawn with "/Name Do", or an inline image (BI ... EI)
  shape:   a path (m l c v y h re ...) and the operator that paints it (S f B ...)
An edit rewrites only those drawing instructions:
  move / resize / rotate: wrapped as  q <M> cm <instructions> Q
  delete:                 removed
so objects keep their place in the drawing order (text drawn over a picture stays over it),
colors and line styles are untouched, and picture data is never decoded or re-encoded.
Clipping paths and objects inside Form XObjects aren't editable. Resizing a shape scales its
line width with it.
"""

import bisect
import contextlib
import functools
import gc
import math
import re
import zlib

import pymupdf

from . import pdfcoords
from .i18n import tr

_TOKEN = re.compile(rb"\s+|%[^\r\n]*|/[^\s/\[\]()<>{}%]*|<<|>>|<[0-9A-Fa-f\s]*>|[\[\]{}]|"
                    rb"\(|[^\s/\[\]()<>{}%]+")
_WS = b" \t\r\n\f\x00"
_CONSTRUCT = {b"m": 2, b"l": 2, b"c": 6, b"v": 4, b"y": 4, b"re": 4, b"h": 0}
_PAINT = {b"S": (True, False), b"s": (True, False), b"f": (False, True), b"F": (False, True),
          b"f*": (False, True), b"B": (True, True), b"B*": (True, True), b"b": (True, True),
          b"b*": (True, True)}
# graphics state operators some producers write between a path and its paint operator
_STATE = {b"w", b"J", b"j", b"M", b"d", b"ri", b"i", b"gs", b"CS", b"cs", b"SC", b"SCN", b"sc",
          b"scn", b"G", b"g", b"RG", b"rg", b"K", b"k"}
CURVE_STEPS = 12
# graphics state that an object's look depends on, kept so it can be redrawn elsewhere in the
# drawing order (Bring to front / Send to back): category -> the operators that set it
_FILL = {b"g", b"rg", b"k", b"sc", b"scn"}
_STROKE = {b"G", b"RG", b"K", b"SC", b"SCN"}
_KEEP = {b"w", b"J", b"j", b"M", b"d", b"ri", b"i"}
_NOTED = {b"cs", b"CS", b"gs"} | _FILL | _STROKE | _KEEP     # (what _note records)


def _gc_paused(fn):
    """Run fn with Python's garbage collector paused: reading or editing a big drawing makes
    hundreds of thousands of small objects (no reference cycles among them), and the
    collector went through all of them again and again meanwhile (a third of the time).
    What it would have collected is collected later, as usual."""
    @functools.wraps(fn)
    def run(*args, **kwargs):
        if not gc.isenabled():
            return fn(*args, **kwargs)
        gc.disable()
        try:
            return fn(*args, **kwargs)
        finally:
            gc.enable()
    return run


def _gc_paused_steps(steps):
    """A generator of steps (as Objects.steps gives) run with the collector paused while each
    step runs (not between steps: the rest of the app runs then)."""
    while True:
        enabled = gc.isenabled()
        gc.disable()
        try:
            next(steps)
        except StopIteration:
            return
        finally:
            if enabled:
                gc.enable()
        yield


def _new_state():
    return {"cs": [], "fill": [], "CS": [], "stroke": [], "keep": {}, "gs": []}


def _note(st, op, raw):
    """Record a graphics-state operator (its bytes) in st."""
    if op == b"cs":
        st["cs"], st["fill"] = [raw], []
    elif op == b"CS":
        st["CS"], st["stroke"] = [raw], []
    elif op in _FILL:
        if op in (b"g", b"rg", b"k"):
            st["cs"] = []
        st["fill"] = [raw]
    elif op in _STROKE:
        if op in (b"G", b"RG", b"K"):
            st["CS"] = []
        st["stroke"] = [raw]
    elif op in _KEEP:
        st["keep"][op] = raw
    elif op == b"gs":
        st["gs"].append(raw)


def _state_after(state, ops):
    """The state bytes after applying the operators in `ops` (bytes) to `state` (bytes from
    _state_bytes): how a full read would record an object whose own settings moved
    in front of it."""
    st = _new_state()
    for chunk in (state, ops):
        for op, _a, s_, e_ in _tokens(chunk):
            _note(st, op, chunk[s_:e_])
    return _state_bytes(st)


def _state_bytes(st):
    return b" ".join(st["cs"] + st["fill"] + st["CS"] + st["stroke"] +
                     [v for _k, v in sorted(st["keep"].items())] + st["gs"])


def _skip_string(data, i):
    """Index just past the literal string starting at data[i] == '('."""
    depth = 0
    n = len(data)
    while i < n:
        c = data[i]
        if c == 0x5C:                   # backslash: skip the escaped character
            i += 2
            continue
        if c == 0x28:
            depth += 1
        elif c == 0x29:
            depth -= 1
            if depth == 0:
                return i + 1
        i += 1
    return n


def _inline_end(data, i):
    """data[i:] is the inline image data after 'ID '. Index just past its 'EI'."""
    n = len(data)
    j = i
    while True:
        k = data.find(b"EI", j)
        if k < 0:
            return n
        before = data[k - 1] if k > 0 else 0x20
        after = data[k + 2] if k + 2 < n else 0x20
        if before in _WS and (after in _WS or after in b"/[(<%"):
            return k + 2
        j = k + 2


def _num(tok):
    try:
        return float(tok)
    except (TypeError, ValueError):
        return None


def _tokens(data):
    """(operator, operands, start of operands, end) for each operator in a content stream.
    Inline images come as ("BI", [], start, end)."""
    operands = []
    i, n = 0, len(data)
    op_start = None
    match = _TOKEN.match
    while i < n:
        if data[i] == 0x28:             # "(" literal string
            if op_start is None:
                op_start = i
            i = _skip_string(data, i)
            operands.append(None)
            continue
        m = match(data, i)
        if m is None:
            i += 1
            continue
        tok = m.group()
        j = m.end()
        c = tok[0]
        if c in _WS or c == 0x25:
            i = j
            continue
        if c in b"/<>[]{}" or (c in b"+-.0123456789" and _num(tok) is not None):
            if op_start is None:
                op_start = i
            operands.append(tok)
            i = j
            continue
        start = op_start if op_start is not None else i
        if tok == b"BI":
            k = data.find(b"ID", j)
            while k >= 0 and not (data[k - 1] in _WS and (k + 2 >= n or data[k + 2] in _WS)):
                k = data.find(b"ID", k + 2)
            if k < 0:
                return
            j = _inline_end(data, k + 3)
            yield b"BI", [], i, j
        else:
            yield tok, operands, start, j
        operands = []
        op_start = None
        i = j


@_gc_paused
def scan(data):
    """Objects in a content stream, in drawing order. Each is a dict with "start", "end"
    (byte range of its drawing instructions), "ctm" (Matrix to PDF space) and either
    "name" (b"/Im1" for Do, None for an inline image) or "path": True with "box" (content
    space bounds), "stroke", "fill" and "width". "ctx" is (the marked content around it,
    the clipping paths in effect, by their number in the stream): two objects with the same
    one are drawn under the same clip, in the same layer."""
    out = []
    for _ in scan_steps(data, out):
        pass
    return out


STEP = 1000                             # instructions read between two pauses (scan_steps)


# A plain shape as CAD exports write hundreds of thousands of them: numbers and path
# operators parted by spaces, then the paint operator (no state settings, clip, comment...).
# scan_steps reads one of these at once (the general reader took a Python step per number).
_SEP = rb"[ \t\r\n\f]+"
_NUMB = rb"[+-]?(?:\d+(?:\.\d*)?|\.\d+)"     # (one way to match: no backtracking)
_PR = _NUMB + _SEP + _NUMB + _SEP
_PLAIN_PATH = re.compile(
    rb"(?:(?:" + _PR + rb"[ml]|" + _PR + _PR + rb"(?:re|[vy])|" + _PR + _PR + _PR + rb"c|h)" +
    _SEP + rb")++(S|s|F|f\*?|B\*?|b\*?)(?=[\s/\[\]()<>{}%]|\Z)")
# (++: what the shape's operators took is never given back, so a long path that isn't
# plain after all, ending in a clip or a state setting, is turned down in one pass)
_NUMS = re.compile(_NUMB)
# the path operators of a shape alone (what comes after them is read the general way). It
# ends right after an operator: the spaces after it are left to the general reader, which
# reads a run of them as one token (a run can hold characters _SEP doesn't take)
_PATH_OP = (rb"(?:" + _PR + rb"[ml]|" + _PR + _PR + rb"(?:re|[vy])|" + _PR + _PR + _PR +
            rb"c|h)(?=[\s/\[\]()<>{}%]|\Z)")
_PLAIN_OPS = re.compile(_PATH_OP + rb"(?:" + _SEP + _PATH_OP + rb")*+")
# the plainest of them, one straight line: "x0 y0 m x1 y1 l S"
_LINE = re.compile(rb"(" + _NUMB + rb")" + _SEP + rb"(" + _NUMB + rb")" + _SEP + rb"m" + _SEP +
                   rb"(" + _NUMB + rb")" + _SEP + rb"(" + _NUMB + rb")" + _SEP + rb"l" + _SEP +
                   rb"(S|s|F|f\*?|B\*?|b\*?)(?=[\s/\[\]()<>{}%]|\Z)")
_NUM_START = frozenset(b"+-.0123456789")
QUICK = True        # read plain shapes at once (False: only the general way; tests compare)


def _plain_xy(seg):
    """The box's x and y values of a plain shape that has a rectangle (re) in it, as
    scan_steps collects them."""
    xs, ys, args = [], [], []
    for t in seg.split():
        k = _CONSTRUCT.get(t)
        if k is None:
            if t in _PAINT:
                break
            args.append(float(t))
            continue
        if t == b"re":
            x, y, w, h = args
            xs += [x, x + w]
            ys += [y, y + h]
        else:
            xs += args[0::2]
            ys += args[1::2]
        args = []
    return xs, ys


def scan_with_clips(data):
    """(scan(data), the clipping paths it sets: [(start, end of its W / W*, ctm)] by the
    numbers an entry's "ctx" names them with; start None when no path came before W)."""
    out, clip_paths = [], []
    for _ in scan_steps(data, out, clip_paths):
        pass
    return out, clip_paths


def scan_steps(data, out, clip_paths=None, end_state=None):
    """scan() a little at a time: a generator that fills out, pausing (yield) every STEP
    instructions, so a big drawing can be read in idle time without freezing the window.
    clip_paths: a list to get the clipping paths (see scan_with_clips).
    end_state: a dict to get the state at the end of the drawing: "depth" (how many  q  are
    still open), "ctm" and "marks" (how many marked contents are still open); left empty
    when the drawing couldn't be read to its end.

    Entries share what doesn't change between them (their "ctm" Matrix, "state" bytes and
    "ctx"): nothing changes those in place, an edit puts new ones in its copies."""
    count = 0
    ctm = pymupdf.Matrix(1, 0, 0, 1, 0, 0)
    width = 1.0
    stack = []
    st = _new_state()
    sb = None                           # _state_bytes(st), made when an object needs it
    bdc, clips, nclip = [], [], 0
    ctx = ((), ())

    def copy(s):
        return {k: (dict(v) if isinstance(v, dict) else list(v)) for k, v in s.items()}

    path_start = None
    path_state = None
    path_ctx = ctx
    clip = False
    xs, ys = [], []
    operands = []
    op_start = None
    i, n = 0, len(data)
    match = _TOKEN.match
    plain = _PLAIN_PATH.match
    line = _LINE.match
    plain_ops = _PLAIN_OPS.match
    numbers = _NUMS.findall
    num_start = _NUM_START
    quick_start = _NUM_START if QUICK else frozenset()
    paint_ops = _PAINT
    while i < n:
        c = data[i]
        if c == 0x28:                   # "(" literal string (as _tokens reads it)
            if op_start is None:
                op_start = i
            i = _skip_string(data, i)
            operands.append(None)
            continue
        if c in quick_start and op_start is None and path_start is None:
            lm = line(data, i)
            if lm is not None:
                # one straight line (most of a CAD drawing)
                e = lm.end()
                x0, y0, x1, y1, paint = lm.groups()
                x0, y0, x1, y1 = float(x0), float(y0), float(x1), float(y1)
                stroke, fill = paint_ops[paint]
                if sb is None:
                    sb = _state_bytes(st)
                out.append({"start": i, "end": e, "ctm": ctm, "path": True,
                            "box": (min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1)),
                            "stroke": stroke, "fill": fill, "width": width,
                            "state": sb, "ctx": ctx})
                i = e
                count += 1
                if count >= STEP:
                    count = 0
                    yield
                continue
            pm = plain(data, i)
            if pm is not None:
                # a plain shape: what the general reader below makes of it, at once
                e = pm.end()
                if data.find(b"re", i, e) < 0:
                    vals = list(map(float, numbers(data, i, e)))
                    pxs, pys = vals[0::2], vals[1::2]
                else:
                    pxs, pys = _plain_xy(data[i:e])
                if pxs:
                    stroke, fill = paint_ops[pm.group(1)]
                    if sb is None:
                        sb = _state_bytes(st)
                    out.append({"start": i, "end": e, "ctm": ctm, "path": True,
                                "box": (min(pxs), min(pys), max(pxs), max(pys)),
                                "stroke": stroke, "fill": fill, "width": width,
                                "state": sb, "ctx": ctx})
                i = e
                count += 1
                if count >= STEP:
                    count = 0
                    yield
                continue
            pm = plain_ops(data, i)
            if pm is not None:
                # a shape whose path is plain but not what follows it (a state setting
                # before the paint: ".6 w h 0 0 1 RG S"): its path operators at once, as the
                # general reader below takes them, which then goes on from there
                e = pm.end()
                if data.find(b"re", i, e) < 0:
                    vals = list(map(float, numbers(data, i, e)))
                    xs, ys = vals[0::2], vals[1::2]
                else:
                    xs, ys = _plain_xy(data[i:e])
                path_start = i
                path_state = None
                path_ctx = ctx
                clip = False
                i = e
                count += 1
                if count >= STEP:
                    count = 0
                    yield
                continue
        m = match(data, i)
        if m is None:
            i += 1
            continue
        tok = m.group()
        j = m.end()
        c = tok[0]
        if c in _WS or c == 0x25:
            i = j
            continue
        if c in b"/<>[]{}" or (c in num_start and _num(tok) is not None):
            if op_start is None:
                op_start = i
            operands.append(tok)
            i = j
            continue
        start = op_start if op_start is not None else i
        if tok == b"BI":
            k = data.find(b"ID", j)
            while k >= 0 and not (data[k - 1] in _WS and (k + 2 >= n or data[k + 2] in _WS)):
                k = data.find(b"ID", k + 2)
            if k < 0:
                return
            j = _inline_end(data, k + 3)
            op, args, start, end = b"BI", [], i, j
        else:
            op, args, end = tok, operands, j
        operands = []
        op_start = None
        i = j
        # one operator: op with its operands args, its bytes data[start:end]
        count += 1
        if count >= STEP:
            count = 0
            yield
        if op in _CONSTRUCT:
            if path_start is None:
                path_start = start
                path_state = None
                path_ctx = ctx
                clip = False
                xs, ys = [], []
            k = _CONSTRUCT[op]
            vals = [_num(t) for t in args[-k:]] if k else []
            if k and (len(args) < k or None in vals):
                continue
            if op == b"re":
                x, y, w, h = vals
                xs += [x, x + w]
                ys += [y, y + h]
            else:
                xs += vals[0::2]
                ys += vals[1::2]
            continue
        if op in (b"W", b"W*"):
            clip = True
            if clip_paths is not None:
                clip_paths.append((path_start, end, ctm))
            clips.append(nclip)
            nclip += 1
            ctx = (ctx[0], tuple(clips))
            continue
        if path_start is not None and op in _STATE:
            if op == b"w" and args:
                width = _num(args[-1]) or 0.0
            if path_state is None:
                if sb is None:
                    sb = _state_bytes(st)
                path_state = sb                 # the state the path started with
            _note(st, op, data[start:end])
            sb = None
            continue
        if path_start is not None:
            if op in paint_ops and not clip and xs:
                stroke, fill = paint_ops[op]
                if path_state is None and sb is None:
                    sb = _state_bytes(st)
                out.append({"start": path_start, "end": end, "ctm": ctm,
                            "path": True, "box": (min(xs), min(ys), max(xs), max(ys)),
                            "stroke": stroke, "fill": fill, "width": width,
                            "state": path_state if path_state is not None else sb,
                            "ctx": path_ctx})
            path_start = None
            if op in paint_ops or op == b"n":
                continue
        if op in _NOTED:
            _note(st, op, data[start:end])
            sb = None
        if op == b"q":
            stack.append((ctm, width, copy(st), len(clips)))
        elif op == b"Q":
            if stack:
                ctm, width, st, k = stack.pop()
                sb = None
                if len(clips) > k:
                    del clips[k:]
                    ctx = (ctx[0], tuple(clips))
        elif op in (b"BDC", b"BMC"):
            bdc.append(data[start:end])
            ctx = (tuple(bdc), ctx[1])
        elif op == b"EMC":
            if bdc:
                bdc.pop()
                ctx = (tuple(bdc), ctx[1])
        elif op == b"cm" and len(args) >= 6:
            vals = [_num(t) for t in args[-6:]]
            if None not in vals:
                ctm = pymupdf.Matrix(*vals) * ctm
        elif op == b"w" and args:
            width = _num(args[-1]) or 0.0
        elif op == b"Do" and args and isinstance(args[-1], bytes) and args[-1][:1] == b"/":
            if sb is None:
                sb = _state_bytes(st)
            out.append({"start": start, "end": end, "ctm": ctm,
                        "name": args[-1], "state": sb, "ctx": ctx})
        elif op == b"BI":
            if sb is None:
                sb = _state_bytes(st)
            out.append({"start": start, "end": end, "ctm": ctm, "name": None,
                        "state": sb, "ctx": ctx})
    if end_state is not None:
        end_state.update(depth=len(stack), ctm=ctm, marks=len(bdc))


def _bezier(p0, p1, p2, p3):
    pts = []
    for i in range(1, CURVE_STEPS + 1):
        t = i / CURVE_STEPS
        u = 1 - t
        pts.append(p0 * (u ** 3) + p1 * (3 * u * u * t) + p2 * (3 * u * t * t) + p3 * (t ** 3))
    return pts


_OPS = set(_CONSTRUCT) | set(_PAINT) | _STATE | {b"n", b"W", b"W*"}


def _path_tokens(raw):
    """[(operator, [operand bytes], raw bytes)] of a shape's instructions, by splitting at
    spaces: several times quicker than _tokens for the plain numbers and operators a drawing's
    lines are made of. None when the bytes have anything that needs the full reader (strings,
    hex, dictionaries, comments, an unknown operator)."""
    if b"(" in raw or b"<" in raw or b"%" in raw:
        return None
    out, args = [], []
    for t in raw.split():
        if t in _OPS:
            out.append((t, args, b" ".join(args + [t])))
            args = []
        elif t[:1].isalpha() and t not in (b"true", b"false", b"null"):
            return None                 # an operator this shortcut doesn't know
        else:
            args.append(t)
    return out


def _quick_entry(piece):
    """scan() of a piece that is one plain shape (state settings, path, paint), worked out
    from _path_tokens: (entry, its own state settings), or None when it isn't one."""
    toks = _path_tokens(piece)
    if toks is None or not toks or toks[-1][0] not in _PAINT:
        return None
    xs, ys, own = [], [], []
    width = None
    start = None
    at = 0
    last = len(toks) - 1
    for k_, (op, args, raw) in enumerate(toks):
        i = piece.find(raw, at)
        if i < 0:
            return None
        at = i + len(raw)
        if op in _STATE:
            own.append(raw)
            if op == b"w" and args:
                width = _num(args[-1])
            continue
        if op in _PAINT:
            if k_ != last:
                return None             # (more than one shape)
            continue
        k = _CONSTRUCT.get(op)
        if k is None:
            return None                 # (a clip, n...: not one plain shape)
        if start is None:
            start = i
        vals = [_num(t) for t in args[-k:]] if k else []
        if k and (len(args) < k or None in vals):
            return None
        if op == b"re":
            x, y, w, h = vals
            xs += [x, x + w]
            ys += [y, y + h]
        else:
            xs += vals[0::2]
            ys += vals[1::2]
    if start is None or not xs:
        return None
    stroke, fill = _PAINT[toks[-1][0]]
    entry = {"start": start, "end": at, "ctm": pymupdf.Matrix(1, 0, 0, 1, 0, 0), "path": True,
             "box": (min(xs), min(ys), max(xs), max(ys)), "stroke": stroke, "fill": fill,
             "width": 1.0 if width is None else width}
    return entry, b" ".join(own)


def _bezier_xy(p0, p1, p2, p3):
    """_bezier on plain (x, y) pairs (much quicker than pymupdf Points for big drawings)."""
    out = []
    for i in range(1, CURVE_STEPS + 1):
        t = i / CURVE_STEPS
        u = 1 - t
        a, b, c, d = u * u * u, 3 * u * u * t, 3 * u * t * t, t * t * t
        out.append((p0[0] * a + p1[0] * b + p2[0] * c + p3[0] * d,
                    p0[1] * a + p1[1] * b + p2[1] * c + p3[1] * d))
    return out


def _path_ops(raw):
    """[(operator, [operand bytes])] of a shape's instructions as _path_tokens reads them,
    without each one's bytes (path_lines doesn't need them). None as _path_tokens."""
    if b"(" in raw or b"<" in raw or b"%" in raw:
        return None
    out, args = [], []
    ops = _OPS
    for t in raw.split():
        if t in ops:
            out.append((t, args))
            args = []
        elif t[:1].isalpha() and t not in (b"true", b"false", b"null"):
            return None                 # an operator this shortcut doesn't know
        else:
            args.append(t)
    return out


def path_lines(data, obj, tm, mat=None):
    """A shape's outline as polylines in page coordinates: [[Point, ...], ...]. mat: the
    numbers (a, b, c, d, e, f) of obj["ctm"] * tm when the caller has them already."""
    if mat is None:
        mat = obj["ctm"] * tm
        ma, mb, mc, md, me, mf = mat.a, mat.b, mat.c, mat.d, mat.e, mat.f
    else:
        ma, mb, mc, md, me, mf = mat
    Point = pymupdf.Point
    lm = _LINE.fullmatch(data, obj["start"], obj["end"]) if QUICK else None
    if lm is not None:
        # one straight line (as the general way below reads it)
        x0, y0, x1, y1, paint = lm.groups()
        x0, y0, x1, y1 = float(x0), float(y0), float(x1), float(y1)
        line = [Point(x0 * ma + y0 * mc + me, x0 * mb + y0 * md + mf),
                Point(x1 * ma + y1 * mc + me, x1 * mb + y1 * md + mf)]
        if paint in (b"s", b"b", b"b*") and (x1, y1) != (x0, y0):
            line.append(Point(x0 * ma + y0 * mc + me, x0 * mb + y0 * md + mf))
        return [line]
    out = []
    cur = None
    first = last = None
    raw = data[obj["start"]:obj["end"]]
    toks = _path_ops(raw)
    if toks is None:
        toks = [(op, args) for op, args, _s, _e in _tokens(raw)]
    for op, args in toks:
        k = _CONSTRUCT.get(op)
        if k is None:
            if op in (b"s", b"b", b"b*") and cur and first is not None and cur[-1] != first:
                cur.append(first)       # (these paint operators close the last subpath)
            continue
        vals = [_num(t) for t in args[-k:]] if k else []
        if k and (len(args) < k or None in vals):
            continue
        if op == b"m":
            first = last = (vals[0], vals[1])
            cur = [first]
            out.append(cur)
        elif op == b"re":
            x, y, w, h = vals
            out.append([(x, y), (x + w, y), (x + w, y + h), (x, y + h), (x, y)])
            cur = None
            first = last = (x, y)
        elif cur is None:
            continue
        elif op == b"l":
            last = (vals[0], vals[1])
            cur.append(last)
        elif op == b"c":
            cur += _bezier_xy(last, vals[0:2], vals[2:4], vals[4:6])
            last = (vals[4], vals[5])
        elif op == b"v":
            cur += _bezier_xy(last, last, vals[0:2], vals[2:4])
            last = (vals[2], vals[3])
        elif op == b"y":
            cur += _bezier_xy(last, vals[0:2], vals[2:4], vals[2:4])
            last = (vals[2], vals[3])
        elif op == b"h" and first is not None:
            cur.append(first)
            last = first
    return [[Point(x * ma + y * mc + me, x * mb + y * md + mf) for x, y in line]
            for line in out]


def _form_box(doc, xref):
    """(BBox, Matrix) of a Form XObject, or (None, None) when it has no usable BBox."""
    def nums(key):
        return pdfcoords.array_numbers(doc, xref, key)
    b = nums("BBox")
    if not b or len(b) != 4:
        return None, None
    m = nums("Matrix")
    fm = pymupdf.Matrix(*m) if m and len(m) == 6 else pymupdf.Matrix(1, 0, 0, 1, 0, 0)
    box = pymupdf.Rect(b).normalize()
    return (box, fm) if not box.is_empty else (None, None)


def _contents(page):
    doc = page.parent
    return b"\n".join(doc.xref_stream(x) or b"" for x in page.get_contents())


def _put_stream(doc, xref, data):
    """Write stream xref deflated quickly (zlib level 1): MuPDF's own compression packs it
    tighter but took two seconds for a big CAD sheet's 7 MB drawing, and left uncompressed
    the drawing made every undo step about four times bigger."""
    doc.update_stream(xref, zlib.compress(data, 1), compress=False)
    doc.xref_set_key(xref, "Filter", "/FlateDecode")     # (update_stream took it away)
    # Save packs it tightly again (see pack_quick_streams): Save's own deflate leaves alone a
    # stream already compressed, and files saved after a CAD edit came out up to half bigger
    doc.xref_set_key(xref, QUICK_KEY, "true")
    quick = getattr(doc, "_kz_quick", None)
    if quick is None:
        quick = doc._kz_quick = set()
    quick.add(xref)


QUICK_KEY = "KZQuick"


def _raw_print(doc, x):
    """A stream's bytes as stored (compressed), in a few numbers: tells a stream packed
    by pack_quick_streams from one written quickly again since."""
    raw = doc.xref_stream_raw(x) or b""
    return len(raw), zlib.crc32(raw)


def pack_quick_streams(doc):
    """Compress tightly (MuPDF's deflate) the streams _put_stream wrote quickly, before a
    Save: about a second for a big sheet's drawing, paid once when saving, not on each
    edit. doc._kz_quick: the xrefs written so (carried from document to document by undo
    and redo); each is checked for the mark, so one that changed since is left alone.
    doc._kz_packed: {xref: _raw_print} of the streams packed (carried the same way), so a
    later Save doesn't pack one again. Returns the xrefs that carry the mark: the file is
    written without it (packed_for_saving)."""
    packed = getattr(doc, "_kz_packed", None)
    if packed is None:
        packed = doc._kz_packed = {}
    marked = []
    for x in sorted(getattr(doc, "_kz_quick", ()) or ()):
        try:
            if x >= doc.xref_length() or doc.xref_get_key(x, QUICK_KEY)[1] != "true" or \
                    not doc.xref_is_stream(x):
                continue
            marked.append(x)
            if packed.get(x) == _raw_print(doc, x):
                continue                # (packed by an earlier Save, not written since)
            data = doc.xref_stream(x)
            doc.update_stream(x, data, compress=True)
            packed[x] = _raw_print(doc, x)
        except Exception:
            continue                    # (left as it is: still a valid, compressed stream)
    # (the list stays: an undo after this Save brings back streams written quickly)
    return marked


@contextlib.contextmanager
def packed_for_saving(doc):
    """The quickly written streams packed (pack_quick_streams) and their mark taken off
    while the file is written, then put back: the document keeps it, as every undo step
    has it. (Taken off for good, an undo after the Save brought back an edit's own
    streams marked and left the others unmarked: a document that never was.)"""
    marked = pack_quick_streams(doc)
    for x in marked:
        doc.xref_set_key(x, QUICK_KEY, "null")
    try:
        yield
    finally:
        for x in marked:
            try:
                doc.xref_set_key(x, QUICK_KEY, "true")
            except Exception:
                pass  # (an object that can't take the mark: left unmarked)


def _set_contents(page, data):
    """Give the page one new content stream (never edits a stream another page may share)."""
    doc = page.parent
    # The stream an earlier edit wrote for this page is written over (a new one each time
    # left every old drawing in the file: an undo step on a big sheet carried all of them)
    # when no other page uses it.
    x = _own_stream(doc, page)
    if x is None:
        x = doc.get_new_xref()
        doc.update_object(x, "<</KzPage %d>>" % page.xref)
    _put_stream(doc, x, data)
    page.set_contents(x)


def _own_stream(doc, page):
    """The page's one content stream when an edit here wrote it for this page and no other
    page shows it, else None."""
    kind, val = doc.xref_get_key(page.xref, "Contents")
    if kind != "xref":
        return None
    x = int(val.split()[0])
    if doc.xref_get_key(x, "KzPage") != ("int", str(page.xref)):
        return None
    for i in range(doc.page_count):
        px = doc.page_xref(i)
        if px != page.xref and doc.xref_get_key(px, "Contents")[1].split()[:1] == [str(x)]:
            return None                 # (shared, as a copied page can be)
    return x


def _clip_key(data, clip):
    """What a clipping path (start, end of its W, ctm: scan_with_clips) is: its instructions
    (spaces evened out) and its matrix (rounded)."""
    start, end, ctm = clip
    path = b" ".join(data[start:end].split()) if start is not None else None
    return path, tuple(round(v, 4) for v in ctm)


class _Shape(dict):
    """A shape item: its "quad" is worked out when first asked for (most never are; making
    one for each of 100,000 lines took seconds)."""

    def __missing__(self, key):
        if key != "quad":
            raise KeyError(key)
        x0, y0, x1, y1 = self["obj"]["box"]
        q = pymupdf.Rect(x0, y0, x1, y1).quad.transform(self["obj"]["ctm"] * self["_tm"])
        self["quad"] = q
        return q


def _mul(m, n):
    """m x n of (a, b, c, d, e, f) tuples, as pymupdf.Matrix does it (m first, then n)."""
    return (m[0] * n[0] + m[1] * n[2], m[0] * n[1] + m[1] * n[3],
            m[2] * n[0] + m[3] * n[2], m[2] * n[1] + m[3] * n[3],
            m[4] * n[0] + m[5] * n[2] + n[4], m[4] * n[1] + m[5] * n[3] + n[5])


def _inv(m):
    a, b, c, d, e, f = m
    det = a * d - b * c
    return (d / det, -b / det, -c / det, a / det, (c * f - d * e) / det, (b * e - a * f) / det)


class Objects:
    """The editable objects of one page, read once (cache it until the page changes)."""

    def __init__(self, page, data=None, found=None, reuse=None, clip_keys=None):
        """data / found: the page's content and its scan when the caller already has them
        (after a move: see transform), so a big drawing isn't read again. reuse: {number in
        found: the shape item it had before an edit that left it as it was} (see _rebuilt).
        clip_keys: the clips' shapes (see clip_shapes) when an edit left them as they were."""
        enabled = gc.isenabled()
        gc.disable()                    # (see _gc_paused)
        try:
            for _ in self.build_steps(page, data, found, reuse, clip_keys):
                pass
        finally:
            if enabled:
                gc.enable()

    @classmethod
    def steps(cls, page):
        """(the Objects, a generator that reads them a little at a time): they're ready once
        it's run out (CAD mode reads a big page in idle time like this)."""
        objs = cls.__new__(cls)
        return objs, _gc_paused_steps(objs.build_steps(page, None, None))

    def build_steps(self, page, data, found, reuse=None, clip_keys=None):
        self.data = _contents(page) if data is None else data
        self.tm = pdfcoords.to_page(page)
        self.items = []
        self.found = []
        self.clip_keys = clip_keys
        if not self.data.strip():
            self.clip_keys = []
            return
        if found is None:
            found, clips = [], []
            yield from scan_steps(self.data, found, clips)
            self.clip_keys = [_clip_key(self.data, c) for c in clips]
        self.found = found
        names = {}
        for it in page.get_images(full=True):
            if it[-1] == 0:             # drawn by the page itself, not inside a form
                names[("/" + it[7]).encode()] = it[0]
        # drawing groups (Form XObjects) the page places itself: flattened markups and stamps
        # become these, and other PDF editors (Acrobat's Edit PDF, PDF-XChange's Edit
        # Content) select and move them as one object, so Edit objects does too
        groups = {}
        doc = page.parent
        for gx in page.get_xobjects():
            xref, gname, invoker = gx[0], gx[1], gx[2]
            if invoker != 0:
                continue
            groups[("/" + gname).encode()] = (xref, _form_box(doc, xref))
        page_area = abs(page.rect) or 1
        big = 0.9 * page_area
        tm = self.tm
        tt = tuple(tm)
        Rect = pymupdf.Rect
        make = object.__new__           # (a Rect made without its __init__: 10 times quicker)
        sqrt = math.sqrt
        reuse = reuse or {}
        last_ctm = None
        for k, d in enumerate(self.found):
            if k % STEP == STEP - 1:
                yield
            old = reuse.get(k)
            if old is not None:
                # the same shape, only further along in the drawing: its box and outline
                # stay (working them out again took a second on a 200,000-line sheet)
                it = _Shape(old)
                it["n"] = k
                it["obj"] = d
                self.items.append(it)
                continue
            if d.get("path"):
                # plain arithmetic: a big drawing has tens of thousands of these (sharing
                # one matrix, worked out once)
                ctm = d["ctm"]
                if ctm is not last_ctm:
                    last_ctm = ctm
                    a, b, c, e_, e, f = _mul(tuple(ctm), tt)
                    det = a * e_ - b * c
                    flat = abs(det) < 1e-12
                    scale = sqrt(abs(det))
                if flat:
                    continue
                x0, y0, x1, y1 = d["box"]
                xs = (x0 * a + y0 * c + e, x1 * a + y0 * c + e, x0 * a + y1 * c + e,
                      x1 * a + y1 * c + e)
                ys = (x0 * b + y0 * e_ + f, x1 * b + y0 * e_ + f, x0 * b + y1 * e_ + f,
                      x1 * b + y1 * e_ + f)
                r = make(Rect)
                r.x0, r.y0, r.x1, r.y1 = min(xs), min(ys), max(xs), max(ys)
                self.items.append(_Shape(n=k, kind="shape", rect=r, xref=0,
                                         stroke=d["stroke"], fill=d["fill"],
                                         width=d["width"] * scale, obj=d, _tm=tm))
                if d["fill"] and (r.x1 - r.x0) * (r.y1 - r.y0) >= big:
                    # a filled shape covering the sheet (a background): picked by a box
                    # around it, or a click on its edge, not by a click anywhere inside
                    self.items[-1]["background"] = True
                continue
            m = d["ctm"] * tm
            if abs(m.a * m.d - m.b * m.c) < 1e-12:
                continue
            if d["name"] is not None and d["name"] in groups:
                gxref, (box, fm) = groups[d["name"]]
                if box is None:
                    continue
                quad = box.quad.transform(fm * m)
                self.items.append({"n": k, "kind": "group", "rect": quad.rect, "xref": gxref,
                                   "quad": quad, "obj": d,
                                   # a group filling the page (some programs wrap the whole
                                   # drawing in one) is picked by a selection box, not by a
                                   # click anywhere on the sheet
                                   "whole": abs(quad.rect) >= 0.9 * page_area})
                continue
            if d["name"] is None:
                xref = 0
            else:
                xref = names.get(d["name"])
                if xref is None:
                    continue            # something else, not a picture
            quad = pymupdf.Rect(0, 0, 1, 1).quad.transform(m)
            self.items.append({"n": k, "kind": "picture", "rect": quad.rect, "xref": xref,
                               "quad": quad, "obj": d,
                               # a picture filling the sheet (a scan): as a group above
                               "background": abs(quad.rect) >= big})

    def clip_shapes(self):
        """For each clipping path the page sets, by its number in an entry's "ctx": what it
        is (its path as written and the matrix it's drawn with), so two clips that cut out
        the same area compare equal (CAD programs set the sheet's frame again for each layer
        or block). Kept from the read; worked out again (a read of the drawing) only after
        an edit moved a clip."""
        if self.clip_keys is None:
            _found, clips = scan_with_clips(self.data)
            self.clip_keys = [_clip_key(self.data, c) for c in clips]
        return self.clip_keys

    def lines(self, item):
        """A shape's outline (cached), or the picture's outline."""
        if "lines" not in item:
            if item["kind"] == "shape":
                obj = item["obj"]
                memo = getattr(self, "_mat", None)
                if memo is None or memo[0] is not obj["ctm"]:
                    # (one matrix for the many shapes drawn under it)
                    m = obj["ctm"] * self.tm
                    memo = self._mat = (obj["ctm"], (m.a, m.b, m.c, m.d, m.e, m.f))
                item["lines"] = path_lines(self.data, obj, self.tm, memo[1])
            else:
                q = item["quad"]
                item["lines"] = [[q.ul, q.ur, q.lr, q.ll, q.ul]]
        return item["lines"]

    @_gc_paused
    def read_lines(self, items=None):
        """The outlines of items (all of them when None) read at once, as the view reads a
        big drawing's after opening it (DocumentView's prep step, with the collector paused
        the same way): the collector going through the hundreds of thousands of points made
        meanwhile doubled the time late in a long session, and made it vary twofold."""
        for it in (self.items if items is None else items):
            self.lines(it)

    def tight(self, item):
        """The box around a shape's line as drawn (its "rect" holds a curve's control
        points too)."""
        if "tight" not in item:
            pts = [q for line in self.lines(item) for q in line]
            item["tight"] = pymupdf.Rect(min(q.x for q in pts), min(q.y for q in pts),
                                         max(q.x for q in pts), max(q.y for q in pts)) \
                if pts else item["rect"]
        return item["tight"]

    def at_index(self):
        """The lookup at() finds the objects near a point with (made once)."""
        from . import hit_index
        near = getattr(self, "_at_index", None)
        if near is None or near.size != len(self.items):
            near = self._at_index = hit_index.BoxIndex(
                (it["rect"] for it in self.items),
                [it.get("width", 0) / 2 for it in self.items])
            self._segments = {}
        return near

    def at(self, pt, tol):
        """The topmost object at page point pt: a line within tol of it first, then a filled
        shape or picture under it."""
        pt = pymupdf.Point(pt)
        filled = None
        items = self.items
        # only the objects whose box is near: a quick lookup made once (going through all
        # of a big drawing's objects took 40 ms on each mouse move)
        for it in (items[i] for i in reversed(self.at_index().near(pt.x, pt.y, tol))):
            r = it["rect"]
            pad = tol + it.get("width", 0) / 2
            if not (r.x0 - pad <= pt.x <= r.x1 + pad and r.y0 - pad <= pt.y <= r.y1 + pad):
                continue
            if it["kind"] in ("picture", "group"):
                if pt in it["quad"] and filled is None and not it.get("whole") and \
                        not it.get("background"):
                    filled = it
                continue
            lines = self.lines(it)
            if sum(len(line) for line in lines) > 64:
                # a long line (a contour, a hatch): all its pieces at once
                segs = self._segments.get(it["n"])
                if segs is None or segs.lines is not lines:
                    from .hit_index import Segments
                    segs = self._segments[it["n"]] = Segments(lines)
                if segs.near(pt, pad):
                    return it
            elif any(_near(line, pt, pad) for line in lines):
                return it
            if it["fill"] and filled is None and not it.get("background") and \
                    _inside(lines, pt):
                filled = it
        return filled

    def inside(self, box):
        """Objects lying entirely inside box."""
        box = pymupdf.Rect(box)
        return [it for it in self.items if box.contains(it["rect"]) or (
            it["kind"] == "shape" and overlap(it["rect"], box) and box.contains(self.tight(it)))]

    def pick(self, region, crossing=False):
        """Objects a CAD selection region (Box or Lasso) takes. A window (crossing False)
        takes the ones lying entirely inside it; a crossing region also the ones it touches:
        a line running through it, a filled shape or a picture it is on. A group, picture or
        filled shape filling the page (a background) is only taken whole (inside a
        window)."""
        return [it for it, taken in self.pick_steps(region, crossing) if taken]

    def pick_steps(self, region, crossing=False):
        """pick() one object at a time: (item, taken) for each object it looks at, so the live
        highlight can do a little at a time (reading a big drawing's lines takes a while)."""
        bounds = region.bounds
        for it in self.items:
            r = it["rect"]
            if not overlap(r, bounds):
                continue
            pic = it["kind"] in ("picture", "group")
            if not crossing and not (bounds.x0 <= r.x0 and r.x1 <= bounds.x1 and
                                     bounds.y0 <= r.y0 and r.y1 <= bounds.y1):
                if pic:
                    continue            # (can't lie inside: no need to read its lines)
                # a curve's box holds its control points, which can stick out well past the
                # curve itself: what counts is the line as drawn
                r = self.tight(it)
                if not (bounds.x0 <= r.x0 and r.x1 <= bounds.x1 and
                        bounds.y0 <= r.y0 and r.y1 <= bounds.y1):
                    continue
            if region.contains_rect(r) or not pic and not isinstance(region, Box) and \
                    region.contains_lines(self.lines(it)):
                yield it, True
            elif not crossing or it.get("whole") or it.get("background"):
                yield it, False
            elif pic:
                q = it["quad"]
                yield it, (region.touches_lines([[q.ul, q.ur, q.lr, q.ll, q.ul]]) or
                           pymupdf.Point(region.inner_point()) in q)
            else:
                yield it, (region.touches_lines(self.lines(it)) or bool(
                    it["fill"] and _inside(self.lines(it),
                                           pymupdf.Point(region.inner_point()))))


def bounding(rects):
    """The box around rects. Not Rect() |= ...: PyMuPDF joins a flat box (a straight
    horizontal or vertical line's) as if it were empty."""
    x0 = y0 = float("inf")
    x1 = y1 = float("-inf")
    for r in rects:
        x0, y0 = min(x0, r[0], r[2]), min(y0, r[1], r[3])
        x1, y1 = max(x1, r[0], r[2]), max(y1, r[1], r[3])
    return pymupdf.Rect(x0, y0, x1, y1) if x0 <= x1 else pymupdf.Rect()


def overlap(a, b):
    """Rects a and b share a point (also a level or plumb line's empty rect)."""
    return a.x0 <= b.x1 and b.x0 <= a.x1 and a.y0 <= b.y1 and b.y0 <= a.y1


class Box:
    """A rectangular CAD selection region (window or crossing box)."""

    def __init__(self, rect):
        self.bounds = pymupdf.Rect(rect).normalize()

    def inner_point(self):
        b = self.bounds
        return ((b.x0 + b.x1) / 2, (b.y0 + b.y1) / 2)

    def contains_point(self, p):
        b = self.bounds
        return b.x0 <= p[0] <= b.x1 and b.y0 <= p[1] <= b.y1

    def contains_rect(self, r):
        b = self.bounds
        return b.x0 <= r.x0 and r.x1 <= b.x1 and b.y0 <= r.y0 and r.y1 <= b.y1

    def contains_lines(self, lines):
        return all(self.contains_point(p) for line in lines for p in line)

    def touches_rect(self, r):
        return overlap(pymupdf.Rect(r), self.bounds)

    def touches_lines(self, lines):
        return lines_meet(lines, self.bounds)


class Lasso:
    """A freehand CAD selection region (its outline closes back to its start). Its edges are
    sorted into a grid of cells and horizontal bands, so a test only looks at the edges near
    it (a crossing lasso over a 100,000-line sheet is redrawn while the pointer moves)."""
    CELLS = 24

    def __init__(self, points):
        self.pts = [(float(p[0]), float(p[1])) for p in points]
        xs = [p[0] for p in self.pts]
        ys = [p[1] for p in self.pts]
        self.bounds = pymupdf.Rect(min(xs), min(ys), max(xs), max(ys))
        self.edges = list(zip(self.pts, self.pts[1:] + self.pts[:1]))
        b = self.bounds
        self._cw = max(b.width, 1e-6) / self.CELLS
        self._ch = max(b.height, 1e-6) / self.CELLS
        self._grid = {}
        self._rows = [[] for _ in range(self.CELLS)]
        for e in self.edges:
            (x0, y0), (x1, y1) = e
            c0, c1 = self._col(min(x0, x1)), self._col(max(x0, x1))
            r0, r1 = self._row(min(y0, y1)), self._row(max(y0, y1))
            for r in range(r0, r1 + 1):
                self._rows[r].append(e)
                for c in range(c0, c1 + 1):
                    self._grid.setdefault((c, r), []).append(e)

    def _col(self, x):
        return max(0, min(self.CELLS - 1, int((x - self.bounds.x0) / self._cw)))

    def _row(self, y):
        return max(0, min(self.CELLS - 1, int((y - self.bounds.y0) / self._ch)))

    def inner_point(self):
        return self.pts[0]

    def contains_point(self, p):
        if not (self.bounds.x0 <= p[0] <= self.bounds.x1 and
                self.bounds.y0 <= p[1] <= self.bounds.y1):
            return False
        hit = False
        x, y = p[0], p[1]
        for (x0, y0), (x1, y1) in self._rows[self._row(y)]:
            if (y0 > y) != (y1 > y) and x < x0 + (y - y0) * (x1 - x0) / (y1 - y0):
                hit = not hit
        return hit

    def _cuts(self, a, b):
        """Segment ab crosses the lasso's outline."""
        lo_x, hi_x = min(a[0], b[0]), max(a[0], b[0])
        lo_y, hi_y = min(a[1], b[1]), max(a[1], b[1])
        if hi_x < self.bounds.x0 or lo_x > self.bounds.x1 or hi_y < self.bounds.y0 or \
                lo_y > self.bounds.y1:
            return False
        c0, c1 = self._col(lo_x), self._col(hi_x)
        r0, r1 = self._row(lo_y), self._row(hi_y)
        seen = set()
        for r in range(r0, r1 + 1):
            for c in range(c0, c1 + 1):
                for e in self._grid.get((c, r), ()):
                    if id(e) in seen:
                        continue
                    seen.add(id(e))
                    (cx, cy), (dx, dy) = e
                    if max(cx, dx) < lo_x or min(cx, dx) > hi_x or \
                            max(cy, dy) < lo_y or min(cy, dy) > hi_y:
                        continue
                    if _segments_cross(a, b, e[0], e[1]):
                        return True
        return False

    def contains_lines(self, lines):
        pts = [p for line in lines for p in line]
        if not pts or not all(self.contains_point(p) for p in pts):
            return False
        return not any(self._cuts(a, b) for line in lines for a, b in zip(line, line[1:]))

    def touches_lines(self, lines):
        for line in lines:
            if line and self.contains_point(line[0]):
                return True
            if any(self._cuts(a, b) for a, b in zip(line, line[1:])):
                return True
        return False

    def contains_rect(self, r):
        r = pymupdf.Rect(r)
        return self.contains_lines([[r.tl, r.tr, r.br, r.bl, r.tl]])

    def touches_rect(self, r):
        r = pymupdf.Rect(r)
        if self.touches_lines([[r.tl, r.tr, r.br, r.bl, r.tl]]):
            return True
        return any(r.x0 <= p[0] <= r.x1 and r.y0 <= p[1] <= r.y1 for p in self.pts[:1])


def _segments_cross(a, b, c, d):
    """Segments ab and cd meet."""
    def orient(p, q, r):
        v = (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])
        return (v > 1e-12) - (v < -1e-12)

    def on(p, q, r):
        return min(p[0], r[0]) - 1e-9 <= q[0] <= max(p[0], r[0]) + 1e-9 and \
            min(p[1], r[1]) - 1e-9 <= q[1] <= max(p[1], r[1]) + 1e-9
    o1, o2, o3, o4 = orient(a, b, c), orient(a, b, d), orient(c, d, a), orient(c, d, b)
    if o1 != o2 and o3 != o4:
        return True
    return (o1 == 0 and on(a, c, b)) or (o2 == 0 and on(a, d, b)) or \
        (o3 == 0 and on(c, a, d)) or (o4 == 0 and on(c, b, d))


def segment_meets(a, b, box):
    """The straight line from point a to point b passes through (or touches) rect box."""
    x0, y0, x1, y1 = box.x0, box.y0, box.x1, box.y1
    t0, t1 = 0.0, 1.0
    dx, dy = b[0] - a[0], b[1] - a[1]
    for p, q in ((-dx, a[0] - x0), (dx, x1 - a[0]), (-dy, a[1] - y0), (dy, y1 - a[1])):
        if p == 0:
            if q < 0:
                return False
        else:
            t = q / p
            if p < 0:
                t0 = max(t0, t)
            else:
                t1 = min(t1, t)
            if t0 > t1:
                return False
    return True


def lines_meet(lines, box):
    """Any segment of these polylines passes through rect box."""
    for line in lines:
        if len(line) == 1 and pymupdf.Point(line[0]) in box:
            return True
        for a, b in zip(line, line[1:]):
            if segment_meets(a, b, box):
                return True
    return False


def _near(line, p, tol):
    t2 = tol * tol
    for a, b in zip(line, line[1:]):
        dx, dy = b.x - a.x, b.y - a.y
        L = dx * dx + dy * dy
        t = 0.0 if L == 0 else max(0.0, min(1.0, ((p.x - a.x) * dx + (p.y - a.y) * dy) / L))
        ex, ey = a.x + t * dx - p.x, a.y + t * dy - p.y
        if ex * ex + ey * ey <= t2:
            return True
    return False


def _inside(lines, p):
    """Even-odd point in polygon over all subpaths."""
    hit = False
    for line in lines:
        for a, b in zip(line, line[1:] + line[:1]):
            if (a.y > p.y) != (b.y > p.y):
                x = a.x + (p.y - a.y) * (b.x - a.x) / (b.y - a.y)
                if x > p.x:
                    hit = not hit
    return hit


# ---- edits ---------------------------------------------------------------------------
@_gc_paused
def _edit(page, ns, new, objs=None, by_n=None):
    """Replace the drawing instructions of objects ns with new(old_bytes, ctm), or with
    by_n[n] (bytes for each object). objs: the page's Objects when the caller has them
    (saves reading a big drawing again)."""
    data = _contents(page)
    have = objs is not None and objs.found and objs.data == data
    found = objs.found if have else scan(data)
    pieces = []
    for n in sorted(set(ns), reverse=True):
        if n >= len(found):
            raise ValueError(tr("The object is no longer on the page."))
        d = found[n]
        piece = by_n[n] if by_n is not None else new(data[d["start"]:d["end"]], d["ctm"])
        start = d["start"]
        if isinstance(piece, tuple):        # (from where the new bytes start, before it)
            start, piece = piece
        pieces.append((start, d["end"], piece, n))
    new_data = _splice(data, pieces)
    _set_contents(page, new_data)
    if not have:
        return None
    # the new scan: what was rewritten is scanned on its own, in its place and matrix
    by_n = {p[3]: p for p in pieces}
    out, origin, shift = [], [], 0
    for n, d in enumerate(found):
        p = by_n.get(n)
        if p is None:
            if shift:
                e = dict(d)
                e["start"] += shift
                e["end"] += shift
            else:
                e = d                   # (unchanged: shared, see _rebuilt)
            out.append(e)
            origin.append((n, None))
            continue
        s_, e_, piece, _n = p
        quick = _quick_entry(piece)
        if quick is not None:
            entries, own = [quick[0]], quick[1]
        else:
            entries, own = scan(piece), _split(piece)[0]
        for x in entries:
            x = dict(x)
            x["start"] += s_ + shift
            x["end"] += s_ + shift
            x["ctm"] = x["ctm"] * d["ctm"]
            x["ctx"] = d.get("ctx")     # (a piece has no clipping or marked content)
            x["state"] = _state_after(d.get("state", b""), own) if own else d.get("state", b"")
            if x.get("path") and not _sets_width(piece):
                # (the piece read alone starts at 1 pt: the width it's drawn with is the
                # one in effect where it is, unless it sets its own, as Line width does)
                x["width"] = d.get("width", x["width"])
            out.append(x)
            origin.append(None)
        shift += len(piece) - (e_ - s_)
    return _rebuilt(page, new_data, out, objs, origin)


def _sets_width(piece):
    """True when a piece of drawing instructions sets a line width ( w ) of its own."""
    if b"w" not in piece:
        return False
    return any(op == b"w" for op, _a, _s, _e in _tokens(piece))


def _split(old):
    """A shape's instructions -> (graphics state settings, path and paint operators), so a
    wrap or delete leaves the state settings in effect for what's drawn after it."""
    state, path = [], []
    for op, _a, s_, e_ in _tokens(old):
        (state if op in _STATE else path).append(old[s_:e_])
    return b" ".join(state), b" ".join(path)


_WRAP = re.compile(rb"\nq ((?:-?[\d.]+ +){6})cm\n$")
WRAP_ROOM = 8               # spaces to spare in a wrapper written first (see _head)


def _head(m, size=None):
    """The  q <m> cm  wrapper put around a moved object (m: 6 numbers). One written over a
    wrapper already there (size: that one's length) keeps its length when it can, spaces
    before cm making up the difference, so nothing after it moves in the stream and a big
    drawing's objects stay as read (see _moved); a first one gets WRAP_ROOM spaces to spare
    for that."""
    head = b"\nq %.6f %.6f %.6f %.6f %.4f %.4f " % tuple(m)
    pad = WRAP_ROOM if size is None else size - len(head) - 3
    return head + b" " * max(pad, 0) + b"cm\n"


CLIP_LOOK_BACK = 4096       # bytes before an object searched for the  q  that opens its clip
CLIP_LOOK_AHEAD = 4096      # bytes after it searched for the  Q  that closes it
_Q_OP = re.compile(rb"(?<![^\s\]>)])q(?=[\s/\[(<%]|\Z)")
_DRAWS = frozenset((b"BT", b"Do", b"BI", b"sh", b"EI", b"Tj", b"TJ", b"'", b'"'))


def _own_clip_span(data, starts, s, e):
    """(start, end) of the  q ... Q  around the object drawn at data[s:e] when that span
    sets a clipping path still in effect at the object and draws nothing else (no other
    object of starts, no text), else None. starts: every object's start, in order.

    Printer drivers ("Print to PDF" of a protected file) write a page as picture strips,
    each one  q <x y w h> re W n <picture> Q : moving the picture alone left its clip
    behind, so it went out of its own window and vanished. Such a clip is the object's own
    and moves with it."""
    k = bisect.bisect_left(starts, s)
    lo = max(0, s - CLIP_LOOK_BACK, (starts[k - 1] + 1) if k else 0)
    for q in reversed([m.start() for m in _Q_OP.finditer(data, lo, s)]):
        end = _clip_span_end(data, q, s, e)
        if end is None:
            continue
        j = bisect.bisect_left(starts, q)
        if any(x != s for x in starts[j:bisect.bisect_left(starts, end)]):
            return None
        return q, end
    return None


def _clip_span_end(data, q, s, e):
    """End of the  q ... Q  opened at data[q] when it holds the object at data[s:e] under
    a clip set inside it, and draws nothing else; else None."""
    depth, clips, seen = 0, [], False
    # (only up to a little past the object: a big drawing isn't read, or copied, to its end
    # for every object moved; a span that doesn't close by then isn't taken)
    for op, _args, s_, e_ in _tokens(data[q:e + CLIP_LOOK_AHEAD]):
        a = q + s_
        if s <= a < e:
            if not seen:
                if not clips:
                    return None         # (no clip of this span is in effect at it)
                seen = True
            continue
        if a >= e and not seen:
            return None
        if op == b"q":
            depth += 1
        elif op == b"Q":
            depth -= 1
            while clips and clips[-1] > depth:
                clips.pop()
            if depth <= 0:
                return q + e_ if seen else None
        elif op in (b"W", b"W*"):
            if seen:
                return None
            clips.append(depth)
        elif op in _DRAWS or op in _PAINT:
            return None                 # (it draws something else too)
    return None


@_gc_paused
def transform(page, ns, t_page, objs=None, lift=False):
    """Apply t_page (a Matrix in unrotated page coordinates) to objects ns. An object this
    module moved before already sits in a  q <M> cm ... Q  wrapper: the new move is folded
    into that one matrix, so nudging a shape a hundred times doesn't nest a hundred
    wrappers.

    objs: the page's Objects (already read) to reuse instead of reading the drawing again.
    lift: a moved line or outline that lands under a fill drawn after it is drawn last
    (lift_covered), so it doesn't vanish under it.
    Returns the page's new Objects, updated in place of a second full read (None when it
    can't be: then read it again)."""
    tm = pdfcoords.to_page(page)
    t_pdf = tm * t_page * ~tm
    data = _contents(page)
    if objs is not None and objs.found and objs.data == data:
        found = objs.found
    else:
        found = scan(data)
    pieces = []
    tp = tuple(t_pdf)
    starts = None
    clips_moved = False
    for n in sorted(set(ns), reverse=True):
        if n >= len(found):
            raise ValueError(tr("The object is no longer on the page."))
        d = found[n]
        s, e, ctm = d["start"], d["end"], d["ctm"]
        ctx = d.get("ctx")
        if ctx and ctx[1]:
            # drawn under a clip: when the clip is its own, it moves along (else it went
            # out of its own window and vanished)
            if starts is None:
                starts = [x["start"] for x in found]
            span = _own_clip_span(data, starts, s, e)
            piece = _clip_piece(data, span, d, n, t_pdf) if span is not None else None
            if piece is not None:
                pieces.append(piece)
                clips_moved = True
                continue
        c = tuple(ctm)
        m = _mul(_mul(c, tp), _inv(c))              # the move, in the object's own space
        old = data[s:e]
        w = _WRAP.search(data, max(0, s - 200), s)
        if w and w.end() == s and data[e:e + 3] == b"\nQ\n":
            outer = pymupdf.Matrix(*[float(v) for v in w.group(1).split()])
            head = _head(_mul(m, tuple(outer)), w.end() - w.start())
            # the object's matrix becomes (written wrapper) x (what was under the old one)
            pieces.append((w.start(), e + 3, head + old + b"\nQ\n", n, len(head), len(old),
                           _written(head) * ~outer, b""))
            continue
        state, body = _split(old) if old[:2] != b"BI" else (b"", old)
        head = _head(m)
        pieces.append((s, e, state + head + body + b"\nQ\n", n,
                       len(state) + len(head), len(body), _written(head), state))
    data = _splice(data, pieces)
    _set_contents(page, data)
    same = objs is not None and objs.found is found      # (else its lines don't apply)
    got = _moved(page, data, found, pieces, objs if same else None, t_page, clips_moved)
    if lift:
        lifted = lift_covered(page, got, ns, t_page)
        if lifted is not None:
            return lifted
    return got


LIFT_COVERED = 0.25     # share of a moved line's box under a later fill where it lands
LIFT_WAS = 0.05         # ... and at most this share under that fill where it was
_WRAP_ANY = re.compile(rb"\nq ((?:-?[\d.]+ +){6})cm\n")


def lift_covered(page, objs, ns, t_page):
    """After objects ns of objs (the page's Objects, read) were moved by t_page: each of
    them that is a line or outline (stroked, not filled) and now lies under a filled shape
    or picture drawn after it, which didn't cover it where it was, is drawn last instead,
    so it stays in sight (moved text does the same: text_shift._lift). A filled shape or
    picture keeps its place in the drawing order, as in other editors (it would cover what
    it lands on); Arrange still changes it.

    The line is drawn last as it was: its colors, line style and transparency, the clipping
    paths and layers it was drawn in, and the wrappers an earlier move or Properties gave
    it (so the next move or Properties finds them). Checked by reading the result: each
    lifted line must read back with the same box, width and painting, else nothing is
    lifted. Returns the page's new Objects, or None when nothing was lifted."""
    items = objs.items
    moving = set(ns)
    picked = []
    for n in sorted(moving):
        i = bisect.bisect_left(items, n, key=lambda it: it["n"])
        if i < len(items) and items[i]["n"] == n and items[i]["kind"] == "shape" and \
                items[i]["stroke"] and not items[i]["fill"]:
            picked.append(items[i])
    if not picked:
        return None
    import numpy as np
    back = ~pymupdf.Matrix(t_page)
    new = [pymupdf.Rect(it["rect"]) + (-0.5, -0.5, 0.5, 0.5) for it in picked]
    around = pymupdf.Rect(new[0])
    for r in new[1:]:
        around |= r
    # (the fills and pictures drawn near where they land, looked for once: a big drawing's
    # group of lines moved together isn't one search of the whole page per line)
    cover = [o for o in (items[j] for j in objs.at_index().meeting(around))
             if o["n"] not in moving and (o["kind"] == "picture" or
                                          (o["kind"] == "shape" and o["fill"]))]
    if not cover:
        return None
    cn = np.array([o["n"] for o in cover])
    cx0, cy0, cx1, cy1 = (np.array([getattr(o["rect"], k) for o in cover])
                          for k in ("x0", "y0", "x1", "y1"))

    def share(box):
        a = (box.x1 - box.x0) * (box.y1 - box.y0)
        w = np.minimum(cx1, box.x1) - np.maximum(cx0, box.x0)
        h = np.minimum(cy1, box.y1) - np.maximum(cy0, box.y0)
        return np.where((w > 0) & (h > 0), w * h, 0.0) / a

    lift = []
    for it, box in zip(picked, new):
        old = (pymupdf.Rect(it["rect"]) * back) + (-0.5, -0.5, 0.5, 0.5)
        if np.any((cn > it["n"]) & (share(box) > LIFT_COVERED) & (share(old) < LIFT_WAS)):
            lift.append(it["n"])
    return _lift(page, objs, lift) if lift else None


def _lift(page, objs, lift):
    """lift_covered's rewrite: objects lift (their numbers in objs) drawn last."""
    data = objs.data
    found, clip_paths, end = [], [], {}
    for _ in scan_steps(data, found, clip_paths, end):
        pass
    if end.get("depth") != 0 or end.get("marks") or len(found) != len(objs.found):
        return None
    cur0 = end["ctm"]
    pieces, tail, done = [], [], []
    starts = [x["start"] for x in found]
    for n in lift:
        d = found[n]
        unit = _lift_unit(data, d, starts)
        if unit is None:
            continue
        u0, u1 = unit
        inner, opened = _opened(data[u0:d["start"]])
        if inner is None:
            continue
        marks, clips = d.get("ctx") or ((), ())
        if any(b"/MCID" in m for m in marks):
            continue            # (a tagged PDF's content item: it can't be there twice)
        marks = marks[:len(marks) - opened]             # (the ones opened outside it)
        paths = [clip_paths[c] for c in clips]
        if any(p[0] is None for p in paths):
            continue
        out = [b"\n" + m for m in marks] + [b"\nq\n"]
        cur = cur0
        for s_, e_, cctm in paths:
            if s_ >= u0:
                continue                                # (set inside it: it comes along)
            out.append(b"%.6f %.6f %.6f %.6f %.4f %.4f cm\n" % tuple(cctm * ~cur))
            out.append(data[s_:e_] + b" n\n")
            cur = cctm
        base = ~inner * d["ctm"]                        # (the matrix where it starts)
        out.append(b"%.6f %.6f %.6f %.6f %.4f %.4f cm\n" % tuple(base * ~cur))
        out.append(_DEFAULTS + b" " + d.get("state", b"") + b"\n")
        out.append(data[u0:u1] + b"\nQ\n" + b"EMC\n" * len(marks))
        pieces.append((u0, u1, b" "))
        tail.append(b"".join(out))
        done.append(n)
    if not done:
        return None
    new_data = _splice(data, pieces) + b"".join(tail)
    new_found = scan(new_data)
    gone = set(done)
    keep = [n for n in range(len(found)) if n not in gone]
    order = keep + done
    if len(new_found) != len(order):
        return None
    tm = pdfcoords.to_page(page)
    for k in range(len(keep), len(order)):
        a, b = found[order[k]], new_found[k]
        if not b.get("path") or (a["stroke"], a["fill"]) != (b["stroke"], b["fill"]):
            return None
        ra = pymupdf.Rect(a["box"]) * (a["ctm"] * tm)
        rb = pymupdf.Rect(b["box"]) * (b["ctm"] * tm)
        scale_a = math.sqrt(abs(a["ctm"].a * a["ctm"].d - a["ctm"].b * a["ctm"].c))
        scale_b = math.sqrt(abs(b["ctm"].a * b["ctm"].d - b["ctm"].b * b["ctm"].c))
        if max(abs(ra.x0 - rb.x0), abs(ra.y0 - rb.y0), abs(ra.x1 - rb.x1),
               abs(ra.y1 - rb.y1)) > 0.01 or \
                abs(a["width"] * scale_a - b["width"] * scale_b) > 0.01:
            return None
    _add_reset_gs(page)
    _set_contents(page, new_data)
    ident = pymupdf.Matrix(1, 0, 0, 1, 0, 0)
    origin = [(n, ident if n in done else None) for n in order]
    return _rebuilt(page, new_data, new_found, objs, origin, clips_kept=False)


def _lift_unit(data, d, starts):
    """(start, end) of what _lift moves for object d: its instructions with the
    q <matrix> cm ... Q  wrapper a move put around them (around its own clip's  q ... Q
    too, when it was moved with it), and the  q <colors, line style> ... Q  wrapper
    Properties put around that, if any. None when it has no move's wrapper (then it wasn't
    moved here)."""
    s, e = d["start"], d["end"]
    own = _OWN_COLOR.search(data, max(0, s - 400), s)
    if own and own.end() == s:
        k = len(_WRAP_ANY.findall(own.group(3) or b"")) + 1
        if k > 1 and data[e:e + 3 * k] == b"\nQ\n" * k:
            return own.start(), e + 3 * k
    w = _WRAP.search(data, max(0, s - 200), s)
    if w and w.end() == s and data[e:e + 3] == b"\nQ\n":
        return w.start(), e + 3
    span = _own_clip_span(data, starts, s, e)
    if span is not None:
        q0, q1 = span
        w = _WRAP.search(data, max(0, q0 - 200), q0)
        if w and w.end() == q0 and data[q1:q1 + 3] == b"\nQ\n":
            return w.start(), q1 + 3
    return None


def _opened(head):
    """(the matrix the  cm  instructions in head, read in order, add, the marked contents
    still open at its end) for the instructions ahead of an object in what _lift moves; the
    matrix is None when it can't be told (an unbalanced  Q)."""
    m, stack, marks = pymupdf.Matrix(1, 0, 0, 1, 0, 0), [], 0
    for op, args, _s, _e in _tokens(head):
        if op == b"q":
            stack.append(m)
        elif op == b"Q":
            if not stack:
                return None, 0
            m = stack.pop()
        elif op == b"cm" and len(args) >= 6:
            vals = [_num(t) for t in args[-6:]]
            if None in vals:
                return None, 0
            m = pymupdf.Matrix(*vals) * m
        elif op in (b"BDC", b"BMC"):
            marks += 1
        elif op == b"EMC":
            marks -= 1
    return m, max(marks, 0)


def _clip_piece(data, span, d, n, t_pdf):
    """transform's piece for object n moved with its own clip: the whole  q ... Q  span
    wrapped in (or a wrapper already there folded into) one  q M cm ... Q ."""
    q0, q1 = span
    s, e, ctm = d["start"], d["end"], d["ctm"]
    # the matrices set inside the span before the object: ctm = inner x (ctm at q0)
    inner, stack = pymupdf.Matrix(1, 0, 0, 1, 0, 0), []
    for op, args, _s, _e in _tokens(data[q0:s]):
        if op == b"q":
            stack.append(inner)
        elif op == b"Q":
            if stack:
                inner = stack.pop()
        elif op == b"cm" and len(args) >= 6:
            try:
                inner = pymupdf.Matrix(*[float(v) for v in args[-6:]]) * inner
            except (TypeError, ValueError):
                return None
    at_q = ~inner * ctm                         # the space at q0
    move = at_q * t_pdf * ~at_q                 # the move, in that space
    body = data[q0:q1]
    w = _WRAP.search(data, max(0, q0 - 200), q0)
    if w and w.end() == q0 and data[q1:q1 + 3] == b"\nQ\n":
        outer = pymupdf.Matrix(*[float(v) for v in w.group(1).split()])
        head = _head(tuple(move * outer), w.end() - w.start())
        new_ctm = inner * _written(head) * ~outer * at_q
        return (w.start(), q1 + 3, head + body + b"\nQ\n", n, len(head) + s - q0, e - s,
                new_ctm * ~ctm, b"")
    head = _head(tuple(move))
    new_ctm = inner * _written(head) * at_q
    return (q0, q1, head + body + b"\nQ\n", n, len(head) + s - q0, e - s, new_ctm * ~ctm, b"")


def _scan_copies(heads, inner, tail=b"\nQ\n"):
    """scan(b"".join(head + inner + tail for head in heads)) where each head is a
    "q <a b c d e f> cm" wrapper and inner draws the same in each: inner is read once and
    its objects repeated under each head's matrix (copying a big selection writes the same
    instructions for every copy). Each copy starts from the same state (q ... Q), so the
    result is exactly what reading it all would give."""
    one = scan(inner)
    out, pos = [], 0
    for head in heads:
        m = _written(head)
        base = pos + len(head)
        for x in one:
            y = dict(x)
            y["start"] += base
            y["end"] += base
            y["ctm"] = x["ctm"] * m
            out.append(y)
        pos = base + len(inner) + len(tail)
    return out


def _splice(data, pieces):
    """data with each (start, end, new bytes, ...) of pieces put in, in one pass (not one
    copy of a whole big drawing for each of thousands of pieces)."""
    out, pos = [], 0
    for s, e, piece, *_ in sorted(pieces, key=lambda p: p[0]):
        out.append(data[pos:s])
        out.append(piece)
        pos = e
    out.append(data[pos:])
    return b"".join(out)


def _written(head):
    """The matrix exactly as written in a  q a b c d e f cm  wrapper (rounded), so the
    object's matrix matches what reading the page gives."""
    return pymupdf.Matrix(*[float(v) for v in head.split()[1:7]])


def _rebuilt(page, data, found, objs, origin, clips_kept=True):
    """The page's Objects after an edit, from its new scan entries `found` (no second read of
    the whole drawing). origin[k] says where entry k came from: (old number, None) for an
    object left as it was, (old number, Matrix) for one moved or copied by that matrix (in
    page coordinates), None for one written anew. Lines already read carry over (moved
    along), so a big drawing's lines aren't read again after every command.

    A scan entry an edit left exactly as it was (same place in the stream, same matrix) is
    shared with the old Objects, not copied (copying 200,000 of them took a good part of a
    small edit on a big sheet): nothing changes a scan entry in place, edits make new ones.
    Items stay each Objects' own (marks on the new ones don't touch the old).
    clips_kept: the edit left every clipping path as it was (their shapes carry over)."""
    if objs is None:
        return Objects(page, data, found)
    old = {it["n"]: it for it in objs.items}
    # shapes left as they were (same matrix and box: only their place in the stream moved)
    # are taken over as they are, with their outline
    reuse = {}
    for k, o in enumerate(origin):
        if o is not None and o[1] is None:
            src = old.get(o[0])
            if src is not None and src["kind"] == "shape":
                reuse[k] = src
    new = Objects(page, data, found, reuse,
                  getattr(objs, "clip_keys", None) if clips_kept else None)
    Point = pymupdf.Point
    for it in new.items:
        o = origin[it["n"]] if it["n"] < len(origin) else None
        if o is None or it["n"] in reuse:
            continue
        src = old.get(o[0])
        if src is None or "lines" not in src or src["kind"] != it["kind"]:
            continue
        if o[1] is None:
            it["lines"] = src["lines"]
        else:
            a, b, c, d, e, f = tuple(o[1])
            it["lines"] = [[Point(q.x * a + q.y * c + e, q.x * b + q.y * d + f) for q in line]
                           for line in src["lines"]]
    return new


def _moved(page, data, found, pieces, objs=None, t_page=None, clips_moved=False):
    """The page's Objects after transform, from the old scan instead of reading the whole
    drawing again: a moved object is wrapped in its own  q M cm ... Q, which leaves the
    graphics state of everything after it as it was, so the other objects only shift by
    the bytes added before them, and the moved one gets M in front of its matrix.
    An object's own state settings (CAD exporters put the color and width inside the shape)
    move in front of it, so its recorded state is the state after them. clips_moved: a clip
    moved along with its object (its shape is read again when needed)."""
    if objs is not None and all(len(p[2]) == p[1] - p[0] for p in pieces):
        got = _moved_in_place(page, data, found, pieces, objs, t_page, clips_moved)
        if got is not None:
            return got
    new = list(found)                   # (unchanged entries shared, see _rebuilt)
    by_n = {p[3]: p for p in pieces}
    shift = 0
    edits = sorted(pieces)                      # front to back
    k = 0
    for n, d in enumerate(found):
        while k < len(edits) and edits[k][1] <= d["start"] and edits[k][3] != n:
            s, e, piece = edits[k][:3]
            shift += len(piece) - (e - s)
            k += 1
        p = by_n.get(n)
        if p is None:
            if shift:
                new[n] = dict(d)
                new[n]["start"] = d["start"] + shift
                new[n]["end"] = d["end"] + shift
            continue
        s, e, piece, _n, off, size, m, state = p
        new[n] = dict(d)
        new[n]["start"] = s + shift + off
        new[n]["end"] = new[n]["start"] + size
        new[n]["ctm"] = pymupdf.Matrix(m) * d["ctm"]
        if state:
            new[n]["state"] = _state_after(d.get("state", b""), state)
        shift += len(piece) - (e - s)
        k += 1
    origin = [(n, t_page if n in by_n else None) for n in range(len(found))]
    return _rebuilt(page, data, new, objs, origin, clips_kept=not clips_moved)


def _moved_in_place(page, data, found, pieces, objs, t_page, clips_moved):
    """_moved when no piece changed length (a wrapper written over again: _head), so every
    other object is where it was in the stream: its scan entry and its item are the old
    ones, shared (nothing changes them in place: see _rebuilt), and only the moved ones are
    made anew, as a read makes them, their lines moved along. A big drawing's moved group
    then takes a few milliseconds, not a pass over its 200,000 objects. None when it can't
    be done (an object that has no item now, or had none): then the general way."""
    new_found = list(found)
    entries = []
    for s, _e, _piece, n, off, size, m, state in pieces:
        d = found[n]
        x = dict(d)
        x["start"] = s + off
        x["end"] = x["start"] + size
        x["ctm"] = pymupdf.Matrix(m) * d["ctm"]
        if state:
            x["state"] = _state_after(d.get("state", b""), state)
        new_found[n] = x
        entries.append(n)
    part = Objects.__new__(Objects)
    for _ in part.build_steps(page, data, [new_found[n] for n in entries]):
        pass
    made = {}
    for it in part.items:
        it["n"] = entries[it["n"]]
        made[it["n"]] = it
    items = list(objs.items)
    rows = []
    a, b, c, d_, e, f = tuple(t_page)
    Point = pymupdf.Point
    for n in entries:
        i = bisect.bisect_left(items, n, key=lambda it: it["n"])
        old = items[i] if i < len(items) and items[i]["n"] == n else None
        it = made.get(n)
        if old is None or it is None or old["kind"] != it["kind"]:
            return None
        if "lines" in old:
            it["lines"] = [[Point(q.x * a + q.y * c + e, q.x * b + q.y * d_ + f) for q in line]
                           for line in old["lines"]]
        items[i] = it
        rows.append(i)
    new = Objects.__new__(Objects)
    new.data, new.tm, new.found, new.items = data, objs.tm, new_found, items
    new.clip_keys = None if clips_moved else objs.clip_keys
    index = getattr(objs, "_at_index", None)
    if index is not None and index.size == len(items):
        # (the lookup of what's under the pointer: the moved ones' boxes put in a copy)
        new._at_index = index.replaced(rows, [items[i]["rect"] for i in rows],
                                       [items[i].get("width", 0) / 2 for i in rows])
        new._segments = {k: v for k, v in objs._segments.items() if k not in made}
    return new


def move_to(page, ns, old_rect, new_rect, objs=None):
    """Move / scale objects ns so their common box old_rect becomes new_rect. Returns the
    page's new Objects when it could be worked out without reading the page again."""
    o, r = pymupdf.Rect(old_rect), pymupdf.Rect(new_rect)
    sx = r.width / o.width if o.width else 1.0
    sy = r.height / o.height if o.height else 1.0
    t = pymupdf.Matrix(1, 0, 0, 1, -o.x0, -o.y0) * pymupdf.Matrix(sx, 0, 0, sy, r.x0, r.y0)
    return transform(page, ns, t, objs, lift=True)


def rotate(page, ns, rect, degrees, objs=None):
    """Turn objects ns about the center of rect (positive = clockwise as shown)."""
    r = pymupdf.Rect(rect)
    c = (r.tl + r.br) / 2
    t = pymupdf.Matrix(1, 0, 0, 1, -c.x, -c.y) * pymupdf.Matrix(degrees) * \
        pymupdf.Matrix(1, 0, 0, 1, c.x, c.y)
    return transform(page, ns, t, objs)


@_gc_paused
def copies(page, ns, matrices, objs=None, placed=None):
    """Copies of objects ns, one for each Matrix in matrices (unrotated page coordinates): each
    drawn right after its original, in a  q <M> cm ... Q  wrapper, so it looks the same (the
    state in effect there is the original's) and leaves the state of what follows alone."""
    tm = pdfcoords.to_page(page)
    data = _contents(page)
    if objs is not None and objs.found and objs.data == data:
        found = objs.found
    else:
        found = scan(data)
    have = objs is not None and objs.found and objs.data == data
    ns = sorted(set(ns))
    if ns and ns[-1] >= len(found):
        raise ValueError(tr("The object is no longer on the page."))
    if len(ns) > 1 and _groupable(page, data, found, ns):
        return _copies_together(page, data, found, ns, matrices, objs if have else None,
                                placed)
    adds = []
    tps = [tuple(tm * pymupdf.Matrix(t) * ~tm) for t in matrices]
    for n in sorted(set(ns)):
        if n >= len(found):
            raise ValueError(tr("The object is no longer on the page."))
        d = found[n]
        old = data[d["start"]:d["end"]]
        state, body = _split(old) if old[:2] != b"BI" else (b"", old)
        c = tuple(d["ctm"])
        ci = _inv(c)
        heads = [b"\nq %.6f %.6f %.6f %.6f %.4f %.4f cm\n" % _mul(_mul(c, tp), ci) for tp in tps]
        add = b"".join(h + body + b"\nQ\n" for h in heads)
        adds.append((d["end"], d["end"], add, n, state, heads, body))
    new_data = _splice(data, adds)
    _set_contents(page, new_data)
    got = {a[3]: _scan_copies(a[5], a[6]) for a in adds}
    if placed is not None:
        # where the originals are now: each one's copies come right after it
        placed["originals"], before = [], 0
        for a in adds:
            placed["originals"].append(a[3] + before)
            before += len(got[a[3]])
    if not have:
        return None
    # the new scan: each original, then its copies (scanned on their own, under its matrix)
    by_n = {a[3]: a for a in adds}
    out, origin, shift = [], [], 0
    for n, d in enumerate(found):
        if shift:
            e = dict(d)
            e["start"] += shift
            e["end"] += shift
        else:
            e = d                       # (unchanged: shared, see _rebuilt)
        out.append(e)
        origin.append((n, None))
        a = by_n.get(n)
        if a is None:
            continue
        at, _e, add, _n, state = a[:5]
        after = _state_after(d.get("state", b""), state) if state else d.get("state", b"")
        mine = got[n]
        for k, x in enumerate(mine):
            x = dict(x)
            x["start"] += at + shift
            x["end"] += at + shift
            x["ctm"] = x["ctm"] * d["ctm"]
            x["ctx"] = d.get("ctx")
            x["state"] = after
            if x.get("path"):
                x["width"] = d.get("width", x["width"])
            out.append(x)
            # (one object per copy: its lines are the original's, moved)
            origin.append((n, matrices[k]) if len(mine) == len(matrices) else None)
        shift += len(add)
    return _rebuilt(page, new_data, out, objs, origin)


def _copies_together(page, data, found, ns, matrices, objs, placed=None):
    """copies() of several objects that can be drawn together (_groupable): each copy of the
    whole selection goes after the last selected object, its objects in their order, as a big
    array's group copies do, so a copy is drawn over the originals (as CAD programs draw new
    objects on top) and small and big arrays stack the same way."""
    tm = pdfcoords.to_page(page)
    _own_resources(page)
    _add_reset_gs(page)
    last = found[ns[-1]]
    ci = _inv(tuple(last["ctm"]))
    inner = b"\n".join([_DEFAULTS] + _standalone(data, found, ns))
    heads = [b"\nq\n%.6f %.6f %.6f %.6f %.4f %.4f cm\n" %
             _mul(tuple(tm * pymupdf.Matrix(t) * ~tm), ci) for t in matrices]
    add = b"".join(h + inner + b"\nQ\n" for h in heads)
    at = last["end"]
    new_data = data[:at] + add + data[at:]
    _set_contents(page, new_data)
    if placed is not None:
        placed["originals"] = list(ns)  # (the copies all come after them)
    if objs is None:
        return None
    after = _after_last(data, last)
    got = _scan_copies(heads, inner)
    one_each = len(got) == len(matrices) * len(ns)
    out, origin = [], []
    for n, d in enumerate(found):
        if d["start"] >= at:
            e = dict(d)
            e["start"] += len(add)
            e["end"] += len(add)
        else:
            e = d                       # (unchanged: shared, see _rebuilt)
        out.append(e)
        origin.append((n, None))
        if n == ns[-1]:
            states = {}
            for k, x in enumerate(got):
                x = dict(x)
                x["start"] += at
                x["end"] += at
                x["ctm"] = x["ctm"] * last["ctm"]
                x["ctx"] = last.get("ctx")
                own = x.get("state", b"")
                if own not in states:   # (copies share a few distinct settings)
                    states[own] = _state_after(after, own)
                x["state"] = states[own]
                out.append(x)
                # (copy k // len(ns) of object ns[k % len(ns)]: its lines, moved)
                origin.append((ns[k % len(ns)], matrices[k // len(ns)]) if one_each else None)
    return _rebuilt(page, new_data, out, objs, origin)


def _contexts(data, starts):
    """{start: (marked content around it, clipping in effect)} for objects starting at
    starts: two objects with the same value are drawn under the same clip, in the same
    layer."""
    want = sorted(set(starts))
    out, i = {}, 0
    bdc, clip, stack = [], [], []
    for op, _args, s_, e_ in _tokens(data):
        while i < len(want) and want[i] <= s_:
            out[want[i]] = (tuple(bdc), tuple(clip))
            i += 1
        if i >= len(want):
            break
        if op == b"q":
            stack.append(len(clip))
        elif op == b"Q":
            if stack:
                del clip[stack.pop():]
        elif op in (b"BDC", b"BMC"):
            bdc.append(data[s_:e_])
        elif op == b"EMC":
            if bdc:
                bdc.pop()
        elif op in (b"W", b"W*"):
            clip.append(s_)
    for w in want[i:]:
        out[w] = (tuple(bdc), tuple(clip))
    return out


def _used_resources(doc, page, body):
    """A resource dictionary (text) with just the page's resources that body uses."""
    used = {}
    for op, args, _s, _e in _tokens(body):
        cat = _RES_OPS.get(op)
        if cat is not None:
            for a in args:
                if isinstance(a, bytes) and a.startswith(b"/"):
                    used.setdefault(cat, set()).add(a[1:].decode("latin-1"))
    parts = []
    for cat, keys in sorted(used.items()):
        have = _res_entries(doc, page.xref, "Resources/" + cat)
        items = []
        for k in sorted(keys):
            if k in have:
                text = _value_text(*have[k])
                if text is not None:
                    items.append("/%s %s" % (k, text))
        if items:
            parts.append("/%s<<%s>>" % (cat, " ".join(items)))
    return "<<%s>>" % "".join(parts)


def holds_text(doc, xref, depth=0):
    """Whether drawing group xref (a Form XObject) may draw text, itself or in a group
    inside it (True when it can't be told)."""
    try:
        if b"BT" in (doc.xref_stream(xref) or b""):
            return True
        for kind, val in _res_entries(doc, xref, "Resources/XObject").values():
            if kind != "xref":
                continue
            sub = int(val.split()[0])
            if doc.xref_get_key(sub, "Subtype")[1] == "/Form" and (
                    depth >= 8 or holds_text(doc, sub, depth + 1)):
                return True
    except Exception:
        return True                     # (unreadable: it may)
    return False


def group_size(doc, xref, memo=None, depth=0):
    """How many objects drawing group xref draws, counting the groups inside it (an Array of
    a group copies all of them)."""
    memo = {} if memo is None else memo
    if xref in memo:
        return memo[xref]
    memo[xref] = 1                      # (a group inside itself counts once)
    try:
        data = doc.xref_stream(xref) or b""
        inner = {("/" + k).encode(): v for k, v in
                 _res_entries(doc, xref, "Resources/XObject").items()}
    except Exception:
        return 1
    n = 0
    for d in scan(data):
        kind, val = inner.get(d.get("name"), (None, None))
        if d.get("name") and kind == "xref" and depth < 8:
            sub = int(val.split()[0])
            if doc.xref_get_key(sub, "Subtype")[1] == "/Form":
                n += group_size(doc, sub, memo, depth + 1)
                continue
        n += 1
    memo[xref] = max(n, 1)
    return memo[xref]


def _groupable(page, data, found, ns):
    """Objects ns can be drawn together somewhere else and look the same: plain shapes and
    pictures (a group's own size isn't known), all under the same clipping and in the same
    layer (marked content), as copies placed right after the last of them are."""
    pictures = {("/" + g[7]).encode() for g in page.get_images(full=True)}
    if any(not found[n].get("path") and found[n].get("name") not in pictures for n in ns):
        return False
    ctx = [found[n].get("ctx") for n in ns]
    if None in ctx:                     # (entries made some other way: read the stream)
        ctx = _contexts(data, [found[n]["start"] for n in ns]).values()
    return len(set(ctx)) == 1


def _standalone(data, found, ns):
    """Each of objects ns as instructions that draw it the same anywhere (after _DEFAULTS):
    q <its matrix> cm <its colors, line style...> <its instructions> Q."""
    out = []
    for n in ns:
        d = found[n]
        out.append(b"q\n%.6f %.6f %.6f %.6f %.4f %.4f cm\n" % tuple(d["ctm"]) +
                   d.get("state", b"") + b"\n" + data[d["start"]:d["end"]] + b"\nQ")
    return out


def _after_last(data, last):
    """The state in effect right after object last: its own settings (colors, width) stay."""
    lo = data[last["start"]:last["end"]]
    own = _split(lo)[0] if lo[:2] != b"BI" else b""
    return _state_after(last.get("state", b""), own) if own else last.get("state", b"")


@_gc_paused
def block_copies(page, ns, matrices, objs=None, placed=None):
    """Copies of objects ns by reference, for big arrays: the objects go once into a drawing
    group (a Form XObject, as CAD programs export blocks), and each copy is one line placing
    it,  q <M> cm /KzBlockN Do Q,  right after the last of them (where the drawing's
    position matrix is that object's). Much quicker, and the file stays small, where copying
    every object for every copy would write the drawing out hundreds of times. The copies
    are groups in Edit objects (Ungroup takes one apart). Returns the page's new Objects
    when objs was given."""
    doc = page.parent
    tm = pdfcoords.to_page(page)
    data = _contents(page)
    have = objs is not None and objs.found and objs.data == data
    found = objs.found if have else scan(data)
    ns = sorted(set(ns))
    if not ns or ns[-1] >= len(found):
        raise ValueError(tr("The object is no longer on the page."))
    # Only where a group looks exactly like copies written out one by one: plain shapes and
    # pictures (a group's own size isn't known here), all under the same clipping and in the
    # same layer (marked content), as the copies placed after the last of them will be.
    # Anything else is copied the usual way.
    if not _groupable(page, data, found, ns):
        return copies(page, ns, matrices, objs, placed)
    _own_resources(page)
    _add_reset_gs(page)
    body = [_DEFAULTS] + _standalone(data, found, ns)
    xs, ys, pad = [], [], 0.0
    for n in ns:
        d = found[n]
        x0, y0, x1, y1 = d["box"] if d.get("path") else (0, 0, 1, 1)
        if d.get("path"):
            c = d["ctm"]                # (the width is in the object's units, the box isn't)
            scale = math.sqrt(abs(c.a * c.d - c.b * c.c))
            pad = max(pad, (d.get("width", 1.0) * 2 + 1) * max(scale, 1.0))
        for x, y in ((x0, y0), (x1, y0), (x0, y1), (x1, y1)):
            q = pymupdf.Point(x, y) * d["ctm"]
            xs.append(q.x)
            ys.append(q.y)
    # the group's own resources: only what its drawing uses (sharing the page's whole set
    # made each Ungroup copy all of it into the page again)
    res = _used_resources(doc, page, b"\n".join(body))
    xref = doc.get_new_xref()
    doc.update_object(xref, "<</Type/XObject/Subtype/Form/BBox[%g %g %g %g]/Resources %s>>"
                      % (min(xs) - pad, min(ys) - pad, max(xs) + pad, max(ys) + pad, res))
    _put_stream(doc, xref, b"\n".join(body))
    name = b"KzBlock%d" % xref
    _set_resource(doc, page.xref, "XObject", name.decode(), "%d 0 R" % xref)
    last = found[ns[-1]]
    ci = _inv(tuple(last["ctm"]))
    heads = [b"\nq\n%.6f %.6f %.6f %.6f %.4f %.4f cm\n" % _mul(tuple(tm * pymupdf.Matrix(t) * ~tm),
                                                                ci) for t in matrices]
    inner = b"/%s Do" % name
    add = b"".join(h + inner + b"\nQ\n" for h in heads)
    at = last["end"]
    new_data = data[:at] + add + data[at:]
    _set_contents(page, new_data)
    if placed is not None:
        placed["originals"] = list(ns)  # (the copies all come after them)
    if not have:
        return None
    after = _after_last(data, last)
    out, origin = [], []
    for n, d in enumerate(found):
        if d["start"] >= at:
            e = dict(d)
            e["start"] += len(add)
            e["end"] += len(add)
        else:
            e = d                       # (unchanged: shared, see _rebuilt)
        out.append(e)
        origin.append((n, None))
        if n == ns[-1]:
            for x in _scan_copies(heads, inner):
                x = dict(x)
                x["start"] += at
                x["end"] += at
                x["ctm"] = x["ctm"] * last["ctm"]
                x["ctx"] = last.get("ctx")
                x["state"] = after
                out.append(x)
                origin.append(None)
    return _rebuilt(page, new_data, out, objs, origin)


def subpaths(data, obj):
    """A path object's pieces: (state bytes, [(subpath bytes, polyline in the object's own
    coordinates, closed)], paint operator bytes)."""
    state, parts, paint = [], [], b""
    cur = None
    first = last = None
    old = data[obj["start"]:obj["end"]]
    toks = _path_tokens(old)
    if toks is None:
        toks = [(op, args, old[s_:e_]) for op, args, s_, e_ in _tokens(old)]
    for op, args, raw in toks:
        if op in _STATE:
            state.append(raw)
            continue
        if op in _PAINT or op == b"n":
            paint = raw
            if op in (b"s", b"b", b"b*") and cur is not None and not cur[2]:
                if cur[1][-1] != first:
                    cur[1].append(first)
                cur[2] = True           # (these paint operators close the last subpath)
            continue
        k = _CONSTRUCT.get(op)
        if k is None:
            continue
        vals = [_num(t) for t in args[-k:]] if k else []
        if k and (len(args) < k or None in vals):
            continue
        P = [pymupdf.Point(vals[i], vals[i + 1]) for i in range(0, len(vals), 2)]
        if op == b"m":
            cur = [raw, [P[0]], False]
            parts.append(cur)
            first = last = P[0]
        elif op == b"re":
            x, y, w, h = vals
            c = [pymupdf.Point(x, y), pymupdf.Point(x + w, y), pymupdf.Point(x + w, y + h),
                 pymupdf.Point(x, y + h), pymupdf.Point(x, y)]
            parts.append([raw, c, True])
            cur = None
            first = last = c[0]
        elif cur is None:
            continue
        else:
            cur[0] += b" " + raw
            if op == b"l":
                cur[1].append(P[0])
                last = P[0]
            elif op == b"c":
                cur[1] += _bezier(last, P[0], P[1], P[2])
                last = P[2]
            elif op == b"v":
                cur[1] += _bezier(last, last, P[0], P[1])
                last = P[1]
            elif op == b"y":
                cur[1] += _bezier(last, P[0], P[1], P[1])
                last = P[1]
            elif op == b"h" and first is not None:
                cur[1].append(first)
                cur[2] = True
                last = first
    return b" ".join(state), [tuple(p_) for p_ in parts], paint


# ---- a subpath's own lines and curves (Trim keeps a curve a curve) ----------------------
FINE_STEPS = 48                 # a curve's steps when Trim looks for where lines cross it


def segments(raw):
    """A subpath's pieces as written (raw: its bytes from subpaths()), in the object's own
    coordinates: ([("l", p0, p1) or ("c", p0, p1, p2, p3)], closed). None when it has
    nothing but a point."""
    toks = _path_tokens(raw)
    if toks is None:
        toks = [(op, args, raw[s_:e_]) for op, args, s_, e_ in _tokens(raw)]
    segs, first, last, closed = [], None, None, False
    for op, args, _raw in toks:
        k = _CONSTRUCT.get(op)
        if k is None:
            continue
        vals = [_num(t) for t in args[-k:]] if k else []
        if k and (len(args) < k or None in vals):
            continue
        P = [pymupdf.Point(vals[i], vals[i + 1]) for i in range(0, len(vals), 2)]
        if op == b"m":
            first = last = P[0]
        elif op == b"re":
            x, y, w, h = vals
            c = [pymupdf.Point(x, y), pymupdf.Point(x + w, y), pymupdf.Point(x + w, y + h),
                 pymupdf.Point(x, y + h), pymupdf.Point(x, y)]
            segs += [("l", a, b) for a, b in zip(c, c[1:])]
            first = last = c[0]
            closed = True
        elif last is None:
            continue
        elif op == b"l":
            segs.append(("l", last, P[0]))
            last = P[0]
        elif op == b"c":
            segs.append(("c", last, P[0], P[1], P[2]))
            last = P[2]
        elif op == b"v":
            segs.append(("c", last, last, P[0], P[1]))
            last = P[1]
        elif op == b"y":
            segs.append(("c", last, P[0], P[1], P[1]))
            last = P[1]
        elif op == b"h" and first is not None:
            if abs(last - first) > 1e-9:
                segs.append(("l", last, first))
            last = first
            closed = True
    return (segs, closed) if segs else None


def has_curves(raw):
    """A subpath's bytes (subpaths()) hold a curve."""
    return any(op in (b"c", b"v", b"y") for op in raw.split())


def _cubic_at(p0, p1, p2, p3, t):
    u = 1 - t
    return p0 * (u ** 3) + p1 * (3 * u * u * t) + p2 * (3 * u * t * t) + p3 * (t ** 3)


def _cubic_part(p0, p1, p2, p3, t0, t1):
    """The control points of the part of a cubic curve from t0 to t1 (the same curve)."""
    def split(a, b, c, d, t):           # (de Casteljau: the part after t)
        ab, bc, cd = a + (b - a) * t, b + (c - b) * t, c + (d - c) * t
        abc, bcd = ab + (bc - ab) * t, bc + (cd - bc) * t
        return abc + (bcd - abc) * t, bcd, cd, d
    q = (p0, p1, p2, p3) if t0 <= 0 else split(p0, p1, p2, p3, t0)
    if t1 >= 1:
        return q
    r = (t1 - t0) / (1 - t0) if t0 < 1 else 1.0

    def before(a, b, c, d, t):          # (the part before t)
        ab, bc, cd = a + (b - a) * t, b + (c - b) * t, c + (d - c) * t
        abc, bcd = ab + (bc - ab) * t, bc + (cd - bc) * t
        return a, ab, abc, abc + (bcd - abc) * t
    return before(*q, r)


def flatten(segs, steps=FINE_STEPS):
    """(points, starts): the subpath as a polyline, a curve in `steps` equal steps of its
    parameter, and where each piece's points start (its first point's number)."""
    pts, starts = [segs[0][1]], []
    for sg in segs:
        starts.append(len(pts) - 1)
        if sg[0] == "l":
            pts.append(sg[2])
        else:
            pts += [_cubic_at(*sg[1:], i / steps) for i in range(1, steps + 1)]
    return pts, starts


def piece_ops(segs, starts, u0, u1, closed, steps=FINE_STEPS):
    """The bytes of the part of the subpath from point number u0 to u1 (fractional, on its
    flatten() polyline; on a closed one u1 can go past the end, round to the start), drawn
    with its own lines and curves."""
    n = len(segs)
    total = starts[-1] + (1 if segs[-1][0] == "l" else steps)

    def where(u):
        lap = 0
        if closed and u > total:
            u, lap = u - total, n
        j = max(0, min(n - 1, _bisect(starts, u) - 1))
        size = 1 if segs[j][0] == "l" else steps
        return j + lap, max(0.0, min(1.0, (u - starts[j]) / size))
    j0, t0 = where(u0)
    j1, t1 = where(u1)
    out = []
    for j in range(j0, j1 + 1):
        sg = segs[j % n]
        a = t0 if j == j0 else 0.0
        b = t1 if j == j1 else 1.0
        if b - a <= 1e-9 and not (j == j0 == j1):
            continue
        if sg[0] == "l":
            p, q = sg[1] + (sg[2] - sg[1]) * a, sg[1] + (sg[2] - sg[1]) * b
            if not out:
                out.append(b"%.4f %.4f m" % (p.x, p.y))
            out.append(b"%.4f %.4f l" % (q.x, q.y))
        else:
            c = _cubic_part(*sg[1:], a, b)
            if not out:
                out.append(b"%.4f %.4f m" % (c[0].x, c[0].y))
            out.append(b"%.4f %.4f %.4f %.4f %.4f %.4f c" % (c[1].x, c[1].y, c[2].x, c[2].y,
                                                              c[3].x, c[3].y))
    return b" ".join(out)


def _bisect(a, x):
    import bisect
    return bisect.bisect_right(a, x)


def _polyline_ops(pts):
    out = [b"%.4f %.4f m" % (pts[0].x, pts[0].y)]
    out += [b"%.4f %.4f l" % (q.x, q.y) for q in pts[1:]]
    return b" ".join(out)


def rewrite_path(page, n, state, parts, paint, objs=None):
    """Write path object n again from (state, [(subpath bytes, polyline, closed) or a list of
    new pieces], paint): a subpath given as bytes is kept as it was; a new piece is a
    polyline (drawn as straight lines) or the bytes of an open subpath (piece_ops). Nothing
    left: the object goes."""
    body = []
    for part in parts:
        if isinstance(part, bytes):
            body.append(part)
        else:
            body += [pts if isinstance(pts, bytes) else _polyline_ops(pts)
                     for pts in part if isinstance(pts, bytes) or len(pts) >= 2]
    if not body:
        return delete(page, [n], objs)
    if paint == b"s" and parts and isinstance(parts[-1], bytes):
        body[-1] += b" h"               # (s closed the last subpath, kept as it was)
    paint = b"S" if paint in (b"s", b"") else paint
    new = (state + b" " if state else b"") + b" ".join(body) + b" " + paint
    return _edit(page, [n], lambda old, ctm: b"\n" + new + b"\n", objs)


_FILL_SET = _FILL | {b"cs"}            # (what sets a fill color, its color space included)
_STROKE_SET = _STROKE | {b"CS"}


# the colors recolor() wrote: a  q , a line of  r g b RG / rg , then the shape
# the  q <settings>  a shape was given by recolor (its colors, line width, dash; and, after
# them, the arrowheads it was given: /KZHeads ... DP, a marked-content point that draws
# nothing), searched for ending where the shape starts (\Z: at the end of the search, so an
# earlier  q  and settings don't stop it there; a move's  q ... cm  may come in between)
_OWN_COLOR = re.compile(
    rb"\nq\n((?:(?:-?[\d.]+ -?[\d.]+ -?[\d.]+ (?:RG|rg)|-?[\d.]+ w|\[[-\d. ]*\] -?[\d.]+ d) ?)*)"
    rb"\n(/KZHeads <<[^<>]*>> DP\n)?((?:\nq (?:-?[\d.]+ +){6}cm\n)*)\Z")
_HEADS_MARK = re.compile(rb"/KZHeads <</S/(\w+)/E/(\w+)/M/(\w+)/N (\d+)(?:/Z ([\d.]+))?>> DP")
_OC_MARK = re.compile(rb"^/OC\s*/[^\s/\[\]()<>{}%]+\s*BDC$")       # (a layer's marked content)
HEAD_KINDS = ("none", "open", "closed")      # a drawing line's arrowheads (closed: outlined)
HEAD_SCALES = (0.25, 5.0)    # their Arrowhead size's range (as annotations.HEAD_SCALES)
# a Line style's dash pattern, in line widths (as annotations.DASHES)
DASHES = {"solid": None, "dash": (3, 2), "dot": (1, 1.5), "dashdot": (3, 1.5, 1, 1.5)}


def _rgb_op(rgb, op):
    return b"%.4g %.4g %.4g " % tuple(max(0.0, min(1.0, float(c))) for c in rgb) + op


def width_scale(d):
    """How much a scan entry's matrix scales its line width (the square root of its area
    change): its width on the page is its own times this."""
    m = d.get("ctm")
    return math.sqrt(abs(m.a * m.d - m.b * m.c)) if m is not None else 1.0


def page_width(d):
    """A scan entry's line width as drawn on the page (points)."""
    return d.get("width", 1.0) * width_scale(d)


def _own(data, d):
    """The match of the  q <settings>  recolor gave shape d, or None."""
    s, e = d["start"], d["end"]
    m = _OWN_COLOR.search(data, max(0, s - 400), s)
    if m and m.end() == s and data[e:e + 3] == b"\nQ\n":
        return m
    return None


def heads_of(data, d):
    """The arrowheads a drawing line was given (Properties > Start / End arrowhead, Middle
    arrow, Arrowhead size): (start, end, middle, how many subpaths they added, their size:
    1 the size the line width gives), or None when it has none."""
    m = _own(data, d)
    h = _HEADS_MARK.search(m.group(2) or b"") if m else None
    if not h:
        return None
    return tuple(x.decode() for x in h.groups()[:3]) + (int(h.group(4)),
                                                         head_scale(h.group(5) or 1))


def head_scale(v):
    """An Arrowhead size (1 = the size the line width gives) within HEAD_SCALES."""
    try:
        v = float(v)
    except (TypeError, ValueError):
        return 1.0
    return min(HEAD_SCALES[1], max(HEAD_SCALES[0], v)) if v == v else 1.0


def head_length(width, size=1.0):
    """How long a line's arrowheads are drawn: from its width on the page (points), times
    its Arrowhead size."""
    return max(6.0, 3.0 * width + 3.0) * head_scale(size)


def head_marker(heads, count, size=1.0):
    """The /KZHeads marked-content point recording a line's arrowheads (heads: start, end,
    middle), the subpaths they added (count) and their Arrowhead size (left out at 1)."""
    size = head_scale(size)
    z = b"" if abs(size - 1.0) < 1e-6 else b"/Z %.4g" % size
    return b"/KZHeads <</S/%s/E/%s/M/%s/N %d%s>> DP\n" % (
        heads[0].encode(), heads[1].encode(), heads[2].encode(), count, z)


def _color_hex(op, args):
    """A color operator's color as #rrggbb (gray, RGB or CMYK), or None (a pattern, a name)."""
    try:
        v = [float(a) for a in args]
    except (TypeError, ValueError):
        return None
    if len(v) == 1:
        v = v * 3
    elif len(v) == 4:
        c, mg, y, k = v
        v = [(1 - c) * (1 - k), (1 - mg) * (1 - k), (1 - y) * (1 - k)]
    elif len(v) != 3:
        return None
    return "#%02x%02x%02x" % tuple(round(max(0.0, min(1.0, x)) * 255) for x in v)


def style_of(d):
    """What a shape is drawn with, from the settings in effect for it: its line color and
    fill color (#rrggbb, or None) and its Line style (a key of DASHES)."""
    stroke = fill = None
    dash = "solid"
    for op, args, _s, _e in _tokens(d.get("state") or b""):
        if op in (b"RG", b"G", b"K", b"SC", b"SCN"):
            stroke = _color_hex(op, args)
        elif op in (b"rg", b"g", b"k", b"sc", b"scn"):
            fill = _color_hex(op, args)
        elif op == b"d":
            dash = _dash_key(args, d.get("width") or 1.0)
    if stroke is None and d.get("stroke"):
        stroke = "#000000"              # (the default: black)
    if fill is None and d.get("fill"):
        fill = "#000000"
    return {"stroke": stroke if d.get("stroke") else None,
            "fill": fill if d.get("fill") else None, "dash": dash}


def _dash_key(args, width):
    """The Line style a dash array is closest to (a  [a b] p d  operator's operands)."""
    try:
        arr = [float(t) for t in b" ".join(a for a in args[:-1] if a).strip(b"[]").split()]
    except (TypeError, ValueError):
        return "dash"
    if not arr or not any(arr):
        return "solid"
    w = max(float(width), 1e-6)
    ratios = [x / w for x in arr]
    best = min(((k, pat) for k, pat in DASHES.items() if pat),
               key=lambda kp: sum(abs(a - b) for a, b in zip(ratios, kp[1])) +
               3 * abs(len(ratios) - len(kp[1])))
    return best[0]


def _dash_op(key, width_user):
    pattern = DASHES.get(key)
    if not pattern:
        return b"[] 0 d"
    w = max(float(width_user), 1e-6)
    return b"[" + b" ".join(b"%.3f" % (k * w) for k in pattern) + b"] 0 d"


def _first_dash(state, dash_op=None):
    """The first dash's length (shape units) of the dash in effect: dash_op (a new  d
    operator) or the last in state; None for a solid line."""
    ops = [(op, args) for op, args, _s, _e in _tokens(state or b"") if op == b"d"]
    if dash_op is not None:
        ops = [(op, args) for op, args, _s, _e in _tokens(dash_op) if op == b"d"]
    if not ops:
        return None
    try:
        arr = [float(t) for t in b" ".join(a for a in ops[-1][1][:-1] if a)
               .strip(b"[]").split()]
    except (TypeError, ValueError):
        return None
    return arr[0] if arr and arr[0] > 0 else None


def can_have_heads(body, added=0):
    """Whether a shape's path and paint (body) is an open line arrowheads can go on: stroked
    only, no closed subpath, no rectangle, plain numbers. added: how many subpaths at its end
    are arrowheads given before (left out of the check)."""
    toks = _path_tokens(body)
    if not toks or toks[-1][0] != b"S" or toks[0][0] != b"m":
        return False
    subs = _subpaths(toks[:-1])
    if added:
        subs = subs[:max(1, len(subs) - added)]
    return all(op in (b"m", b"l", b"c", b"v", b"y") for sub in subs for op, _a, _r in sub)


def _subpaths(toks):
    subs = []
    for op, args, raw in toks:
        if op == b"m":
            subs.append([])
        if subs:
            subs[-1].append((op, args, raw))
    return subs


def _points(sub):
    """A subpath's points in order (curves' control points too: their directions)."""
    out = []
    for _op, args, _raw in sub:
        v = [float(a) for a in args]
        out += [pymupdf.Point(v[i], v[i + 1]) for i in range(0, len(v) - 1, 2)]
    return out


def _arrow(tip, frm, length, closed, piece=None):
    """An arrowhead's subpaths at tip, coming from frm (piece coordinates). piece: on a
    dashed line, the longest piece each stroke is cut into (each piece is a subpath of its
    own, and a dash pattern starts again at each subpath, so the arrowhead is drawn solid on
    a dashed or dotted line); None: one subpath."""
    u = tip - frm
    n = abs(u)
    if n < 1e-9:
        return []
    u = u / n
    side = pymupdf.Point(-u.y, u.x) * (length * 0.45)
    back = tip - u * length
    a, b = back + side, back - side
    if not piece:
        return [b"%.3f %.3f m %.3f %.3f l %.3f %.3f l%s" % (
            a.x, a.y, tip.x, tip.y, b.x, b.y, b" h" if closed else b"")]
    out = []
    for p, q in [(a, tip), (tip, b)] + ([(b, a)] if closed else []):
        k = max(1, math.ceil(abs(q - p) / piece))
        for i in range(k):
            x, y = p + (q - p) * (i / k), p + (q - p) * ((i + 1) / k)
            out.append(b"%.3f %.3f m %.3f %.3f l" % (x.x, x.y, y.x, y.y))
    return out


def _with_heads(body, heads, old_n, length, piece=None):
    """body (path and paint) with old_n subpaths added before taken off, and the arrowheads
    heads (start, end, middle: each a key of HEAD_KINDS) added: (new body, how many
    subpaths added). piece: see _arrow."""
    toks = _path_tokens(body)
    paint = toks[-1]
    subs = _subpaths(toks[:-1])
    if old_n:
        subs = subs[:max(1, len(subs) - old_n)]
    pts = [q for sub in subs for q in _points(sub)]
    added = []
    start, end, mid = heads
    if start in ("open", "closed") and len(pts) >= 2:
        frm = next((q for q in pts[1:] if abs(q - pts[0]) > 1e-9), None)
        if frm is not None:
            added += _arrow(pts[0], frm, length, start == "closed", piece)
    if end in ("open", "closed") and len(pts) >= 2:
        frm = next((q for q in reversed(pts[:-1]) if abs(q - pts[-1]) > 1e-9), None)
        if frm is not None:
            added += _arrow(pts[-1], frm, length, end == "closed", piece)
    if mid in ("open", "closed") and len(pts) >= 2:
        segs = [(a, b) for a, b in zip(pts, pts[1:]) if abs(b - a) > 1e-9]
        half = sum(abs(b - a) for a, b in segs) / 2
        for a, b in segs:
            n = abs(b - a)
            if half <= n or (a, b) == segs[-1]:
                u = (b - a) / n
                c = a + u * min(half, n)
                added += _arrow(c + u * (length / 2), c - u * (length / 2) - u, length,
                                mid == "closed", piece)
                break
            half -= n
    raws = [raw for sub in subs for _op, _a, raw in sub]
    return b" ".join(raws + added + [paint[2]]), len(added)


def recolor(page, ns, stroke=None, fill=None, objs=None, width=None, dash=None, heads=None):
    """Give shapes ns (path objects) a new line color (stroke) and/or fill color (fill), each
    (r, g, b) from 0 to 1 or None to keep it; a new line width (width: points on the page,
    whatever the shape's own scale); a Line style (dash: a key of DASHES); and arrowheads
    (heads: {"start", "end", "mid"} -> a key of HEAD_KINDS, and "size" -> their Arrowhead size,
    on open lines only, added to the line's own path, so they move and turn with it). They're set in a  q ... Q  of the
    shape's own, so what's drawn after it keeps its settings; a shape restyled this way before
    has its settings replaced in that one (no nesting), and its arrowheads replaced. Pictures
    and groups are left as they are. objs: the page's Objects (already read). Returns the
    page's new Objects, or None."""
    if stroke is None and fill is None and width is None and dash is None and not heads:
        return objs
    data = _contents(page)
    found = objs.found if objs is not None and objs.found and objs.data == data else scan(data)
    shapes = [n for n in set(ns) if n < len(found) and found[n].get("path")]
    if width is not None or dash is not None or heads:
        shapes = [n for n in shapes if found[n].get("stroke")]
    if not shapes:
        return objs
    colors = ([_rgb_op(stroke, b"RG")] if stroke is not None else []) + \
        ([_rgb_op(fill, b"rg")] if fill is not None else [])
    pieces = {}
    for n in shapes:
        d = found[n]
        k = width_scale(d)
        k = k if k > 1e-12 else 1.0
        new_ops = list(colors)
        if width is not None:
            new_ops.append(b"%.4f w" % (max(0.0, width) / k))
        if dash is not None:
            w_user = (width / k) if width is not None else d.get("width", 1.0)
            new_ops.append(_dash_op(dash, w_user))
        s, e = d["start"], d["end"]
        old = data[s:e]
        m = _own(data, d)
        state, body = _split(old)
        marker = m.group(2) if m else None
        had = heads_of(data, d)
        if had and not heads and (width is not None or dash is not None):
            heads = {}          # (drawn again: they're as long as the line is wide, and solid)
        if heads is not None and (heads or had) and can_have_heads(body, had[3] if had else 0):
            want = (heads.get("start", had[0] if had else "none"),
                    heads.get("end", had[1] if had else "none"),
                    heads.get("mid", had[2] if had else "none"))
            size = head_scale(heads.get("size", had[4] if had else 1.0))
            w_page = (width if width is not None else page_width(d))
            length = head_length(w_page, size) / k
            first = _first_dash(d.get("state"),
                                _dash_op(dash, (width / k) if width is not None
                                         else d.get("width", 1.0)) if dash is not None
                                else None)
            body, count = _with_heads(body, want, had[3] if had else 0, length,
                                      first * 0.9 if first else None)
            marker = head_marker(want, count, size) if count else None
        if m:
            # restyled before: its settings (the line after its own  q ) replaced there, not
            # a wrapper in a wrapper
            ops = m.group(1)
            kept = [ops[s_:e_] for op, _a, s_, e_ in _tokens(ops)
                    if not (stroke is not None and op == b"RG")
                    and not (fill is not None and op == b"rg")
                    and not (width is not None and op == b"w")
                    and not (dash is not None and op == b"d")]
            piece = (state + b" " if state else b"") + body
            pieces[n] = (m.start(1), b" ".join(kept + new_ops) + b"\n" + (marker or b"") +
                         m.group(3) + piece)
        else:
            # its settings stay for what's after it; the new ones only for it
            pieces[n] = (state + b"\n" if state else b"") + b"\nq\n" + \
                b" ".join(new_ops) + b"\n" + (marker or b"") + body + b"\nQ\n"
    return _edit(page, list(pieces), None, objs, by_n=pieces)


def delete(page, ns, objs=None):
    """Take objects ns off the page. Returns the page's new Objects when objs (the old
    ones) were given, else None."""
    return _edit(page, ns, lambda old, ctm: b" " + (_split(old)[0] if old[:2] != b"BI"
                                                    else b"") + b" ", objs)


_RESET = b"KZReset"
_DEFAULTS = b"0 g 0 G 1 w 0 J 0 j 10 M [] 0 d /KZReset gs"


def _add_reset_gs(page):
    """Give the page an ExtGState /KZReset (fully opaque, normal blending, no soft mask), so
    a moved object can drop the transparency in effect where it lands."""
    doc = page.parent
    value = "<</Type/ExtGState/CA 1/ca 1/BM/Normal/SMask/None>>"
    kind, val = doc.xref_get_key(page.xref, "Resources")
    if kind == "xref":
        res_xref, prefix = int(val.split()[0]), ""
    else:
        if kind != "dict":
            doc.xref_set_key(page.xref, "Resources", "<<>>")
        res_xref, prefix = page.xref, "Resources/"
    kind, val = doc.xref_get_key(res_xref, prefix + "ExtGState")
    if kind == "xref":
        doc.xref_set_key(int(val.split()[0]), "KZReset", value)
    else:
        if kind != "dict":
            doc.xref_set_key(res_xref, prefix + "ExtGState", "<<>>")
        doc.xref_set_key(res_xref, prefix + "ExtGState/KZReset", value)


def reorder(page, ns, how, dry_run=False):
    """Change where objects ns sit in the drawing order: front, back (of everything on the
    page, text included), forward, backward (past the next / previous object they overlap).
    Each moved object is redrawn as  q <matrix> cm <its colors, line style, transparency>
    <its instructions> Q  at the new place, so it looks the same; its old instructions are
    removed (state settings kept for what follows). A clipping path that was in effect at
    its old place doesn't come with it. Returns False if there's nowhere to move (dry_run:
    only check)."""
    tm = pdfcoords.to_page(page)
    data = _contents(page)
    found = scan(data)
    sel = sorted(set(n for n in ns if n < len(found)))
    if not sel:
        return False

    def bounds(d):
        if d.get("path"):
            x0, y0, x1, y1 = d["box"]
            return pymupdf.Rect(x0, y0, x1, y1).quad.transform(d["ctm"] * tm).rect
        return pymupdf.Rect(0, 0, 1, 1).quad.transform(d["ctm"] * tm).rect
    area = bounding(bounds(found[n]) for n in sel)
    ident = pymupdf.Matrix(1, 0, 0, 1, 0, 0)
    if how == "front":
        at, target = len(data), ident
    elif how == "back":
        at, target = 0, ident
    elif how == "forward":
        later = [k for k in range(sel[-1] + 1, len(found))
                 if k not in sel and overlap(bounds(found[k]), area)]
        if not later:
            return False
        d = found[later[0]]
        at, target = d["end"], d["ctm"]
    else:
        earlier = [k for k in range(sel[0] - 1, -1, -1)
                   if k not in sel and overlap(bounds(found[k]), area)]
        if not earlier:
            return False
        d = found[earlier[0]]
        at, target = d["start"], d["ctm"]
    if abs(target.a * target.d - target.b * target.c) < 1e-12:
        return False
    if dry_run:
        return True
    snippet = b""
    pieces = []
    # (each keeps its layers: the ones not open where it goes are opened around it, so
    # hiding a layer still hides it, a drawing.py shape sent to the back included)
    there = set()
    if how in ("forward", "backward"):
        there = set((d.get("ctx") or ((), ()))[0])     # (d: the object it goes past)
    for n in sel:
        d = found[n]
        old = data[d["start"]:d["end"]]
        moved = old
        own = _own(data, d)
        if own is not None:
            # (restyled before, recolor: its settings and its arrowheads' marker go with it,
            # as recolor writes them, so Properties reads them where it now is; its arrowheads
            # showed "none" after To back or To front)
            moved = b"\nq\n" + own.group(1) + b"\n" + (own.group(2) or b"") + old + b"\nQ\n"
        m = d["ctm"] * ~target
        layers = [b for b in (d.get("ctx") or ((), ()))[0]
                  if _OC_MARK.match(b.strip()) and b not in there]
        snippet += (b"".join(b"\n" + b for b in layers) +
                    b"\nq %.6f %.6f %.6f %.6f %.4f %.4f cm\n" % tuple(m) + _DEFAULTS + b" " +
                    d.get("state", b"") +
                    b"\n" + moved + b"\nQ\n" + b"EMC\n" * len(layers))
        keep = _split(old)[0] if old[:2] != b"BI" else b""
        pieces.append((d["start"], d["end"], b" " + keep + b" "))
    pieces.append((at, at, snippet))
    for s, e, piece in sorted(pieces, key=lambda p: (p[0], p[1]), reverse=True):
        data = data[:s] + piece + data[e:]
    _add_reset_gs(page)
    _set_contents(page, data)
    return True


def images(page):
    """The page's editable pictures (kept for callers and tests)."""
    return [it for it in Objects(page).items if it["kind"] == "picture"]


# ---- ungroup ---------------------------------------------------------------------------------
# operator -> the resource category its name operand comes from
_RES_OPS = {b"Tf": "Font", b"Do": "XObject", b"gs": "ExtGState", b"cs": "ColorSpace",
            b"CS": "ColorSpace", b"scn": "Pattern", b"SCN": "Pattern", b"sh": "Shading",
            b"BDC": "Properties", b"DP": "Properties"}
_RES_KINDS = ("Font", "XObject", "ExtGState", "ColorSpace", "Pattern", "Shading", "Properties")


def _dict_keys(text):
    """Top-level keys of a PDF dictionary written as text: '<</F1 5 0 R/F2 <<...>>>>'."""
    keys, depth, i, n = [], 0, 0, len(text)
    while i < n:
        if text.startswith("<<", i):
            depth += 1
            i += 2
        elif text.startswith(">>", i):
            depth -= 1
            i += 2
        elif text[i] in "[(" and depth == 1:
            i = _skip_value(text, i)        # an array or string value, whole
        elif text[i] == "/" and depth == 1:
            m = re.match(r"/([^\s/\[\]()<>{}%]+)", text[i:])
            name = m.group(1)
            i += m.end()
            keys.append(name)
            # its value: skip a name value too, so it isn't taken for the next key
            j = i
            while j < n and text[j] in " \r\n\t":
                j += 1
            if text.startswith("/", j):
                m2 = re.match(r"/[^\s/\[\]()<>{}%]*", text[j:])
                i = j + m2.end()
        else:
            i += 1
    return keys


def _skip_value(text, i):
    """Index just past the array "[...]" or string "(...)" starting at text[i]."""
    open_, close = (text[i], "]" if text[i] == "[" else ")")
    depth, n = 0, len(text)
    while i < n:
        c = text[i]
        if c == "\\" and open_ == "(":
            i += 2
            continue
        if c == open_:
            depth += 1
        elif c == close:
            depth -= 1
            if depth == 0:
                return i + 1
        i += 1
    return n


def _res_entries(doc, xref, path):
    """{key: value text} of the resource dictionary at xref/path (e.g. 'Resources/Font')."""
    kind, val = doc.xref_get_key(xref, path)
    if kind == "xref":
        sub = int(val.split()[0])
        return {k: doc.xref_get_key(sub, k) for k in doc.xref_get_keys(sub)}
    if kind == "dict":
        return {k: doc.xref_get_key(xref, path + "/" + k) for k in _dict_keys(val)}
    return {}


def _own_resources(page):
    """Make sure the page has its own /Resources (not only one inherited from its parents),
    so names added to it don't land in a dictionary other pages depend on unchanged."""
    doc = page.parent
    kind, _v = doc.xref_get_key(page.xref, "Resources")
    if kind != "null":
        return
    x = page.xref
    while True:
        k, parent = doc.xref_get_key(x, "Parent")
        if k != "xref":
            doc.xref_set_key(page.xref, "Resources", "<<>>")
            return
        x = int(parent.split()[0])
        k, v = doc.xref_get_key(x, "Resources")
        if k in ("xref", "dict"):
            doc.xref_set_key(page.xref, "Resources", v)
            return


def _set_resource(doc, xref, cat, key, text):
    """Resources/<cat>/<key> = text on object xref, following indirect dictionaries (which
    xref_set_key can't write through)."""
    kind, val = doc.xref_get_key(xref, "Resources")
    path = "Resources/"
    if kind == "xref":
        xref, path = int(val.split()[0]), ""
    kind, val = doc.xref_get_key(xref, path + cat)
    if kind == "xref":
        doc.xref_set_key(int(val.split()[0]), key, text)
    elif kind == "dict":
        doc.xref_set_key(xref, f"{path}{cat}/{key}", text)
    else:
        doc.xref_set_key(xref, path + cat, f"<</{key} {text}>>")


def _value_text(kind, val):
    return {"xref": val, "dict": val, "array": val, "name": val, "int": val, "float": val,
            "bool": val, "string": val}.get(kind)


def _expand(doc, page, fx, taken, depth=0, clip=True):
    """The drawing instructions of Form XObject fx, to stand in for its "/Name Do" on the
    page (None when fx isn't a usable form). A group holding nothing but one other group (a
    wrapper, as many programs write) is taken apart too. clip: kept inside the form's box
    (False: a markup's appearance drawn into the page, drawing.py, whose shapes then stay
    under the same clipping as the page's own lines, so they can be grouped with them)."""
    if fx is None or depth > 8 or doc.xref_get_key(fx, "Subtype")[1] != "/Form":
        return None
    box, fm = _form_box(doc, fx)
    if box is None:
        return None
    # the group's resources, renamed into the page's
    rename, forms = {}, {}
    page_res = {}
    for cat in _RES_KINDS:
        page_res[cat] = {k: _value_text(*v) for k, v in
                         _res_entries(doc, page.xref, "Resources/" + cat).items()}
    for cat in _RES_KINDS:
        for key, (kind, val) in _res_entries(doc, fx, "Resources/" + cat).items():
            text = _value_text(kind, val)
            if text is None:
                continue
            if key in taken[cat] and page_res.get(cat, {}).get(key) == text:
                # the page has this very one under this name already
                if cat == "XObject" and kind == "xref":
                    forms[("/" + key).encode()] = int(val.split()[0])
                continue
            k = 1
            while f"KZ{k}{key}" in taken[cat]:
                k += 1
            new = f"KZ{k}{key}"
            taken[cat].add(new)
            _set_resource(doc, page.xref, cat, new, text)
            rename[(cat, ("/" + key).encode())] = ("/" + new).encode()
            if cat == "XObject" and kind == "xref":
                forms[("/" + new).encode()] = int(val.split()[0])
    body = doc.xref_stream(fx) or b""
    out, last = [], 0
    for op, args, s_, e_ in _tokens(body):
        cat = _RES_OPS.get(op)
        if cat is None:
            continue
        for a in args:
            new = rename.get((cat, a)) if isinstance(a, bytes) else None
            if new is not None:
                at = body.find(a, s_, e_)
                if at >= 0:
                    out.append(body[last:at])
                    out.append(new)
                    last = at + len(a)
                break
    out.append(body[last:])
    body = b"".join(out)
    inner = scan(body)
    if len(inner) == 1 and inner[0].get("name") in forms:
        sub = _expand(doc, page, forms[inner[0]["name"]], taken, depth + 1)
        if sub is not None:
            body = body[:inner[0]["start"]] + sub + body[inner[0]["end"]:]
    m = " ".join(f"{v:g}" for v in (fm.a, fm.b, fm.c, fm.d, fm.e, fm.f)).encode()
    if not clip:
        return b"\nq " + m + b" cm\n" + body + b"\nQ\n"
    box_clip = f"{box.x0:g} {box.y0:g} {box.width:g} {box.height:g} re W n".encode()
    return b"\nq " + m + b" cm " + box_clip + b"\n" + body + b"\nQ\n"


def group_problem(objs, items):
    """Why Edit objects items (of the page's Objects objs) can't be one group, or None when
    they can: two or more shapes, pictures (not inline ones), groups and paragraphs of text,
    the shapes, pictures and groups drawn under the same clipping (the same area cut out:
    clip_shapes), as the group placed after the last of them will be. They may be on
    different layers (each keeps its own inside the group: group), but not in different
    parts of a tagged page's structure (marked content with an MCID, which the tags point
    at). (Text is written again, as a move does: text_edit.)"""
    if len(items) < 2:
        return tr("Select two or more objects to group them.")
    drawn = [it for it in items if it["kind"] != "text"]
    if any(it["kind"] not in ("shape", "picture", "group") or
           it["kind"] == "picture" and not it.get("xref") for it in drawn):
        return tr("Some of the selected objects can't be grouped.")
    if not drawn:
        return None
    found = objs.found if objs is not None else None
    if not found or any(it["n"] >= len(found) for it in drawn):
        return tr("The object is no longer on the page.")
    ctx = [found[it["n"]].get("ctx") for it in drawn]
    if None in ctx:                     # (entries made some other way: read the stream)
        ctx = list(_contexts(objs.data, [found[it["n"]]["start"] for it in drawn]).values())
        clips = {c[1] for c in ctx}     # (where each clip is set, not what it is)
    else:
        clips = {c[1] for c in ctx}
        if len(clips) > 1:
            shapes = objs.clip_shapes()
            clips = {frozenset(shapes[k] if k < len(shapes) else ("?", k) for k in c)
                     for c in clips}
        if len(clips) > 1:
            # a clip some of them are under and others not that holds all of them (a CAD
            # sheet's frame, and lines drawn with the Drawing tab, which have none) cuts
            # nothing off: drawn inside it or not, they look the same
            common = frozenset.intersection(*clips)
            area = _pdf_area(objs, drawn)
            if area is not None and all(_clip_holds(k, area)
                                        for k in frozenset.union(*clips) - common):
                clips = {common}
    if len(clips) > 1:
        return tr("The selected objects are drawn under different clipping: they can't be "
                  "one group.")
    _common, own = _layer_split([c[0] for c in ctx])
    if any(b"/MCID" in b for mine in own for b in mine):
        return tr("The selected objects are tagged as different parts of the page (for "
                  "screen readers): they can't be one group.")
    return None


def _pdf_area(objs, items):
    """Where items (Objects items) are drawn, in the page's PDF space, their lines' width
    around them; None when it can't be told."""
    tm = getattr(objs, "tm", None)
    if tm is None or not items:
        return None
    area = bounding(pymupdf.Rect(it["rect"]) for it in items) * ~tm
    pad = max(page_width(it["obj"]) for it in items if it.get("obj")) if \
        any(it.get("obj") for it in items) else 0.0
    return area.normalize() + (-pad - 1, -pad - 1, pad + 1, pad + 1)


def _clip_holds(key, area):
    """Whether clip key (a clip_shapes entry) is a rectangle, not turned, holding area (PDF
    space): it cuts nothing of what's drawn there."""
    path, ctm = key
    if not isinstance(path, bytes) or not isinstance(ctm, tuple) or len(ctm) != 6 or \
            abs(ctm[1]) > 1e-9 or abs(ctm[2]) > 1e-9:
        return False                    # (a clip that couldn't be read: as it was, apart)
    t = path.split()
    if len(t) != 6 or t[4] != b"re" or t[5] not in (b"W", b"W*"):
        return False
    try:
        x, y, w, h = (float(v) for v in t[:4])
    except ValueError:
        return False
    box = (pymupdf.Rect(x, y, x + w, y + h).normalize() * pymupdf.Matrix(*ctm)).normalize()
    return box.contains(area)


def _layer_split(chains):
    """(the marked content (BDC ... EMC: layers, tags) that all of chains are in, each
    chain's own inside that). chains: an entry's "ctx"[0] for each object."""
    first = chains[0] if chains else ()
    k = len(first)
    for c in chains[1:]:
        k = min(k, len(c))
        for i in range(k):
            if c[i] != first[i]:
                k = i
                break
    return first[:k], [tuple(c[k:]) for c in chains]


def _key(d):
    """What an object is, to find it again after the page's text was taken out (a redaction
    writes the page's instructions again)."""
    return (d.get("name"), tuple(round(v, 3) for v in d.get("box") or ()),
            tuple(round(v, 4) for v in d["ctm"]))


@_gc_paused
def group(page, ns, text=None, objs=None):
    """Make objects ns (shapes, pictures and groups, see group_problem), and the page's text
    lines text (text_edit lines), one group: a Form XObject, as CAD programs export blocks,
    drawn where the last object was (objects between them come out under the group; with
    text only, on top), the objects themselves taken off the page. The text is written again
    inside it, in its own font, size and color, as a move writes it. Edit objects and CAD
    mode select and move a group as one object; Ungroup takes it apart again.

    Objects on different layers each keep theirs: inside the group each is drawn in its own
    layer's marked content (/OC /name BDC ... EMC, the layer copied into the group's
    resources), and the group itself is placed outside the layers they don't share, so
    hiding a layer still hides just its own objects.

    objs: the page's Objects (already read) to use instead of reading the drawing again.
    Returns (the group's xref, the fonts the text was written with, the page's new Objects
    worked out from the old ones without reading the drawing again, or None). Raises
    ValueError (before anything changes) when a line can't be written."""
    from . import text_edit
    doc = page.parent
    ns = sorted(set(ns))
    lines = list(text or [])
    if len(ns) + len(lines) < 2:
        raise ValueError(tr("Select two or more objects to group them."))
    data = _contents(page)
    have = not lines and objs is not None and objs.found and objs.data == data
    found = objs.found if have else scan(data)
    if ns and ns[-1] >= len(found):
        raise ValueError(tr("The object is no longer on the page."))
    extra, boxes, used = b"", [], []
    if lines:
        keys = [_key(found[n]) for n in ns]
        text_edit.refuse_with_marks(page)
        plans, styled, decor = text_edit._plan_lines(page, lines)   # (the fonts first)
        tm = pdfcoords.to_page(page)
        for line in lines:
            boxes.append(pymupdf.Rect(line["bbox"]) * ~tm)
        text_edit._remove_lines(page, lines, decor=decor)
        base = _contents(page)
        used = text_edit._write_lines(page, plans, styled, (0, 0))
        after = _contents(page)
        if not after.startswith(base):
            raise ValueError(tr("The text couldn't be put in a group."))
        extra = after[len(base):]
        _set_contents(page, base)       # (it goes in the group instead)
        data = _contents(page)
        found = scan(data)
        if ns and [_key(found[n]) for n in ns if n < len(found)] != keys:
            # (taking the text out wrote the page's instructions again: the same objects,
            # found by what they are)
            want, out, k = list(keys), [], 0
            for i, d in enumerate(found):
                if k < len(want) and _key(d) == want[k]:
                    out.append(i)
                    k += 1
            if len(out) != len(ns):
                raise ValueError(tr("The object is no longer on the page."))
            ns = out
    forms = {("/" + g[1]).encode(): g[0] for g in page.get_xobjects() if g[2] == 0}
    _own_resources(page)
    _add_reset_gs(page)
    ctx = [found[n].get("ctx") for n in ns]
    if None in ctx:                     # (entries made some other way: read the stream)
        got = _contexts(data, [found[n]["start"] for n in ns])
        ctx = [got[found[n]["start"]] for n in ns]
    common, own = _layer_split([c[0] for c in ctx])
    # each object in its own layers (the ones not all of them are in); objects next to
    # each other in the same layers share one  BDC ... EMC
    body, run, run_own = [_DEFAULTS], [], ()
    for piece, mine in list(zip(_standalone(data, found, ns), own)) + [(None, None)]:
        if run and mine != run_own:
            body.append(b"\n".join(run_own + (b"\n".join(run),)) + b"\nEMC" * len(run_own))
            run = []
        run_own = mine
        run.append(piece)
    if extra:
        body.append(b"q\n" + extra + b"\nQ")
    xs, ys, pad = [], [], 1.0
    for n in ns:
        d = found[n]
        if d.get("path"):
            x0, y0, x1, y1 = d["box"]
            corners = [pymupdf.Point(x, y) for x, y in ((x0, y0), (x1, y0), (x0, y1), (x1, y1))]
            c = d["ctm"]                # (the width is in the object's units, the box isn't)
            scale = math.sqrt(abs(c.a * c.d - c.b * c.c))
            pad = max(pad, (d.get("width", 1.0) * 2 + 1) * max(scale, 1.0))
        elif d.get("name") in forms:
            box, fm = _form_box(doc, forms[d["name"]])
            if box is None:
                raise ValueError(tr("Some of the selected objects can't be grouped."))
            q = box.quad.transform(fm)
            corners = [q.ul, q.ur, q.ll, q.lr]
        else:
            corners = [pymupdf.Point(x, y) for x, y in ((0, 0), (1, 0), (0, 1), (1, 1))]
        for p in corners:
            p = p * d["ctm"]
            xs.append(p.x)
            ys.append(p.y)
    for r in boxes:
        xs += [r.x0, r.x1]
        ys += [r.y0, r.y1]
    res = _used_resources(doc, page, b"\n".join(body))
    xref = doc.get_new_xref()
    doc.update_object(xref, "<</Type/XObject/Subtype/Form/BBox[%g %g %g %g]/Resources %s>>"
                      % (min(xs) - pad, min(ys) - pad, max(xs) + pad, max(ys) + pad, res))
    _put_stream(doc, xref, b"\n".join(body))
    name = b"KzGroup%d" % xref
    _set_resource(doc, page.xref, "XObject", name.decode(), "%d 0 R" % xref)
    if not ns:
        # (text only: on top, where the text was written again; the page's instructions
        # end with the default coordinates, PyMuPDF keeps them balanced)
        _set_contents(page, data + b"\nq\n/%s Do\nQ\n" % name)
        return xref, used, None
    # the group right after the last of them (their numbers in the drawing order stay the
    # same), outside the layers that one is in and the others aren't; the objects go (their
    # own state settings stay, for what's drawn after them); all in one pass
    last = found[ns[-1]]
    leave = ctx[-1][0][len(common):]
    # (placed in a wrapper as a move writes one: moving it then writes over that, keeping
    # its length, see _head)
    head = _head(_inv(tuple(last["ctm"])))
    do = b"/%s Do" % name
    old = data[last["start"]:last["end"]]
    keep = _split(old)[0] if old[:2] != b"BI" else b""
    span = _alone_in_q(data, [d["start"] for d in found], last["start"], last["end"]) \
        if leave else None
    if span is None:
        put = b" " + keep + b" " + b"\nEMC" * len(leave)
        place = (last["start"], last["end"])
    else:
        # drawn alone in its own  q <its colors...> ... Q  (as some CAD programs write each
        # line): that goes, and the group is drawn at its level with the same settings, so
        # the layers are closed and opened again outside it, nested as they were
        put = b"\n" + b"EMC\n" * len(leave) + b"q\n" + \
            data[span[0]:last["start"]].lstrip(_WS)[1:] + b" " + keep
        place = span
    put += head + do + b"\nQ\n" + (b"Q\n" if span is not None else b"") + \
        b"".join(b + b"\n" for b in leave)
    pieces = []
    for n in ns[:-1]:
        d = found[n]
        old = data[d["start"]:d["end"]]
        own = _split(old)[0] if old[:2] != b"BI" else b""
        pieces.append((d["start"], d["end"], b" " + own + b" ", n))
    pieces.append(place + (put, ns[-1]))
    new_data = _splice(data, pieces)
    _set_contents(page, new_data)
    # the new scan, from the old one: the objects after them only shifted
    by_n = {p[3]: p for p in pieces}
    out, origin, shift = [], [], 0
    for n, d in enumerate(found):
        p = by_n.get(n)
        if p is None:
            if shift:
                e = dict(d)
                e["start"] += shift
                e["end"] += shift
            else:
                e = d                   # (unchanged: shared, see _rebuilt)
            out.append(e)
            origin.append((n, None))
            continue
        if n == ns[-1]:
            s_ = p[0] + shift + put.index(do)
            out.append({"start": s_, "end": s_ + len(do),
                        "ctm": _written(head) * last["ctm"],
                        "name": b"/" + name, "state": _after_last(data, last),
                        "ctx": (common, ctx[-1][1])})
            origin.append(None)
        shift += len(p[2]) - (p[1] - p[0])
    return xref, used, _rebuilt(page, new_data, out, objs if have else None, origin)


_SPAN_OPS = _NOTED | {b"cm"}


def _alone_in_q(data, starts, s, e):
    """(start of the  q , end of the  Q ) when the object at data[s:e] is drawn alone in its
    own  q <graphics state settings> <the object> Q , else None. starts: every object's
    start, in order."""
    k = bisect.bisect_left(starts, s)
    lo = max(0, s - CLIP_LOOK_BACK, (starts[k - 1] + 1) if k else 0)
    qs = [m.start() for m in _Q_OP.finditer(data, lo, s)]
    if not qs:
        return None
    q0 = qs[-1]
    toks = list(_tokens(data[q0:s]))
    if not toks or toks[0][0] != b"q" or any(t[0] not in _SPAN_OPS for t in toks[1:]) or \
            data[q0 + toks[-1][3]:s].strip(_WS):
        return None
    for op, _a, _s, e_ in _tokens(data[e:e + CLIP_LOOK_AHEAD]):
        if op == b"Q":
            return q0, e + e_
        if op not in _SPAN_OPS:
            return None
    return None


def ungroup(page, ns):
    """Turn the groups (Form XObjects drawn with /Name Do) among objects ns into ordinary page
    content: the "Do" is replaced by the group's own drawing instructions, kept inside its
    matrix and bounding box, and the fonts, pictures and styles it uses are added to the
    page's resources under new names. Afterwards each shape, picture and line of text in it
    can be selected and edited on its own. Returns how many groups were taken apart."""
    doc = page.parent
    data = _contents(page)
    found = scan(data)
    forms = {("/" + g[1]).encode(): g[0] for g in page.get_xobjects() if g[2] == 0}
    _own_resources(page)
    taken = {cat: set(_res_entries(doc, page.xref, "Resources/" + cat)) for cat in _RES_KINDS}
    pieces = []
    for n in sorted(set(ns), reverse=True):
        if n >= len(found):
            raise ValueError(tr("The object is no longer on the page."))
        d = found[n]
        piece = _expand(doc, page, forms.get(d.get("name")), taken)
        if piece is not None:
            pieces.append((d["start"], d["end"], piece))
    for s, e, piece in pieces:          # back to front: earlier offsets stay valid
        data = data[:s] + piece + data[e:]
    if pieces:
        _set_contents(page, data)
    return len(pieces)
