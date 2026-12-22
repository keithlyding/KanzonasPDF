"""A single rendered PDF page inside the scrolling document view.

Handles drawing (page image, search hits, comment boxes, selection handles, previews)
and turns mouse input into calls on the DocumentView, which owns all PDF edits.
"""

import math
import time

import pymupdf
from PySide6.QtCore import Qt, QRectF, QPointF
from PySide6.QtGui import (QPainter, QImage, QPixmap, QColor, QPen, QPainterPath,
                           QFontMetrics, QTransform, QFont)
from PySide6.QtWidgets import QWidget, QToolTip, QApplication

from . import annotations as A
from . import cad_draw
from . import cad_grips
from . import cad_select
from . import curves
from . import render_layers as RL
from .i18n import tr

TEXT_TOOLS = {"select", "highlight", "underline", "strikeout", "comment", "redact"}
SHAPE_TOOLS = {"textbox", "rect", "ellipse", "circle", "mask", "areahighlight", "line", "arrow",
               "eraser", "cloud", "callout", "m_length", "m_calibrate", "m_radius", "image",
               "placeholder", "erasecontent", "capture", "crop", "link", "legend", "findsimilar"}
POLY_TOOLS = {"polygon", "polyline", "m_poly", "m_area", "m_angle", "m_perimeter", "m_volume",
              "arc", "curve", "m_dim", "space", "m_cutout"}
# three clicks: Arc = start, a point it passes through, end; Curve = start, end, the bend
CURVE_TOOLS = {"arc", "curve"}
# three clicks, the last one ends it: an angle's end, corner, end; a dimension's two points
# and where its dimension line goes (a drag gives a dimension its two points too)
THREE_CLICKS = {"m_angle", "arc", "curve", "m_dim"}
# While one of these drawing tools is active, clicking an existing markup selects it for
# moving / resizing / restyling (like the Select tool) instead of starting a new one.
# (not the Pen: handwriting crosses its own strokes, and a stroke started on an earlier one
# moved that one instead of drawing; MrWorldAr, issue #179. Select picks a stroke up.)
EDIT_IN_PLACE = {"rect", "ellipse", "circle", "mask", "areahighlight", "cloud", "line", "arrow",
                 "polygon", "polyline", "arc", "curve", "textbox", "callout", "note", "stamp",
                 "m_length", "m_poly", "m_area", "m_count", "m_angle", "m_radius", "m_perimeter",
                 "m_volume", "m_dim", "image", "attach", "placeholder", "legend", "space", "dot"}
MEASURE_TOOLS = {"m_length", "m_calibrate", "m_poly", "m_area", "m_angle", "m_radius",
                 "m_perimeter", "m_volume", "m_dim"}
FORM_TOOLS = {"f_text", "f_check", "f_radio", "f_combo", "f_sign", "f_initials"}
SIGN_TOOLS = {"signature", "initials"}
HANDLE = 7          # handle size in px
FULL_LIMIT = 16_000_000     # device pixels: above this a page is drawn in tiles ...
FULL_MIN = 4_000_000        # ... and above this too when it's more than FULL_SCREENS
FULL_SCREENS = 2.5          #     windowfuls (see PageWidget._tiled)
HEAVY_S = 0.1               # a page whose content takes this long to render is drawn after
                            # showing it as it was (scaled), not while the window waits
PREDECODE_AFTER_S = 0.25    # tiles this slow on a page with big pictures: decode them once
SMALL_PREVIEW = 400         # px: the small copy of a page's bitmap kept once it's let go ...
SMALL_PREVIEWS = 40         # ... for this many pages
TILE = 512                  # tile size in device pixels
# the room around a page for its markups outside it (DocumentView.outside_margins): the same
# gray as the canvas the pages lie on, so it looks as the gray always has (issue #82)
WS_COLOR = QColor("#525659")
TILE_LIMIT = 160            # tiles kept in memory per document (~125 MB)
CARD_W = 190        # comment box width in px
ROT_GAP = 26        # rotation handle distance above the selection, px
# tools whose points snap (to the grid / to objects) while drawing
# (Crop too: its box snaps to the page's corners and edges, the grid and objects, the owner
# 23 Nov: "when cropping, I need to be able to snap to page, including corners"; Find similar's
# box is drawn around a symbol as seen, not snapped)
SNAP_TOOLS = (SHAPE_TOOLS - {"eraser", "erasecontent", "capture", "link", "findsimilar"}) | POLY_TOOLS | {"stamp", "note", "m_count", "attach", "dot"}
STRAIGHT_TOOLS = {"line", "arrow", "m_length", "m_calibrate", "m_radius", "callout"}   # Shift = 45° steps
SQUARE_TOOLS = {"rect", "ellipse", "cloud", "mask", "areahighlight"}     # Shift = square / circle


def box_handles(r, h=HANDLE):
    """{id: QRectF} the eight resize handles (corners and sides) of screen rect r."""
    c = r.center()
    pts = {"tl": r.topLeft(), "tr": r.topRight(), "bl": r.bottomLeft(), "br": r.bottomRight(),
           "t": QPointF(c.x(), r.top()), "b": QPointF(c.x(), r.bottom()),
           "l": QPointF(r.left(), c.y()), "r": QPointF(r.right(), c.y())}
    return {k: QRectF(v.x() - h / 2, v.y() - h / 2, h, h) for k, v in pts.items()}


def handle_cursor(hid):
    """Mouse cursor over a handle: resize arrows, a hand for rotation, a cross for points."""
    return (Qt.SizeFDiagCursor if hid in ("tl", "br") else
            Qt.SizeBDiagCursor if hid in ("tr", "bl") else
            Qt.SizeVerCursor if hid in ("t", "b") else
            Qt.SizeHorCursor if hid in ("l", "r") else
            Qt.PointingHandCursor if hid == "rot" else Qt.CrossCursor)


def snap45(a, b):
    """b moved so the line a->b runs at a multiple of 45 degrees (same length)."""
    d = b - a
    length = math.hypot(d.x(), d.y())
    if length == 0:
        return QPointF(b)
    ang = round(math.atan2(d.y(), d.x()) / (math.pi / 4)) * (math.pi / 4)
    return a + QPointF(math.cos(ang) * length, math.sin(ang) * length)


_DIRS = [QPointF(1, 0), QPointF(0, 1), QPointF(math.sqrt(0.5), math.sqrt(0.5)),
         QPointF(math.sqrt(0.5), -math.sqrt(0.5))]


def ortho_corner(pos, neighbors, near_px=20):
    """pos moved so its sides to its neighbors run straight (at multiples of 45 degrees): to
    where a straight side from each of two neighbors meet, when that's within near_px of pos
    (a square corner); else onto the nearest straight side from a neighbor, which then gets
    longer or shorter as pos moves. The owner, 20 Nov 2026: "when lengthening or shortening
    lines of the polygon (to make them connect straight and at right angles), holding shift
    did not work to make the lines straight"."""
    def dist(p):
        return math.hypot(p.x() - pos.x(), p.y() - pos.y())
    best = None
    if len(neighbors) == 2:
        a, b = neighbors
        for da in _DIRS:
            for db in _DIRS:
                cross = da.x() * db.y() - da.y() * db.x()
                if abs(cross) < 1e-9:
                    continue
                t = ((b.x() - a.x()) * db.y() - (b.y() - a.y()) * db.x()) / cross
                p = a + da * t
                if min(math.hypot(p.x() - n.x(), p.y() - n.y()) for n in neighbors) < 1:
                    continue                # (a side of no length)
                if dist(p) <= near_px and (best is None or dist(p) < dist(best)):
                    best = p
    if best is not None:
        return best
    for n in neighbors:
        for d in _DIRS:
            t = (pos.x() - n.x()) * d.x() + (pos.y() - n.y()) * d.y()
            p = n + d * t
            if best is None or dist(p) < dist(best):
                best = p
    return QPointF(pos) if best is None else best


def square_corner(a, b):
    """b moved so the box a-b is a square."""
    d = b - a
    side = max(abs(d.x()), abs(d.y()))
    return a + QPointF(side if d.x() >= 0 else -side, side if d.y() >= 0 else -side)


def shift_held(e):
    return bool(e.modifiers() & Qt.ShiftModifier)


def ctrl_held(e):
    return bool(e.modifiers() & Qt.ControlModifier)


def alt_held(e):
    return bool(e.modifiers() & Qt.AltModifier)



HIT_FRAME_MIN = (36, 24)    # px: the frame around the current search match never gets smaller


def hit_frame(rect):
    """The frame drawn around the current search match: the match's screen rect with a
    little padding, widened to HIT_FRAME_MIN around its center when the text is small."""
    r = QRectF(rect).adjusted(-3, -3, 3, 3)
    w, h = max(r.width(), HIT_FRAME_MIN[0]), max(r.height(), HIT_FRAME_MIN[1])
    c = r.center()
    return QRectF(c.x() - w / 2, c.y() - h / 2, w, h)

THIN_LINE_PX = 1.0          # Enhance thin lines: no line drawn on screen narrower than this


class screen_lines:
    """While a page is drawn on screen: with Enhance thin lines on, every line is at least
    THIN_LINE_PX device pixels wide, so the hairlines of CAD drawings don't fade to pale gray
    when zoomed out (as Acrobat's Enhance thin lines). The setting is the rendering engine's,
    for the whole program, so it's reset right after: printing, export, OCR and Compare keep
    the true line widths."""

    def __init__(self, on):
        self.on = on

    def __enter__(self):
        if self.on:
            pymupdf.TOOLS.set_graphics_min_line_width(THIN_LINE_PX)

    def __exit__(self, *exc):
        if self.on:
            pymupdf.TOOLS.set_graphics_min_line_width(0)
        return False


def night_samples(samples, width, height, stride):
    """Night mode (CAD style): the page's lightness is inverted and its hues kept, so a black
    line on white paper becomes a white line on black, red stays red, a yellow highlight stays
    yellow. Per pixel: add (255 - max - min) to every channel. RGB bytes in, RGB bytes out
    (tightly packed)."""
    return _night_array(samples, width, height, stride).tobytes()


def _night_array(samples, width, height, stride):
    """night_samples as a (height, width, 3) array of bytes. Worked in bytes, not wider
    numbers (casting a big page to 16 bits and back took most of a second): a channel c
    between the pixel's min and max becomes (c - min) + (255 - max), never below 0 or
    above 255."""
    import numpy as np
    a = np.frombuffer(samples, dtype=np.uint8)
    rows = a[: height * stride].reshape(height, stride)[:, : width * 3].reshape(height, width, 3)
    r, g, b = rows[:, :, 0], rows[:, :, 1], rows[:, :, 2]
    mx = np.maximum(np.maximum(r, g), b)
    mn = np.minimum(np.minimum(r, g), b)
    out = rows - mn[:, :, None]
    np.subtract(255, mx, out=mx)
    out += mx[:, :, None]
    return out


def lines_path(lines):
    """Lines (lists of points) as one QPainterPath, in their own coordinates. Each piece is
    on its own, so the path draws exactly as one drawLine per piece did (dashes start again
    on each piece), but in one call: drawing a big selection a piece at a time from Python
    took most of a second on each mouse move."""
    path = QPainterPath()
    move, to = path.moveTo, path.lineTo
    for line in lines:
        for a, b in zip(line, line[1:]):
            move(a[0], a[1])
            to(b[0], b[1])
    return path


def _boxed(quad):
    """The quad is its own box, upright (not turned)."""
    r = quad.rect
    corners = {(round(x, 2), round(y, 2)) for x in (r.x0, r.x1) for y in (r.y0, r.y1)}
    return {(round(q.x, 2), round(q.y, 2)) for q in (quad.ul, quad.ur, quad.ll, quad.lr)} \
        == corners


SELECTED = QColor(0, 120, 215)
# the Drawing tab's shapes (drawing.py) selected with Edit objects: told apart at a glance from
# markups and from the drawing's other lines, as page content on its own layer
DRAWING_SELECTED = QColor(214, 90, 0)
GRIPS_MAX = 1500        # grips drawn for a selection at most (a huge one shows its outline)
CURVED_MAX = 300        # selected markups whose curves are drawn along them (more: 2,000 bent
                        # lines took 0.14 s a paint)


def paint_selected_path(p, path, color=SELECTED):
    """What's selected, drawn so it shows on anything, a blue line included: a white line
    under a dashed blue one (AutoCAD draws a selection dashed too); color: the dashes'."""
    p.setBrush(Qt.NoBrush)
    # (square ends: Qt strokes a path of many pieces with round ends a hundred times slower,
    # 380 ms a paint for 2,500 selected lines)
    under = QPen(QColor(255, 255, 255, 230), 4)
    p.setPen(under)
    p.drawPath(path)
    dash = QPen(color, 2, Qt.CustomDashLine)
    dash.setDashPattern([3, 2])
    p.setPen(dash)
    p.drawPath(path)


def paint_selected_rects(p, rects):
    """paint_selected_path for many boxes (QRectF): drawn as rectangles, not as one path. A
    path of hundreds of boxes is stroked smoothed a dozen times slower: 300 selected markups
    took 30 ms a paint for their boxes, against 2 ms."""
    p.setBrush(Qt.NoBrush)
    p.setPen(QPen(QColor(255, 255, 255, 230), 4))
    p.drawRects(rects)
    dash = QPen(SELECTED, 2, Qt.CustomDashLine)
    dash.setDashPattern([3, 2])
    p.setPen(dash)
    p.drawRects(rects)


def paint_grips(p, points, color=SELECTED):
    """Grips: small filled squares on the selected things' ends and corners, as AutoCAD
    marks a selection (points: widget coordinates)."""
    p.setPen(QPen(Qt.white, 1))
    p.setBrush(color)
    h = 6
    p.drawRects([QRectF(q.x() - h / 2, q.y() - h / 2, h, h) for q in points])   # (one call)
    p.setBrush(Qt.NoBrush)


def grip_points(lines, out=None, seen=None):
    """The grips of these lines (lists of points): each one's two ends, and its corners when
    it has few (a curve read as many short pieces gets its ends only); none twice. Appended
    to out (a list of (x, y)); stops at GRIPS_MAX."""
    out = [] if out is None else out
    seen = set() if seen is None else seen
    for line in lines:
        if len(out) >= GRIPS_MAX:
            break
        pts = line if len(line) <= 9 else (line[0], line[-1])
        for q in pts:
            key = (round(q[0], 1), round(q[1], 1))
            if key not in seen:
                seen.add(key)
                out.append((q[0], q[1]))
    return out


def tile_span(rect, dpr):
    """(tx0, ty0, tx1, ty1): the tiles holding every device pixel the widget area rect (a
    QRect, whole widget pixels) touches at dpr device pixels per widget pixel: at 150% a
    widget pixel covers a device pixel and a half, and the last one, partly covered, may be
    the first of the next tile (left unpainted, it kept what was on the screen before)."""
    return (int(rect.left() * dpr) // TILE, int(rect.top() * dpr) // TILE,
            (math.ceil((rect.right() + 1) * dpr - 1e-6) - 1) // TILE,
            (math.ceil((rect.bottom() + 1) * dpr - 1e-6) - 1) // TILE)


def check_content(view, i, force=False):
    """Before page i's kept content (display list, renders) is used after it may have
    changed (an edit, an undo, a layer shown): keep it if the page's content key is the one
    it was made from, else let it go."""
    rc = view._rc
    if not force and i not in rc.recheck:
        return
    rc.recheck.discard(i)
    old = rc.keys.get(i)
    if old is None:
        if i in view._dlists or rc.has_page(i):
            view._dlists.pop(i, None)
            rc.drop_page(i)
        return
    if i not in view._dlists and not rc.has_page(i) and \
            not any(k[0] == i for k in view._tiles):
        # nothing drawn from it is kept any more (scrolled far away): its key is let go
        # rather than read again to compare (a layer shown, Show markups, or an edit seen by
        # the split view checks every page: 300 heavy sheets visited, 0.1-0.2 s each time)
        new = None
    else:
        try:
            new = RL.content_key(view.doc[i])
        except Exception:
            new = None
    if new is None or new != old:
        view._dlists.pop(i, None)
        rc.drop_page(i)
        view._img_info.pop(i, None)
        view._img_big.pop(i, None)
        view._decoded = {d for d in view._decoded if d[0] != i}
        for key in [k for k in view._tiles if k[0] == i]:
            del view._tiles[key]
        if new is None:
            rc.keys.pop(i, None)
        else:
            rc.keys[i] = new


def thumbnail(view, i, s):
    """Page i at zoom s for the page list, as a QImage: scaled down from the page's content
    render on screen when there is one (with the markups drawn over it), else rendered from
    its parsed drawing when it was parsed, else from the page (as before)."""
    page = view.doc[i]
    check_content(view, i)
    rc = view._rc
    size = (page.rect * pymupdf.Matrix(s, s)).round()
    best = None
    for (pi, ps, tile, _thin), pm in rc.renders.items():
        if pi == i and tile is None and ps >= s and (best is None or ps < best[0]):
            best = (ps, pm)
    al = RL.annots_list(page) if best is not None or i in view._dlists else None
    if best is not None:
        ps, pm = best
        if al is not None:
            pm = RL.draw_over(pm, al, ps)
        img = QImage(pm.samples_mv, pm.width, pm.height, pm.stride, QImage.Format_RGB888)
        return img.scaled(size.width, size.height, Qt.IgnoreAspectRatio,
                          Qt.SmoothTransformation)
    dl = view._dlists.get(i)
    if dl is not None:
        pm = RL.render(dl, s)
        if al is not None:
            pm = RL.draw_over(pm, al, s)
    elif not view.line_weights:
        from . import line_weights
        RL.sync_transparency(page)
        pm = RL.render(line_weights.thin(page.get_displaylist(annots=False)), s)
        al = RL.annots_list(page)
        if al is not None:
            pm = RL.draw_over(pm, al, s)
    else:
        RL.sync_transparency(page)          # (as a page opened afresh: see there)
        pm = page.get_pixmap(matrix=pymupdf.Matrix(s, s), annots=True)
    return QImage(pm.samples, pm.width, pm.height, pm.stride, QImage.Format_RGB888).copy()


class PageWidget(QWidget):
    def __init__(self, view, index):
        super().__init__()
        self.view = view
        self.index = index
        self._reset_state()
        self.setMouseTracking(True)
        self.setAttribute(Qt.WA_OpaquePaintEvent)
        self.update_size()

    def reuse(self, index):
        """Take over page index after pages were added, removed, moved or rotated: a
        rebuild renumbers the existing widgets instead of making 2,000 new ones."""
        self.index = index
        for child in self.findChildren(QWidget, options=Qt.FindDirectChildrenOnly):
            child.deleteLater()             # an on-page text editor from before
        self._reset_state()
        self.update_size()
        self.update()

    def _reset_state(self):
        self._shown_at = None       # (zoom, page offset) the points being drawn were taken at
        self._pix = None
        self._preview = None        # (QPixmap, page rect): the page as last drawn whole
        self._tile_scale = None     # the scale its tiles were last drawn at
        self._failed = set()        # tiles MuPDF couldn't draw: (scale, tx, ty)
        self._drag_start = None     # shape tools / box selection
        self._drag_now = None
        self._placed_dot = False    # the last left press placed a dot (its double-click: nothing)
        self._text_sel = None       # (mode, words) while selecting text
        self._text_mode = None      # "text" or "box" for the drag in progress
        self._ink = []
        self._hot_ink = False       # CAD mode: the Pen's stroke started by a click (cad_grips.py)
        self._hot_text = False      # ... and text marked up from a click to the next one
        self._hover = None          # edit-text hover rect
        self._edit = None           # dragging a selected annotation
        self._cards = []            # [(QRectF, xref)] comment boxes drawn last paint
        self._ghost = None          # signature / stamp preview position (widget coords)
        self._fit_hover = None      # (page rect) what a click with a form tool would fill
        self._poly = []             # polygon / polyline points so far (widget coords)
        self._poly_hover = None
        self._dim_press = None      # Dimension: where its first point was pressed (a drag)
        self._marquee = False       # Ctrl+drag with Select: selection box only, no text
        self._cad_down = None       # CAD mode: a press with Select / Edit objects (cad_select.py)
        self._snap_mark = None      # (widget point, "object" | "page" | "grid") last snap
        self._snap_guides = []      # ("x" | "y", widget coordinate): a dragged box lined up
        self._obj_hover = None      # Edit objects: picture under the mouse
        self._obj_edit = None       # Edit objects: dragging / resizing the selected picture
        self._sig_drag = None       # signature / initials: press point while sizing
        self._sig_now = None
        self._shape_press = None    # shape tools: (position, time) of the press (cad_draw.py)
        self._shape_end = None      # CAD mode: a shape whose ending click is down (cad_draw.py)

    # ---- geometry -------------------------------------------------------
    def margins_pt(self):
        """The room around the page for its markups outside it, in points as shown: (left,
        top, right, bottom); all 0 when it has none (or they're hidden)."""
        try:
            return self.view.outside_margins(self.index)
        except Exception:
            return (0.0, 0.0, 0.0, 0.0)

    def _margins_px(self):
        z = self.view.zoom
        return tuple(int(round(m * z)) for m in self.margins_pt())

    def offset(self):
        """Where the page's top-left corner is in the widget (pixels): (0, 0) unless it has
        room around it for markups outside it."""
        left, top, _r, _b = self._margins_px()
        return QPointF(left, top)

    def page_px(self):
        """The page's own size in widget pixels (without the working space)."""
        r = self.view.page_rects[self.index]
        z = self.view.zoom
        return max(1, int(r.width * z)), max(1, int(r.height * z))

    def page_area(self):
        """The page itself in widget coordinates."""
        w, h = self.page_px()
        o = self.offset()
        return QRectF(o.x(), o.y(), w, h)

    def shown_rect(self, r):
        """A rect in page coordinates as shown (turned) -> widget QRectF."""
        z = self.view.zoom
        o = self.offset()
        return QRectF(o.x() + r.x0 * z, o.y() + r.y0 * z, r.width * z, r.height * z)

    def update_size(self):
        r = self.view.page_rects[self.index]
        z = self.view.zoom
        w, h = self.page_px()
        left, top, right, bottom = self._margins_px()
        size = (w + left + right, h + top + bottom)
        del z
        if self._pix is not None and size != (self.width(), self.height()):
            # (a new zoom: the page as it was is shown, scaled, until it's drawn sharp again)
            self._preview = (self._pix, r)
        self.setFixedSize(*size)
        self._pix = None
        self._keep_drawn_points()

    # what a shape being drawn holds in widget pixels (the points clicked so far)
    _DRAWN_POINTS = ("_poly_hover", "_drag_start", "_drag_now", "_dim_press", "_sig_drag",
                     "_sig_now")

    def _keep_drawn_points(self):
        """A shape being drawn keeps its points where they were clicked on the page: they're
        widget pixels, so a new zoom (or new room around the page) moves them with the page.
        The owner, 20 Nov 2026: "I was in the middle of drawing a polygon and had to zoom.
        The whole shape moved on me"."""
        z, o = self.view.zoom, self.offset()
        old, self._shown_at = self._shown_at, (z, QPointF(o))
        if old is None:
            return
        oz, oo = old
        if abs(oz - z) < 1e-9 and oo == o:
            return
        k = z / oz

        def moved(p):
            return QPointF(o.x() + (p.x() - oo.x()) * k, o.y() + (p.y() - oo.y()) * k)
        if self._poly:
            self._poly = [moved(p) for p in self._poly]
        for name in self._DRAWN_POINTS:
            p = getattr(self, name, None)
            if isinstance(p, QPointF):
                setattr(self, name, moved(p))
        # (and in CAD mode, zooming between two clicks: a grip made hot, the selection picked
        # up, a stroke of the Pen: cad_grips.py)
        if self._ink:
            self._ink = [moved(p) for p in self._ink]
        for st in (self._edit, self._obj_edit, getattr(self, "_cad_resize", None),
                   self._cad_down):
            if not st:
                continue
            for key, val in list(st.items()):
                if isinstance(val, QPointF):
                    st[key] = moved(val)
                elif isinstance(val, QRectF):
                    st[key] = QRectF(moved(val.topLeft()), moved(val.bottomRight()))
            if isinstance(st.get("pts"), list):
                st["pts"] = [moved(p) for p in st["pts"]]
            for key in ("ghost_pm", "ghost_rect", "bounds_rect", "ghost_path"):
                st.pop(key, None)       # (pictures of it at the old zoom: drawn again)

    def invalidate(self):
        """The page changed: its markups are drawn again; its content too if that changed
        (its content key is no longer the same: an erase, a redaction, a text edit...), else
        its content render is reused (a markup added, moved, restyled or deleted)."""
        self._pix = None
        self._preview = None
        self._failed = set()
        v = self.view
        v._small_previews.pop(self.index, None)
        v._alists.pop(self.index, None)
        self._drop_tiles()
        check_content(v, self.index, force=True)
        self.update()

    def drop_cache(self):
        """Far from the window: let the page's bitmaps go (memory). A small copy is kept
        for a while: scrolled back to, a heavy page is shown with it until drawn sharp."""
        pv = self._preview
        if pv is not None and pv[0].width() * pv[0].height() > 0:
            small = pv[0].scaled(SMALL_PREVIEW, SMALL_PREVIEW, Qt.KeepAspectRatio,
                                 Qt.SmoothTransformation)
            keep = self.view._small_previews
            keep[self.index] = (small, pv[1])
            keep.move_to_end(self.index)
            while len(keep) > SMALL_PREVIEWS:
                keep.popitem(last=False)
        self._pix = None
        self._outside = None            # (its markups beside it: drawn again when back in view)
        self._preview = None
        self.view._rc.drop_page(self.index, whole_only=True)

    def redraw(self):
        """A display option changed (night mode, thin lines): draw the page again, from its
        content render when it has one for the option."""
        self._pix = None
        self._preview = None

    def _drop_tiles(self):
        tiles = self.view._tiles
        for key in [k for k in tiles if k[0] == self.index]:
            del tiles[key]

    def _display_list(self):
        """The page's content (without its markups) parsed once, as a DisplayList, and reused
        for every render and tile while the content stays the same."""
        v = self.view
        check_content(v, self.index)
        dl = v._dlists.get(self.index)
        if dl is None:
            page = v.doc[self.index]
            if self.index not in v._rc.keys:
                v._rc.keys[self.index] = RL.content_key(page)
            dl = page.get_displaylist(annots=False)
            if not v.line_weights:
                from . import line_weights
                dl = line_weights.thin(dl)      # (View > Show line weights off)
            v._dlists[self.index] = dl
        return dl

    def _annots(self, on_page=True):
        """The page's markups and form fields as a DisplayList (None: none to draw, or
        View > Show markups off)."""
        v = self.view
        if not v.show_markups or (on_page and not v.show_page_markups):
            return None
        if self.index not in v._alists:
            page = v.doc[self.index]
            # (drawn again after a change: its pictures decoded afresh, as when opened)
            pics = RL.markup_pictures(page)
            RL.forget_pictures(page.parent, pics)
            v._alists[self.index] = RL.annots_list(page)
            v.__dict__.setdefault("_alist_pics", {})[self.index] = pics
            if pics:            # (pictures decoded here: the other pages draw theirs afresh)
                v._pic_tick = getattr(v, "_pic_tick", 0) + 1
                v.__dict__.setdefault("_pic_seen", {})[self.index] = (None, v._pic_tick)
        return v._alists[self.index]

    def _forget_markup_pictures(self, s):
        """Before the markups are drawn anew: their pictures (stamps, images) decoded afresh.
        MuPDF keeps a decoded copy of a picture and draws from one decoded for another page or
        size, a few levels of color off (a stamp duplicated onto another page: random
        battery, seed 9, 1.12); the page's content does the same before each render."""
        v = self.view
        pics = getattr(v, "_alist_pics", {}).get(self.index)
        if not pics or self.index not in v._alists:
            return
        # once per page and zoom, while no other page or zoom draws pictures in between (a
        # big page draws in tiles: not made anew for each)
        tick = getattr(v, "_pic_tick", 0)
        seen = v.__dict__.setdefault("_pic_seen", {})
        if seen.get(self.index) == (round(s, 6), tick):
            return
        # (the markups' drawing holds the pictures it read: made anew, as the content's)
        page = v.doc[self.index]
        RL.forget_pictures(v.doc, pics)
        v._alists[self.index] = RL.annots_list(page)
        v._pic_tick = tick + 1
        seen[self.index] = (round(s, 6), v._pic_tick)

    def _content(self, s, clip=None, tile=None):
        """The page's content rendered at zoom s (device pixels per point), whole or the clip,
        as a pymupdf.Pixmap: the one kept from before when there is one."""
        v = self.view
        check_content(v, self.index)
        thin = v.screen_look
        pm = v._rc.get(self.index, s, tile, thin)
        if pm is None:
            pics = self._pictures()
            if pics:
                # its pictures read and decoded afresh, as a document just opened draws them:
                # MuPDF draws a picture from any decoded copy of it it still has (whole, for
                # another page that shows all of it; at a finer size, for another zoom; at
                # the size a tile render decoded it), a few levels of color apart along its
                # edges and stripes from one decoded for this page alone. So the page looked
                # as what was drawn before had it (random battery, 1.9.1 seed 6, 1.10 seed
                # 2103). Its content's parsed drawing holds the pictures it read: made anew.
                RL.forget_pictures(v.doc, pics)
                v._dlists.pop(self.index, None)
            dl = self._display_list()
            t = time.perf_counter()
            with screen_lines(thin):
                pm = RL.render(dl, s, clip)
            v._note_render_cost(self.index, time.perf_counter() - t)
            v._rc.put(self.index, s, tile, thin, pm)
        return pm

    def _with_markups(self, base, s, clip=None):
        """base (the content at zoom s) with the markups drawn over it by MuPDF (blend modes,
        opacity and all, as a whole-page render draws them)."""
        if self._annots() is None:
            return base
        self._forget_markup_pictures(s)
        al = self._annots()
        with screen_lines(self.view.thin_lines):
            return RL.draw_over(base, al, s, clip)

    def _to_qimage(self, pm):
        """pm as a 32-bit QImage of its own (night mode applied)."""
        # one copy of the pixels, not three: the image is read in place from the rendered
        # pixmap (or night mode's array), both kept alive here until the conversion to
        # 32 bits has made Qt's own copy. (Not .copy() then fromImage: Qt keeps an image
        # of the screen's own format as it is, so it would go on pointing into this memory.)
        if self.view.night_mode:
            data = _night_array(pm.samples_mv, pm.width, pm.height, pm.stride)
            img = QImage(data.data, pm.width, pm.height, pm.width * 3, QImage.Format_RGB888)
        else:
            data = pm.samples_mv
            img = QImage(data, pm.width, pm.height, pm.stride, QImage.Format_RGB888)
        return img.convertToFormat(QImage.Format_RGB32)

    def _to_qpixmap(self, pm, dpr):
        pix = QPixmap.fromImage(self._to_qimage(pm))
        pix.setDevicePixelRatio(dpr)
        return pix

    def _device_rect(self, dpr):
        """The widget in device pixels, the last ones even when partly covered (3890 widget
        pixels at 125% are 4862.5 device pixels: 4863 to paint)."""
        w, h = self.page_px()
        return pymupdf.IRect(0, 0, math.ceil(w * dpr - 1e-6), math.ceil(h * dpr - 1e-6))

    def _tiled(self):
        """Drawn in tiles (only what's in view) rather than as one bitmap: a page bigger than
        FULL_LIMIT device pixels, or bigger than FULL_MIN and FULL_SCREENS windowfuls (a heavy
        drawing at 400% isn't rendered whole to show a corner of it)."""
        dpr = self.devicePixelRatioF()
        w, h = self.page_px()
        px = w * h * dpr * dpr
        if px <= FULL_MIN:
            return False
        if px > FULL_LIMIT:
            return True
        vp = self.view.viewport()
        return px > FULL_SCREENS * vp.width() * vp.height() * dpr * dpr

    def _paint_tiles(self, p, exposed):
        """Large page at high zoom: draw only the visible area, in cached tiles. Missing tiles
        are rendered together (MuPDF reads the drawing once for all of them); on a heavy page
        with something to show meanwhile (the page as it was, scaled) they're drawn a moment
        later instead (DocumentView._render_tick), so zooming and scrolling don't wait."""
        dpr = self.devicePixelRatioF()
        s = self.view.zoom * dpr
        s5 = round(s, 5)
        full = self._device_rect(dpr)
        tiles = self.view._tiles
        rc = self.view._rc
        thin = self.view.screen_look
        check_content(self.view, self.index)
        tx0, ty0, tx1, ty1 = tile_span(exposed, dpr)
        missing = []
        for ty in range(ty0, ty1 + 1):
            for tx in range(tx0, tx1 + 1):
                key = (self.index, s5, tx, ty)
                hit = tiles.get(key)
                if hit is None:
                    dev = pymupdf.IRect(tx * TILE, ty * TILE, (tx + 1) * TILE, (ty + 1) * TILE) & full
                    if dev.is_empty:
                        continue
                    if (s5, tx, ty) in self._failed:
                        p.fillRect(QRectF(dev.x0 / dpr, dev.y0 / dpr, dev.width / dpr,
                                          dev.height / dpr), Qt.white)
                        continue
                    raw = rc.get(self.index, s, (tx, ty), thin)
                    if raw is None:
                        missing.append((tx, ty, dev))
                        continue
                    try:            # (the content kept: only the markups are drawn again)
                        clip = pymupdf.Rect(dev) / s
                        pix = self._to_qpixmap(self._with_markups(raw, s, clip), dpr)
                        hit = (pix, dev.x0, dev.y0)
                    except Exception:
                        missing.append((tx, ty, dev))
                        continue
                    self._keep_tile(key, hit)
                else:
                    tiles.move_to_end(key)
                pix, x, y = hit
                p.drawPixmap(QPointF(x / dpr, y / dpr), pix)
        if missing:
            if self._defer(s):
                self._paint_preview(p, [QRectF(d.x0 / dpr, d.y0 / dpr, d.width / dpr,
                                               d.height / dpr) for _tx, _ty, d in missing], s)
                self.view._render_later(self)
                return
            for key, hit in self._render_tiles(missing, s, dpr):
                if hit is None:
                    d = key
                    p.fillRect(QRectF(d.x0 / dpr, d.y0 / dpr, d.width / dpr, d.height / dpr),
                               Qt.white)
                    continue
                pix, x, y = hit
                p.drawPixmap(QPointF(x / dpr, y / dpr), pix)
        self._tile_scale = s5

    def _keep_tile(self, key, hit):
        tiles = self.view._tiles
        tiles[key] = hit
        while len(tiles) > TILE_LIMIT:
            tiles.popitem(last=False)

    def _render_tiles(self, missing, s, dpr):
        """Render the tiles [(tx, ty, device rect)]: their content in one go (or a row at a
        time when they're scattered), cut into tiles, the markups drawn over. Yields
        (key, (QPixmap, x, y)), or (device rect, None) for a tile that couldn't be drawn."""
        v = self.view
        s5 = round(s, 5)
        cols = {tx for tx, _ty, _d in missing}
        rows = {ty for _tx, ty, _d in missing}
        if (max(cols) - min(cols) + 1) * (max(rows) - min(rows) + 1) <= 2 * len(missing):
            batches = [missing]
        else:
            batches = [[m for m in missing if m[1] == ty] for ty in sorted(rows)]
        if self.index in v._img_info:
            self._predecode(s)
        for batch in batches:
            box = batch[0][2]
            for _tx, _ty, d in batch[1:]:
                box = box | d
            clip = pymupdf.Rect(box) / s
            try:
                dl = self._display_list()
                t = time.perf_counter()
                with screen_lines(v.screen_look):
                    pm = RL.render(dl, s, clip)
                took = time.perf_counter() - t
                v._note_render_cost(self.index, took)
                if took >= PREDECODE_AFTER_S and self.index not in v._img_info:
                    # slow: if it's a big picture decoded again for each piece, decode it once
                    # now (and before the tiles of every other zoom of this page)
                    self._predecode(s)
                img = self._to_qimage(self._with_markups(pm, s, clip))
            except Exception:
                for tx, ty, d in batch:
                    self._failed.add((s5, tx, ty))
                    yield d, None
                continue
            for tx, ty, d in batch:
                v._rc.put(self.index, s, (tx, ty), v.screen_look,
                          pm if len(batch) == 1 else RL.cut(pm, d))
                part = img if len(batch) == 1 else \
                    img.copy(d.x0 - pm.x, d.y0 - pm.y, d.width, d.height)
                pix = QPixmap.fromImage(part)
                pix.setDevicePixelRatio(dpr)
                hit = (pix, d.x0, d.y0)
                key = (self.index, s5, tx, ty)
                self._keep_tile(key, hit)
                yield key, hit

    def _pictures(self):
        """The object numbers of the pictures the page's content draws, with their soft
        masks (in the forms it draws too, at any depth: render_layers.content_pictures)."""
        try:
            return RL.content_pictures(self.view.doc[self.index])
        except Exception:
            return set()        # (pictures MuPDF can't list: none)

    def _predecode(self, s):
        """A scanned page at high zoom: its big pictures decoded once, at the size the tiles
        need, so each tile doesn't decode the whole JPEG again (render_layers.predecode).
        (Where they're drawn is read once per page, after a slow render: reading it runs the
        page's drawing, a fifth of a second on a heavy sheet.)"""
        v = self.view
        page = v.doc[self.index]
        info = v._img_info.get(self.index)
        if info is None:
            info = []
            big = self._big_images()
            try:
                # (matched by size: asking for xrefs has PyMuPDF checksum every picture)
                shown = page.get_image_info() if big else []
            except Exception:
                shown = []
            for xref, w, h, nbytes in big:
                sizes = [(math.hypot(t[0], t[1]), math.hypot(t[2], t[3]))
                         for t in (x["transform"] for x in shown
                                   if x["width"] == w and x["height"] == h)]
                if sizes:
                    info.append((xref, w, h, nbytes, max(a for a, _b in sizes),
                                 max(b for _a, b in sizes)))
            v._img_info[self.index] = info
        todo = []
        for xref, w, h, nbytes, rw, rh in info:
            # (MuPDF decodes a picture drawn smaller at 1/2, 1/4... of its size)
            dw, dh = max(1.0, rw * s), max(1.0, rh * s)
            n = 0
            while n < 6 and (w >> (n + 1)) >= dw and (h >> (n + 1)) >= dh:
                n += 1
            if (nbytes >> (2 * n)) > RL.DECODE_LIMIT or (self.index, xref, n) in v._decoded:
                continue
            v._decoded.add((self.index, xref, n))
            todo.append((xref, dw, dh))
        if todo:
            RL.predecode(page, todo)

    def _defer(self, s):
        """Show something now (the page as it was, scaled) and render it sharp a moment later
        instead of making the window wait: while Ctrl+wheel zooming, and for a heavy page."""
        v = self.view
        if not v.progressive:
            return False
        # (a page with big pictures counts as heavy: its next zoom may need them decoded
        # at another size, however quick it was the last time)
        heavy = v._render_cost(self.index) >= HEAVY_S or bool(self._big_images())
        if v._zooming:
            return heavy or self._preview_source() is not None
        return heavy and self._preview_source() is not None

    def _big_images(self):
        v = self.view
        big = v._img_big.get(self.index)
        if big is None:
            big = v._img_big[self.index] = RL.big_images(v.doc[self.index])
        return big

    def _preview_source(self):
        """What a page not yet drawn at this zoom is shown with: its last bitmap (at another
        zoom), else its thumbnail from the page list; None when there's neither."""
        rect = self.view.page_rects[self.index]
        for pv in (self._preview, self.view._small_previews.get(self.index)):
            if pv is not None and pv[1] == rect:
                return pv[0]
        if self.view.night_mode:
            return None                 # (the thumbnails aren't in night colors)
        try:
            got = self.view.thumb_icons.get(self.view.doc.page_xref(self.index))
        except Exception:
            got = None
        if got and got[1]:
            sizes = got[0].availableSizes()
            if sizes:
                return got[0].pixmap(max(sizes, key=lambda z: z.width()))
        return None

    def _paint_preview(self, p, rects, s):
        """Fill rects (widget coordinates) with the page as last drawn: tiles of the zoom it
        was last shown at, over its last bitmap (or its thumbnail), scaled to this zoom; the
        paper color where there's neither."""
        p.save()
        p.setRenderHint(QPainter.SmoothPixmapTransform)
        area = QPainterPath()
        for r in rects:
            area.addRect(r)
        p.setClipPath(area, Qt.IntersectClip)
        paper = Qt.black if self.view.night_mode else Qt.white
        src = self._preview_source()
        if src is None:
            for r in rects:
                p.fillRect(r, paper)
        else:
            w, h = self.page_px()
            p.drawPixmap(QRectF(0, 0, w, h), src,
                         QRectF(0, 0, src.width(), src.height()))
        old = getattr(self, "_tile_scale", None)
        if old and abs(old - round(s, 5)) > 1e-9:
            f = s / old
            dpr = self.devicePixelRatioF()
            bound = area.boundingRect()
            for (i, sc, _tx, _ty), (pix, x, y) in list(self.view._tiles.items()):
                if i != self.index or sc != old:
                    continue
                r = QRectF(x * f / dpr, y * f / dpr, pix.width() * f / dpr,
                           pix.height() * f / dpr)
                if r.intersects(bound):
                    p.drawPixmap(r, pix, QRectF(0, 0, pix.width(), pix.height()))
        p.restore()

    def render_step(self):
        """Draw what's waiting to be drawn sharp on this page (DocumentView._render_tick):
        the whole bitmap, or the missing tiles in view. Returns False when there was nothing
        to do."""
        v = self.view
        if v.doc.is_closed or self.index >= v.doc.page_count:
            return False
        vis = self.visibleRegion().boundingRect().translated(-self.offset().toPoint()) & \
            self.page_area().translated(-self.offset()).toRect()
        if vis.isEmpty():
            return False
        if not self._tiled():
            if self._pix is not None:
                return False
            try:
                self._render()
            except Exception:
                # (drawn at once at the next paint, as without deferring: white where
                # MuPDF can't draw the page, not the blurred stand-in for good)
                self._no_defer = round(v.zoom * self.devicePixelRatioF(), 5)
                self.update()
                return False
            self.update()
            return True
        dpr = self.devicePixelRatioF()
        s = v.zoom * dpr
        s5 = round(s, 5)
        full = self._device_rect(dpr)
        tx0, ty0, tx1, ty1 = tile_span(vis, dpr)
        missing = []
        for ty in range(ty0, ty1 + 1):
            for tx in range(tx0, tx1 + 1):
                if (self.index, s5, tx, ty) in v._tiles or (s5, tx, ty) in self._failed or \
                        v._rc.get(self.index, s, (tx, ty), v.screen_look) is not None:
                    continue
                dev = pymupdf.IRect(tx * TILE, ty * TILE, (tx + 1) * TILE, (ty + 1) * TILE) & full
                if not dev.is_empty:
                    missing.append((tx, ty, dev))
        if not missing:
            return False
        for _key, _hit in self._render_tiles(missing, s, dpr):
            pass
        self.update()
        return True

    def to_pdf(self, pos):
        """Widget position -> unrotated PDF point (what PyMuPDF expects)."""
        page = self.view.doc[self.index]
        z = self.view.zoom
        o = self.offset()
        return pymupdf.Point((pos.x() - o.x()) / z, (pos.y() - o.y()) / z) * \
            page.derotation_matrix

    def to_screen(self, rect, page=None):
        """Unrotated PDF rect -> widget QRectF."""
        page = page or self.view.doc[self.index]
        r = pymupdf.Rect(rect) * page.rotation_matrix
        z = self.view.zoom
        o = self.offset()
        return QRectF(o.x() + r.x0 * z, o.y() + r.y0 * z, r.width * z, r.height * z)

    def to_screen_pt(self, pt, page=None):
        page = page or self.view.doc[self.index]
        q = pymupdf.Point(pt) * page.rotation_matrix
        o = self.offset()
        return QPointF(o.x() + q.x * self.view.zoom, o.y() + q.y * self.view.zoom)

    # ---- painting -------------------------------------------------------
    _no_defer = None            # the scale at which drawing this page later failed

    def _render(self):
        """The whole page at the current zoom as one bitmap: its content (kept from before
        when it's the same) with its markups drawn over it."""
        dpr = self.devicePixelRatioF()
        s = self.view.zoom * dpr
        pm = self._with_markups(self._content(s), s)
        self._pix = self._to_qpixmap(pm, dpr)
        self._preview = (self._pix, self.view.page_rects[self.index])
        self.view._pix_pages.add(self.index)

    def paintEvent(self, event):
        p = QPainter(self)
        o = self.offset()
        room = any(self._margins_px())
        if room:
            p.fillRect(event.rect(), WS_COLOR)          # the room around the page
        if self.view.doc.is_closed or self.index >= self.view.doc.page_count:
            # tab closing, or a widget of a page that was just deleted (its deleteLater is
            # still queued): a repaint must not touch the document
            p.fillRect(event.rect(), Qt.white)
            return
        # the page itself, drawn in its own pixels (moved by the working space, if shown)
        w, h = self.page_px()
        exposed = event.rect().translated(-o.toPoint()) & QRectF(0, 0, w, h).toRect()
        p.save()
        p.translate(o)
        if exposed.isEmpty():
            pass
        elif self._tiled():
            self._pix = None
            self._paint_tiles(p, exposed)
        else:
            if self._pix is None:
                s = self.view.zoom * self.devicePixelRatioF()
                check_content(self.view, self.index)
                if self.view._rc.get(self.index, s, None, self.view.screen_look) is None \
                        and self._no_defer != round(s, 5) and self._defer(s):
                    self._paint_preview(p, [QRectF(exposed)], s)
                    self.view._render_later(self)
                else:
                    try:
                        self._render()
                    except Exception:
                        p.fillRect(QRectF(0, 0, w, h), Qt.white)
                        p.restore()
                        return
            if self._pix is not None:
                p.drawPixmap(0, 0, self._pix)
        if self.view.grid_on:
            self._paint_grid(p, QRectF(exposed))
        p.restore()
        page = self.view.doc[self.index]
        if room:
            self._paint_outside(p, event.rect())
        p.setRenderHint(QPainter.Antialiasing)

        hits = self.view.search_hits.get(self.index)
        if hits:
            cur = self.view.current_hit()
            # (a match can be more than one rect: a word split at a line's end)
            mine = {id(r) for r in self.view.hit_rects(cur)} \
                if cur is not None and cur[0] == self.index else set()
            for r in hits:
                active = id(r) in mine
                color = QColor(255, 120, 0, 120) if active else QColor(255, 230, 0, 90)
                sr = self.to_screen(r, page)
                p.fillRect(sr, color)
                if active:
                    # the match you're on gets a bold frame that stays at least a thumb's
                    # size on screen, so it's easy to spot when zoomed out and the text is tiny
                    frame = hit_frame(sr)
                    p.setPen(QPen(QColor(255, 255, 255, 200), 5))
                    p.drawRect(frame)
                    p.setPen(QPen(QColor(255, 90, 0), 2.5))
                    p.drawRect(frame)

        rm = self.view.read_mark
        if rm is not None and rm[0] == self.index:
            # Read aloud: the sentence being read, the word being spoken darker
            for r in rm[1]:
                p.fillRect(self.to_screen(r, page), QColor(90, 170, 255, 45))
            for r in rm[2]:
                p.fillRect(self.to_screen(r, page), QColor(30, 120, 255, 110))

        self._paint_comment_cards(p, page)
        self._paint_space_names(p, page)

        if self.view.highlight_fields and self.view.tool not in FORM_TOOLS:
            # shade fillable fields (screen only) with a blue outline so they stand out even
            # on colored forms; required ones get a red outline
            for r, required in self.view.field_rects(self.index):
                sr = self.to_screen(r, page)
                p.fillRect(sr, QColor(160, 185, 255, 130))
                p.setPen(QPen(QColor(220, 0, 0) if required else QColor(30, 90, 220),
                              2 if required else 1.5))
                p.drawRect(sr.adjusted(0.5, 0.5, -0.5, -0.5))
            fr = self.view.field_focus_rect(self.index)
            if fr is not None:                  # the field Tab moved to
                p.setPen(QPen(QColor(255, 140, 0), 2.5))
                p.drawRect(self.to_screen(fr, page).adjusted(-2, -2, 2, 2))
        preview = self.view.detect_preview_rects(self.index)
        if preview:
            # Detect form fields: what it found, while its window is open (screen only)
            for r, cur in preview:
                sr = self.to_screen(r, page)
                p.fillRect(sr, QColor(255, 160, 0, 110 if cur else 50))
                p.setPen(QPen(QColor(230, 110, 0), 2.5 if cur else 1.2, Qt.DashLine))
                p.drawRect(sr)
        flagged = self.view.required_flag_rects(self.index)
        if flagged:
            # required fields left empty, flagged on Save or Print (screen only)
            p.setPen(QPen(QColor(220, 0, 0), 2.5))
            for r in flagged:
                sr = self.to_screen(r, page)
                p.fillRect(sr, QColor(255, 80, 80, 90))
                p.drawRect(sr.adjusted(-1, -1, 1, 1))

        if self.view.show_boxes:
            self._paint_page_boxes(p, page)
        if self.view.show_scale_bar:
            self._paint_scale_bar(p)

        self._paint_overlay(p, page)

        if self.view.current_page() == self.index and self.view.page_count() > 1:
            p.setPen(QPen(QColor(0, 120, 215), 1))
            p.setBrush(Qt.NoBrush)
            p.drawRect(self.page_area().adjusted(0, 0, -1, -1))

    def _paint_overlay(self, p, page):
        """What's being drawn, placed, moved or selected over the page: the tool's preview,
        the selection and its handles, snap marks. Also painted by the gray canvas around the
        pages (document_view._Canvas) where it reaches past this widget, so a markup put in
        the gray shows while it's placed (the owner, 11 Nov: "they disappear until I
        click")."""
        tool = self.view.tool
        self._paint_text_selection(p, page, tool)
        cad_select.paint(self, p)
        drop = getattr(self.view, "_drop_ghost", None)
        if drop is not None and drop[0] == self.index:
            # a selection dragged from another page: where it lands here
            p.setPen(QPen(QColor(0, 120, 215), 1, Qt.DashLine))
            p.setBrush(Qt.NoBrush)
            p.drawRect(drop[1])

        if tool in FORM_TOOLS:
            p.setPen(QPen(QColor(0, 90, 200), 1, Qt.DashLine))
            for wdg in page.widgets():
                r = self.to_screen(wdg.rect, page)
                p.drawRect(r)
                p.drawText(r.adjusted(2, -14, 200, 0).topLeft() + QPointF(0, 11), wdg.field_name or "")
        if self._fit_hover is not None and tool in FORM_TOOLS and self._drag_start is None:
            # what a click fills: the printed box or line under the pointer
            p.setPen(QPen(QColor(0, 140, 60), 1.5, Qt.DashLine))
            p.setBrush(QColor(0, 160, 70, 40))
            p.drawRect(self.to_screen(self._fit_hover, page))
            p.setBrush(Qt.NoBrush)
        if self._drag_start is not None and self._drag_now is not None and tool in FORM_TOOLS:
            p.setPen(QPen(QColor(0, 90, 200), 1.5))
            p.setBrush(QColor(235, 242, 255, 160))
            p.drawRect(QRectF(self._drag_start, self._drag_now).normalized())
            p.setBrush(Qt.NoBrush)
        if self._poly:
            pen = QPen(self.view.tool_color(tool),
                       max(1.0, float(self.view.tool_props(tool).get("width", 2)) * self.view.zoom))
            p.setPen(pen)
            pts = self._poly + ([self._poly_hover] if self._poly_hover is not None else [])
            if tool == "m_dim":
                self._paint_dim_preview(p, pts)
            elif tool in CURVE_TOOLS:
                p.setBrush(Qt.NoBrush)
                p.drawPath(self._curve_preview(tool, pts))
            else:
                for a_, b_ in zip(pts, pts[1:]):
                    p.drawLine(a_, b_)
            if tool in ("polygon", "space", "m_cutout") + A.CLOSED_MEASURES and len(pts) > 2:
                p.setPen(QPen(self.view.tool_color(tool), 1, Qt.DashLine))
                p.drawLine(pts[-1], pts[0])
            if tool in MEASURE_TOOLS:
                self._draw_readout(p, pts)
        if self._ghost is not None and tool == "stamp":
            pm = self.view.stamp_preview()
            if pm is not None:
                r = self.view.stamp_rect(self.index, self.to_pdf(self._ghost))
                rr = self.to_screen(r)
                p.setOpacity(0.6)
                p.drawPixmap(rr, pm, QRectF(pm.rect()))
                p.setOpacity(1.0)
        if self._sig_drag is not None and tool in SIGN_TOOLS:
            r = self._sig_box()
            pm = self.view.sig_pixmap(tool)
            if r is not None and pm is not None:
                p.setOpacity(0.7)
                p.drawPixmap(self.shown_rect(r), pm,
                             QRectF(pm.rect()))
                p.setOpacity(1.0)
                p.setPen(QPen(QColor(0, 120, 215), 1, Qt.DashLine))
                p.drawRect(self.shown_rect(r))
        elif self._ghost is not None and tool in SIGN_TOOLS:
            pm = self.view.sig_pixmap(tool)
            if pm is not None:
                r = self.view.sig_display_rect(self.index, tool, self.to_pdf(self._ghost))
                p.setOpacity(0.6)
                p.drawPixmap(self.shown_rect(r), pm,
                             QRectF(pm.rect()))
                p.setOpacity(1.0)
        if self._ghost is not None and tool == "date":
            # (today's date, see-through, where the click writes it: its baseline at the pointer)
            pm, r = self.view.date_preview(self.index, self.to_pdf(self._ghost))
            p.setOpacity(0.6)
            p.drawPixmap(self.shown_rect(r), pm, QRectF(pm.rect()))
            p.setOpacity(1.0)
        # a shape being dragged, or (CAD mode) one started with a click that follows the pointer
        shape = cad_draw.points(self) or (self._drag_start, self._drag_now)
        if shape[0] is not None and shape[1] is not None and tool in SHAPE_TOOLS:
            a, b = shape
            if tool == "eraser":
                pen = QPen(QColor(220, 0, 0), 1.5, Qt.DashLine)
            elif tool in ("mask", "areahighlight") and not self.view.tool_props(tool).get("stroke"):
                pen = QPen(QColor(0, 120, 215), 1, Qt.DashLine)
            else:
                pen = QPen(self.view.tool_color(tool),
                           max(1.0, float(self.view.tool_props(tool).get("width", 1)) * self.view.zoom))
            p.setPen(pen)
            if tool in ("line", "arrow", "m_length", "m_calibrate", "m_radius"):
                p.drawLine(a, b)
                if tool == "m_radius":
                    d = b - a
                    r = (d.x() ** 2 + d.y() ** 2) ** 0.5
                    p.drawEllipse(a, r, r)
                if tool in MEASURE_TOOLS:
                    self._draw_readout(p, [a, b])
            elif tool == "callout":
                p.drawLine(a, b)
                p.drawRect(QRectF(b, b + QPointF(160, 40) * self.view.zoom))
            elif tool == "ellipse":
                p.drawEllipse(QRectF(a, b).normalized())
            elif tool == "circle":
                d = b - a
                r = (d.x() ** 2 + d.y() ** 2) ** 0.5
                p.drawEllipse(a, r, r)
                p.setPen(QPen(QColor(0, 120, 215), 1, Qt.DashLine))
                p.drawLine(a, b)                # the radius
            elif tool == "mask":
                fill = self.view.tool_props(tool).get("fill")
                p.setBrush(QColor(fill) if fill else Qt.NoBrush)
                p.drawRect(QRectF(a, b).normalized())
                p.setBrush(Qt.NoBrush)
            elif tool == "areahighlight":
                # (multiplied with the page as the markup will be: the text stays readable)
                fill = self.view.tool_props(tool).get("fill") or "#ffdc00"
                p.save()
                p.setCompositionMode(QPainter.CompositionMode_Multiply)
                p.fillRect(QRectF(a, b).normalized(), QColor(fill))
                p.restore()
            else:
                p.drawRect(QRectF(a, b).normalized())

        if tool in ("editobjects", "edittext"):
            self._paint_objects(p, page)
        self._paint_link_borders(p)
        if tool == "link":
            # the page's links, outlined so they can be found and clicked to change them
            p.setPen(QPen(QColor(0, 90, 220), 1, Qt.DashLine))
            p.setBrush(QColor(0, 90, 220, 28))
            for r, _ln in self.view.links(self.index):
                p.drawRect(self.shown_rect(r))
            p.setBrush(Qt.NoBrush)

        if self._hover is not None and tool == "edittext":
            p.setPen(QPen(QColor(0, 120, 215), 1, Qt.DashLine))
            p.drawRect(self.to_screen(self._hover).adjusted(-2, -2, 2, 2))

        if len(self._ink) > 1:
            p.setPen(QPen(self.view.tool_color("ink"),
                          max(1.0, float(self.view.tool_props("ink").get("width", 2)) * self.view.zoom),
                          Qt.SolidLine, Qt.RoundCap, Qt.RoundJoin))
            path = QPainterPath(self._ink[0])
            for pt in self._ink[1:]:
                path.lineTo(pt)
            p.drawPath(path)

        self._paint_selection(p, page)
        self._paint_more_fields(p, page)
        self._paint_held(p, page)
        if self.view._cad_cmd is not None:
            self.view._cad_cmd.paint(self, p)
        self._paint_snap_mark(p)
        ed = self.view._inline
        if ed is not None and ed.parentWidget() is self:
            cover = getattr(ed, "kz_cover", None)
            if cover is not None:
                # (the text being edited taken off the page under its see-through box)
                p.drawPixmap(cover[1].topLeft(), cover[0])
            ed.paint_preview(p)             # (small text typed enlarged: where it goes)

    def _paint_outside(self, p, exposed):
        """The markups (and parts of markups) in the working space around the page, drawn
        as MuPDF draws them, over the gray (kept per zoom and page drawing in the view's
        _outside cache). Nothing to draw: nothing is made."""
        img = self._outside_image()
        if img is None:
            return
        p.save()
        clip = QPainterPath()
        clip.addRect(QRectF(self.rect()))
        page = QPainterPath()
        page.addRect(self.page_area())
        p.setClipPath(clip.subtracted(page))
        p.drawImage(QRectF(self.rect()), img, QRectF(img.rect()))
        p.restore()

    OUTSIDE_PX = 4_000_000      # the markups beside the page drawn at most this many pixels

    def _outside_image(self):
        """The page's markups drawn over the whole widget, working space included (MuPDF
        draws past the page's edge when asked to), as a QImage with transparency; None when
        nothing of them is outside the page. Kept until the markups, the zoom or the size
        change (their DisplayList is made anew after any change: its id is in the key)."""
        if not (self.view.show_markups and self.view.show_outside):
            return None
        dl = self._annots(on_page=False)
        if dl is None:
            return None
        dpr = self.devicePixelRatioF()
        z = self.view.zoom
        key = (id(dl), round(z, 6), dpr, self.width(), self.height())
        got = getattr(self, "_outside", None)
        if got is not None and got[0] == key:
            return got[1]
        img = None
        if any(self._margins_px()):          # (markups outside the page: the room has them)
            m = pymupdf.mupdf
            # (a very big page at a high zoom: drawn smaller, then stretched)
            f = min(1.0, math.sqrt(self.OUTSIDE_PX / max(1.0, self.width() * self.height()
                                                         * dpr * dpr)))
            s = z * dpr * f
            o = self.offset()
            x0, y0 = -int(round(o.x() * dpr * f)), -int(round(o.y() * dpr * f))
            w, h = max(1, int(self.width() * dpr * f)), max(1, int(self.height() * dpr * f))
            # (MuPDF's own device RGB, as the page is drawn: pymupdf.csRGB is another RGB,
            # and colors drawn into it came out converted, a pure blue dull)
            raw = m.fz_new_pixmap_with_bbox(m.fz_device_rgb(), m.FzIrect(x0, y0, x0 + w, y0 + h),
                                            m.FzSeparations(), 1)
            m.fz_clear_pixmap(raw)                  # transparent
            dev = m.fz_new_draw_device(m.FzMatrix(s, 0, 0, s, 0, 0), raw)
            try:
                m.fz_run_display_list(dl.this, dev, m.FzMatrix(),
                                      m.FzRect(m.FzRect.Fixed_INFINITE), m.FzCookie())
            finally:
                m.fz_close_device(dev)
            pix = pymupdf.Pixmap(raw)
            img = QImage(pix.samples, pix.width, pix.height, pix.stride,
                         QImage.Format_RGBA8888_Premultiplied).copy()
        self._outside = (key, img)
        return img

    def _paint_text_selection(self, p, page, tool):
        """Blue highlight over text being dragged or already selected on this page.

        A drag can start on another page and cross the gap onto this one. A box drag also
        draws its dashed rectangle on the page where the drag began."""
        v = self.view
        words = []
        dragging = False
        for i, _mode, wds in (v._text_drag or []):
            if i == self.index:
                words = wds
                dragging = True
                break
        if not words and v.text_sel:
            for i, wds in v.text_sel:
                if i == self.index:
                    words = wds
                    break
        if words and (tool in TEXT_TOOLS or dragging):
            color = QColor(0, 120, 215, 80) if dragging else QColor(0, 120, 215, 70)
            for r in v.line_rects(words):
                p.fillRect(self.to_screen(r, page), color)
        # a box drag (empty space, or Ctrl) still draws its rectangle when it holds no words yet
        if (self._text_sel is not None and self._drag_start is not None
                and self._drag_now is not None and self._text_mode == "box"):
            p.setPen(QPen(QColor(0, 120, 215), 1, Qt.DashLine))
            p.drawRect(QRectF(self._drag_start, self._drag_now).normalized())

    def _selected_words(self):
        """Character units selected on this page (a finished selection, not a live drag)."""
        for i, words in (self.view.text_sel or []):
            if i == self.index:
                return words
        return []

    def _draw_readout(self, p, pts):
        """Live measurement next to the cursor while drawing."""
        if len(pts) < 2:
            return
        text = self.view.live_measure(self.index, self.view.tool, [self.to_pdf(q) for q in pts])
        if not text:
            return
        fm = QFontMetrics(self.font())
        lines = text.split("\n")
        w_ = max(fm.horizontalAdvance(t) for t in lines) + 10
        h_ = fm.lineSpacing() * len(lines) + 6
        at = pts[-1] + QPointF(14, 14)
        box = QRectF(at.x(), at.y(), w_, h_)
        p.setPen(QPen(QColor(0, 90, 200), 1))
        p.setBrush(QColor(255, 255, 255, 235))
        p.drawRoundedRect(box, 3, 3)
        p.setBrush(Qt.NoBrush)
        p.setPen(Qt.black)
        p.drawText(box.adjusted(5, 3, -5, -3), Qt.AlignLeft | Qt.AlignTop, text)

    def _paint_space_names(self, p, page):
        """Each space's name written in it (spaces.py; on screen only, like Revu's)."""
        if not self.view.show_markups:
            return
        found = self.view.space_labels(self.index)
        if not found:
            return
        f = QFont(self.font())
        f.setBold(True)
        f.setPixelSize(max(9, min(28, int(round(10 * self.view.zoom)))))
        p.setFont(f)
        fm = QFontMetrics(f)
        for name, at in found:
            c = self.to_screen_pt(at, page)
            w = fm.horizontalAdvance(name)
            r = QRectF(c.x() - w / 2 - 3, c.y() - fm.height() / 2, w + 6, fm.height())
            p.fillRect(r, QColor(255, 255, 255, 170))
            p.setPen(QColor(20, 70, 160))
            p.drawText(r, Qt.AlignCenter, name)
        p.setFont(self.font())

    def _paint_comment_cards(self, p, page):
        """Adobe-style note boxes beside commented text (drawn by us, not in the PDF)."""
        self._cards = []
        if not self.view.show_comment_boxes:
            return
        fm = QFontMetrics(self.font())
        for anchor, text, xref in self.view.comment_cards(self.index):
            a = self.to_screen(anchor, page)
            body = text if text.strip() else tr("(empty note)")
            br = fm.boundingRect(0, 0, CARD_W - 12, 2000, Qt.TextWordWrap, body)
            h = min(br.height(), fm.lineSpacing() * 6) + 10
            x = a.right() + 14
            if x + CARD_W > self.width():
                x = max(2, self.width() - CARD_W - 2)
                y = a.bottom() + 6
            else:
                y = a.top()
            card = QRectF(x, y, CARD_W, h)
            sel = self.view.selection == (self.index, xref)
            p.setPen(QPen(QColor(180, 150, 0), 1, Qt.DotLine))
            p.drawLine(QPointF(a.right(), a.center().y()), QPointF(card.left(), card.top() + 8))
            p.setPen(QPen(QColor(0, 120, 215) if sel else QColor(190, 160, 0), 2 if sel else 1))
            p.setBrush(QColor(255, 248, 196, 235))
            p.drawRoundedRect(card, 4, 4)
            p.setPen(Qt.black)
            p.drawText(card.adjusted(6, 5, -6, -5), Qt.TextWordWrap, body)
            self._cards.append((card, xref))
        p.setBrush(Qt.NoBrush)

    def _selected_here(self):
        sel = self.view.selection
        if sel is None or sel[0] != self.index or self.view.selected_model is None:
            return None
        return self.view.selected_model

    def _handles(self, model):
        """{id: QRectF} handle squares for the selected annotation (none when several are
        selected: then they move together)."""
        h = HANDLE
        if self.view.extra:
            return {}
        if model["kind"] in ("line", "arrow", "m_length", "m_radius"):
            out = {}
            for i, q in enumerate(model["points"]):
                s = self.to_screen_pt(q)
                out[f"p{i}"] = QRectF(s.x() - h / 2, s.y() - h / 2, h, h)
            if model["kind"] in ("line", "arrow"):         # (drag it to bend the line)
                s = self.to_screen_pt(curves.grip(model))
                out["mid"] = QRectF(s.x() - h / 2 - 1, s.y() - h / 2 - 1, h + 2, h + 2)
            out.update(self._rot_handle(model))
            return out
        if model["kind"] in A.VERTEXED:
            out = {}
            for i, q in enumerate(model["points"]):
                s = self.to_screen_pt(q)
                out[f"v{i}"] = QRectF(s.x() - h / 2, s.y() - h / 2, h, h)
            out.update(self._rot_handle(model))
            return out
        if not A.movable(model) or model["kind"] in ("note", "m_count", "attach", "dot"):
            return {}
        extra = {}
        if model["kind"] == "callout":
            for i, q in enumerate(model["points"]):     # (each leader's end)
                s_ = self.to_screen_pt(q)
                extra[f"p{i}"] = QRectF(s_.x() - h / 2, s_.y() - h / 2, h, h)
        out = box_handles(self.to_screen(A.bounds(model)))
        out.update(extra)
        out.update(self._rot_handle(model))
        return out

    def _rot_handle(self, model):
        """Round handle above the shape for free rotation (not text boxes: 90° steps only)."""
        if model["kind"] not in A.ROTATABLE or model["kind"] in A.QUARTER_TURNS or \
                self.view.extra:
            return {}
        r = self.to_screen(A.bounds(model))
        h = HANDLE + 2
        c = QPointF(r.center().x(), r.top() - ROT_GAP)
        return {"rot": QRectF(c.x() - h / 2, c.y() - h / 2, h, h)}

    @staticmethod
    def _shown_box(m):
        """The box a selected markup's outline is drawn around: its bounds, or for a markup
        that is one point (a count marker, a dot) the box it's drawn in, with its number.
        A count marker's outline was a box of no size under its dot: nothing showed it was
        selected (cloydcc-dev, issue #107, 21 Nov 2026: "there is no box or any visible
        indicator on what is selected on the page")."""
        r = A.bounds(m)
        if r.width < 1 and r.height < 1 and m.get("rect") is not None:
            return pymupdf.Rect(m["rect"])
        return r

    def _model_lines(self, m, page, curved=True, pad=0):
        """A markup's outline as lines of widget points ((x, y) pairs), as the selection
        shows it: its shape for lines and shapes with corners, else its box (pad pixels out).
        curved: an arc or a bent line along its curve (else through its points: quicker, for
        many)."""
        def pt(q):
            w = self.to_screen_pt(q, page)
            return (w.x(), w.y())
        if A.turned(m):
            pts = [pt(q) for q in A.outline(m, 36)]
            return [pts + pts[:1]]
        if m["kind"] in ("line", "arrow", "m_length", "m_radius"):
            return [[pt(q) for q in (A.path_points(m) if curved else m["points"])]]
        if m["kind"] in A.VERTEXED:
            pts = [pt(q) for q in (A.path_points(m) if curved or m["kind"] == "m_dim"
                                   else m["points"])]
            if m["kind"] in ("polygon",) + A.CLOSED_MEASURES:
                pts.append(pts[0])
            return [pts]
        if m["kind"] == "callout":
            r = self.to_screen(m["rect"], page).adjusted(-pad, -pad, pad, pad)
            box = pymupdf.Rect(m["rect"])
            return [[(r.left(), r.top()), (r.right(), r.top()), (r.right(), r.bottom()),
                     (r.left(), r.bottom()), (r.left(), r.top())]] + \
                [[pt(q), pt(A.callout_knee(box, q))] for q in m["points"]]
        r = self.to_screen(self._shown_box(m), page).adjusted(-pad, -pad, pad, pad)
        return [[(r.left(), r.top()), (r.right(), r.top()), (r.right(), r.bottom()),
                 (r.left(), r.bottom()), (r.left(), r.top())]]

    def _paint_cad_markups(self, p, models, page):
        """Selected markups in CAD mode (changed by commands, not handles): dashed over white
        with grips on their ends and corners, as selected drawing objects are, so a blue
        markup shows as selected too."""
        # (worked out once for the same markups and zoom: painted again on each pointer move
        # while a click, move, click follows the pointer, 2,000 markups' outlines took 75 ms
        # a paint. The models are kept with it, so their ids stay theirs)
        t = self._screen_transform(page)
        key = (tuple(map(id, models)), t.m11(), t.m12(), t.m21(), t.m22(), t.dx(), t.dy())
        got = getattr(self, "_cad_marks", None)
        if got is None or got[0] != key:
            lines = []
            curved = len(models) <= CURVED_MAX
            for m in models:
                try:
                    lines += self._model_lines(m, page, curved)
                except Exception:
                    continue        # (a markup that can't be outlined: the rest are)
            path = lines_path(lines)
            got = self._cad_marks = (key, list(models), path,
                                     [QPointF(x, y) for x, y in grip_points(lines)],
                                     path.boundingRect().adjusted(-5, -5, 5, 5))
        if p.device() is not self and QRectF(self.rect()).contains(got[4]):
            return              # (drawn on the gray around the page: none of it would show)
        paint_selected_path(p, got[2])
        paint_grips(p, got[3])

    def _paint_selection(self, p, page):
        model = self._selected_here()
        if model is None:
            return
        blue = QColor(0, 120, 215)
        p.setBrush(Qt.NoBrush)
        if self.view.extra:
            # several markups: their outlines follow the pointer while dragging. The outlines
            # are drawn once and slid; copying every markup on each move is what made a group
            # drag slow, and a box around each one looked empty.
            ed = self._edit
            if ed and ed.get("mode") == "group" and ed.get("ghost_path") is not None \
                    and ed.get("delta") is not None:
                origin = pymupdf.Point(0, 0)
                d = self.to_screen_pt(origin + ed["delta"], page) - self.to_screen_pt(origin, page)
                p.save()
                p.translate(d.x(), d.y())
                p.setPen(QPen(blue, 1.75))
                p.drawPath(ed["ghost_path"])
                p.restore()
                return
            group = self._edit["preview"] if self._edit and self._edit.get("preview") else None
            if group is None:
                group = [m for _x, m in self.view.selected_models_to_paint()]
            if self.view.cad_select and not self._edit and len(group) <= 2000:
                self._paint_cad_markups(p, group, page)
                return
            # (shows on any color: white under blue)
            paint_selected_rects(p, [self.to_screen(self._shown_box(m), page).adjusted(
                -3, -3, 3, 3) for m in group])
            return
        shown = self._edit["preview"] if self._edit and self._edit.get("preview") else model
        if self.view.cad_select and self.view.tool == "editobjects" and not self._edit:
            self._paint_cad_markups(p, [shown], page)
            if not self._objects_here():
                # one markup selected: its handles resize it here too (cad_select.press)
                self._paint_handles(p, model)
            return
        # (white under dashed blue, as CAD mode shows a selection: it shows on a blue markup)
        path = QPainterPath()
        for line in self._model_lines(shown, page, pad=3):
            if len(line) > 1:
                path.moveTo(*line[0])
                for xy in line[1:]:
                    path.lineTo(*xy)
        paint_selected_path(p, path)
        if self._edit and self._edit["mode"] == "rot":
            p.setPen(blue)
            at = self._edit.get("pos", QPointF())
            p.drawText(at + QPointF(14, -8), f"{A.angle(shown):.0f}\u00b0")
        if not self._edit:
            self._paint_handles(p, model)

    def _paint_handles(self, p, model):
        """The selected markup's handles (resize, turn, a line's ends and middle)."""
        blue = QColor(0, 120, 215)
        if True:
            p.setPen(QPen(blue, 1))
            p.setBrush(Qt.white)
            for hid, r in self._handles(model).items():
                if hid == "rot":
                    top = QPointF(r.center().x(), r.center().y() + ROT_GAP)
                    p.drawLine(QPointF(r.center().x(), r.bottom()), top)
                    p.drawEllipse(r)
                elif hid == "mid":          # a line's middle grip: a diamond
                    c_ = r.center()
                    d_ = r.width() / 2
                    p.drawPolygon([c_ + QPointF(0, -d_), c_ + QPointF(d_, 0),
                                   c_ + QPointF(0, d_), c_ + QPointF(-d_, 0)])
                else:
                    p.drawRect(r)
            p.setBrush(Qt.NoBrush)

    # ---- Edit objects ---------------------------------------------------
    def _objects_here(self):
        sel = self.view.obj_sel
        return sel[1] if sel is not None and sel[0] == self.index else []

    def _objects_handles(self):
        items = self._objects_here()
        if not items or any(it["kind"] == "text" for it in items):
            return {}                   # text is moved, not resized (Edit text changes it)
        r = self.to_screen(self.view.selected_objects_rect()).adjusted(-2, -2, 2, 2)
        out = box_handles(r)
        # the round handle above them turns them (as a markup's), about their middle
        h = HANDLE + 2
        c = QPointF(r.center().x(), r.top() - ROT_GAP)
        out["rot"] = QRectF(c.x() - h / 2, c.y() - h / 2, h, h)
        return out

    def _objects_turn(self, pos, steps=False):
        """Degrees the selected objects turn while their round handle is dragged to pos
        (clockwise as shown, -180 to 180; Shift: 15 degree steps)."""
        ed = self._obj_edit
        c = QRectF(self.to_screen(self.view.selected_objects_rect())).center()
        a0 = math.atan2(ed["start"].y() - c.y(), ed["start"].x() - c.x())
        a1 = math.atan2(pos.y() - c.y(), pos.x() - c.x())
        deg = math.degrees(a1 - a0)             # (screen y grows downward: clockwise)
        deg = (deg + 180.0) % 360.0 - 180.0
        if steps:
            deg = round(deg / 15.0) * 15.0
        return deg

    def _selected_size(self, items):
        """How many line pieces the selected objects have (worked out once per selection)."""
        key = (id(self.view.obj_sel), len(items))
        if getattr(self, "_size_key", None) != key:
            self._size_key = key
            total = 0
            for it in items:
                total += sum(max(0, len(line) - 1)
                             for line in self.view.object_lines(self.index, it))
                if total > 30000:
                    break
            self._size = total
        return self._size

    def _screen_transform(self, page):
        """Unrotated PDF point -> widget point (to_screen_pt) as a QTransform."""
        z = self.view.zoom
        m = page.rotation_matrix
        o = self.offset()
        return QTransform(m.a * z, m.b * z, m.c * z, m.d * z, m.e * z + o.x(), m.f * z + o.y())

    def _draw_object(self, p, item, page):
        p.drawPath(self._screen_transform(page).map(
            lines_path(self.view.object_lines(self.index, item))))

    def _drawn_split(self):
        """The selected objects: (the others, the Drawing tab's shapes on its layer)."""
        from . import drawing
        names = self.view.drawing_names(self.index)
        items = self._objects_here()
        if not names:
            return items, []
        mine = [it for it in items if drawing.on_layer((it.get("obj") or {}).get("ctx"), names)]
        if not mine:
            return items, []
        ids = {id(it) for it in mine}
        return [it for it in items if id(it) not in ids], mine

    def _selection_parts(self, page):
        """The selected objects' lines on screen, as two paths: the others' and the Drawing
        tab's shapes' (made once per selection, moved onto the screen again only when the
        zoom or the page's turn changes)."""
        sel = self.view.obj_sel
        t = self._screen_transform(page)
        key = (t.m11(), t.m12(), t.m21(), t.m22(), t.dx(), t.dy())
        got = getattr(self, "_sel_path", None)
        if got is None or got[0] is not sel or got[1] != self.index:
            paths = tuple(lines_path(line for it in part
                                     for line in self.view.object_lines(self.index, it))
                          for part in self._drawn_split())
            got = self._sel_path = (sel, self.index, paths, None, None)
        if got[3] != key:
            got = self._sel_path = got[:3] + (key, tuple(t.map(q) for q in got[2]))
        return got[4]

    def _selection_path(self, page):
        """The selected objects' lines on screen, as one path."""
        others, drawn = self._selection_parts(page)
        if drawn.isEmpty():
            return others
        path = QPainterPath(others)
        path.addPath(drawn)
        return path

    def _selection_grips(self, page):
        """The selected objects' grips on the screen, as _selection_path parts them (worked
        out once per selection, put on the screen again only when the zoom or the page's
        turn changes)."""
        sel = self.view.obj_sel
        t = self._screen_transform(page)
        key = (t.m11(), t.m12(), t.m21(), t.m22(), t.dx(), t.dy())
        got = getattr(self, "_sel_grips", None)
        if got is None or got[0] is not sel or got[1] != self.index:
            parts, seen, total = [], set(), 0
            for part in self._drawn_split():
                out = []
                for it in part:
                    if total + len(out) >= GRIPS_MAX:
                        break
                    grip_points(self.view.object_lines(self.index, it), out, seen)
                total += len(out)
                parts.append(out)
            got = self._sel_grips = (sel, self.index, tuple(parts), None, None)
        if got[3] != key:
            got = self._sel_grips = got[:3] + (key, tuple([t.map(QPointF(x, y)) for x, y in part]
                                                         for part in got[2]))
        return got[4]

    def _paint_objects(self, p, page):
        blue = QColor(0, 120, 215)
        p.setBrush(Qt.NoBrush)
        items = self._objects_here()
        chosen = {it["n"] for it in items}
        hover = self._obj_hover
        if hover is not None and hover["n"] not in chosen:
            from . import drawing
            drawn = drawing.on_layer((hover.get("obj") or {}).get("ctx"),
                                     self.view.drawing_names(self.index))
            color = QColor(DRAWING_SELECTED if drawn else blue)
            color.setAlpha(200)
            p.setPen(QPen(color, 2, Qt.DashLine))
            self._draw_object(p, hover, page)
        ed = self._obj_edit
        if ed is not None and ed["mode"] == "box" and ed.get("now") is not None:
            p.setPen(QPen(blue, 1, Qt.DashLine))
            p.setBrush(QColor(0, 120, 215, 30))
            p.drawRect(QRectF(ed["start"], ed["now"]).normalized())
            p.setBrush(Qt.NoBrush)
        if not items:
            return
        p.setPen(QPen(QColor(0, 120, 215, 220), 2))
        dragging = ed is not None and ed.get("preview") is not None
        if dragging:
            # one picture of the shapes, drawn when the drag starts, then only slid.
            # redrawing every line on each mouse move is what made a group drag slow,
            # and the old preview was an empty box, so the shapes looked like they vanished.
            self._paint_object_ghost(p, ed, page)
        else:
            if len(items) <= 3000 and self._selected_size(items) <= 30000:
                # (dashed over white, and grips on its ends and corners: a selection shows
                # on a blue drawing too, and doesn't look like the box's preview glow)
                others, drawn = self._selection_parts(page)
                grips, drawn_grips = self._selection_grips(page)
                paint_selected_path(p, others)
                paint_grips(p, grips)
                if not drawn.isEmpty():
                    paint_selected_path(p, drawn, DRAWING_SELECTED)
                    paint_grips(p, drawn_grips, DRAWING_SELECTED)
            elif len(items) <= 3000:            # (a huge drawing: each one's box)
                for it in items:
                    p.drawRect(self.to_screen(it["rect"], page))
            if not (len(items) == 1 and items[0]["kind"] in ("group", "picture") and
                    _boxed(items[0]["quad"])):
                # (one group or picture not turned: its outline is its box, and a second box
                # just outside it looked like two things selected; the owner, 23 Nov)
                p.setPen(QPen(blue, 1, Qt.DashLine))
                p.drawRect(self.to_screen(self.view.selected_objects_rect(), page).adjusted(
                    -2, -2, 2, 2))
            if ed is None:
                p.setPen(QPen(blue, 1))
                p.setBrush(Qt.white)
                for hid, r in self._objects_handles().items():
                    if hid == "rot":
                        top = QPointF(r.center().x(), r.bottom())
                        p.drawLine(top, top + QPointF(0, ROT_GAP - r.height() / 2 - 2))
                        p.drawEllipse(r)
                    else:
                        p.drawRect(r)
                p.setBrush(Qt.NoBrush)

    def _objects_press(self, e, pos, pdf):
        if self._objects_here() and not ctrl_held(e):
            for hid, r in self._objects_handles().items():
                if r.adjusted(-3, -3, 3, 3).contains(pos):
                    self._obj_edit = {"mode": hid, "start": pos, "preview": None}
                    return
        if not self.view.read_only and self.view.widget_at(self.index, pdf) is not None:
            # a form field (a signature field...): selected, so Delete takes it away; with
            # Ctrl, one more field selected (or one out), to line them up with Align. It's
            # drawn over the page, so it comes before the page's text and shapes under it
            # (a checkbox placed on a line of a Word form took the line)
            if not ctrl_held(e):
                self.view.clear_object_selection()
            self.view.select_field_at(self.index, pdf, add=ctrl_held(e))
            return
        item = self.view.object_at(self.index, pdf)
        if ctrl_held(e):
            self.view.hold_others(self.index)   # (what's selected on other pages stays)
        if item is None:
            self.view.hint_other_tool(self.index, pdf, "editobjects")
            # drag a box from empty space: select everything inside it
            if not ctrl_held(e):
                self.view.clear_object_selection()
            self._obj_edit = {"mode": "box", "start": pos, "now": None, "preview": None,
                              "add": ctrl_held(e)}
            return
        if ctrl_held(e):
            self.view.select_objects(self.index, [item], add=True)
            return
        if item["n"] not in {it["n"] for it in self._objects_here()}:
            self.view.drop_held()       # (a plain click: one page's selection again)
            self.view.select_objects(self.index, [item])
        self._obj_edit = {"mode": "move", "start": pos, "preview": None}
        self.update()

    def _paint_held(self, p, page):
        """What's held selected on this page while the selection goes on on another (a
        selection across pages: DocumentView.hold_others): outlined."""
        h = self.view.__dict__.get("_held", {}).get(self.index)
        if not h:
            return
        p.save()
        p.setPen(QPen(QColor(0, 120, 215), 1.5, Qt.DashLine))
        p.setBrush(QColor(0, 120, 215, 30))
        for r in h["boxes"]:
            p.drawRect(self.to_screen(r, page).adjusted(-2, -2, 2, 2))
        p.restore()

    def _paint_more_fields(self, p, page):
        """The other form fields selected (a box or Ctrl+click took several): outlined."""
        v = self.view
        more = [x for i, x in v.cad_fields if i == self.index and (i, x) != v.selection]
        if not more:
            return
        p.save()
        p.setPen(QPen(QColor(0, 120, 215), 1.5, Qt.DashLine))
        p.setBrush(Qt.NoBrush)
        for x in more:
            try:
                r = page.load_widget(x).rect
            except Exception:
                continue        # (gone since: an undo, or a delete)
            if r is not None:
                p.drawRect(self.to_screen(r, page).adjusted(-2, -2, 2, 2))
        p.restore()

    def _edit_text_press(self, e, pos, pdf):
        """Edit text works as text boxes do in PowerPoint (the owner, 1 Dec 2026): a click
        selects the text under it as one piece (its paragraph, or all Add text wrote in one
        go), a press and drag moves it, and Copy, Cut, Paste, Duplicate and Delete work on it
        as with Edit objects; a double-click types in it (mouseDoubleClickEvent). A press off
        text clears the selection and drags a box selecting the text inside it; a click there
        (no drag) types new text at that spot, as Add text did (the owner, 8 Dec 2026: "it's a
        pain going back and forth between add text and edit text"), unless it only clears a
        selection."""
        v = self.view
        had = bool(v.obj_sel) or v._inline is not None
        item = v.object_at(self.index, pdf)
        if item is not None and item["kind"] != "text":
            item = None         # (a picture, a shape, or a group holding the text: not here)
        if ctrl_held(e):
            v.hold_others(self.index)       # (what's selected on other pages stays)
        else:
            v.drop_held()
        if item is None:
            if not ctrl_held(e):
                v.clear_object_selection()
            self._obj_edit = {"mode": "box", "start": pos, "now": None, "preview": None,
                              "add": ctrl_held(e), "had": had}
            self.update()
            return
        if ctrl_held(e):
            v.select_objects(self.index, [item], add=True)
            return
        if item["n"] not in {it["n"] for it in self._objects_here()}:
            v.select_objects(self.index, [item])
        self._obj_edit = {"mode": "move", "start": pos, "preview": None}
        self.update()

    def _objects_preview(self, pos, free=False, snap=False):
        """The selection's new box on screen while dragging (a move snapped: _snap_box, to
        markups and to the page's drawing but its points where the dragged objects were:
        those are the dragged objects' own; the owner, 11 Nov: snapping "doesn't seem to be
        working anymore" when moving the page's own objects)."""
        ed = self._obj_edit
        r = QRectF(self.to_screen(self.view.selected_objects_rect()))
        d = pos - ed["start"]
        mode = ed["mode"]
        if mode == "move":
            if snap:
                own = self.view.selected_objects_rect() + (-0.5, -0.5, 0.5, 0.5)
                d = self._snap_box(r, d, skip=own)
            return r.translated(d)
        left, top, right, bottom = r.left(), r.top(), r.right(), r.bottom()
        if "l" in mode:
            left += d.x()
        if "r" in mode:
            right += d.x()
        if "t" in mode:
            top += d.y()
        if "b" in mode:
            bottom += d.y()
        new = QRectF(QPointF(left, top), QPointF(right, bottom)).normalized()
        if len(mode) == 2 and not free and r.width() > 0 and r.height() > 0:
            # corner: keep the proportions (Shift = free)
            s_ = max(new.width() / r.width(), new.height() / r.height())
            w, h = r.width() * s_, r.height() * s_
            ax = r.right() if "l" in mode else r.left()
            ay = r.bottom() if "t" in mode else r.top()
            new = QRectF(ax - w if "l" in mode else ax, ay - h if "t" in mode else ay, w, h)
        return new

    def _build_object_ghost(self):
        """Rasterize the selected shapes once, in screen space, so dragging only moves a picture."""
        ed = self._obj_edit
        if ed is None or "ghost_pm" in ed:
            return
        items = self._objects_here()
        page = self.view.doc[self.index]
        bounds = QRectF(self.to_screen(self.view.selected_objects_rect(), page))
        ed["bounds_rect"] = bounds
        if bounds.width() < 1 or bounds.height() < 1 or not items:
            ed["ghost_pm"] = None
            ed["ghost_rect"] = bounds
            return
        pad = 6.0
        src = bounds.adjusted(-pad, -pad, pad, pad)
        max_px = 1_500_000
        w, h = max(1.0, src.width()), max(1.0, src.height())
        scale = (max_px / (w * h)) ** 0.5 if w * h > max_px else 1.0
        img = QImage(max(1, int(w * scale)), max(1, int(h * scale)),
                     QImage.Format_ARGB32_Premultiplied)
        img.fill(Qt.transparent)
        gp = QPainter(img)
        gp.setRenderHint(QPainter.Antialiasing, True)
        gp.scale(scale, scale)
        gp.translate(-src.left(), -src.top())
        gp.setPen(QPen(QColor(0, 90, 200), 1.75))
        gp.setBrush(Qt.NoBrush)
        gp.drawPath(self._selection_path(page))
        gp.end()
        ed["ghost_pm"] = QPixmap.fromImage(img)
        ed["ghost_rect"] = src
        if ed.get("mode") == "move":
            self._lift_text(ed, items, src)

    LIFT_MAX_LINES = 400        # (more selected text than this: only its outline moves)

    def _lift_text(self, ed, items, src):
        """Selected text being dragged: the text itself is the picture that moves, and its
        old spot shows the page without it, so it doesn't look copied until it's dropped
        (the owner, 1 Dec 2026)."""
        lines = [ln for it in items if it["kind"] == "text" for _r, ln in it["lines"]]
        got = self.text_pictures(lines, src)
        if got is not None:
            ed["lift"] = got

    def text_pictures(self, lines, src=None):
        """(the text's pixels, its spot's pixels without it, where both go on the widget) for
        these lines of the page's text as shown now: pictures of the text's own pixels only,
        transparent elsewhere, so what lies under or around it (lines, markups) stays as it
        is. src: the area of the widget to look in (around the lines when None). None when
        it can't be done (too much text, a page this can't copy or render)."""
        if not lines or len(lines) > self.LIFT_MAX_LINES:
            return None
        if self.view._render_cost(self.index) >= HEAVY_S:
            # (a heavy sheet: taking the text off a copy and drawing it twice would hold up
            # the drag or the box for a noticeable time; shown as before)
            return None
        if src is None:
            box = pymupdf.Rect()
            for ln in lines:
                box |= pymupdf.Rect(ln["bbox"])
            src = self.to_screen(box).adjusted(-4, -4, 4, 4)
        import numpy as np
        from . import text_edit
        v = self.view
        o = self.offset()
        z = v.zoom
        dpr = self.devicePixelRatioF()
        # the spot in the page's displayed coordinates (as rendered, its turn included)
        clip = pymupdf.Rect((src.left() - o.x()) / z, (src.top() - o.y()) / z,
                            (src.right() - o.x()) / z, (src.bottom() - o.y()) / z)
        m = pymupdf.Matrix(z * dpr, z * dpr)
        try:
            # (a copy of the page with the text taken out, as Delete takes it out)
            tmp = pymupdf.open()
            tmp.insert_pdf(v.doc, from_page=self.index, to_page=self.index)
            gone = tmp[0]
            for ln in lines:
                for r in text_edit.removal_bands(ln):
                    gone.add_redact_annot(r, fill=False)
            gone.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_NONE,
                                  graphics=pymupdf.PDF_REDACT_LINE_ART_NONE,
                                  text=pymupdf.PDF_REDACT_TEXT_REMOVE)
            pm = v.doc[self.index].get_pixmap(matrix=m, clip=clip, annots=False)
            pm_gone = gone.get_pixmap(matrix=m, clip=clip, annots=False)
            tmp.close()
        except Exception:
            return None     # (a page this can't copy or render: shown as before)
        if (pm.width, pm.height) != (pm_gone.width, pm_gone.height) or pm.n != 3:
            return None
        h, w = pm.height, pm.width
        if v.night_mode:
            a = _night_array(pm.samples_mv, w, h, pm.stride)
            b = _night_array(pm_gone.samples_mv, w, h, pm_gone.stride)
        else:
            a = np.frombuffer(pm.samples_mv, np.uint8)[: h * pm.stride].reshape(
                h, pm.stride)[:, : w * 3].reshape(h, w, 3)
            b = np.frombuffer(pm_gone.samples_mv, np.uint8)[: h * pm_gone.stride].reshape(
                h, pm_gone.stride)[:, : w * 3].reshape(h, w, 3)
        ink = np.any(a != b, axis=2)
        if not ink.any():
            return None

        def picture(rgb):
            # the text's pixels, transparent elsewhere (32-bit ARGB, as Qt keeps it)
            out = np.zeros((h, w, 4), np.uint8)
            out[..., 0] = rgb[..., 2]
            out[..., 1] = rgb[..., 1]
            out[..., 2] = rgb[..., 0]
            out[..., 3] = np.where(ink, 255, 0)
            img = QImage(out.data, w, h, w * 4, QImage.Format_ARGB32).copy()
            pix = QPixmap.fromImage(img)
            pix.setDevicePixelRatio(dpr)
            return pix
        # where the pixmaps sit on the widget (whole device pixels of the clip)
        at = QRectF(o.x() + pm.x / dpr, o.y() + pm.y / dpr, w / dpr, h / dpr)
        return picture(a), picture(b), at

    def _paint_object_ghost(self, p, ed, page):
        if "ghost_pm" not in ed:
            self._build_object_ghost()
        pm = ed.get("ghost_pm")
        preview = ed.get("preview")
        if ed["mode"] == "rot" and preview is not None:
            # (the shapes' picture turned about their middle, and the angle beside it)
            bounds, src = ed.get("bounds_rect"), ed.get("ghost_rect")
            c = preview.center()
            p.save()
            p.translate(c)
            p.rotate(ed.get("turn", 0.0))
            p.translate(-c)
            if pm is not None and not pm.isNull() and src is not None:
                p.drawPixmap(src, pm, QRectF(0, 0, pm.width(), pm.height()))
            p.setPen(QPen(QColor(0, 120, 215), 1, Qt.DashLine))
            p.setBrush(Qt.NoBrush)
            p.drawRect(bounds if bounds is not None else preview)
            p.restore()
            return
        bounds = ed.get("bounds_rect")
        src = ed.get("ghost_rect")
        lift = ed.get("lift")
        if lift is not None and preview is not None and bounds is not None:
            text, spot, at = lift
            p.drawPixmap(at.topLeft(), spot)        # (its old spot, without it)
            p.drawPixmap(at.topLeft() + (preview.topLeft() - bounds.topLeft()), text)
        if (pm is not None and not pm.isNull() and bounds is not None and src is not None
                and bounds.width() > 0 and bounds.height() > 0
                and preview is not None and preview.width() > 0 and preview.height() > 0):
            sx = preview.width() / bounds.width()
            sy = preview.height() / bounds.height()
            dest = QRectF(preview.left() - (bounds.left() - src.left()) * sx,
                          preview.top() - (bounds.top() - src.top()) * sy,
                          preview.width() + (src.width() - bounds.width()) * sx,
                          preview.height() + (src.height() - bounds.height()) * sy)
            p.drawPixmap(dest, pm, QRectF(0, 0, pm.width(), pm.height()))
        if preview is not None:
            p.setPen(QPen(QColor(0, 120, 215), 1, Qt.DashLine))
            p.setBrush(Qt.NoBrush)
            p.drawRect(preview)

    def _markup_outline(self, path, model, page):
        """Add one markup's outline to path, in this widget's coordinates."""
        if A.turned(model):
            pts = [self.to_screen_pt(q, page) for q in A.outline(model, 24)]
        elif model["kind"] in ("line", "arrow", "m_length", "m_radius") and model.get("points"):
            pts = [self.to_screen_pt(q, page) for q in A.path_points(model)]
        elif model["kind"] in A.VERTEXED and model.get("points"):
            pts = [self.to_screen_pt(q, page) for q in A.path_points(model)]
            if model["kind"] in ("polygon",) + A.CLOSED_MEASURES and pts:
                pts = pts + [pts[0]]
        elif model["kind"] == "ink":
            for stroke in model.get("strokes") or []:
                pts = [self.to_screen_pt(q, page) for q in stroke]
                if len(pts) >= 2:
                    path.moveTo(pts[0])
                    for q in pts[1:]:
                        path.lineTo(q)
            return
        elif model["kind"] == "ellipse":
            path.addEllipse(self.to_screen(A.bounds(model), page))
            return
        else:
            path.addRect(self.to_screen(A.bounds(model), page).adjusted(-3, -3, 3, 3))
            return
        if len(pts) >= 2:
            path.moveTo(pts[0])
            for q in pts[1:]:
                path.lineTo(q)

    def _build_markup_ghost(self):
        ed = self._edit
        if ed is None or "ghost_path" in ed:
            return
        path = QPainterPath()
        page = self.view.doc[self.index]
        for _x, model in ed.get("group") or []:
            self._markup_outline(path, model, page)
        ed["ghost_path"] = path

    # ---- a selection dragged onto another page --------------------------------------------
    def _drop_target(self, e, start):
        """(page index, how far the drag moved, as the pages are shown) when the pointer is
        over another page than this one, else None."""
        g = e.globalPosition().toPoint()
        for pw in self.view.pages:
            if pw is self or not pw.isVisible():
                continue
            local = pw.mapFromGlobal(g)
            if pw.rect().contains(local):
                z = self.view.zoom
                a, b = pw.offset(), self.offset()       # (each page's own working space)
                return pw.index, pymupdf.Point((local.x() - a.x() - start.x() + b.x()) / z,
                                               (local.y() - a.y() - start.y() + b.y()) / z), pw
        return None

    def _show_drop(self, e, start, box):
        """While dragging: the selection's box (box, on this page's screen) where it would land
        on another page under the pointer."""
        v = self.view
        old = getattr(v, "_drop_ghost", None)
        got = self._drop_target(e, start) if box is not None else None
        v._drop_ghost = None
        if got is not None:
            index, d, pw = got
            z = v.zoom
            v._drop_ghost = (index, QRectF(box).translated(d.x * z, d.y * z))
            pw.update()
        if old is not None and 0 <= old[0] < len(v.pages):
            v.pages[old[0]].update()

    def _end_drop(self):
        v = self.view
        old = getattr(v, "_drop_ghost", None)
        v._drop_ghost = None
        if old is not None and 0 <= old[0] < len(v.pages):
            v.pages[old[0]].update()

    def _markups_box(self):
        """The selected markups' box on this page's screen, or None."""
        v = self.view
        if v.selection is None or v.selection[0] != self.index:
            return None
        box = None
        for _x, m in v.selected_models():
            r = A.bounds(m)
            box = r if box is None else box | r
        return self.to_screen(box) if box is not None else None

    def _dropped_elsewhere(self, e, start):
        """A drag of the selection ended over another page: it moves there (one undo step).
        True when it did."""
        self._end_drop()
        got = self._drop_target(e, start) if e is not None else None
        if got is None:
            return False
        index, d, _pw = got
        return bool(self.view.transfer_selection(index, d))

    def _objects_release(self, e, pos):
        ed, self._obj_edit = self._obj_edit, None
        self._snap_mark = None
        self._snap_guides = []
        self.update()
        if ed["mode"] == "box":
            if ed.get("now") is None:
                if self.view.tool == "edittext" and not ed.get("add") and not ed.get("had"):
                    self.view.add_text_at(self.index, self.to_pdf(ed["start"]))
                return
            q = QRectF(ed["start"], pos).normalized()
            box = pymupdf.Rect(self.to_pdf(q.topLeft()), self.to_pdf(q.bottomRight())).normalize()
            found = self.view.objects_in(self.index, box)
            if self.view.tool == "edittext":
                found = [it for it in found if it["kind"] == "text"]    # (Edit text: text)
            self.view.select_objects(self.index, found, add=ed.get("add", False))
            if self.view.tool == "editobjects":
                # (and the form fields inside it: Delete takes them away too)
                self.view.take_fields(self.index, [w.xref for w in self.view.doc[self.index]
                                                   .widgets() if box.contains(w.rect)],
                                      add=ed.get("add", False))
            return
        if ed["mode"] == "move" and ed["preview"] is not None and \
                self._dropped_elsewhere(e, ed["start"]):
            return
        if ed["mode"] == "rot":
            if ed["preview"] is not None and self._objects_here() and abs(ed.get("turn", 0)) > 1e-6:
                self.view.rotate_objects(ed["turn"])
            return
        if ed["preview"] is not None and self._objects_here():
            q = ed["preview"]
            new = pymupdf.Rect(self.to_pdf(q.topLeft()), self.to_pdf(q.bottomRight())).normalize()
            self.view.move_objects(new)

    def _paint_link_borders(self, p):
        """Links with a visible border (/BS or /Border): MuPDF doesn't draw these, other
        PDF readers do, so draw them like Acrobat."""
        z = self.view.zoom
        for r, ln in self.view.links(self.index):
            b = ln.get("kz_border")
            if not b:
                continue
            width, rgb, style = b
            pen = QPen(QColor.fromRgbF(*rgb), max(1.0, width * z),
                       Qt.DashLine if style == "D" else Qt.SolidLine)
            p.setPen(pen)
            p.setBrush(Qt.NoBrush)
            box = self.shown_rect(r)
            if style == "U":
                p.drawLine(box.bottomLeft(), box.bottomRight())
            else:
                p.drawRect(box)

    def _nav_actions(self, menu):
        """Back and Forward first in the page's right-click menu (grayed when there's nowhere
        to go)."""
        win = self.window()
        if hasattr(win, "a_back"):
            menu.addAction(win.a_back)
            menu.addAction(win.a_forward)
            menu.addSeparator()

    def _objects_menu(self, e, pdf):
        """The Edit objects menu; False (no menu) when there's no object there."""
        from PySide6.QtWidgets import QMenu
        item = self.view.object_at(self.index, pdf)
        if item is not None and item["n"] not in {it["n"] for it in self._objects_here()}:
            self.view.select_objects(self.index, [item])
        items = self._objects_here()
        if not items:
            return False
        one_pic = len(items) == 1 and items[0]["kind"] == "picture"
        has_text = any(it["kind"] == "text" for it in items)
        menu = QMenu(self)
        menu.setToolTipsVisible(True)       # (Group grayed says why)
        self._nav_actions(menu)
        if self.view.tool == "edittext":
            def edit():
                self.view.clear_object_selection()
                self.view.edit_text_at(self.index, pdf)
            menu.addAction(tr("Edit text"), edit)           # (as a double-click does)
            menu.addSeparator()
        a = menu.addAction(tr("Copy picture"), self.view.copy_picture)
        a.setEnabled(one_pic)
        a = menu.addAction(tr("Save picture as..."), self.view.save_picture)
        a.setEnabled(one_pic and bool(items[0]["xref"]))
        menu.addSeparator()
        # what's selected, as the page's own content (Ctrl+V pastes it into a page, here or
        # in another document)
        win = self.window()
        for what, label, keys, on in (("cut", tr("Cut"), "Ctrl+X", True),
                                      ("copy", tr("Copy"), "Ctrl+C", True),
                                      ("paste", tr("Paste"), "Ctrl+V", True),
                                      ("dup", tr("Duplicate"), "Ctrl+D", True)):
            a = menu.addAction(f"{label}\t{keys}")
            a.triggered.connect(lambda _=False, w=what: win._clipboard(w))
            a.setEnabled(on)
        menu.addSeparator()
        why = self.view.group_problem()
        a = menu.addAction(tr("Group"), self.view.group_selection)
        a.setEnabled(why is None)
        if why:
            a.setToolTip(why)
        a = menu.addAction(tr("Ungroup"), self.view.ungroup_objects)
        a.setEnabled(any(it["kind"] == "group" for it in items))
        menu.addSeparator()
        can = self.view.object_colors()
        for what, label in (("stroke", tr("Line color...")), ("fill", tr("Fill color...")),
                            ("text", tr("Text color..."))):
            a = menu.addAction(label, lambda w=what: self.view.pick_object_color(w))
            a.setEnabled(what in can)
        menu.addSeparator()
        for deg, label in ((90, tr("Rotate clockwise")), (-90, tr("Rotate counterclockwise"))):
            a = menu.addAction(label, lambda d=deg: self.view.rotate_objects(d))
            a.setEnabled(not has_text)
        a = menu.addAction(tr("Rotate by an angle..."), self.view.rotate_objects_by)
        a.setEnabled(not has_text)
        menu.addSeparator()
        for how, label, keys in (("front", tr("Bring to front"), "Ctrl+Shift+]"),
                                 ("forward", tr("Bring forward"), "Ctrl+]"),
                                 ("backward", tr("Send backward"), "Ctrl+["),
                                 ("back", tr("Send to back"), "Ctrl+Shift+[")):
            a = menu.addAction(f"{label}\t{keys}", lambda h=how: self.view.arrange_objects(h))
            a.setEnabled(not has_text)
        self._link_actions(menu, pdf, True)
        menu.addSeparator()
        menu.addAction(tr("Delete") + "\tDel", self.view.delete_everything_selected)
        menu.exec(e.globalPosition().toPoint())
        return True

    def _sig_box(self):
        """While dragging to size a signature / initials: its box in displayed page
        coordinates (width from the drag, height from the picture's proportions), or None
        for a plain click."""
        a, b = self._sig_drag, self._sig_now
        if a is None or b is None or abs(b.x() - a.x()) < 6:
            return None
        pm = self.view.sig_pixmap(self.view.tool)
        aspect = pm.height() / pm.width() if pm is not None and pm.width() else 0.35
        z = self.view.zoom
        o = self.offset()
        a, b = a - o, b - o                     # (page pixels: without the working space)
        x0, x1 = sorted((a.x() / z, b.x() / z))
        w = x1 - x0
        h = w * aspect
        y0 = a.y() / z if b.y() >= a.y() else a.y() / z - h
        return pymupdf.Rect(x0, y0, x1, y0 + h)

    def _link_actions(self, menu, pdf, selected):
        """Add link... for what's selected; Edit link... / Remove link for a link here."""
        v = self.view
        here = v.link_at(self.index, pdf)
        if not selected and here is None:
            return
        menu.addSeparator()
        if selected:
            menu.addAction(tr("Add link..."), v.add_link_to_selection)
        if here is not None:
            menu.addAction(tr("Edit link..."), lambda: v.edit_link(self.index, here))
            menu.addAction(tr("Remove link"), lambda: v.remove_link_at(self.index, pdf))

    def _field_menu(self, e, pdf):
        """Right-click on a form field: its properties, the tab order and Delete field.
        False (no menu) when there's no field there."""
        from PySide6.QtWidgets import QMenu
        v = self.view
        xref = v.widget_at(self.index, pdf)
        if xref is None:
            return False
        if v.tool in FORM_TOOLS:
            v.select_field_at(self.index, pdf)
        else:
            v._set_field_focus(self.index, xref)
        win = self.window()
        menu = QMenu(self)
        menu.addAction(tr("Field properties..."),
                       lambda: v.edit_field_properties(self.index, xref))
        if hasattr(win, "set_tab_order"):
            menu.addAction(tr("Set tab order..."), win.set_tab_order)
        # (with any tool: a signature field can't be selected with Select, and it had no
        # other way to go; the owner, 1 Dec 2026)
        menu.addSeparator()
        menu.addAction(tr("Delete field"), lambda: v.delete_field(self.index, xref))
        menu.exec(e.globalPosition().toPoint())
        return True

    def _content_menu(self, e, pdf):
        """Right-click on the page: copy / cut / paste / delete, and for selected text the
        text markups. A right-click on a markup that isn't selected selects it first; one
        on selected text keeps the selection."""
        from PySide6.QtWidgets import QMenu
        v = self.view
        win = self.window()
        if v.tool == "hand":
            # (view only: where to go, copying what's selected already, and the tool that
            # selects; nothing under the pointer is selected or edited)
            menu = QMenu(self)
            self._nav_actions(menu)
            if v.text_sel is not None and hasattr(win, "_clipboard"):
                menu.addAction("%s\tCtrl+C" % tr("Copy"), lambda: win._clipboard("copy"))
            if hasattr(win, "tool_actions") and "select" in win.tool_actions:
                menu.addAction(win.tool_actions["select"])
            menu.exec(e.globalPosition().toPoint())
            return
        if not v.read_only and self._field_menu(e, pdf):
            return
        on_text = any(pymupdf.Rect(w[:4]).contains(pdf) for w in self._selected_words())
        if not on_text:
            xref = v.annot_at(self.index, pdf)
            if xref is not None and xref not in (v.selected_xrefs() if v.selection and
                                                 v.selection[0] == self.index else []):
                v.clear_text_selection()
                v.select_xref(self.index, xref)
        has_text = v.text_sel is not None
        has_markups = v.selection is not None
        menu = QMenu(self)
        self._nav_actions(menu)
        if v.tool in FORM_TOOLS and hasattr(win, "detect_form_fields"):
            # (designing a form: the commands that make or order its fields)
            menu.addAction(tr("Detect form fields..."), win.detect_form_fields)
            menu.addAction(tr("Set tab order..."), win.set_tab_order)
            menu.addSeparator()
        if v.tool == "edittext" and v.text_line_rect(self.index, pdf) is not None:
            # the text written into the page under the pointer (its whole paragraph)
            menu.addAction(tr("Delete text"), lambda: v.delete_text_at(self.index, pdf))
            menu.addSeparator()
        # menu-only actions (the Edit menu's own ones keep their enabled state)
        for what, label, keys in (("cut", tr("Cut"), "Ctrl+X"), ("copy", tr("Copy"), "Ctrl+C"),
                                  ("paste", tr("Paste"), "Ctrl+V")):
            act = menu.addAction(f"{label}\t{keys}")
            act.triggered.connect(lambda _=False, w=what: win._clipboard(w))
            if what != "paste":
                act.setEnabled(has_text or has_markups)
        if has_markups:
            if not v.extra and v.selected_model is not None and \
                    A.text_editable(v.selected_model):
                sel = v.selection
                menu.addAction(tr("Edit text..."), lambda: v.edit_annot_text(*sel))
            if v.selected_model is not None and v.selected_model["kind"] != "field":
                # (review: replies and status, the standard PDF way: review.py)
                from . import review_ui
                review_ui.add_review_actions(menu, v, v.selection[0], v.selected_xrefs())
            if v.default_tool_of_selected() is not None:
                # its style for the next markups made with its tool (Bluebeam's name for it)
                menu.addAction(tr("Set as Default"), v.set_selected_as_default)
            if v.selected_callout() is not None:
                # (more leaders, as Bluebeam's Add Leader: this one points where it was
                # right-clicked)
                menu.addAction(tr("Add leader"), lambda: v.add_callout_leader(pdf))
                if len(v.selected_model["points"]) > 1:
                    menu.addAction(tr("Remove leader"), lambda: v.remove_callout_leader(pdf))
            if v.convertible_selection() and hasattr(win, "a_to_drawing"):
                # (drawing.py: shapes and lines drawn into the page, on its drawing layer)
                menu.addAction(win.a_to_drawing)
            if v.can_fit_to_text():
                # (issue #90) the box around its text, and as tall as it from then on; or
                # the text as large as fits in the box
                menu.addAction(tr("Fit box to text"), v.fit_selected_to_text)
                menu.addAction(tr("Fit text to box"), v.fit_selected_text_to_box)
            if not v.read_only and any(m["kind"] == "m_count" for _x, m in v.selected_models()):
                # (issue #107) its group numbered 1, 2, 3... again, with no gaps
                menu.addAction(tr("Renumber group"), v.renumber_selected_counts)
            if win is not None and hasattr(win, "a_group"):
                menu.addSeparator()
                for act in (win.a_group, win.a_ungroup, win.a_flip_h, win.a_flip_v):
                    if act.isEnabled():
                        menu.addAction(act)
            if v.selected_space() is not None and not v.read_only:
                menu.addAction(tr("Rename space..."), v.rename_space)      # (spaces.py)
            cuts = [(x, m) for x, m in v.selected_models()
                    if m["kind"] in A.CUT_KINDS] if not v.read_only else []
            if len(cuts) == 1 and not v.extra:
                # (an Area's or Volume's openings: measure.cut_area)
                x, m = cuts[0]
                menu.addAction(tr("Add cut-out"), lambda: win.set_tool("m_cutout")
                               if win is not None else None)
                k = v.cutout_at(self.index, x, pdf) if m.get("holes") else None
                # (x and k bound now: the Layer menu below uses x for its own)
                if k is not None:
                    menu.addAction(tr("Remove this cut-out"),
                                   lambda x=x, k=k: v.remove_cutouts(self.index, x, k))
                if m.get("holes"):
                    menu.addAction(tr("Remove all cut-outs"),
                                   lambda x=x: v.remove_cutouts(self.index, x))
            polys = [(x, m) for x, m in v.selected_models()
                     if m["kind"] == "m_poly"] if not v.read_only else []
            if len(polys) == 1 and not v.extra:
                # (a drop or rise at the point clicked near: measure.drops_m)
                x, m = polys[0]
                k = v.poly_point_at(self.index, x, pdf)
                if k is not None:
                    from . import measure
                    have = dict(measure.drops_m(m["props"], len(m["points"])))
                    unit = measure.get_scale(v.doc[self.index])[1]

                    def ask(k=k, x=x, have=have, unit=unit):
                        metres = v.ask_drop(measure.fmt_length(have[k], unit)
                                            if k in have else "")
                        if metres:
                            v.set_drop(self.index, x, k, metres)
                    menu.addAction(tr("Change this drop...") if k in have else
                                   tr("Add drop or rise..."), ask)
                    if k in have:
                        menu.addAction(tr("Remove this drop"),
                                       lambda x=x, k=k: v.set_drop(self.index, x, k, None))
            if win is not None and hasattr(win, "new_markup_layer") and not v.read_only:
                # (1.12) the layer the selected markups are on: none, one of the document's,
                # or a new one
                from . import markup_layers
                lm = menu.addMenu(tr("Layer"))
                now = v.selection_layer()
                for x, name in [(None, tr("No layer"))] + [
                        (x, name) for x, name, _on in markup_layers.layers(v.doc)]:
                    act = lm.addAction(name, lambda x=x: v.move_selection_to_layer(x))
                    act.setCheckable(True)
                    act.setChecked(x == now)
                lm.addSeparator()
                lm.addAction(tr("New layer..."), lambda: win.new_markup_layer(True))
            # (all that's selected: in CAD mode, the drawing's objects selected with them too)
            menu.addAction(tr("Delete"), v.delete_everything_selected)
        elif on_text:
            # right-click on selected text that is also highlighted: offer to remove the markup
            xref = v.annot_at(self.index, pdf)
            if xref is not None:
                def remove(x=xref):
                    v.clear_text_selection()
                    v.select_xref(self.index, x)
                    v.delete_selected()
                menu.addAction(tr("Delete {what}").format(
                    what=v.annot_label(self.index, pdf).lower()), remove)
        if has_text:
            menu.addSeparator()
            # (verbs, as Strike out: the tools' own names are nouns in Spanish)
            for tool, label in (("highlight", tr("Highlight", ctx="verb")),
                                ("underline", tr("Underline", ctx="verb")),
                                ("strikeout", tr("Strike out")),
                                ("comment", tr("Comment on text...")),
                                ("redact", tr("Mark for redaction"))):
                menu.addAction(label, lambda t=tool: v.markup_text_selection(t))
        self._link_actions(menu, pdf, has_text or has_markups)
        menu.addSeparator()
        act = menu.addAction(tr("Select all text") + "\tCtrl+A")
        act.triggered.connect(lambda: win._clipboard("all"))
        menu.exec(e.globalPosition().toPoint())

    def _objects_hover(self, pos):
        if self._objects_here():
            for hid, r in self._objects_handles().items():
                if r.adjusted(-3, -3, 3, 3).contains(pos):
                    self.setCursor(handle_cursor(hid))
                    return
        if self.view.cad_select:
            # (CAD mode: what a click takes, markups too, gets the pick box cursor and fades:
            # cad_select.rollover; what's selected, the four-way arrow)
            cad_select.apply_cursor(self)
            item = None
        else:
            item = self.view.object_at(self.index, self.to_pdf(pos))
            if item is not None:
                self.setCursor(Qt.SizeAllCursor)
            else:
                self.unsetCursor()
        key = item["n"] if item is not None else None
        if key != (self._obj_hover["n"] if self._obj_hover is not None else None):
            self._obj_hover = item
            self.update()

    # ---- snapping -------------------------------------------------------
    def _snapping(self, e=None):
        v = self.view
        if not (v.snap_grid or v.snap_objects or v.snap_page):
            return False
        return e is None or not e.modifiers() & Qt.AltModifier      # Alt = don't snap

    def _command_point(self, cmd, e, pos):
        """The PDF point a CAD command takes from the pointer at pos: snapped (unless Alt), and
        with Shift or Ctrl held kept straight across or straight up and down, as the page is
        shown, from the command's point before (AutoCAD's Ortho: a mirror line at 0 or 90
        degrees, a move along one direction). The snapped point's other coordinate stays,
        so a point can still be lined up with an object."""
        if cmd.snap:
            pos = self._snap(pos, e)
        ref = cmd.straight_from() if e.modifiers() & (Qt.ShiftModifier |
                                                      Qt.ControlModifier) else None
        if ref is not None and self.index == cmd.page:
            r = self.to_screen_pt(ref)
            if abs(pos.x() - r.x()) >= abs(pos.y() - r.y()):
                pos = QPointF(pos.x(), r.y())
            else:
                pos = QPointF(r.x(), pos.y())
        return self.to_pdf(pos)

    def _snap(self, pos, e=None, exclude=()):
        """Widget point -> snapped widget point (records the marker)."""
        self._snap_mark = None
        if not self._snapping(e):
            return pos
        r = self.view.snap_point(self.index, self.to_pdf(pos), exclude)
        if r is None:
            return pos
        sp = self.to_screen_pt(r[0])
        self._snap_mark = (sp, r[1])
        return sp

    def _paint_grid(self, p, exposed):
        v = self.view
        step = v.grid_spacing * v.zoom
        major = max(1, int(v.grid_major))
        if step * major < 6:
            return
        only_major = step < 6
        if only_major:
            step, major = step * major, 1
        minor_pen = QPen(QColor(0, 120, 215, 45), 0)
        major_pen = QPen(QColor(0, 120, 215, 100), 0)
        x0, x1 = exposed.left(), exposed.right()
        y0, y1 = exposed.top(), exposed.bottom()
        i = int(x0 // step)
        while i * step <= x1:
            p.setPen(major_pen if i % major == 0 else minor_pen)
            p.drawLine(QPointF(i * step, y0), QPointF(i * step, y1))
            i += 1
        j = int(y0 // step)
        while j * step <= y1:
            p.setPen(major_pen if j % major == 0 else minor_pen)
            p.drawLine(QPointF(x0, j * step), QPointF(x1, j * step))
            j += 1

    def _paint_snap_mark(self, p):
        if self._snap_guides:
            # a dragged box lined up with the page's edge or center: a guide across the page
            pen = QPen(QColor(0, 150, 60), 1, Qt.DashLine)
            p.setPen(pen)
            for axis, at in self._snap_guides:
                if axis == "x":
                    p.drawLine(QPointF(at, 0), QPointF(at, self.height()))
                else:
                    p.drawLine(QPointF(0, at), QPointF(self.width(), at))
        if self._snap_mark is None:
            return
        pt, kind = self._snap_mark
        p.setBrush(Qt.NoBrush)
        if kind == "object":
            p.setPen(QPen(QColor(230, 0, 160), 1.5))
            p.drawRect(QRectF(pt.x() - 5, pt.y() - 5, 10, 10))
        elif kind == "page":
            p.setPen(QPen(QColor(0, 150, 60), 1.5))
            p.drawEllipse(pt, 5.5, 5.5)
        else:
            p.setPen(QPen(QColor(0, 120, 215), 1.5))
            p.drawLine(pt + QPointF(-6, 0), pt + QPointF(6, 0))
            p.drawLine(pt + QPointF(0, -6), pt + QPointF(0, 6))

    # ---- mouse ----------------------------------------------------------
    def _card_at(self, pos):
        for r, xref in self._cards:
            if r.contains(pos):
                return xref
        return None

    def update(self, *args):
        """Repaint (Qt's update), and the gray around the pages where what's being drawn,
        placed or moved reaches past this page (the canvas paints it there: _paint_overlay)."""
        super().update(*args)
        if args:
            return
        busy = self.in_progress()
        if busy or getattr(self, "_gray_had", False):
            self._gray_had = busy
            canvas = self.parentWidget()
            redraw = getattr(canvas, "update_gray", None)
            if redraw is not None:
                redraw()

    def in_progress(self):
        """Something being drawn, placed or moved here, that may reach past the page."""
        v = self.view
        return bool(self._drag_start is not None or self._edit is not None or self._poly or
                    self._ink or self._obj_edit is not None or
                    self._sig_drag is not None or self._ghost is not None or
                    getattr(self, "_cad_down", None) is not None or
                    getattr(self, "_cad_resize", None) is not None or
                    getattr(v, "_cad_cmd", None) is not None or
                    (getattr(v, "_drop_ghost", None) or (None,))[0] == self.index)

    def _gone(self):
        """The document is closed, or this page no longer in it (a widget waiting for its
        deleteLater): no mouse event may touch the document."""
        doc = self.view.doc
        return doc.is_closed or self.index >= doc.page_count

    def mousePressEvent(self, e):
        if self._gone():
            return                      # (its tab is closing: the document is closed)
        self.view.held_buttons |= e.button()    # (the view's own: DocumentView.held_buttons)
        if e.button() == Qt.MiddleButton:
            # hold the wheel down and drag to pan (CAD style), with any tool; a click on a
            # link to a page of this document (with the Hand, or Ctrl held, as a left click
            # follows links) shows its place aside (the owner, 19 Nov 2026)
            self._mid_link = None
            if self.view.tool == "hand" or ctrl_held(e):
                link = self.view.link_to_follow(self.index, self.to_pdf(e.position()))
                if self.view.link_in_this_document(link):
                    self._mid_link = (link, e.position())
            self._mid_pan = True
            self.view.begin_pan(e.globalPosition())
            return
        self._swallow = False
        if cad_grips.press(self, e):
            return                          # (CAD mode: the click that places a hot grip)
        cmd = self.view._cad_cmd
        if cmd is not None and cmd.selecting and e.button() == Qt.RightButton:
            cmd.enter_key()                 # (selection done: the command goes on)
            return
        if cmd is not None and not cmd.selecting:
            # a CAD tab command takes the clicks (snapped); right-click = Enter
            if e.button() == Qt.LeftButton:
                cmd.click(self.index, self._command_point(cmd, e, e.position()))
            elif e.button() == Qt.RightButton:
                cmd.enter_key()
            return
        if e.button() == Qt.RightButton and cad_draw.cancel(self.view):
            return                          # (CAD mode: a shape started with a click goes)
        if e.button() == Qt.RightButton and self.view.tool == "editobjects":
            pdf = self.to_pdf(e.position())
            v = self.view
            # CAD mode: a markup lies on top of the drawing, so it has its own menu
            on_markup = v.cad_select and (self._card_at(e.position()) is not None or
                                          v.annot_at(self.index, pdf) is not None)
            if (on_markup or not self._objects_menu(e, pdf)) and v.cad_select and \
                    not self._poly and self._edit is None:
                self._content_menu(e, pdf)
            return
        if e.button() == Qt.RightButton and self.view.tool == "edittext" and \
                not self._poly and self._edit is None:
            # (on text: its menu as with Edit objects, the text selected, Edit text first)
            pdf = self.to_pdf(e.position())
            item = self.view.object_at(self.index, pdf)
            if item is None or item["kind"] != "text" or not self._objects_menu(e, pdf):
                self._content_menu(e, pdf)
            return
        if e.button() == Qt.RightButton and not self._poly and self._edit is None:
            self._content_menu(e, self.to_pdf(e.position()))
            return
        if e.button() != Qt.LeftButton:
            return super().mousePressEvent(e)
        self._placed_dot = False
        if self.view._inline is not None:
            # clicking outside the text editor finishes the edit (and nothing else)
            self.view.commit_pending()
            return
        self.view.setFocus()
        tool = self.view.tool
        pos = e.position()
        pdf = self.to_pdf(pos)
        if cad_draw.finish(self, e):
            return                          # (CAD mode: the click that ends a shape)

        if tool in ("hand", "select") and not self.view.read_only:
            xref = self.view.widget_at(self.index, pdf)
            if xref is not None and tool == "select" and self.view.is_signature_field(
                    self.index, xref):
                # Select: a click selects a signature (initials) field, Delete takes it away
                # and a double-click signs it (the owner, 1 Dec 2026: "I couldn't even select
                # it to delete it"); the Hand signs with a click
                self.view.select_field_at(self.index, pdf, add=ctrl_held(e))
                return
            if xref is not None:            # fill in a form field
                self.view.clear_selection()
                self.view.fill_field(self.index, xref)
                return
        # a click (press and release without dragging) on a link follows it, also on a markup
        # made a link: with the Hand tool a plain click; with every other tool, in every mouse
        # mode, a Ctrl+click, so clicking to select, draw on or edit what the link is on never
        # opens it by accident
        self._link_press = None
        if tool == "hand" or ctrl_held(e) and not self._poly:
            link = self.view.link_to_follow(self.index, pdf)
            if link is not None:
                self._link_press = (link, pos)
                if tool != "hand":
                    cad_select.cancel(self.view)    # (no box left started under it)
                    return              # (the release follows it: nothing else starts here)
        if cad_select.active(self):
            cad_select.press(self, e, pos, pdf)
            return
        if tool == "hand" or self.view.space_pan:
            self._space_drag = tool != "hand"
            # the Hand only views: it moves the page, follows links and fills forms; it never
            # selects text, markups or objects (the owner, 19 Nov 2026: "Selecting text or
            # objects while in hand should not be doable. Hand is like a view only type
            # thing"). Space held: the same with any tool, as in Acrobat
            self.view.begin_pan(e.globalPosition())
            return
        if tool == "editobjects":
            self._objects_press(e, pos, pdf)
            return
        if tool in EDIT_IN_PLACE and not self._poly:
            if shift_held(e) or self.view.cad_select or self.view.drawing_tool is not None:
                # Shift = draw a new one here even on top of a markup (to start a line at the
                # end of another, say): no selecting or moving. In CAD mode always, as in
                # AutoCAD: a drawing tool draws (snapped to that end); Edit objects selects.
                # A Drawing tab tool always: it makes page content, and a markup under it
                # isn't what it edits
                if self.view.selection is not None:
                    self.view.clear_selection()
            elif self._press_on_markup(pos, pdf, ctrl_held(e)):
                return
        if tool in SNAP_TOOLS:
            pos = self._snap(pos, e)
            pdf = self.to_pdf(pos)
        if tool == "date":
            self.view.place_date(self.index, pdf)
            return
        if tool in SIGN_TOOLS:
            # click: place at the default size; drag: a box that sets its width
            self._sig_drag = pos
            self._sig_now = pos
            return
        if tool == "stamp":
            self.view.place_stamp(self.index, pdf)
            return
        if tool == "m_count":
            self.view.place_count(self.index, pdf)
            return
        if tool == "dot":
            self.view.place_dot(self.index, pdf)
            self._placed_dot = True
            return
        if tool in POLY_TOOLS:
            if self._poly and shift_held(e):
                pos = snap45(self._poly[-1], pos)
            self._poly.append(pos)
            self.update()
            if tool in THREE_CLICKS and len(self._poly) == 3:
                self.finish_poly()          # an angle is three clicks: end, corner, end
            elif tool == "m_dim":
                self._dim_press = pos if len(self._poly) == 1 else None
                self._dim_status()
            return
        if tool in FORM_TOOLS:
            self._fit_hover = None
            model = self._selected_here()
            if model is not None and model["kind"] == "field":
                for hid, r in self._handles(model).items():
                    if r.adjusted(-3, -3, 3, 3).contains(pos):
                        self._edit = {"mode": hid, "start": pos, "model": model, "preview": None}
                        return
            if ctrl_held(e) and self.view.select_field_at(self.index, pdf, add=True):
                return                  # (Ctrl+click: one more field selected, or one out)
            if self.view.select_field_at(self.index, pdf):
                self._edit = {"mode": "move", "start": pos, "model": self.view.selected_model,
                              "preview": None}
                return
            self.view.clear_selection()
            self._drag_start = self._drag_now = pos
            return
        if tool == "select":
            if self._link_press is None and self._press_on_markup(pos, pdf, ctrl_held(e),
                                                                  cards=True):
                return
            if self._link_press is None:
                self.view.hint_other_tool(self.index, pdf, "select")
        if tool in TEXT_TOOLS:
            if self._triple_click(e):
                return
            self._begin_text_drag(pos, pdf, marquee=tool == "select" and ctrl_held(e))
            if cad_grips.on(self.view):
                self._hot_text = True       # (CAD mode: a click starts it, the next ends it)
                cad_grips.hold(self)
        elif tool in SHAPE_TOOLS:
            self._drag_start = self._drag_now = pos
            self._shape_press = (e.position(), e.timestamp())   # (a click or a drag: cad_draw)
        elif tool == "ink":
            self._ink = [pos]
            if cad_grips.on(self.view):
                self._hot_ink = True        # (CAD mode: a click starts it, the next ends it)
                cad_grips.hold(self)
        elif tool == "edittext":
            self._hover = None
            self._edit_text_press(e, pos, pdf)
        elif tool == "addtext":
            self.view.add_text_at(self.index, pdf)
        elif tool in ("note", "attach"):
            self.view.apply_point_tool(self.index, tool, pdf)

    def _begin_text_drag(self, pos, pdf, marquee):
        """A press that starts selecting (or marking up) text; marquee: Ctrl with Select, a
        box of the text inside it."""
        self.view.clear_text_selection()
        self._drag_start = self._drag_now = pos
        mode, words = self.view.text_selection(self.index, pdf, pdf)
        self._marquee = marquee
        self._text_mode = "box" if marquee else mode
        self._text_sel = (self._text_mode, [] if marquee else words)
        if marquee:
            self.view._set_text_drag([(self.index, "box", [])])
        else:
            self.view._set_text_drag([(self.index, mode, words)])
        self.update()

    def _paint_dim_preview(self, p, pts):
        """The Dimension being drawn (widget points): the measured line, then with the third
        point its extension lines and dimension line (dimensions.py)."""
        if len(pts) < 3:
            if len(pts) == 2:
                p.drawLine(pts[0], pts[1])
            return
        from . import dimensions
        a, b, a2, b2, _n, _d = dimensions.geometry(
            [pymupdf.Point(q.x(), q.y()) for q in pts[:3]])
        path = QPainterPath(QPointF(a.x, a.y))
        for q in (a2, b2, b):
            path.lineTo(q.x, q.y)
        p.setBrush(Qt.NoBrush)
        p.drawPath(path)

    def _curve_preview(self, tool, pts):
        """The Arc or Curve being drawn (widget coordinates) through the points clicked and
        the pointer: a straight line until there are three."""
        q = [pymupdf.Point(t.x(), t.y()) for t in pts]
        if len(q) >= 3:
            q = curves.arc_path(*q[:3], tol=0.2) if tool == "arc" else \
                curves.bend_path(q[0], q[1], q[2], tol=0.2)
        path = QPainterPath(QPointF(q[0].x, q[0].y))
        for t in q[1:]:
            path.lineTo(t.x, t.y)
        return path

    def _dim_status(self):
        """The status bar says what the Dimension tool's next click does."""
        if len(self._poly) == 1:
            self.view.statusMessage.emit(tr("Dimension: click the second point (Escape "
                                            "cancels)"))
        elif len(self._poly) == 2:
            self.view.statusMessage.emit(tr("Dimension: click where the dimension line goes"))

    def _press_on_markup(self, pos, pdf, ctrl=False, cards=False):
        """Handle a press on a selected markup's handle or on any markup: select it and start
        moving / resizing / rotating. Ctrl+click adds to / removes from the selection; pressing
        on one of several selected markups moves them all. Returns False when the press is on
        empty page (the caller draws or selects text); the selection is cleared then unless
        Ctrl is held."""
        model = self._selected_here()
        if model is not None and not ctrl:
            for hid, r in self._handles(model).items():
                if r.adjusted(-3, -3, 3, 3).contains(pos):
                    self._edit = {"mode": hid, "start": pos, "model": model, "preview": None}
                    return True
        if cards:
            card = self._card_at(pos)
            if card is not None:
                self.view.select_xref(self.index, card, add=ctrl)
                return True
        xref = self.view.annot_at(self.index, pdf)
        if xref is not None:
            if ctrl:
                # (what's selected on other pages stays selected)
                self.view.hold_others(self.index)
                self.view.select_xref(self.index, xref, add=True)
                return True
            self.view.drop_held()
            if self.view.extra and self.view.selection[0] == self.index and \
                    xref in self.view.selected_xrefs():
                group = [(x, m) for x, m in self.view.selected_models() if A.movable(m)]
                self._edit = {"mode": "group", "start": pos, "group": group, "preview": None}
                return True
            if self.view.select_xref(self.index, xref):
                model = self._selected_here()
                if model is not None and A.movable(model):
                    self._edit = {"mode": "move", "start": pos, "model": model, "preview": None}
            return True
        if self.view.selection is not None and not ctrl:
            self.view.clear_selection()
        return False

    def _snapped_delta(self, model, pos, snap):
        """PDF move vector for a drag, snapping the markup's box (as displayed): its corners,
        edge middles and center to objects, its edges and center to the page's, its top-left
        corner to the grid (_snap_box)."""
        ed = self._edit
        if not snap:
            return self.to_pdf(pos) - self.to_pdf(ed["start"])
        box = self.to_screen(A.bounds(model))
        d = self._snap_box(box, pos - ed["start"], exclude=set(self.view.selected_xrefs()))
        corner = box.topLeft()
        return self.to_pdf(corner + d) - self.to_pdf(corner)

    def _snap_box(self, box, d, exclude=(), content=True, skip=None):
        """The drag d (widget) of a box (widget QRectF) snapped: one of the box's corners,
        edge middles or center onto an object's point (snap to objects; content: the page's
        drawing too); else, each way on its own, its left / center / right onto the page's
        left / center / right and its top / middle / bottom onto the page's (snap to page,
        with a guide line along what it lines up with); else its top-left corner to the grid.
        A picture dragged near the middle of the sheet settles in the middle. With both on,
        the nearer one wins (each measured by the larger of its moves across and down): an
        object first, whatever its distance, kept a picture dropped by the page's center
        from settling there on any drawing with a line end near one of its corners."""
        v = self.view
        self._snap_mark = None
        self._snap_guides = []
        moved = box.translated(d)
        best = None
        if v.snap_objects:
            for x in (moved.left(), moved.center().x(), moved.right()):
                for y in (moved.top(), moved.center().y(), moved.bottom()):
                    at = QPointF(x, y)
                    hit = v.snap_object_point(self.index, self.to_pdf(at), exclude, content,
                                              skip)
                    if hit is not None:
                        sp = self.to_screen_pt(hit)
                        gap = (sp - at).manhattanLength()
                        if best is None or gap < best[0]:
                            best = (gap, sp, at)
        if v.snap_page:
            page = v.doc[self.index]
            pr = self.to_screen(page.rect * page.derotation_matrix)
            tol = v.SNAP_PX
            dx = dy = None
            for at in (moved.left(), moved.center().x(), moved.right()):
                for to in (pr.left(), pr.center().x(), pr.right()):
                    if abs(to - at) <= tol and (dx is None or abs(to - at) < abs(dx[0])):
                        dx = (to - at, to)
            for at in (moved.top(), moved.center().y(), moved.bottom()):
                for to in (pr.top(), pr.center().y(), pr.bottom()):
                    if abs(to - at) <= tol and (dy is None or abs(to - at) < abs(dy[0])):
                        dy = (to - at, to)
            far = max(abs(dx[0]) if dx else 0.0, abs(dy[0]) if dy else 0.0)
            if (dx is not None or dy is not None) and (
                    best is None or far <= max(abs(best[1].x() - best[2].x()),
                                               abs(best[1].y() - best[2].y()))):
                if dx is not None:
                    self._snap_guides.append(("x", dx[1]))
                if dy is not None:
                    self._snap_guides.append(("y", dy[1]))
                return d + QPointF(dx[0] if dx else 0.0, dy[0] if dy else 0.0)
        if best is not None:
            self._snap_mark = (best[1], "object")
            return d + (best[1] - best[2])
        if v.snap_grid and v.grid_spacing > 0:
            from . import snapping
            corner = moved.topLeft()
            hit = self.to_screen_pt(snapping.grid_snap(v.doc[self.index], self.to_pdf(corner),
                                                       v.grid_spacing))
            self._snap_mark = (hit, "grid")
            return d + (hit - corner)
        return d

    def _edit_preview(self, pos, shift=False, snap=False):
        ed = self._edit
        excl = set(self.view.selected_xrefs())
        if ed["mode"] == "group":
            # the move itself, not a fresh copy of every markup, until the button is released
            if not ed.get("group"):
                return None
            ed["delta"] = self._snapped_delta(ed["group"][0][1], pos, snap)
            self._build_markup_ghost()
            return True
        model = ed["model"]
        if ed["mode"] == "move":
            return A.moved(model, self._snapped_delta(model, pos, snap))
        point_grip = ed["mode"][:1] == "p" and ed["mode"][1:].isdigit()    # (p0, p1...)
        if snap and (point_grip or ed["mode"] == "mid" or ed["mode"].startswith("v")):
            pos = self._snap(pos, exclude=excl)
        if ed["mode"] == "mid":
            # bend the line through the grip; back onto the straight line (4 px) straightens it
            return A.bent(model, self.to_pdf(pos), 4 / max(self.view.zoom, 0.05))
        if ed["mode"] == "rot":
            c = self.to_screen(A.bounds(model)).center()
            a0 = math.atan2(ed["start"].y() - c.y(), ed["start"].x() - c.x())
            a1 = math.atan2(pos.y() - c.y(), pos.x() - c.x())
            new = A.angle(model) - math.degrees(a1 - a0)      # screen y grows downward
            if shift:
                new = round(new / 15.0) * 15
            ed["pos"] = pos
            return A.rotated(model, new)
        if point_grip:
            i = int(ed["mode"][1:])
            if shift and model["kind"] != "callout":
                other = self.to_screen_pt(model["points"][1 - i])
                pos = snap45(other, pos)
            return A.with_endpoint(model, i, self.to_pdf(pos))
        if ed["mode"].startswith("v"):
            i = int(ed["mode"][1:])
            if model["kind"] == "m_dim":
                if shift and i < 2:         # (Shift: 45 degree steps from the other point)
                    pos = snap45(self.to_screen_pt(model["points"][1 - i]), pos)
                return A.with_endpoint(model, i, self.to_pdf(pos))
            pts = model["points"]
            if shift and len(pts) > 1:
                # (Shift: its sides to the corners before and after it straight; a polygon's
                # first and last corners are neighbors, a polyline's ends have one)
                closed = model["kind"] in ("polygon", "space") + A.CLOSED_MEASURES
                near = [j for j in (i - 1, i + 1) if closed or 0 <= j < len(pts)]
                pos = ortho_corner(pos, [self.to_screen_pt(pts[j % len(pts)])
                                         for j in dict.fromkeys(near) if j % len(pts) != i])
            return A.with_endpoint(model, i, self.to_pdf(pos))
        r = self.to_screen(A.bounds(model))
        d = pos - ed["start"]
        x0, y0, x1, y1 = r.left(), r.top(), r.right(), r.bottom()
        if "l" in ed["mode"]:
            x0 += d.x()
        if "r" in ed["mode"]:
            x1 += d.x()
        if "t" in ed["mode"]:
            y0 += d.y()
        if "b" in ed["mode"]:
            y1 += d.y()
        if snap and ed["mode"] in ("tl", "tr", "bl", "br", "t", "b", "l", "r"):
            sp = self._snap(QPointF(x0 if "l" in ed["mode"] else x1,
                                    y0 if "t" in ed["mode"] else y1), exclude=excl)
            if "l" in ed["mode"]:
                x0 = sp.x()
            if "r" in ed["mode"]:
                x1 = sp.x()
            if "t" in ed["mode"]:
                y0 = sp.y()
            if "b" in ed["mode"]:
                y1 = sp.y()
        if shift and ed["mode"] in ("tl", "tr", "bl", "br"):
            # Shift on a corner: squares / circles stay perfect, everything else keeps its shape
            fixed = QPointF(x1 if "l" in ed["mode"] else x0, y1 if "t" in ed["mode"] else y0)
            moving = QPointF(x0 if "l" in ed["mode"] else x1, y0 if "t" in ed["mode"] else y1)
            dv = moving - fixed
            if model["kind"] in ("rect", "ellipse") and not A.turned(model):
                moving = square_corner(fixed, moving)
            elif r.width() > 0 and r.height() > 0:
                k = max(abs(dv.x()) / r.width(), abs(dv.y()) / r.height())
                moving = fixed + QPointF(math.copysign(r.width() * k, dv.x() or 1),
                                         math.copysign(r.height() * k, dv.y() or 1))
            x0, y0, x1, y1 = fixed.x(), fixed.y(), moving.x(), moving.y()
        new = pymupdf.Rect(self.to_pdf(QPointF(x0, y0)), self.to_pdf(QPointF(x1, y1))).normalize()
        if new.width < 2 or new.height < 2:
            return model
        return A.resized(model, new)

    def mouseMoveEvent(self, e):
        if self._gone():
            return                      # (its tab is closing: the document is closed)
        self.view.held_buttons &= e.buttons()   # (a release that never reached it)
        self.view.pointer_at(self.index, e.position())     # (rulers, the status bar)
        if getattr(self, "_mid_pan", False):
            self.view.continue_pan(e.globalPosition())
            return
        hot = cad_grips.owner(self.view)
        if hot is not None:
            # (CAD mode: a hot grip or the selection picked up follows the pointer, button
            # held or not, wherever it is)
            cad_grips.move(hot, e if hot is self else cad_grips.mapped(hot, e))
            return
        pos = e.position()
        tool = self.view.tool
        cmd = self.view._cad_cmd
        taking_points = cmd is not None and not cmd.selecting
        if not e.buttons() and tool != "hand" and not self._poly and not taking_points:
            # Ctrl over a link, with any tool: a pointing hand and where it goes (a Ctrl+click
            # follows it). Not while a CAD command takes points: Ctrl keeps them straight.
            link = self.view.link_to_follow(self.index, self.to_pdf(pos)) \
                if ctrl_held(e) else None
            if link is not None:
                self._ctrl_link = True
                self.setCursor(Qt.PointingHandCursor)
                QToolTip.showText(self.mapToGlobal(pos.toPoint()), self.view.link_tip(link), self)
                return
            if getattr(self, "_ctrl_link", False):
                self._ctrl_link = False
                self.unsetCursor()
        if taking_points and not e.buttons():
            cmd.move(self.index, self._command_point(cmd, e, pos))
            return
        if getattr(self, "_cad_resize", None) is not None and e.buttons():
            cad_select.resize_move(self, e, pos)
            return
        if self._cad_down is not None and e.buttons():
            cad_select.move(self, e, pos)
            return
        if not e.buttons():
            cad_select.hover(self, e)
            if cad_draw.hover(self, e):
                return                      # (CAD mode: a shape started with a click follows)
        if not e.buttons():
            if tool in SIGN_TOOLS or tool in ("stamp", "date"):
                self._ghost = pos
                self.update()
                return
            if tool in FORM_TOOLS:
                self._form_hover(pos)
            if tool in SNAP_TOOLS and self._snapping(e):
                old = self._snap_mark
                pos = self._snap(pos, e)
                if old != self._snap_mark and not self._poly:
                    self.update()
            elif self._snap_mark is not None:
                self._snap_mark = None
                self.update()
            if self._poly:
                self._poly_hover = snap45(self._poly[-1], pos) if shift_held(e) else pos
                self.update()
                return
            if tool in ("select", "hand") and self.view.widget_at(self.index, self.to_pdf(pos)) is not None:
                self.setCursor(Qt.PointingHandCursor)
                return
            if tool in ("select", "hand"):
                pdf = self.to_pdf(pos)
                link = self.view.link_to_follow(self.index, pdf)
                if link is not None:
                    if tool == "hand":
                        self.setCursor(Qt.PointingHandCursor)
                    tip = self.view.link_tip(link)
                    if tool == "select":
                        tip += "\n" + tr("Ctrl+click to open")
                    QToolTip.showText(self.mapToGlobal(pos.toPoint()), tip, self)
                    if tool == "hand":
                        return
            if tool == "hand":
                self.unsetCursor()          # (the view's open hand, everywhere but a link)
            if tool == "editobjects":
                self._objects_hover(pos)
                return
            if tool == "edittext":
                # outline what a click selects (a double-click edits): the paragraph, or the
                # line with Alt; the four-way arrow over it (it can be dragged)
                r = self.view.text_target_rect(self.index, self.to_pdf(pos), alt_held(e))
                if r is not None:
                    self.setCursor(Qt.SizeAllCursor)
                else:
                    self.unsetCursor()
                if r != self._hover:
                    self._hover = r
                    self.update()
            elif tool in EDIT_IN_PLACE and not self._poly and \
                    (shift_held(e) or self.view.cad_select or
                     self.view.drawing_tool is not None):
                self.unsetCursor()              # (the view's own: a plus in CAD mode)
            elif tool == "select" or (tool in EDIT_IN_PLACE and not self._poly):
                self._update_select_cursor(pos, restore=tool != "select")
            return
        if self._dim_press is not None and tool == "m_dim" and len(self._poly) == 1:
            # (a drag from its first point: the second follows the pointer, as Length's)
            if tool in SNAP_TOOLS:
                pos = self._snap(pos, e)
            self._poly_hover = snap45(self._poly[0], pos) if shift_held(e) else pos
            self.update()
            return
        if tool == "hand" or getattr(self, "_space_drag", False):
            self.view.continue_pan(e.globalPosition())      # (the Hand, or Space held)
        elif self._sig_drag is not None:
            self._sig_now = pos
            self.update()
        elif self._obj_edit is not None or self._edit is not None:
            self._edit_move(e, pos)
        elif self._text_sel is not None:
            self._text_drag_move(pos)
        elif self._drag_start is not None:
            self._drag_now = self._shape_point(pos, e, self._drag_start)
            self.update()
        elif self._ink:
            self._ink.append(pos)
            self.update()

    def _form_hover(self, pos):
        """With a form tool, outline what a click there would fill (a printed checkbox, the
        blank line or box under the pointer); nothing over a field already there."""
        pdf = self.to_pdf(pos)
        r = None
        if self.view.widget_at(self.index, pdf) is None:
            r = self.view.fit_field(self.index, pdf, self.view.tool)
        if r != self._fit_hover:
            self._fit_hover = r
            self.update()

    def _edit_move(self, e, pos):
        """A drag (or, in CAD mode, a hot grip: cad_grips.py) of the selected objects' or
        markup's handle, or of them, reached pos: the preview follows."""
        if self._obj_edit is not None:
            if (pos - self._obj_edit["start"]).manhattanLength() >= 3:
                if self._obj_edit["mode"] == "box":
                    self._obj_edit["now"] = pos
                elif self._obj_edit["mode"] == "rot":
                    ed = self._obj_edit
                    ed["turn"] = self._objects_turn(pos, shift_held(e))
                    ed["preview"] = QRectF(self.to_screen(self.view.selected_objects_rect()))
                    self._build_object_ghost()
                    # (said counterclockwise, as the angle typed in Rotate by an angle...)
                    self.view.statusMessage.emit(tr("Rotate: {deg}\u00b0 (Shift: 15\u00b0 "
                                                    "steps)").format(
                        deg=("%.1f" % -ed["turn"]).rstrip("0").rstrip(".")))
                else:
                    self._obj_edit["preview"] = self._objects_preview(pos, shift_held(e),
                                                                      self._snapping(e))
                    self._build_object_ghost()
                    if self._obj_edit["mode"] == "move":
                        self._show_drop(e, self._obj_edit["start"],
                                        self.to_screen(self.view.selected_objects_rect()))
                self.update()
        elif self._edit is not None:
            if (pos - self._edit["start"]).manhattanLength() >= 3:
                self._edit["preview"] = self._edit_preview(pos, shift_held(e), self._snapping(e))
                if self._edit["mode"] in ("move", "group"):
                    self._show_drop(e, self._edit["start"], self._markups_box())
                self.update()

    def _text_drag_move(self, pos):
        """Selecting (or marking up) text from the press reached pos: what it takes so far
        is shown."""
        self._drag_now = pos
        end_i, end_pt = self.view.page_point_from(self, pos)
        spans = self.view.text_selection_span(
            self.index, self.to_pdf(self._drag_start), end_i, end_pt, box=self._marquee)
        self._text_mode = "box" if self._marquee else (spans[0][1] if spans else "text")
        self._text_sel = (self._text_mode, [])
        self.view._set_text_drag(spans)
        self.view.autoscroll_toward(self.mapToGlobal(pos))

    def _shape_point(self, pos, e, start):
        """Where a shape drawn from widget point start ends with the pointer at pos: snapped,
        and with Shift at 45 degree steps (lines) or square (boxes)."""
        tool = self.view.tool
        if tool in SNAP_TOOLS:
            pos = self._snap(pos, e)
        if shift_held(e) and tool in STRAIGHT_TOOLS:
            pos = snap45(start, pos)
        elif shift_held(e) and tool in SQUARE_TOOLS:
            pos = square_corner(start, pos)
        return pos

    def _update_select_cursor(self, pos, restore=False):
        model = self._selected_here()
        if model is not None:
            for hid, r in self._handles(model).items():
                if r.adjusted(-3, -3, 3, 3).contains(pos):
                    self.setCursor(handle_cursor(hid))
                    return
        over = self.view.annot_at(self.index, self.to_pdf(pos))
        if over is None:
            over = self._card_at(pos)
        if over is not None:
            if self.view.cad_select and self.view.tool == "select":
                # CAD mode: the pick box shows a click takes it (cad_select.rollover), the
                # four-way arrow that a click on what's selected picks it up
                cad_select.apply_cursor(self)
            else:
                self.setCursor(Qt.SizeAllCursor)
            card = self._card_at(pos)
            if card is None:
                tip = self.view.annot_tooltip(self.index, self.to_pdf(pos))
                if tip:
                    QToolTip.showText(self.mapToGlobal(pos.toPoint()), tip, self)
        elif self.view.tool == "select" and self.view.text_cursor_at(self.index, self.to_pdf(pos)):
            self.setCursor(Qt.IBeamCursor)      # (a drag from here selects text)
        else:
            self.unsetCursor()

    def mouseReleaseEvent(self, e):
        if self._gone():
            return                      # (its tab is closing: the document is closed)
        self.view.held_buttons &= ~e.button()
        if getattr(self, "_swallow", False) and e.button() != Qt.MiddleButton:
            self._swallow = False       # (the click that placed a hot grip: cad_grips.press)
            return
        press = getattr(self, "_link_press", None)
        self._link_press = None
        self._release(e)
        if press is not None and e.button() == Qt.LeftButton:
            p = e.position() - press[1]
            if abs(p.x()) + abs(p.y()) < 5:
                self.view.follow_link(press[0])

    def _release(self, e):
        if e.button() == Qt.LeftButton and cad_grips.owner(self.view) is self:
            return              # (CAD mode: the click made it hot; the next click places)
        if e.button() == Qt.MiddleButton and getattr(self, "_mid_pan", False):
            self._mid_pan = False
            self.view.end_pan()
            press, self._mid_link = getattr(self, "_mid_link", None), None
            if press is not None:
                moved = e.position() - press[1]
                if abs(moved.x()) + abs(moved.y()) < 5:     # (a click, not a drag)
                    self.view.linkAside.emit(press[0])
            return
        if e.button() != Qt.LeftButton:
            return
        if cad_draw.released(self):
            return                          # (CAD mode: the shape the click ended is made)
        tool = self.view.tool
        pos = e.position()
        if self._dim_press is not None:
            start, self._dim_press = self._dim_press, None
            if tool == "m_dim" and len(self._poly) == 1 and \
                    not cad_draw.is_click(start, pos, None) and not cad_grips.clicks(self.view):
                # released after a drag: that's its second point; a click then places its line
                # (in CAD mode a drag is a click and a move: the next click is the point)
                if tool in SNAP_TOOLS:
                    pos = self._snap(pos, e)
                if shift_held(e):
                    pos = snap45(self._poly[0], pos)
                self._poly.append(pos)
                self._poly_hover = pos
                self._dim_status()
                self.update()
            return
        if getattr(self, "_cad_resize", None) is not None:
            cad_select.resize_release(self, e, pos)
            return
        if self._cad_down is not None:
            cad_select.release(self, e, pos)
            return
        if tool == "hand" or getattr(self, "_space_drag", False):
            self._space_drag = False
            self.view.end_pan()
        elif self._sig_drag is not None:
            self._sig_now = pos
            box = self._sig_box()
            start, self._sig_drag, self._sig_now = self._sig_drag, None, None
            self.update()
            if box is None:                       # a click: default size, centered there
                self.view.place_signature(self.index, tool, self.to_pdf(start))
            else:
                self.view.place_signature(self.index, tool, box=box)
        elif self._obj_edit is not None:
            self._objects_release(e, pos)
        elif self._edit is not None:
            self._edit_release(e, pos)
        elif self._text_sel is not None:
            self._text_release(e, pos)
        elif self._drag_start is not None and tool in FORM_TOOLS:
            a, b = self._drag_start, self._drag_now
            self._drag_start = self._drag_now = None
            self.update()
            self.view.create_field(self.index, tool, self.to_pdf(a), self.to_pdf(b),
                                   (b - a).manhattanLength() < 4)
        elif self._drag_start is not None:
            a, b = self._drag_start, self._drag_now
            if tool in SHAPE_TOOLS and cad_draw.start(self, e, a, b):
                return                      # (CAD mode: a click starts it; a click ends it)
            self._drag_start = self._drag_now = None
            self.update()
            self.view.apply_drag_tool(self.index, tool, self.to_pdf(a), self.to_pdf(b),
                                      (b - a).manhattanLength() < 4)
        elif self._ink:
            pts = [self.to_pdf(p) for p in self._ink]
            self._ink = []
            self.update()
            if len(pts) > 1:
                self.view.apply_ink(self.index, pts)

    def _edit_release(self, e, pos):
        """The end of a drag of a selected markup or its handle (in CAD mode, the click that
        places a hot grip): the change is made, one undo step."""
        self._snap_mark = None
        self._snap_guides = []
        ed, self._edit = self._edit, None
        preview = ed.get("preview")
        self.update()
        if ed["mode"] in ("move", "group") and preview is not None and \
                self._dropped_elsewhere(e, ed["start"]):
            return
        if ed["mode"] == "group" and ed.get("delta") is not None:
            delta = ed["delta"]
            self.view.commit_models(self.index, [(x, A.moved(m, delta))
                                                 for x, m in ed["group"]])
        elif preview is not None:
            if A.fits_text(preview) and ed["mode"] in box_handles(QRectF()):
                # a text box or callout resized (issue #90): a new width, its height
                # follows the text; its height changed by hand, it keeps that box (and
                # stops following its text: Right-click > Fit box to text turns it on again)
                across = A.quarter(preview["props"]) in (90, 270)
                sides = "lr" if across else "tb"
                if any(c in sides for c in ed["mode"]):
                    preview = A.copy(preview)
                    preview["props"]["fit"] = False
                else:
                    preview = A.fitted(self.view.doc[self.index], preview)
            self.view.commit_model(self.index, self.view.selection[1], preview)
        elif ed["mode"] == "move" and self.view.tool in ("textbox", "callout") and \
                ed["model"]["kind"] in A.FIT_KINDS and self.view.selection is not None:
            # a click (no drag) with the Text box or Callout tool on one edits its text (the
            # owner, 8 Dec 2026: with the tool still picked after drawing one, a double-click
            # on it made another box over it); a drag moves it
            self.view.edit_annot_text(self.index, self.view.selection[1])

    def _text_release(self, e, pos):
        """The end of selecting (or marking up) text from the press (in CAD mode, the click
        that ends it: cad_grips.py): the text from there to pos is selected or marked up."""
        tool = self.view.tool
        a, b = self._drag_start, pos
        mode = self._text_mode
        end_i, end_pt = self.view.page_point_from(self, pos)
        start_pt = self.to_pdf(a)
        marquee = self._marquee
        self._text_sel = None
        self._text_mode = None
        self._marquee = False
        self._drag_start = self._drag_now = None
        self.view._set_text_drag(None)
        if (b - a).manhattanLength() >= 3:
            if tool == "select" and mode == "box" and end_i == self.index:
                # a box drawn from empty space selects the markups inside it
                box = pymupdf.Rect(start_pt, self.to_pdf(b)).normalize()
                if ctrl_held(e):
                    self.view.hold_others(self.index)   # (other pages' selection stays)
                if self.view.select_in_box(self.index, box, add=ctrl_held(e)) or ctrl_held(e):
                    return
            self.view.apply_text_span("select" if tool == "hand" else tool,
                                      (self.index, start_pt), (end_i, end_pt), box=marquee)

    def finish_poly(self, cancel=False):
        pts, self._poly, self._poly_hover = self._poly, [], None
        self.update()
        tool = self.view.tool
        self._dim_press = None
        if cancel or len(pts) < 2 or (tool in ("polygon", "m_angle", "m_volume", "arc", "m_dim",
                                               "space", "m_cutout") and len(pts) < 3):
            return
        self.view.apply_poly(self.index, tool, [self.to_pdf(q) for q in pts])

    def mouseDoubleClickEvent(self, e):
        if self._gone():
            return                      # (its tab is closing: the document is closed)
        if cad_grips.double_click(self, e):
            return                      # (CAD mode: the click that places a hot grip)
        if e.button() == Qt.LeftButton and cad_draw.finish(self, e):
            return      # (CAD mode: a quick second click near the first ends the shape)
        if cad_select.double_click(self, e):
            return                          # (CAD selection: taken as a click, see there)
        cad_select.cancel(self.view)        # (a double-click selects a word: no box after it)
        if self.view.tool == "edittext" and e.button() == Qt.LeftButton:
            # (a click selects the text, a double-click types in it: Alt+double-click, the
            # line only; off text, new text there, as a click: its second press closed the
            # empty box the first click opened)
            pdf = self.to_pdf(e.position())
            if self.view.text_line_rect(self.index, pdf) is None:
                self._obj_edit = None
                self.view.add_text_at(self.index, pdf)
                return
            self._obj_edit = None
            self.view.clear_object_selection()
            self.view.edit_text_at(self.index, self.to_pdf(e.position()),
                                   one_line=alt_held(e))
            return
        if self.view.tool == "m_dim":
            # two quick clicks are two of its points (a click on the last point adds none)
            pos = e.position()
            if self.view.tool in SNAP_TOOLS:
                pos = self._snap(pos, e)
            if self._poly and (pos - self._poly[-1]).manhattanLength() >= cad_draw.SAME_PX:
                if shift_held(e):
                    pos = snap45(self._poly[-1], pos)
                self._poly.append(pos)
                self._dim_press = None
                if len(self._poly) >= 3:
                    self.finish_poly()
                else:
                    self._dim_status()
                    self.update()
            return
        if self.view.tool in POLY_TOOLS:
            # the double-click's first press already added this point
            self.finish_poly()
            return
        if self.view.tool in FORM_TOOLS:
            xref = self.view.widget_at(self.index, self.to_pdf(e.position()))
            if xref is not None:
                self.view.edit_field_properties(self.index, xref)
            return
        if self.view.tool == "select" and not self.view.read_only:
            xref = self.view.widget_at(self.index, self.to_pdf(e.position()))
            if xref is not None and self.view.is_signature_field(self.index, xref):
                self.view.clear_selection()
                self.view.fill_field(self.index, xref)      # (a click selected it: sign it)
                return
        if self.view.tool == "dot":
            if self._placed_dot:
                # the first click placed this dot, which stays selected as drawn (1.11): the
                # second click of the double-click mustn't open its text as on a chosen dot
                self._placed_dot = False
                return
            # the first click selected a dot (it didn't place one): the second edits its text
            pdf = self.to_pdf(e.position())
            xref = self.view.annot_at(self.index, pdf)
            selection = self.view.selection
            on_selected = (xref is not None and selection is not None
                           and selection[0] == self.index
                           and xref in self.view.selected_xrefs())
            if on_selected:
                self.view.edit_annot_text(self.index, xref)
            return
        if self.view.tool == "hand":
            # (view only: a file attached to the page opens; nothing is edited or selected)
            pdf = self.to_pdf(e.position())
            xref = self.view.annot_at(self.index, pdf)
            if xref is not None and self.view.is_attachment(self.index, xref):
                self.view.edit_annot_at(self.index, pdf)
            return
        if self.view.tool == "select":
            card = self._card_at(e.position())
            pdf = self.to_pdf(e.position())
            if card is not None:
                self.view.edit_annot_text(self.index, card)
            elif self.view.annot_at(self.index, pdf) is not None:
                self.view.edit_annot_at(self.index, pdf)
            else:
                self._select_word(pdf, e)
        elif self.view.tool in TEXT_TOOLS:
            self._select_word(self.to_pdf(e.position()), e)

    BOX_LOOKS = {"trimbox": (QColor(0, 150, 60), Qt.DashLine),
                 "bleedbox": (QColor(220, 30, 30), Qt.DashLine),
                 "artbox": (QColor(30, 90, 220), Qt.DotLine)}

    def _paint_page_boxes(self, p, page):
        """View > Show page boxes: the trim (green), bleed (red) and art (blue) boxes the page
        has, each named inside one of its own corners (they're often only points apart: the
        names would cover each other at the same corner) (on screen only)."""
        # (their own words: "Trim" alone is also the CAD tab's command, a verb in Spanish)
        names = {"trimbox": tr("Trim box"), "bleedbox": tr("Bleed box"), "artbox": tr("Art box")}
        f = p.font()
        f.setPointSizeF(max(6.0, f.pointSizeF() * 0.8))
        p.setFont(f)
        p.setBrush(Qt.NoBrush)
        for which, r in self.view.page_boxes_shown(self.index):
            color, style = self.BOX_LOOKS[which]
            sr = self.to_screen(r, page)
            p.setPen(QPen(color, 1.2, style))
            p.drawRect(sr)
            p.setPen(color)
            at = {"trimbox": Qt.AlignLeft | Qt.AlignTop, "bleedbox": Qt.AlignRight | Qt.AlignTop,
                  "artbox": Qt.AlignLeft | Qt.AlignBottom}[which]
            p.drawText(sr.adjusted(4, 2, -4, -2), int(at), names[which])

    def _paint_scale_bar(self, p):
        """View > Show scale bar: the page's graphic scale at its bottom left corner (on
        screen only; the picture is made once per page and zoom, see scale_bar_pixmap)."""
        dpr = self.devicePixelRatioF()
        area = self.page_area()
        pm = self.view.scale_bar_pixmap(self.index, dpr, int(area.width()))
        if pm is None:
            return
        from .scale_display import BAR_MARGIN
        h = pm.height() / dpr
        p.drawPixmap(QPointF(area.x() + BAR_MARGIN, round(area.bottom() - h - BAR_MARGIN)), pm)

    def _select_word(self, pdf, e):
        """Double-click: select the word under the pointer (a third click selects the line)."""
        word = self.view.word_at(self.index, pdf)
        self._drag_start = self._drag_now = None
        self._text_sel = None
        self.view._set_text_drag(None)
        if word:
            self.view.set_text_selection(self.index, word)
        else:
            self.view.clear_text_selection()
        import time
        self._dbl_click = (time.monotonic(), e.position().toPoint())

    def _triple_click(self, e):
        """True (and the line under the pointer selected) when this press follows a
        double-click closely enough to be the third click."""
        import time
        last = getattr(self, "_dbl_click", None)
        if last is None:
            return False
        t, pos = last
        self._dbl_click = None
        if time.monotonic() - t > QApplication.doubleClickInterval() / 1000 or \
                (e.position().toPoint() - pos).manhattanLength() > 6:
            return False
        line = self.view.line_at(self.index, self.to_pdf(e.position()))
        if line:
            self.view.set_text_selection(self.index, line)
        return bool(line)

    def enterEvent(self, e):
        # (the gray around the pages shows the cursor of the page it hands the pointer to,
        # _Canvas.mouseMoveEvent; here that one would show through wherever this page has
        # none of its own, a text cursor on blank paper)
        canvas = self.parentWidget()
        if canvas is not None and canvas is not self.view.viewport():
            canvas.unsetCursor()
        super().enterEvent(e)

    def leaveEvent(self, e):
        if not self._gone():
            self.view.pointer_left()
        cad_select.clear_rollover(self)
        if self._obj_hover is not None:
            self._obj_hover = None
            self.update()
        self._poly_hover = None
        if self._snap_mark is not None or self._snap_guides:
            self._snap_mark = None
            self._snap_guides = []
            self.update()
        if self._ghost is not None:
            self._ghost = None
            self.update()
        if self._fit_hover is not None:
            self._fit_hover = None
            self.update()
        if self._hover is not None:
            self._hover = None
            self.update()
