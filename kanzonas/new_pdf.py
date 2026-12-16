"""File > New PDF: a blank, unsaved document; the page size is asked for (or remembered:
Preferences > Pages and display > New PDF page size). A size is one of the paper sizes or a
custom width and height (SizeChooser, also used by Pages > Page size)."""

import pymupdf
from PySide6.QtCore import Signal
from PySide6.QtWidgets import (QDialog, QVBoxLayout, QFormLayout, QComboBox, QCheckBox,
                               QDialogButtonBox, QLabel, QWidget, QHBoxLayout, QDoubleSpinBox)

from .i18n import tr

# name -> (width, height) in inches, portrait
SIZES = {
    "Letter": (8.5, 11), "Legal": (8.5, 14), "Tabloid": (11, 17),
    "ANSI C": (17, 22), "ANSI D": (22, 34), "ANSI E": (34, 44),
    "ARCH A": (9, 12), "ARCH B": (12, 18), "ARCH C": (18, 24), "ARCH D": (24, 36),
    "ARCH E": (36, 48),
    "A4": (8.27, 11.69), "A3": (11.69, 16.54), "A2": (16.54, 23.39), "A1": (23.39, 33.11),
    "A0": (33.11, 46.81),
}
ASK = "ask"                     # the Preferences choice "Ask every time"
CUSTOM = "Custom"               # a width and height typed in (kept in new_pdf_custom_w / _h)
SMALLEST = 10.0                 # points: the smallest page side offered
LARGEST = 14400.0               # PDF's largest page side: 200 inches (ISO 32000, Annex C)
SAME = 0.5                      # points: sizes closer than this are the same paper size


def label(name):
    w, h = SIZES[name]
    if name.startswith("A") and name[1:].isdigit():
        mm = pymupdf.paper_size(name.lower())
        return f"{name} ({round(mm[0] / 72 * 25.4)} x {round(mm[1] / 72 * 25.4)} mm)"
    return f"{_PAPER_NAMES.get(name, name)} ({w:g} x {h:g} in)"


def custom_label(size):
    """"Custom (20 x 30 in)" for a size in points."""
    return tr("Custom ({w} x {h} in)").format(w="%g" % round(size[0] / 72, 2),
                                             h="%g" % round(size[1] / 72, 2))


# the US paper names as shown (the SIZES keys are kept in the settings)
_PAPER_NAMES = {"Letter": tr("Letter"), "Legal": tr("Legal"), "Tabloid": tr("Tabloid")}


def page_size(name, landscape=False, custom=None):
    """(width, height) in points. custom: the size for CUSTOM, as it is (not turned)."""
    if name == CUSTOM and custom is not None:
        return tuple(custom)
    if name.startswith("A") and name[1:].isdigit():
        w, h = pymupdf.paper_size(name.lower())
    else:
        w, h = (v * 72 for v in SIZES.get(name, SIZES["Letter"]))
    return (h, w) if landscape else (w, h)


def custom_size(settings):
    """The custom size kept for New PDF, in points, or None."""
    from . import paths
    w = paths.stored_float(settings, "new_pdf_custom_w", 0.0, SMALLEST, LARGEST)
    h = paths.stored_float(settings, "new_pdf_custom_h", 0.0, SMALLEST, LARGEST)
    return (w, h) if w and h else None


def remembered(settings):
    """(size name, landscape) from the settings."""
    from . import paths
    name = paths.stored_str(settings, "new_pdf_size", "Letter", list(SIZES) + [CUSTOM])
    if name == CUSTOM and custom_size(settings) is None:
        name = "Letter"
    return name, settings.value("new_pdf_landscape", "false") == "true"


def remembered_size(settings):
    """The page size New PDF uses without asking, in points."""
    return page_size(*remembered(settings), custom=custom_size(settings))


def size_combo(with_ask=False, custom=None):
    """The paper sizes; with_ask: "Ask every time" first; custom: a custom size (points) to
    offer last."""
    box = QComboBox()
    if with_ask:
        box.addItem(tr("Ask every time"), ASK)
    for name in SIZES:
        box.addItem(label(name), name)
    if custom is not None:
        box.addItem(custom_label(custom), CUSTOM)
    return box


def orientation_combo():
    box = QComboBox()
    box.addItem(tr("Portrait"), False)
    box.addItem(tr("Landscape"), True)
    return box


def preset_for(size):
    """(name, landscape) of the paper size equal to size (points, either way round), or
    (CUSTOM, width > height)."""
    w, h = size
    for name in SIZES:
        pw, ph = page_size(name)
        if abs(pw - w) < SAME and abs(ph - h) < SAME:
            return name, False
        if abs(ph - w) < SAME and abs(pw - h) < SAME:
            return name, True
    return CUSTOM, w > h


class SizeChooser(QWidget):
    """A page size: a paper size and its orientation, or Custom with a width and height typed
    in (inches, millimeters or points). Typing a width or height makes it Custom."""
    changed = Signal()

    def __init__(self, size, parent=None):
        from .print_production_ui import UNITS
        super().__init__(parent)
        self._units = UNITS
        self._filling = False
        self.size_box = QComboBox()
        for name in SIZES:
            self.size_box.addItem(label(name), name)
        self.size_box.addItem(tr("Custom"), CUSTOM)
        self.orient = orientation_combo()
        self.unit = QComboBox()
        for name, _k in UNITS:
            self.unit.addItem(name)
        self.unit.setCurrentIndex(1)                        # inches
        self._k = UNITS[1][1]
        self.width = QDoubleSpinBox()
        self.height = QDoubleSpinBox()
        for s in (self.width, self.height):
            s.setDecimals(3)
            s.setRange(SMALLEST / self._k, LARGEST / self._k)
            s.valueChanged.connect(self._typed)
        top = QHBoxLayout()
        top.setContentsMargins(0, 0, 0, 0)
        top.addWidget(self.size_box, 1)
        top.addWidget(self.orient)
        dims = QHBoxLayout()
        dims.setContentsMargins(0, 0, 0, 0)
        dims.addWidget(QLabel(tr("Width")))
        dims.addWidget(self.width, 1)
        dims.addWidget(QLabel(tr("Height")))
        dims.addWidget(self.height, 1)
        dims.addWidget(self.unit)
        lay = QVBoxLayout(self)
        lay.setContentsMargins(0, 0, 0, 0)
        lay.addLayout(top)
        lay.addLayout(dims)
        self.set_size(size)
        self.size_box.currentIndexChanged.connect(self._preset_chosen)
        self.orient.currentIndexChanged.connect(self._turned)
        self.unit.currentIndexChanged.connect(self._unit_changed)

    def set_size(self, size):
        name, landscape = preset_for(size)
        self._filling = True
        self.size_box.setCurrentIndex(self.size_box.findData(name))
        self.orient.setCurrentIndex(1 if landscape else 0)
        self.width.setValue(size[0] / self._k)
        self.height.setValue(size[1] / self._k)
        self._filling = False

    def size(self):
        """(width, height) in points."""
        return self.width.value() * self._k, self.height.value() * self._k

    def name(self):
        return self.size_box.currentData()

    def landscape(self):
        return bool(self.orient.currentData())

    def _fill(self, size):
        self._filling = True
        self.width.setValue(size[0] / self._k)
        self.height.setValue(size[1] / self._k)
        self._filling = False
        self.changed.emit()

    def _preset_chosen(self, _i):
        if self.name() != CUSTOM:
            self._fill(page_size(self.name(), self.landscape()))

    def _turned(self, _i):
        w, h = self.size()
        if (w > h) != self.landscape():
            self._fill((h, w))

    def _typed(self, _v):
        if self._filling:
            return
        name, landscape = preset_for(self.size())
        self._filling = True
        self.size_box.setCurrentIndex(self.size_box.findData(name))
        if name != CUSTOM or self.width.value() != self.height.value():
            self.orient.setCurrentIndex(1 if landscape else 0)
        self._filling = False
        self.changed.emit()

    def _unit_changed(self, i):
        size = self.size()
        self._k = self._units[i][1]
        self._filling = True
        for s, v in ((self.width, size[0]), (self.height, size[1])):
            s.setRange(SMALLEST / self._k, LARGEST / self._k)
            s.setValue(v / self._k)
        self._filling = False


class PageSizeDialog(QDialog):
    def __init__(self, parent, settings):
        super().__init__(parent)
        self.setWindowTitle(tr("New PDF"))
        lay = QVBoxLayout(self)
        form = QFormLayout()
        self.chooser = SizeChooser(remembered_size(settings))
        self.size, self.orient = self.chooser.size_box, self.chooser.orient
        form.addRow(tr("Page size:"), self.chooser)
        lay.addLayout(form)
        self.dont_ask = QCheckBox(tr("Don't ask again"))
        lay.addWidget(self.dont_ask)
        hint = QLabel(tr("You can change the size later in File > Preferences > Pages and "
                         "display."))
        hint.setWordWrap(True)
        lay.addWidget(hint)
        btns = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        btns.button(QDialogButtonBox.Ok).setText(tr("Create"))
        btns.accepted.connect(self.accept)
        btns.rejected.connect(self.reject)
        lay.addWidget(btns)

    def choice(self):
        """(size name, landscape); the size itself: chooser.size()."""
        return self.chooser.name(), self.chooser.landscape()


def ask(parent, settings):
    """The page size for a new PDF as (width, height) in points, or None if canceled. Asks
    unless the user chose "Don't ask again"; remembers the answer either way."""
    if settings.value("new_pdf_ask", "true") == "false":
        return remembered_size(settings)
    dlg = PageSizeDialog(parent, settings)
    if not dlg.exec():
        return None
    name, landscape = dlg.choice()
    size = dlg.chooser.size()
    settings.setValue("new_pdf_size", name)
    settings.setValue("new_pdf_landscape", "true" if landscape else "false")
    if name == CUSTOM:
        settings.setValue("new_pdf_custom_w", size[0])
        settings.setValue("new_pdf_custom_h", size[1])
    if dlg.dont_ask.isChecked():
        settings.setValue("new_pdf_ask", "false")
    return size


def blank_doc(size):
    doc = pymupdf.open()
    doc.new_page(width=size[0], height=size[1])
    return doc
