"""Saved signature and initials, for each person signing on this computer.

The images are stored in the user's app-data folder. With a PIN set they're encrypted
(PBKDF2-derived key, SHAKE-256 keystream, HMAC check) so other people using the same
Windows account can't simply copy the files and reuse them.

Several people can keep theirs (the owner, 3 Dec 2026: "Both myself and my wife use the same
home computer, and we would both need our signatures (and initials saved)"): each person has
a signature, initials and PIN of their own, and the one signing is chosen with Signing as
(Protect). The first person's files are the folder's own (as before there were people), each
other person's are in a folder of their own.

When placed, a signature is written into the page content as an image (plus the date),
not as a movable annotation, so it can't be dragged or restyled like markup.
"""

import base64
import hashlib
import hmac
import json
import os
import secrets
from datetime import date

from PySide6.QtCore import Qt, QRectF, QBuffer, QIODevice, QByteArray
from PySide6.QtGui import QImage, QPainter, QPen, QColor, QPainterPath
from PySide6.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QPushButton, QLabel,
                               QWidget, QFileDialog, QInputDialog, QLineEdit, QMessageBox,
                               QComboBox, QCheckBox, QSlider)

from .i18n import tr

KINDS = ("signature", "initials")
DATE_FORMATS = ["%m/%d/%Y", "%d/%m/%Y", "%Y-%m-%d", "%B %d, %Y"]


def _dir():
    from . import paths
    return paths.data_dir("signatures")


def _meta_path():
    return os.path.join(_dir(), "settings.json")


def load_meta():
    try:
        with open(_meta_path(), "r", encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return {}


def save_meta(meta):
    with open(_meta_path(), "w", encoding="utf-8") as f:
        json.dump(meta, f)


# ---- encryption (stdlib only) ------------------------------------------------------
def _derive(pin, salt):
    return hashlib.pbkdf2_hmac("sha256", pin.encode("utf-8"), salt, 200_000, dklen=64)


def _xor_stream(key, nonce, data):
    stream = hashlib.shake_256(key + nonce).digest(len(data))
    return bytes(a ^ b for a, b in zip(data, stream))


def _encrypt(pin, data):
    salt, nonce = secrets.token_bytes(16), secrets.token_bytes(16)
    k = _derive(pin, salt)
    ct = _xor_stream(k[:32], nonce, data)
    tag = hmac.new(k[32:], nonce + ct, hashlib.sha256).digest()
    return b"KZS1" + salt + nonce + tag + ct


def _decrypt(pin, blob):
    if not blob.startswith(b"KZS1"):
        raise ValueError(tr("not an encrypted signature"))
    salt, nonce, tag, ct = blob[4:20], blob[20:36], blob[36:68], blob[68:]
    k = _derive(pin, salt)
    if not hmac.compare_digest(tag, hmac.new(k[32:], nonce + ct, hashlib.sha256).digest()):
        raise ValueError(tr("wrong PIN"))
    return _xor_stream(k[:32], nonce, ct)


# ---- people --------------------------------------------------------------------------
FIRST = ""          # the first person's id: the files in the folder itself


def _others(meta):
    return [p for p in meta.get("people", []) if isinstance(p, dict) and p.get("id")]


def people():
    """The ids of everyone with a signature here, the first person first."""
    return [FIRST] + [p["id"] for p in _others(load_meta())]


def current():
    """The id of the person signing now (Signing as)."""
    who = load_meta().get("signer", FIRST)
    return who if who in people() else FIRST


def set_current(who):
    meta = load_meta()
    meta["signer"] = who
    save_meta(meta)


def _record(meta, who):
    """Where who's name and PIN check are kept: the settings themselves for the first person,
    else their entry in the list of people."""
    if who == FIRST:
        return meta
    for p in _others(meta):
        if p["id"] == who:
            return p
    raise KeyError(who)


def name(who=None):
    """The person's name; the first person's is the author name until they give one."""
    who = current() if who is None else who
    try:
        n = _record(load_meta(), who).get("name", "")
    except KeyError:
        n = ""
    if not n and who == FIRST:
        from . import annotations
        n = annotations.author()
    return n or tr("Me")


def add_person(person_name):
    meta = load_meta()
    who = "p" + secrets.token_hex(4)
    meta.setdefault("people", []).append({"id": who, "name": person_name})
    save_meta(meta)
    return who


def rename_person(who, person_name):
    meta = load_meta()
    _record(meta, who)["name"] = person_name
    save_meta(meta)


def remove_person(who):
    """Forget a person (not the first) and delete their signature and initials."""
    import shutil
    if who == FIRST:
        raise ValueError(who)
    meta = load_meta()
    meta["people"] = [p for p in _others(meta) if p["id"] != who]
    if meta.get("signer") == who:
        meta["signer"] = FIRST
    save_meta(meta)
    Session.pins.pop(who, None)
    shutil.rmtree(os.path.join(_dir(), who), ignore_errors=True)


def _who(who):
    return current() if who is None else who


def has_pin(who=None):
    try:
        return bool(_record(load_meta(), _who(who)).get("pin_check"))
    except KeyError:
        return False


def _pin_ok(pin, who=None):
    try:
        check = _record(load_meta(), _who(who)).get("pin_check")
    except KeyError:
        return False
    if not check:
        return True
    try:
        _decrypt(pin, base64.b64decode(check))
        return True
    except ValueError:
        return False


# ---- storage -----------------------------------------------------------------------
def _path(kind, who=None):
    who = _who(who)
    if who == FIRST:
        return os.path.join(_dir(), kind + ".kzsig")
    folder = os.path.join(_dir(), who)
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, kind + ".kzsig")


def exists(kind, who=None):
    return os.path.exists(_path(kind, who))


def store(kind, png_bytes, pin=None, who=None):
    data = _encrypt(pin, png_bytes) if pin else png_bytes
    with open(_path(kind, who), "wb") as f:
        f.write(data)


def load(kind, pin=None, who=None):
    """PNG bytes, or raises ValueError('PIN required' / 'wrong PIN')."""
    with open(_path(kind, who), "rb") as f:
        blob = f.read()
    if blob.startswith(b"KZS1"):
        if not pin:
            raise ValueError(tr("PIN required"))
        return _decrypt(pin, blob)
    return blob


def set_pin(new_pin, old_pin=None, who=None):
    """Re-encrypt the person's stored images with a new PIN ('' removes the PIN)."""
    who = _who(who)
    images = {k: load(k, old_pin, who) for k in KINDS if exists(k, who)}
    meta = load_meta()
    rec = _record(meta, who)
    if new_pin:
        rec["pin_check"] = base64.b64encode(_encrypt(new_pin, b"ok")).decode()
    else:
        rec.pop("pin_check", None)
    save_meta(meta)
    for k, png in images.items():
        store(k, png, new_pin or None, who)


def date_format():
    fmt = load_meta().get("date_format", DATE_FORMATS[0])
    return fmt if fmt in DATE_FORMATS else DATE_FORMATS[0]


def set_date_format(fmt):
    meta = load_meta()
    meta["date_format"] = fmt
    save_meta(meta)


def date_text():
    """Today's date in the chosen format (the Date tool; Preferences > You)."""
    return date.today().strftime(date_format())


# ---- image helpers ----------------------------------------------------------------
def qimage_to_png(img):
    ba = QByteArray()
    buf = QBuffer(ba)
    buf.open(QIODevice.WriteOnly)
    img.save(buf, "PNG")
    return bytes(ba)


def clean_scan(img, threshold=200, ink=None):
    """Photo/scan of a signature -> transparent background, cropped to the ink.
    Pixels lighter than threshold become transparent; ink can be recolored."""
    import numpy as np
    img = img.convertToFormat(QImage.Format_RGBA8888)
    w, h = img.width(), img.height()
    arr = np.frombuffer(img.constBits(), np.uint8).reshape(h, img.bytesPerLine())[:, :w * 4]
    arr = arr.reshape(h, w, 4).astype(np.float32)
    lum = 0.299 * arr[..., 0] + 0.587 * arr[..., 1] + 0.114 * arr[..., 2]
    alpha = np.clip((threshold - lum) / max(1.0, threshold * 0.5), 0, 1) * 255
    alpha[lum >= threshold] = 0
    alpha[(alpha > 0) & (alpha < 40)] = 40
    out = arr.copy()
    if ink:
        c = QColor(ink)
        out[..., 0], out[..., 1], out[..., 2] = c.red(), c.green(), c.blue()
    out[..., 3] = alpha
    out = np.ascontiguousarray(out.astype(np.uint8))
    res = QImage(out.data, w, h, w * 4, QImage.Format_RGBA8888).copy()
    ys, xs = np.nonzero(alpha)
    if len(xs) == 0:
        return res
    pad = 4
    x0, y0 = max(0, xs.min() - pad), max(0, ys.min() - pad)
    x1, y1 = min(w, xs.max() + pad + 1), min(h, ys.max() + pad + 1)
    return res.copy(int(x0), int(y0), int(x1 - x0), int(y1 - y0))


class DrawPad(QWidget):
    """Draw a signature with the mouse or a pen."""

    def __init__(self):
        super().__init__()
        self.setMinimumSize(520, 180)
        self.setStyleSheet("background: white; border: 1px solid #999;")
        self.strokes = []
        self.ink = QColor("#000000")
        self.setCursor(Qt.CrossCursor)

    def clear(self):
        self.strokes = []
        self.update()

    def mousePressEvent(self, e):
        self.strokes.append([e.position()])

    def mouseMoveEvent(self, e):
        if e.buttons() and self.strokes:
            self.strokes[-1].append(e.position())
            self.update()

    def paintEvent(self, e):
        p = QPainter(self)
        p.fillRect(self.rect(), Qt.white)
        p.setPen(QPen(QColor("#cccccc"), 1, Qt.DashLine))
        p.drawLine(20, self.height() - 40, self.width() - 20, self.height() - 40)
        self._draw(p, 1.0)

    def _draw(self, p, scale):
        p.setRenderHint(QPainter.Antialiasing)
        p.setPen(QPen(self.ink, 2.6 * scale, Qt.SolidLine, Qt.RoundCap, Qt.RoundJoin))
        for s in self.strokes:
            if len(s) == 1:
                p.drawPoint(s[0] * scale)
                continue
            path = QPainterPath(s[0] * scale)
            for q in s[1:]:
                path.lineTo(q * scale)
            p.drawPath(path)

    def image(self):
        """High-resolution transparent image cropped to the strokes."""
        if not self.strokes:
            return None
        scale = 4
        img = QImage(self.width() * scale, self.height() * scale, QImage.Format_ARGB32)
        img.fill(Qt.transparent)
        p = QPainter(img)
        self._draw(p, scale)
        p.end()
        xs = [q.x() for s in self.strokes for q in s]
        ys = [q.y() for s in self.strokes for q in s]
        pad = 6
        r = QRectF(min(xs) - pad, min(ys) - pad, max(xs) - min(xs) + 2 * pad,
                   max(ys) - min(ys) + 2 * pad)
        return img.copy(int(r.x() * scale), int(r.y() * scale),
                        int(r.width() * scale), int(r.height() * scale))


class SignatureSetup(QDialog):
    """Create / replace the saved signature or initials, choose date format, set a PIN."""

    def __init__(self, parent, kind, who=None):
        super().__init__(parent)
        self.kind = kind
        self.who = _who(who)
        initials = kind == "initials"
        self.setWindowTitle(tr("Set up your initials") if initials else tr("Set up your signature"))
        lay = QVBoxLayout(self)
        if len(people()) > 1:           # (whose it is, when several people sign here)
            whose = QLabel("<b>" + tr("Signing as {name}").format(name=_html(name(self.who)))
                           + "</b>")
            lay.addWidget(whose)
        lay.addWidget(QLabel(tr("Draw your initials below, or load a scan/photo of your wet "
                                "initials (signed on white paper).") if initials else
                             tr("Draw your signature below, or load a scan/photo of your wet "
                                "signature (signed on white paper).")))
        self.pad = DrawPad()
        lay.addWidget(self.pad)
        self.preview = QLabel()
        self.preview.setAlignment(Qt.AlignCenter)
        self.preview.setMinimumHeight(60)
        self.preview.hide()
        lay.addWidget(self.preview)
        row = QHBoxLayout()
        b_clear = QPushButton(tr("Clear"))
        b_clear.clicked.connect(self._clear)
        b_load = QPushButton(tr("Load scan / photo..."))
        b_load.clicked.connect(self._load)
        self.ink = QComboBox()
        self.ink.addItems([tr("Black ink"), tr("Blue ink"), tr("Keep original colors")])
        self.ink.currentIndexChanged.connect(self._ink_changed)
        row.addWidget(b_clear)
        row.addWidget(b_load)
        row.addWidget(self.ink)
        row.addStretch(1)
        lay.addLayout(row)
        self.thresh = QSlider(Qt.Horizontal)
        self.thresh.setRange(120, 245)
        self.thresh.setValue(200)
        self.thresh.setToolTip(tr("Background removal for scans: move right if paper is left "
                                  "behind, left if ink is lost"))
        self.thresh.sliderReleased.connect(self._reprocess)
        self.thresh_label = QLabel(tr("Background removal (scans):"))
        self.thresh_label.hide()
        self.thresh.hide()
        lay.addWidget(self.thresh_label)
        lay.addWidget(self.thresh)

        self.use_pin = QCheckBox(tr("Protect my signature and initials with a PIN "
                                    "(asked once each time the app starts)"))
        self.use_pin.setChecked(has_pin(self.who))
        lay.addWidget(self.use_pin)

        btns = QHBoxLayout()
        btns.addStretch(1)
        ok = QPushButton(tr("Save"))
        ok.setDefault(True)
        ok.clicked.connect(self._save)
        cancel = QPushButton(tr("Cancel"))
        cancel.clicked.connect(self.reject)
        btns.addWidget(ok)
        btns.addWidget(cancel)
        lay.addLayout(btns)
        self._scan = None
        self._scan_src = None
        self.png = None

    def _ink_color(self):
        return {0: "#000000", 1: "#1a3c9e"}.get(self.ink.currentIndex())

    def _ink_changed(self):
        self.pad.ink = QColor(self._ink_color() or "#000000")
        self.pad.update()
        self._reprocess()

    def _clear(self):
        self.pad.clear()
        self._scan = self._scan_src = None
        self.preview.hide()
        self.thresh.hide()
        self.thresh_label.hide()
        self.pad.show()

    def _load(self):
        path, _ = QFileDialog.getOpenFileName(self, tr("Signature image"), "",
                                              tr("Images") + " (*.png *.jpg *.jpeg *.bmp *.tif *.tiff)")
        if not path:
            return
        img = QImage(path)
        if img.isNull():
            QMessageBox.warning(self, tr("Signature"), tr("Couldn't read that image."))
            return
        if img.width() > 1600:              # plenty for a signature; keeps processing quick
            img = img.scaledToWidth(1600, Qt.SmoothTransformation)
        self._scan_src = img
        self.pad.hide()
        self.thresh.show()
        self.thresh_label.show()
        self._reprocess()

    def _reprocess(self):
        if self._scan_src is None:
            return
        self._scan = clean_scan(self._scan_src, self.thresh.value(), self._ink_color())
        from PySide6.QtGui import QPixmap
        pm = QPixmap.fromImage(self._scan).scaled(500, 160, Qt.KeepAspectRatio,
                                                  Qt.SmoothTransformation)
        self.preview.setPixmap(pm)
        self.preview.show()

    def _save(self):
        img = self._scan if self._scan is not None else self.pad.image()
        if img is None:
            QMessageBox.information(self, tr("Signature"),
                                    tr("Draw or load your initials first.") if self.kind == "initials"
                                    else tr("Draw or load your signature first."))
            return
        pin = None
        who = self.who
        if self.use_pin.isChecked():
            pin = ask_pin(self, tr("Enter your signature PIN") if has_pin(who) else
                          tr("Choose a PIN for your signature and initials"), who)
            if pin is None:
                return
            if has_pin(who) and not _pin_ok(pin, who):
                QMessageBox.warning(self, tr("Signature"), tr("Wrong PIN."))
                return
            if not has_pin(who):
                try:
                    set_pin(pin, who=who)
                except ValueError:
                    QMessageBox.warning(self, tr("Signature"),
                                        tr("Existing images are protected by a different PIN."))
                    return
        elif has_pin(who):
            old = ask_pin(self, tr("Enter your current PIN to remove PIN protection"), who)
            if old is None or not _pin_ok(old, who):
                return
            set_pin("", old, who)
        store(self.kind, qimage_to_png(img), pin, who)
        self.png = qimage_to_png(img)
        if pin:
            Session.pins[who] = pin
        self.accept()


def _html(text):
    from html import escape
    return escape(text)


def ask_pin(parent, prompt, who=None):
    """The PIN typed, or None. With several people, the prompt names whose PIN it asks for."""
    if len(people()) > 1:
        prompt = name(who) + ": " + prompt
    pin, ok = QInputDialog.getText(parent, tr("Signature PIN"), prompt, QLineEdit.Password)
    return pin if ok and pin else None


class Session:
    """Each person's PIN, remembered for this run of the app only (never written to disk)."""
    pins = {}


def get_image(parent, kind, who=None):
    """PNG bytes of the person's saved signature/initials (the one signing now when who is
    None), asking for setup or the PIN as needed."""
    who = _who(who)
    if not exists(kind, who):
        dlg = SignatureSetup(parent, kind, who)
        if dlg.exec() != QDialog.Accepted:
            return None
        return dlg.png
    for _ in range(3):
        try:
            return load(kind, Session.pins.get(who), who)
        except ValueError:
            pin = ask_pin(parent, tr("Enter your PIN to use your initials") if kind == "initials"
                          else tr("Enter your PIN to use your signature"), who)
            if pin is None:
                return None
            if _pin_ok(pin, who):
                Session.pins[who] = pin
            else:
                QMessageBox.warning(parent, tr("Signature"), tr("Wrong PIN."))
    return None
