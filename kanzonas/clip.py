"""The app's clipboard for markups and pages (text and pictures use the Windows clipboard).

When markups or pages are copied, a marker is put on the system clipboard too; Paste uses
our payload only while that marker is still there, so copying text in another program and
pasting here pastes that text, as you'd expect.
"""

import itertools

from PySide6.QtCore import QMimeData
from PySide6.QtGui import QGuiApplication

MIME = "application/x-kanzonaspdf"
_ids = itertools.count(1)
_state = {"kind": None, "payload": None, "id": None}


def _release():
    """Before Qt shuts down, swap our custom clipboard data for plain text: PySide crashes at
    exit while the clipboard still holds a QMimeData created from Python."""
    try:
        cb = QGuiApplication.clipboard()
        md = cb.mimeData()
        if md is not None and md.hasFormat(MIME):
            cb.setText(md.text())
    except Exception:
        pass  # (Qt's clipboard already gone at exit: nothing to swap)


IMAGE = "application/x-qt-image"


class _Drawn(QMimeData):
    """Clipboard data with a picture drawn only when a program asks for it (Qt asks the
    QMimeData when another program pastes, on Windows and Linux alike): Capture area's
    picture of a scanned sheet took most of its time to draw."""

    def __init__(self, draw):
        super().__init__()
        self._draw = draw

    def formats(self):
        out = list(super().formats())
        return out if IMAGE in out else out + [IMAGE]

    def hasFormat(self, mime):
        return mime == IMAGE or super().hasFormat(mime)

    def retrieveData(self, mime, kind):
        if mime == IMAGE:
            try:
                return self._draw()
            except Exception:
                return None             # (nothing to give: the paste there gets no picture)
        return super().retrieveData(mime, kind)


def put(kind, payload, text="", image=None):
    """kind: 'markups' (list of models), 'pages' (PDF bytes) or 'capture' (picture of an
    area). image: a QImage also offered to other programs, or a function drawing it when one
    asks for it."""
    if not _state.get("hooked"):
        import atexit
        from PySide6.QtCore import QCoreApplication
        app = QCoreApplication.instance()
        if app is not None:
            app.aboutToQuit.connect(_release)
        atexit.register(_release)
        _state["hooked"] = True
    cid = str(next(_ids))
    _state.update(kind=kind, payload=payload, id=cid)
    md = _Drawn(image) if callable(image) else QMimeData()
    md.setData(MIME, f"{kind}:{cid}".encode())
    if text:
        md.setText(text)
    if image is not None and not callable(image):
        md.setImageData(image)
    QGuiApplication.clipboard().setMimeData(md)


def get():
    """(kind, payload) for our own markups/pages on the clipboard, else (None, None)."""
    md = QGuiApplication.clipboard().mimeData()
    if md is None or not md.hasFormat(MIME):
        return None, None
    # (another program may have put anything under our format: not ours, then)
    kind, _sep, cid = bytes(md.data(MIME)).decode("utf-8", "replace").partition(":")
    if cid != _state["id"]:
        return None, None
    return kind, _state["payload"]
