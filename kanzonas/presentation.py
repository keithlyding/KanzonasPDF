"""View > Presentation (F5): the document's pages one at a time, each fitted to the whole
screen on black, for showing to an audience.

Next page: click, Space, Right / Down arrow, Page Down, Enter, N. Previous: right-click,
Backspace, Left / Up arrow, Page Up, P. Home / End: first / last page; a page number and
Enter goes there. B (or .) turns the screen black and W (or ,) white, until any key. L shows a
laser pointer: a red dot where the mouse is. Escape ends the presentation, back at the page
shown.

A click on a link follows it (the pointer is a hand over one): to a page of the document, then
Alt+Left goes back to where it was and Alt+Right forward again; a web address opens in the
browser (asked first, as in the window); a link to another file ends the presentation and is
followed in the window. (A click on a link turned the page instead: MrWorldAr, #179, 10 Dec
2026.)

Zoom (the owner, 11 Dec 2026: "If they show a pdf in fullscreen, it would be nice if they
could control minor things"): Ctrl+wheel zooms in and out where the pointer is, Ctrl+plus and
Ctrl+minus at the middle of the screen, Ctrl+0 fits the page again, and so does turning the
page. Zoomed in, a drag moves the page and a click without dragging still turns the page or
follows a link.

The pages are drawn here with PyMuPDF, fitted to the screen, the page shown and the next one
kept (the next one drawn while the current one is on screen), so a page turns at once. Zoomed
in, the fitted picture is shown enlarged at once and the part on screen is drawn sharp a moment
after the zoom or the drag stops (only that part: a whole page at 8 times would be hundreds of
megabytes)."""

from collections import OrderedDict

import pymupdf
import shiboken6
from PySide6.QtCore import Qt, QTimer, QPointF, QRectF, Signal
from PySide6.QtGui import QColor, QImage, QPainter, QPixmap, QRadialGradient, QCursor
from PySide6.QtWidgets import QWidget

from .i18n import tr

KEEP = 4                # pages kept drawn
MAX_ZOOM = 8.0          # times the fitted size
ZOOM_STEP = 1.25        # a wheel notch, Ctrl+plus or Ctrl+minus
DRAG = 4                # px the pointer moves before a press is a drag, not a click


class Presentation(QWidget):
    finished = Signal(int)          # the page shown last (to go back to)

    NEXT = (Qt.Key_Space, Qt.Key_Right, Qt.Key_Down, Qt.Key_PageDown, Qt.Key_Return,
            Qt.Key_Enter, Qt.Key_N)
    PREV = (Qt.Key_Backspace, Qt.Key_Left, Qt.Key_Up, Qt.Key_PageUp, Qt.Key_P)

    def __init__(self, view, page=0, screen=None):
        super().__init__(None, Qt.Window | Qt.FramelessWindowHint)
        self.setAttribute(Qt.WA_DeleteOnClose)
        self.setWindowTitle(tr("Presentation"))
        self.view = view
        self.page = max(0, min(page, view.doc.page_count - 1))
        self.blank = None           # None, "black" or "white"
        self.laser = False
        self._typed = ""            # a page number being typed
        self._back = []             # pages left by following a link (Alt+Left)
        self._forward = []          # and gone back from (Alt+Right)
        self._cache = OrderedDict()
        self._laser_at = None
        self.zoom = 1.0             # times the fitted size
        self._origin = None         # zoomed in: where the page's top left is on the screen
        self._sharp = None          # zoomed in: (key, pixmap, where) of the part on screen
        self._press = None          # zoomed in: (where the left button went down, origin)
        self._dragged = False
        self.setMouseTracking(True)
        self.setFocusPolicy(Qt.StrongFocus)
        self.setStyleSheet("background: black;")
        self._hide_timer = QTimer(self, singleShot=True, interval=2000)
        self._hide_timer.timeout.connect(self._hide_cursor)
        self._ahead = QTimer(self, singleShot=True, interval=30)
        self._ahead.timeout.connect(self._draw_ahead)
        self._sharpen = QTimer(self, singleShot=True, interval=80)
        self._sharpen.timeout.connect(self._draw_sharp)
        if screen is not None:
            self.setScreen(screen)
            self.setGeometry(screen.geometry())
        view.destroyed.connect(self.close)
        # (the document edited in the window meanwhile, a second screen showing it: the
        # pages drawn again as they are now)
        view.documentChanged.connect(self._doc_changed)
        view.structureChanged.connect(self._doc_changed)

    def start(self):
        self.showFullScreen()
        self.raise_()
        self.activateWindow()
        self.setFocus()
        self._hide_timer.start()

    # ---- pages ---------------------------------------------------------------------
    @property
    def doc(self):
        """The document the window shows now, None once it's closed. (Never one kept from
        the start: Apply redactions, Undo or Reload replace the window's document object, and
        the one from before, kept for undo, still holds what was redacted.)"""
        v = self.view
        doc = getattr(v, "doc", None) if shiboken6.isValid(v) else None
        return None if doc is None or doc.is_closed else doc

    def _page_rect(self):
        """The shown page's rect (as shown: turned), or None."""
        doc = self.doc
        if doc is None or not 0 <= self.page < doc.page_count:
            return None
        return doc[self.page].rect

    def _render(self, page, scale, clip=None):
        """A QPixmap of page (or of clip on it, in the page's shown points) at scale screen
        px per point, or None."""
        dpr = self.devicePixelRatioF()
        try:
            pix = page.get_pixmap(matrix=pymupdf.Matrix(scale * dpr, scale * dpr), clip=clip,
                                  alpha=False,
                                  annots=bool(getattr(self.view, "show_markups", True)))
        except Exception:
            return None                     # (a page MuPDF can't draw: left black)
        img = QImage(pix.samples, pix.width, pix.height, pix.stride, QImage.Format_RGB888)
        pm = QPixmap.fromImage(img.copy())
        pm.setDevicePixelRatio(dpr)
        return pm

    def _pixmap(self, index):
        dpr = self.devicePixelRatioF()
        size = (self.width(), self.height(), dpr)
        key = (index, size)
        pm = self._cache.get(key)
        if pm is not None:
            self._cache.move_to_end(key)
            return pm
        doc = self.doc
        if doc is None or not 0 <= index < doc.page_count:
            return None
        page = doc[index]
        r = page.rect
        pm = self._render(page, min(self.width() / max(r.width, 1),
                                    self.height() / max(r.height, 1)))
        if pm is None:
            return None
        self._cache[key] = pm
        while len(self._cache) > KEEP:
            self._cache.popitem(last=False)
        return pm

    def _doc_changed(self):
        self._cache.clear()
        self._sharp = None
        doc = self.doc
        if doc is not None:
            self.page = max(0, min(self.page, doc.page_count - 1))
        if self.zoom > 1:
            self._origin = self._clamped(self._origin, self._scale())
            self._sharpen.start()
        self.update()

    def _draw_ahead(self):
        doc = self.doc
        if doc is not None and self.page + 1 < doc.page_count:
            self._pixmap(self.page + 1)

    def go(self, index):
        doc = self.doc
        if doc is None:
            return
        index = max(0, min(index, doc.page_count - 1))
        if index != self.page:
            self.page = index
        self.blank = None
        self._fit()
        self.update()
        self._ahead.start()

    # ---- zoom ----------------------------------------------------------------------
    def _fit_scale(self):
        r = self._page_rect()
        if r is None:
            return 1.0
        return min(self.width() / max(r.width, 1), self.height() / max(r.height, 1))

    def _scale(self):
        """Screen px per point of the page as shown now."""
        return self._fit_scale() * self.zoom

    def _place(self):
        """(where the page's top left is on the screen, px per point)."""
        s = self._scale()
        if self.zoom > 1 and self._origin is not None:
            return self._origin, s
        r = self._page_rect()
        if r is None:
            return QPointF(0, 0), s
        return QPointF((self.width() - r.width * s) / 2, (self.height() - r.height * s) / 2), s

    def _clamped(self, origin, s):
        """origin moved so the page leaves no black where it's larger than the screen, and
        is centered where it's smaller."""
        r = self._page_rect()
        if r is None or origin is None:
            return origin
        out = []
        for o, length, room in ((origin.x(), r.width * s, self.width()),
                                (origin.y(), r.height * s, self.height())):
            out.append((room - length) / 2 if length <= room else
                       max(room - length, min(0.0, o)))
        return QPointF(*out)

    def _fit(self):
        self.zoom = 1.0
        self._origin = None
        self._sharp = None
        self._press = None

    def zoom_at(self, factor, at=None):
        """Zoom by factor (from the fitted size up to MAX_ZOOM times) keeping the point of
        the page under at (screen px; the middle of the screen by default) where it is."""
        if self._page_rect() is None or self.blank:
            return
        at = QPointF(self.width() / 2, self.height() / 2) if at is None else QPointF(at)
        new = max(1.0, min(MAX_ZOOM, self.zoom * factor))
        if new == self.zoom:
            return
        origin, s = self._place()
        pt = (at - origin) / s
        if new == 1.0:
            self._fit()
        else:
            self.zoom = new
            self._origin = self._clamped(at - pt * self._scale(), self._scale())
            self._sharpen.start()
        self.update()

    def _draw_sharp(self):
        """Draw the part of the page on the screen at the zoom (the enlarged fitted picture
        is shown meanwhile)."""
        if self.zoom <= 1 or self._origin is None:
            return
        doc = self.doc
        r = self._page_rect()
        if doc is None or r is None:
            return
        origin, s = self._place()
        seen = pymupdf.Rect(-origin.x() / s, -origin.y() / s,
                            (self.width() - origin.x()) / s,
                            (self.height() - origin.y()) / s) & r
        if seen.is_empty:
            return
        pm = self._render(doc[self.page], s, seen)
        if pm is None:
            return
        self._sharp = (self._sharp_key(), pm,
                       QPointF(origin.x() + seen.x0 * s, origin.y() + seen.y0 * s))
        self.update()

    def _sharp_key(self):
        o = self._origin or QPointF()
        return (self.page, round(self.zoom, 4), round(o.x(), 1), round(o.y(), 1),
                self.width(), self.height())

    # ---- drawing -------------------------------------------------------------------
    def paintEvent(self, e):
        p = QPainter(self)
        if self.blank:
            p.fillRect(self.rect(), Qt.black if self.blank == "black" else Qt.white)
            return
        p.fillRect(self.rect(), Qt.black)
        doc = self.doc
        if doc is None or self.page >= doc.page_count:
            return
        pm = self._pixmap(self.page)
        if pm is not None:
            w = pm.width() / pm.devicePixelRatio()
            h = pm.height() / pm.devicePixelRatio()
            if self.zoom > 1:
                origin, _s = self._place()
                p.setRenderHint(QPainter.SmoothPixmapTransform)
                p.drawPixmap(QRectF(origin.x(), origin.y(), w * self.zoom, h * self.zoom), pm,
                             QRectF(0, 0, pm.width(), pm.height()))
                if self._sharp is not None and self._sharp[0] == self._sharp_key():
                    p.drawPixmap(self._sharp[2], self._sharp[1])
            else:
                p.drawPixmap(QPointF((self.width() - w) / 2, (self.height() - h) / 2), pm)
        if self.laser and self._laser_at is not None:
            c = self._laser_at
            g = QRadialGradient(c, 14)
            g.setColorAt(0, QColor(255, 40, 40, 255))
            g.setColorAt(0.35, QColor(255, 0, 0, 220))
            g.setColorAt(1, QColor(255, 0, 0, 0))
            p.setRenderHint(QPainter.Antialiasing)
            p.setPen(Qt.NoPen)
            p.setBrush(g)
            p.drawEllipse(c, 14, 14)

    # ---- links -------------------------------------------------------------------------
    def _shown_point(self, pos):
        """The point of the page as shown (turned, as the links' rects are) under widget
        position pos, or None off the page."""
        r = self._page_rect()
        if r is None or self.blank:
            return None
        origin, s = self._place()
        pt = pymupdf.Point((pos.x() - origin.x()) / s, (pos.y() - origin.y()) / s)
        return pt if pt in r else None

    def link_at(self, pos):
        """The link under widget position pos, or None."""
        pt = self._shown_point(pos)
        view = self.view
        if pt is None or not shiboken6.isValid(view):
            return None
        try:
            return view.link_at(self.page, pt * self.doc[self.page].derotation_matrix)
        except Exception:
            return None                     # (the document changed under it: no link)

    def follow(self, link):
        """A click on link."""
        k = link.get("kind")
        doc = self.doc
        if doc is None:
            return
        target = None
        if k in (pymupdf.LINK_GOTO, pymupdf.LINK_NAMED) and link.get("page", -1) >= 0:
            target = link["page"]
        elif k == pymupdf.LINK_NAMED:
            target = {"nextpage": self.page + 1, "prevpage": self.page - 1, "firstpage": 0,
                      "lastpage": doc.page_count - 1}.get((link.get("name") or "").lower())
        if target is not None:
            if 0 <= target < doc.page_count and target != self.page:
                self._back.append(self.page)
                self._forward.clear()
                self.go(target)
            return
        if k == pymupdf.LINK_URI:
            uri = (link.get("uri") or "").strip()
            if uri.lower().startswith(self.view.WEB_SCHEMES):
                from PySide6.QtCore import QUrl
                from PySide6.QtGui import QDesktopServices
                self.setCursor(Qt.ArrowCursor)
                if self.view._confirm_web(uri, self):
                    QDesktopServices.openUrl(QUrl(uri))
                return
        # (another file, or an address the window explains it won't open: shown there)
        view = self.view
        self.close()
        view.follow_link(link)

    def _travel(self, source, dest):
        doc = self.doc
        while source and doc is not None:
            page = source.pop()
            if 0 <= page < doc.page_count and page != self.page:
                dest.append(self.page)
                self.go(page)
                return

    # ---- keys and mouse ----------------------------------------------------------------
    def keyPressEvent(self, e):
        k = e.key()
        mods = e.modifiers() & ~Qt.KeypadModifier
        if k == Qt.Key_Escape:
            self.close()
            return
        if mods & Qt.AltModifier and k in (Qt.Key_Left, Qt.Key_Right):
            self.blank = None
            if k == Qt.Key_Left:
                self._travel(self._back, self._forward)
            else:
                self._travel(self._forward, self._back)
            self.update()
            return
        if mods & Qt.ControlModifier and k in (Qt.Key_Plus, Qt.Key_Equal, Qt.Key_Minus,
                                               Qt.Key_0):
            self._typed = ""
            if k == Qt.Key_0:
                self._fit()
                self.update()
            else:
                self.zoom_at(1 / ZOOM_STEP if k == Qt.Key_Minus else ZOOM_STEP)
            return
        if self.blank and k not in (Qt.Key_B, Qt.Key_W, Qt.Key_Period, Qt.Key_Comma):
            self.blank = None               # (any key brings the page back)
            self.update()
            return
        if Qt.Key_0 <= k <= Qt.Key_9:
            self._typed += chr(k)
            return
        if k in (Qt.Key_Return, Qt.Key_Enter) and self._typed:
            n, self._typed = int(self._typed), ""
            self.go(n - 1)
            return
        self._typed = ""
        if k in (Qt.Key_B, Qt.Key_Period):
            self.blank = None if self.blank == "black" else "black"
            self.update()
        elif k in (Qt.Key_W, Qt.Key_Comma):
            self.blank = None if self.blank == "white" else "white"
            self.update()
        elif k == Qt.Key_L:
            self.laser = not self.laser
            self._laser_at = QPointF(self.mapFromGlobal(QCursor.pos())) if self.laser else None
            self.setCursor(Qt.BlankCursor if self.laser else Qt.ArrowCursor)
            self.update()
        elif k in self.NEXT:
            self.go(self.page + 1)
        elif k in self.PREV:
            self.go(self.page - 1)
        elif k == Qt.Key_Home:
            self.go(0)
        elif k == Qt.Key_End:
            self.go(10 ** 9)                # (go keeps it to the last page)
        else:
            super().keyPressEvent(e)

    def _click(self, pos):
        """A left click (not a drag): follow the link there, or turn the page."""
        link = None if self.laser else self.link_at(pos)
        if link is not None:
            self.follow(link)
        else:
            self.go(self.page + 1)

    def mousePressEvent(self, e):
        if self.blank:
            self.blank = None
            self.update()
        elif e.button() == Qt.LeftButton:
            if self.zoom > 1:
                # (zoomed in: a drag moves the page; what a click does waits for the release)
                self._press = (e.position(), QPointF(self._origin))
                self._dragged = False
            else:
                self._click(e.position())
        elif e.button() == Qt.RightButton:
            self.go(self.page - 1)

    def mouseReleaseEvent(self, e):
        if e.button() == Qt.LeftButton and self._press is not None:
            press, self._press = self._press, None
            if self._dragged:
                self._dragged = False
                self.unsetCursor()
                self._sharpen.start()
            else:
                self._click(press[0])

    def wheelEvent(self, e):
        dy = e.angleDelta().y()
        if not dy:
            return
        if e.modifiers() & Qt.ControlModifier:
            self.zoom_at(ZOOM_STEP ** (dy / 120), e.position())
        else:
            self.go(self.page + (1 if dy < 0 else -1))

    def mouseMoveEvent(self, e):
        if self._press is not None and e.buttons() & Qt.LeftButton:
            start, origin = self._press
            d = e.position() - start
            if self._dragged or abs(d.x()) + abs(d.y()) > DRAG:
                self._dragged = True
                self.setCursor(Qt.ClosedHandCursor)
                self._origin = self._clamped(origin + d, self._scale())
                self.update()
                return
        if self.laser:
            old = self._laser_at
            self._laser_at = e.position()
            for c in (old, self._laser_at):
                if c is not None:
                    self.update(QRectF(c.x() - 16, c.y() - 16, 32, 32).toAlignedRect())
            return
        if self.link_at(e.position()) is not None:
            self.setCursor(Qt.PointingHandCursor)
        else:
            self.unsetCursor()
        self._hide_timer.start()

    def _hide_cursor(self):
        if not self.laser and self._press is None:
            self.setCursor(Qt.BlankCursor)

    def closeEvent(self, e):
        self._cache.clear()
        self._sharp = None
        self.finished.emit(self.page)
        super().closeEvent(e)
