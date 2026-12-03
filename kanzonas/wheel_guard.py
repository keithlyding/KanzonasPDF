"""The mouse wheel scrolls, it doesn't change settings: over a dropdown or a number box with
up and down arrows, it scrolls what they're in (the window, a panel, a dialog) and leaves
their value alone (the owner, 3 Dec 2026: "No app that I ever use works this way, and it
causes things to get changed unintentionally"). Clicking, the arrow keys and the arrows
still change them; an open dropdown's list still scrolls.

install() puts the guard on the application, for every window and dialog.
"""

from PySide6.QtCore import QEvent, QObject, QPointF
from PySide6.QtGui import QWheelEvent
from PySide6.QtWidgets import QAbstractSpinBox, QApplication, QComboBox


class WheelGuard(QObject):
    def eventFilter(self, obj, e):
        if e.type() != QEvent.Wheel or not isinstance(obj, (QComboBox, QAbstractSpinBox)):
            return False
        # the same turn of the wheel for what they're in, up to the first that takes it (a
        # wheel event sent from here isn't handed on up by Qt, as the mouse's own one is)
        w, pos = obj, e.position().toPoint()
        while not w.isWindow() and w.parentWidget() is not None:
            pos = w.mapToParent(pos)
            w = w.parentWidget()
            ev = QWheelEvent(QPointF(pos), e.globalPosition(), e.pixelDelta(), e.angleDelta(),
                             e.buttons(), e.modifiers(), e.phase(), e.inverted())
            ev.ignore()
            if QApplication.sendEvent(w, ev) and ev.isAccepted():
                break
        return True


_guard = None


def install(app=None):
    """Once per application (again: nothing more)."""
    global _guard
    app = app or QApplication.instance()
    if app is None or _guard is not None:
        return _guard
    _guard = WheelGuard(app)
    app.installEventFilter(_guard)
    return _guard
