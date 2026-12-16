"""Pages > Add space around page: the page made bigger on the sides chosen, as it's shown,
with its drawing, markups, links and form fields staying where they are on it (issue #82: room
beside a sheet for comments, or to paste other sheets into for one combined plan).

The page's boxes grow outward in PDF space (the media box, and the crop box with it, by the
same amounts on the same sides), so nothing written in the page moves: the new space is real
page, shown, printed and kept by every PDF program. The positions KanzonasPDF keeps in page
coordinates follow (annotations.rebase_page). Crop pages takes the space off again.

(Bluebeam's way, Page Setup with a custom size and Fit Media, scales or re-places the drawing,
and markups then don't always follow it: Bluebeam Community, "increase page extents and
maintain existing markups positions".)"""

import pymupdf
from PySide6.QtWidgets import (QDialog, QDialogButtonBox, QFormLayout, QGridLayout, QLabel,
                               QMessageBox, QVBoxLayout, QComboBox, QDoubleSpinBox)

from . import annotations, pdfcoords
from .i18n import tr

LARGEST = 14400.0           # PDF's largest page side: 200 inches (ISO 32000, Annex C)


def _media_pdf(page):
    """The page's media box in PDF user space (inherited from the page tree if need be)."""
    mu = pymupdf.mupdf
    obj = mu.pdf_page_from_fz_page(page.this).obj()
    r = mu.pdf_to_rect(mu.pdf_dict_get_inheritable(obj, mu.PDF_ENUM_NAME_MediaBox))
    return pymupdf.Rect(r.x0, r.y0, r.x1, r.y1).normalize()


def media_as_crop(page):
    """The media box in the crop box's own terms (PyMuPDF gives page.cropbox with y measured
    down from the media box's top): the most a crop box can show. Not page.mediabox, which is
    in PDF user space and differs once the media box doesn't start at y = 0 (add_space)."""
    mb = page.mediabox
    return pymupdf.Rect(mb.x0, 0, mb.x1, mb.y1 - mb.y0)


def cropped(page):
    """Whether the page shows less than its media box."""
    full, cb = media_as_crop(page), page.cropbox
    return any(abs(a - b) > 0.01 for a, b in zip(cb, full))


def set_crop(page, box, key="CropBox"):
    """Set the crop box (or key: "TrimBox", "BleedBox", "ArtBox") to box, in page.cropbox's
    terms, kept inside the media box; None for the whole media box (Remove crop). Written
    straight to the page: rounding can put a box clamped in these terms a hair outside the
    media box, which PyMuPDF's set_cropbox refuses."""
    mb = _media_pdf(page)
    if box is None:
        pdf = mb
    else:
        top = page.mediabox.y1
        pdf = pymupdf.Rect(box.x0, top - box.y1, box.x1, top - box.y0) & mb
    arr = "[%s]" % " ".join(("%.4f" % c).rstrip("0").rstrip(".") for c in pdf)
    page.parent.xref_set_key(page.xref, key, arr)


def grown(page, margins):
    """(media box, crop box) in PDF user space with margins (left, top, right, bottom, in
    points, as the page is shown) added outside the crop box, and the media box grown by
    the same amounts on the same sides."""
    left, top, right, bottom = margins
    shown = page.rect                                       # the page as shown: 0, 0, w, h
    bigger = pymupdf.Rect(shown.x0 - left, shown.y0 - top, shown.x1 + right, shown.y1 + bottom)
    to_pdf = page.derotation_matrix * pdfcoords.to_pdf(page)
    crop = (shown * to_pdf).normalize()
    new_crop = (bigger * to_pdf).normalize()
    media = _media_pdf(page)
    new_media = pymupdf.Rect(media.x0 - (crop.x0 - new_crop.x0),
                             media.y0 - (crop.y0 - new_crop.y0),
                             media.x1 + (new_crop.x1 - crop.x1),
                             media.y1 + (new_crop.y1 - crop.y1))
    return new_media, new_crop


def check(page, margins):
    """A sentence saying why these margins can't be added to page, or None."""
    if any(m < 0 for m in margins):
        return tr("Space can only be added; to take some away, use Crop pages.")
    media, _crop = grown(page, margins)
    if media.width > LARGEST or media.height > LARGEST:
        return tr("A PDF page can be at most 200 inches (5.08 m) on a side.")
    return None


def add_space(page, margins):
    """Grow page by margins (see grown). Returns the page as loaded again."""
    doc = page.parent
    number = page.number
    before = annotations.page_origin(page)
    media, crop = grown(page, margins)
    arr = "[%s]" % " ".join(("%.4f" % c).rstrip("0").rstrip(".") for c in media)
    doc.xref_set_key(page.xref, "MediaBox", arr)
    arr = "[%s]" % " ".join(("%.4f" % c).rstrip("0").rstrip(".") for c in crop)
    doc.xref_set_key(page.xref, "CropBox", arr)
    page = doc[number]
    annotations.sync_page(page)
    annotations.rebase_page(page, annotations.page_origin(page) - before)
    return page


# where the drawing stays when the page changes size: (fraction of the added or removed width
# on its left, of the height above it), as the page is shown
ANCHORS = [
    ("top_left", (0.0, 0.0)), ("top", (0.5, 0.0)), ("top_right", (1.0, 0.0)),
    ("left", (0.0, 0.5)), ("center", (0.5, 0.5)), ("right", (1.0, 0.5)),
    ("bottom_left", (0.0, 1.0)), ("bottom", (0.5, 1.0)), ("bottom_right", (1.0, 1.0)),
]


def _anchor_names():
    return {"top_left": tr("Top left"), "top": tr("Top", ctx="edge"),
            "top_right": tr("Top right"), "left": tr("Left"), "center": tr("Center"),
            "right": tr("Right"), "bottom_left": tr("Bottom left"),
            "bottom": tr("Bottom", ctx="edge"), "bottom_right": tr("Bottom right")}


def check_size(page, size):
    """A sentence saying why page can't be given this size (points, as shown), or None."""
    w, h = size
    if not (w >= 2 and h >= 2):
        return tr("A page must be at least 2 points on a side.")
    grow = (max(w - page.rect.width, 0), max(h - page.rect.height, 0))
    if any(grow):
        media, _crop = grown(page, (grow[0], grow[1], 0, 0))
        if media.width > LARGEST or media.height > LARGEST:
            return tr("A PDF page can be at most 200 inches (5.08 m) on a side.")
    return None


def resize(page, size, anchor=(0.5, 0.5)):
    """Pages > Page size: the page given size (width, height, points, as shown), nothing on it
    scaled or moved on the paper: a bigger page gets space around the drawing (add_space), a
    smaller one shows less of it (the crop box: Remove crop brings it back). anchor: where
    the drawing stays (ANCHORS). Returns the page as loaded again."""
    ax, ay = anchor
    w, h = size
    dw, dh = w - page.rect.width, h - page.rect.height
    margins = (max(dw, 0) * ax, max(dh, 0) * ay, max(dw, 0) * (1 - ax), max(dh, 0) * (1 - ay))
    if any(m > 1e-6 for m in margins):
        page = add_space(page, margins)
    if dw < -1e-6 or dh < -1e-6:
        x0 = -dw * ax if dw < 0 else 0.0
        y0 = -dh * ay if dh < 0 else 0.0
        keep = pymupdf.Rect(x0, y0, x0 + min(w, page.rect.width), y0 + min(h, page.rect.height))
        keep = (keep * page.derotation_matrix).normalize()      # (unrotated page coordinates)
        cb = page.cropbox
        box = (keep + (cb.x0, cb.y0, cb.x0, cb.y0)) & media_as_crop(page)
        doc, number = page.parent, page.number
        before = annotations.page_origin(page)
        set_crop(page, box)
        page = doc[number]
        annotations.sync_page(page)
        annotations.rebase_page(page, annotations.page_origin(page) - before)
    return page


class PageSizeDialog(QDialog):
    """Pages > Page size: a paper size or a custom one for the pages chosen, and where the
    drawing stays on them; nothing is scaled."""

    def __init__(self, parent, view):
        from .print_production_ui import PagesChoice
        from .new_pdf import SizeChooser
        super().__init__(parent)
        self.view = view
        self.setWindowTitle(tr("Page size"))
        r = view.page_rects[view.current_page()]
        self.chooser = SizeChooser((r.width, r.height))
        self.anchor = QComboBox()
        names = _anchor_names()
        for key, _a in ANCHORS:
            self.anchor.addItem(names[key], key)
        self.anchor.setCurrentIndex(self.anchor.findData("center"))
        self.pages = PagesChoice(view)
        self.pages.current.setChecked(True)
        form = QFormLayout()
        form.addRow(tr("Page size:"), self.chooser)
        form.addRow(tr("Keep the drawing at"), self.anchor)
        form.addRow(tr("Pages"), self.pages)
        note = QLabel(tr("Nothing is scaled: the drawing, text, pictures and markups keep "
                         "their size and stay together. A bigger page gets empty space around "
                         "them; a smaller one hides what falls outside it (Pages > Remove crop "
                         "shows it again), but it stays in the file: Redact and Apply "
                         "redactions remove it for good."))
        note.setWordWrap(True)
        buttons = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        buttons.accepted.connect(self._ok)
        buttons.rejected.connect(self.reject)
        lay = QVBoxLayout(self)
        lay.addLayout(form)
        lay.addWidget(note)
        lay.addWidget(buttons)

    def anchor_point(self):
        return dict(ANCHORS)[self.anchor.currentData()]

    def _ok(self):
        from .print_production_ui import _bad_pages
        pages = self.pages.pages()
        if not pages:
            _bad_pages(self, self.view)
            return
        try:
            self.view.resize_pages(pages, self.chooser.size(), self.anchor_point())
        except ValueError as ex:
            QMessageBox.warning(self, tr("Page size"), str(ex))
            return
        self.accept()


# ---- the window ------------------------------------------------------------------------------
class AddSpaceDialog(QDialog):
    """How much space on each side (as the page is shown), in which unit, on which pages."""

    def __init__(self, parent, view):
        from .print_production_ui import PagesChoice, UNITS
        super().__init__(parent)
        self.view = view
        self.units = UNITS
        self.setWindowTitle(tr("Add space around page"))
        self.unit = QComboBox()
        for name, _k in UNITS:
            self.unit.addItem(name)
        self.unit.setCurrentIndex(1)                        # inches
        self._k = UNITS[1][1]
        self.unit.currentIndexChanged.connect(self._unit_changed)
        grid = QGridLayout()
        self.spins = []
        for c, label in enumerate((tr("Left"), tr("Top", ctx="edge"), tr("Right"),
                                   tr("Bottom", ctx="edge"))):
            s = QDoubleSpinBox()
            s.setRange(0, LARGEST)
            s.setDecimals(3)
            s.setSingleStep(1.0)
            grid.addWidget(QLabel("<b>%s</b>" % label), 0, c)
            grid.addWidget(s, 1, c)
            self.spins.append(s)
        self.spins[2].setValue(10.0)                        # 10 inches on the right
        note = QLabel(tr("The page gets bigger on these sides, as it's shown; the drawing, "
                         "markups, links and form fields stay where they are on it. What you "
                         "put in the new space prints and shows in every PDF program. Crop "
                         "pages takes the space off again."))
        note.setWordWrap(True)
        self.pages = PagesChoice(view)
        self.pages.current.setChecked(True)
        form = QFormLayout()
        form.addRow(tr("Units"), self.unit)
        form.addRow(tr("Pages"), self.pages)
        buttons = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        buttons.accepted.connect(self._ok)
        buttons.rejected.connect(self.reject)
        lay = QVBoxLayout(self)
        lay.addLayout(grid)
        lay.addWidget(note)
        lay.addLayout(form)
        lay.addWidget(buttons)

    def _unit_changed(self, i):
        k = self.units[i][1]
        for s in self.spins:
            s.setValue(s.value() * self._k / k)
        self._k = k

    def margins(self):
        """(left, top, right, bottom) in points."""
        return tuple(s.value() * self._k for s in self.spins)

    def _ok(self):
        from .print_production_ui import _bad_pages
        pages = self.pages.pages()
        if not pages:
            _bad_pages(self, self.view)
            return
        margins = self.margins()
        if not any(margins):
            self.reject()
            return
        try:
            self.view.add_page_space(pages, margins)
        except ValueError as ex:
            QMessageBox.warning(self, tr("Add space around page"), str(ex))
            return
        self.accept()
