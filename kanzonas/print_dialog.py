"""KanzonasPDF's Print window (File > Print, Ctrl+P): printer, copies, pages, orientation and
size on the left, a preview of each sheet as it will print on the right (like Acrobat's and
PDF-XChange's print dialogs; Windows' standard print dialog has no preview)."""

import math
import re

import pymupdf
from PySide6.QtCore import QPointF, QRectF, QSizeF, Qt
from PySide6.QtGui import QColor, QImage, QPageLayout, QPageSize, QPainter, QPixmap
from PySide6.QtPrintSupport import QPageSetupDialog, QPrinter, QPrinterInfo
from PySide6.QtWidgets import (QApplication, QButtonGroup, QCheckBox, QComboBox, QDialog,
                               QDialogButtonBox, QFormLayout, QHBoxLayout, QLabel, QLineEdit,
                               QMessageBox, QProgressDialog, QPushButton, QRadioButton, QSpinBox,
                               QDoubleSpinBox,
                               QToolButton, QVBoxLayout, QWidget)

from .i18n import tr

PREVIEW_W, PREVIEW_H = 380, 470
# paper offered when the printer doesn't list its own (no printer installed, or a driver that
# lists none): office sizes, then the ANSI and architectural drawing sizes plotters take
PAPERS = (QPageSize.Letter, QPageSize.Legal, QPageSize.Tabloid, QPageSize.A4, QPageSize.A3,
          QPageSize.A2, QPageSize.A1, QPageSize.A0, QPageSize.AnsiC, QPageSize.AnsiD,
          QPageSize.AnsiE, QPageSize.ArchA, QPageSize.ArchB, QPageSize.ArchC, QPageSize.ArchD,
          QPageSize.ArchE)
STATES_KEPT = 200           # documents whose print settings are remembered (the most recent)
BAND_BYTES = 48 * 1024 * 1024      # largest piece of a page rendered at once when printing


def parse_pages(text, count):
    """'1-3, 5, 8-' -> [0, 1, 2, 4, 7, 8, ...] (0-based, in order, no repeats). ValueError if
    a part isn't a page number or range within 1..count."""
    out = []
    for part in [p.strip() for p in text.replace(";", ",").split(",") if p.strip()]:
        m = re.fullmatch(r"(\d*)\s*-\s*(\d*)|(\d+)", part)
        if not m:
            raise ValueError(part)
        if m.group(3):
            a = b = int(m.group(3))
        else:
            a = int(m.group(1)) if m.group(1) else 1
            b = int(m.group(2)) if m.group(2) else count
        if not (1 <= a <= b <= count):
            raise ValueError(part)
        out += [i - 1 for i in range(a, b + 1) if i - 1 not in out]
    if not out:
        raise ValueError(text)
    return out


def print_list(page, markups=True):
    """page as it prints, as a pymupdf.DisplayList. With markups: the annotations and form
    fields that have the Print flag, including ones hidden on screen (NoView), and not those
    without it (PDF 12.5.3). The screen rendering (get_pixmap) follows the view flags."""
    from .render_layers import sync_transparency
    sync_transparency(page)             # (drawn as a page opened afresh: see there)
    if not markups:
        return page.get_displaylist(annots=False)
    if not page.parent.is_pdf:
        return page.get_displaylist(annots=True)
    m = pymupdf.mupdf
    dl = m.FzDisplayList(m.fz_bound_page(page.this))
    dev = m.fz_new_list_device(dl)
    try:
        m.pdf_run_page_with_usage(m.pdf_page_from_fz_page(page.this), dev, m.FzMatrix(),
                                  "Print", m.FzCookie())
    finally:
        m.fz_close_device(dev)
    return pymupdf.DisplayList(dl)


def print_annots_list(page):
    """The page's markups and form fields that print (the Print flag), without the page's
    content, as a pymupdf.DisplayList: what's kept beside the page is drawn from it (Print:
    Markups outside pages)."""
    m = pymupdf.mupdf
    pdf_page = m.pdf_page_from_fz_page(page.this)
    dl = m.FzDisplayList(m.fz_bound_page(page.this))
    dev = m.fz_new_list_device(dl)
    try:
        m.pdf_run_page_annots_with_usage(pdf_page, dev, m.FzMatrix(), "Print", m.FzCookie())
        m.pdf_run_page_widgets_with_usage(pdf_page, dev, m.FzMatrix(), "Print", m.FzCookie())
    finally:
        m.fz_close_device(dev)
    return pymupdf.DisplayList(dl)


def beside_rect(page):
    """The page (as shown) with the markups kept beside it (partly or wholly outside it, in
    the working space), or None when none are."""
    shown = page.rect
    out = None
    for a in page.annots():
        if a.flags & pymupdf.PDF_ANNOT_IS_HIDDEN or not a.flags & pymupdf.PDF_ANNOT_IS_PRINT:
            continue
        r = (pymupdf.Rect(a.rect) * page.rotation_matrix).normalize()
        if r.is_valid and not shown.contains(r):
            out = r if out is None else out | r
    return None if out is None else shown | out


EXTRA_PAGE_OPACITY = 0.35    # the page on its extra sheet: faint, under the markups beside it
PRINT_MIN_LINE_PT = 0.15      # Dark thin lines: no line printed thinner than this (0.05 mm)


class print_lines:
    """While a page is drawn for the printer with Dark thin lines on: every line is at least
    PRINT_MIN_LINE_PT wide and never less than one printer dot, and lines and shapes are drawn
    without smoothing, so a line thinner than a dot prints solid black instead of a pale gray
    the printer then breaks into sparse dots (a 0.1 pt line printed at 300 dpi came out 55%
    gray: faint). Text keeps its smoothing. MuPDF's settings are for the whole program, so
    they're put back right after (the screen, export, OCR and Compare keep the true widths and
    the smoothing)."""

    def __init__(self, dpi, on=True):
        self.on = on
        self.px = max(1.0, PRINT_MIN_LINE_PT * dpi / 72.0)

    def __enter__(self):
        if self.on:
            m = pymupdf.mupdf
            self.aa = m.fz_graphics_aa_level()
            m.fz_set_graphics_aa_level(0)
            pymupdf.TOOLS.set_graphics_min_line_width(self.px)
        return self

    def __exit__(self, *exc):
        if self.on:
            pymupdf.mupdf.fz_set_graphics_aa_level(self.aa)
            pymupdf.TOOLS.set_graphics_min_line_width(0)
        return False


def dark_lines_setting():
    """Dark thin lines, as last chosen in the Print window (on unless turned off)."""
    from PySide6.QtCore import QSettings
    return QSettings().value("print_dark_lines", "true") != "false"


def _state_key(view):
    import os
    return None if getattr(view, "untitled", False) else os.path.normcase(
        os.path.abspath(view.path))


def stored_state(view):
    """The print settings stored for view's document ({} when it was never printed here)."""
    from . import paths
    key = _state_key(view)
    return paths.stored_json(paths.settings(), "print_states", {}).get(key, {}) if key else {}


def store_state(view, state):
    """Remember state (PrintDialog.state()) for view's document, the most recent kept."""
    import json
    from . import paths
    key = _state_key(view)
    if not key:
        return
    s = paths.settings()
    states = paths.stored_json(s, "print_states", {})
    states.pop(key, None)                   # (moves to the end: the most recent)
    states[key] = state
    if len(states) > STATES_KEPT:
        states = dict(list(states.items())[-STATES_KEPT:])
    s.setValue("print_states", json.dumps(states))


class PrintDialog(QDialog):
    def __init__(self, parent, view):
        super().__init__(parent)
        self.view = view
        self.setWindowTitle(tr("Print"))
        self.printer = QPrinter(QPrinter.HighResolution)
        self.printer.setFullPage(True)          # we place each page on the sheet ourselves
        self.printer.setDocName(view.path.rsplit("\\", 1)[-1].rsplit("/", 1)[-1])
        self._shown = 0                         # which sheet the preview shows
        self._cache = {}

        left = QFormLayout()
        self.printer_box = QComboBox()
        names = QPrinterInfo.availablePrinterNames()
        default = QPrinterInfo.defaultPrinterName()
        for n in names:
            self.printer_box.addItem(n)
        if default in names:
            self.printer_box.setCurrentText(default)
        if not names:
            self.printer_box.addItem(tr("(no printer installed)"))
            self.printer_box.setEnabled(False)
        setup = QPushButton(tr("Page setup..."))
        setup.setToolTip(tr("Margins and other paper settings for this printer"))
        setup.clicked.connect(self._page_setup)
        row = QHBoxLayout()
        row.addWidget(self.printer_box, 1)
        row.addWidget(setup)
        left.addRow(tr("Printer"), self._wrap(row))
        # the paper here, not only behind Page setup (the owner, 23 Nov: "paper size needs
        # to be included in the dialog without having to click on page setup"): the
        # printer's own sizes
        self.paper = QComboBox()
        self.paper.setToolTip(tr("The paper to print on (the sizes this printer has)"))
        left.addRow(tr("Paper"), self.paper)
        self.copies = QSpinBox()
        self.copies.setRange(1, 999)
        left.addRow(tr("Copies"), self.copies)

        n = view.page_count()
        self.all_pages = QRadioButton(tr("All ({n} pages)").format(n=n) if n != 1 else
                                      tr("All (1 page)"))
        self.current = QRadioButton(tr("Current page ({n})").format(n=view.current_page() + 1))
        self.some = QRadioButton(tr("Pages"))
        self.range_text = QLineEdit()
        self.range_text.setPlaceholderText(tr("e.g. 1-3, 5"))
        self.all_pages.setChecked(True)
        group = QButtonGroup(self)
        pages = QVBoxLayout()
        for b in (self.all_pages, self.current):
            group.addButton(b)
            pages.addWidget(b)
        group.addButton(self.some)
        some = QHBoxLayout()
        some.addWidget(self.some)
        some.addWidget(self.range_text, 1)
        pages.addLayout(some)
        left.addRow(tr("Pages"), self._wrap(pages))

        self.orientation = QComboBox()
        self.orientation.addItems([tr("Auto (turn each sheet to fit the page)"), tr("Portrait"),
                                   tr("Landscape")])
        left.addRow(tr("Orientation"), self.orientation)
        self.size = QComboBox()
        self.size.addItems([tr("Fit to paper"), tr("Actual size (shrink pages that are too big)"),
                            tr("Custom scale")])
        # issue #253: a drawing or template printed at an exact scale (100%, 101%, 99.5%...),
        # never fitted; what doesn't fit the paper is cut off, centered as previewed
        self.scale = QDoubleSpinBox()
        self.scale.setRange(1.0, 1000.0)
        self.scale.setDecimals(2)
        self.scale.setSingleStep(0.5)
        self.scale.setValue(100.0)
        self.scale.setSuffix("%")
        self.scale.setToolTip(tr("The page printed at exactly this size, never fitted: 100% "
                                 "is its true size. What doesn't fit the paper is cut off. "
                                 "To check a printer, print a ruler or a known length and "
                                 "measure it; if it comes out 1% short, print at 101%."))
        size_row = QHBoxLayout()
        size_row.setContentsMargins(0, 0, 0, 0)
        size_row.addWidget(self.size, 1)
        size_row.addWidget(self.scale)
        left.addRow(tr("Size"), self._wrap(size_row))
        self.markups = QCheckBox(tr("Print markups and form fields"))
        self.markups.setChecked(True)
        left.addRow("", self.markups)
        self.dark_lines = QCheckBox(tr("Dark thin lines"))
        self.dark_lines.setToolTip(tr(
            "Print every line at least 0.15 pt wide and solid, so the thin lines of drawings "
            "don't come out faint. Turn off to print lines exactly as thin as they are."))
        self.dark_lines.setChecked(dark_lines_setting())
        left.addRow("", self.dark_lines)
        self.marks = QCheckBox(tr("Crop marks (at the trim box; the drawing out to the bleed box)"))
        self.marks.setToolTip(tr("Marks at the corners of each page's trim box, on the paper "
                                 "only (the file isn't changed). Set the boxes with Set page "
                                 "boxes (Print tab, or Pages > Print production); a page without "
                                 "a trim box is marked at its edges."))
        left.addRow("", self.marks)
        # markups kept outside the pages (issue #82): left out (as every PDF program does),
        # on the same sheet with the page smaller, or on an extra sheet after the page so the
        # page prints at its size (a drawing at scale); the file isn't changed
        self.beside = QComboBox()
        self.beside.addItems([tr("Leave them out"),
                              tr("On the same sheet (the page smaller)"),
                              tr("On an extra sheet after the page (the page at scale)")])
        self.beside.setToolTip(tr("Markups kept outside a page's edge (in the gray beside it) "
                                  "don't print unless you choose so here"))
        doc = view.doc
        self.beside.setEnabled(any(beside_rect(doc[i]) is not None
                                   for i in range(min(doc.page_count, 2000))))
        # (as answered when the first markup went outside a page: MainWindow._ask_outside)
        from . import paths
        start = {"same": 1, "extra": 2}.get(paths.settings().value("print_beside", "no"), 0)
        self.beside.setCurrentIndex(start if self.beside.isEnabled() else 0)
        left.addRow(tr("Markups outside pages"), self.beside)

        # preview
        self.picture = QLabel()
        self.picture.setFixedSize(PREVIEW_W, PREVIEW_H)
        self.picture.setAlignment(Qt.AlignCenter)
        self.picture.setStyleSheet("background: #8a8a8a;")
        self.prev_b, self.next_b = QToolButton(), QToolButton()
        self.prev_b.setArrowType(Qt.LeftArrow)
        self.next_b.setArrowType(Qt.RightArrow)
        self.prev_b.clicked.connect(lambda: self._step(-1))
        self.next_b.clicked.connect(lambda: self._step(1))
        self.sheet_label = QLabel()
        nav = QHBoxLayout()
        nav.addStretch(1)
        nav.addWidget(self.prev_b)
        nav.addWidget(self.sheet_label)
        nav.addWidget(self.next_b)
        nav.addStretch(1)
        right = QVBoxLayout()
        right.addWidget(self.picture)
        right.addLayout(nav)

        body = QHBoxLayout()
        body.addLayout(left, 1)
        body.addLayout(right)
        self.buttons = QDialogButtonBox(QDialogButtonBox.Cancel)
        self.print_b = self.buttons.addButton(tr("Print"), QDialogButtonBox.AcceptRole)
        self.print_b.setDefault(True)
        self.print_b.setEnabled(bool(names))
        self.buttons.accepted.connect(self._accept)
        self.buttons.rejected.connect(self.reject)
        outer = QVBoxLayout(self)
        outer.addLayout(body)
        outer.addWidget(self.buttons)

        # this document's settings from the last time it was printed
        self._restore(stored_state(view))
        self._apply_printer()
        self._fill_papers(self._wanted_paper)
        for sig in (self.all_pages.toggled, self.current.toggled, self.some.toggled,
                    self.orientation.currentIndexChanged, self.size.currentIndexChanged,
                    self.scale.valueChanged,
                    self.markups.toggled, self.marks.toggled, self.dark_lines.toggled,
                    self.beside.currentIndexChanged,
                    self.printer_box.currentIndexChanged):
            sig.connect(self._changed)
        self.printer_box.currentIndexChanged.connect(self._printer_changed)
        self.size.currentIndexChanged.connect(self._size_changed)
        self._size_changed()
        self.paper.currentIndexChanged.connect(self._paper_changed)
        self.range_text.textChanged.connect(lambda _t: (self.some.setChecked(True),
                                                        self._changed()))
        self._changed()

    def _size_changed(self, *_):
        """The scale box only means something with Custom scale."""
        self.scale.setEnabled(self.size.currentIndex() == 2)

    @staticmethod
    def _wrap(layout):
        w = QWidget()
        layout.setContentsMargins(0, 0, 0, 0)
        w.setLayout(layout)
        return w

    # ---- settings ---------------------------------------------------------------------
    def _apply_printer(self):
        if self.printer_box.isEnabled():
            self.printer.setPrinterName(self.printer_box.currentText())

    def _page_setup(self):
        self._apply_printer()
        if QPageSetupDialog(self.printer, self).exec():
            # (a paper chosen there shows in the Paper list too)
            self._fill_papers(self.printer.pageLayout().pageSize())
            self._changed()

    def _printer_changed(self, *_):
        self._apply_printer()
        self._fill_papers(self._current_paper())     # (the same paper when it has it)

    def _papers(self):
        """The paper sizes the chosen printer has (QPageSize list), or PAPERS."""
        if self.printer_box.isEnabled():
            info = QPrinterInfo.printerInfo(self.printer_box.currentText())
            sizes = [q for q in info.supportedPageSizes() if q.isValid()]
            if sizes:
                return sizes
        return [QPageSize(i) for i in PAPERS]

    def _fill_papers(self, want=None):
        """The Paper list for the chosen printer, want (a QPageSize) chosen when the printer
        has it, else the printer's own paper."""
        sizes = self._papers()
        self.paper.blockSignals(True)
        self.paper.clear()
        for q in sizes:
            self.paper.addItem(q.name(), q)
        self.paper.blockSignals(False)
        mine = self.printer.pageLayout().pageSize()
        for pick in (want, mine):
            k = self._paper_index(pick) if pick is not None and pick.isValid() else -1
            if k >= 0:
                self.paper.setCurrentIndex(k)
                break
        self._paper_changed()

    def _paper_index(self, q):
        """Where paper q is in the Paper list (by its kind, else by its size), or -1."""
        for k in range(self.paper.count()):
            other = self.paper.itemData(k)
            if q.id() != QPageSize.Custom and other.id() == q.id():
                return k
        for k in range(self.paper.count()):
            if self.paper.itemData(k).isEquivalentTo(q):
                return k
        return -1

    def _current_paper(self):
        return self.paper.currentData() if self.paper.count() else None

    def _paper_changed(self, *_):
        q = self._current_paper()
        if q is not None:
            self.printer.setPageSize(q)
            self._changed()

    # ---- what's remembered per document (the owner, 23 Nov: "the document needs to remember
    # the last printed settings") -------------------------------------------------------
    def state(self):
        """The window's settings, as stored for this document."""
        q = self._current_paper()
        return {"printer": self.printer_box.currentText() if self.printer_box.isEnabled()
                else "",
                "paper": [q.key(), q.size(QPageSize.Point).width(),
                          q.size(QPageSize.Point).height()] if q is not None else None,
                "copies": self.copies.value(),
                "pages": "current" if self.current.isChecked() else
                         "some" if self.some.isChecked() else "all",
                "range": self.range_text.text(),
                "orientation": self.orientation.currentIndex(),
                "size": self.size.currentIndex(),
                "scale": self.scale.value(),
                "markups": self.markups.isChecked(),
                "dark_lines": self.dark_lines.isChecked(),
                "marks": self.marks.isChecked(),
                "beside": self.beside.currentIndex()}

    def _restore(self, st):
        """Put this document's stored settings (state()) back; ones that no longer apply (a
        printer since removed, a page range past the end) are left as they were."""
        self._wanted_paper = None
        if not st:
            return
        printer = st.get("printer")
        if printer and self.printer_box.isEnabled() and \
                self.printer_box.findText(printer) >= 0:
            self.printer_box.setCurrentText(printer)
        paper = st.get("paper")
        if paper:
            q = QPageSize(QPageSize.id(QSizeF(paper[1], paper[2]), QPageSize.Point))
            if q.id() == QPageSize.Custom:
                q = QPageSize(QSizeF(paper[1], paper[2]), QPageSize.Point, paper[0])
            self._wanted_paper = q
        self.copies.setValue(int(st.get("copies", 1)))
        pages = st.get("pages")
        if pages == "some" and st.get("range"):
            self.range_text.setText(st["range"])
            self.some.setChecked(True)
        elif pages == "current":
            self.current.setChecked(True)
        for combo, key in ((self.orientation, "orientation"), (self.size, "size")):
            k = st.get(key)
            if isinstance(k, int) and 0 <= k < combo.count():
                combo.setCurrentIndex(k)
        scale = st.get("scale")
        if isinstance(scale, (int, float)):
            self.scale.setValue(float(scale))
        for box, key in ((self.markups, "markups"), (self.dark_lines, "dark_lines"),
                         (self.marks, "marks")):
            if key in st:
                box.setChecked(bool(st[key]))
        k = st.get("beside")
        if isinstance(k, int) and 0 <= k < self.beside.count() and self.beside.isEnabled():
            self.beside.setCurrentIndex(k)

    def pages(self):
        """The pages to print (0-based), or None when the range text isn't valid."""
        v = self.view
        if self.current.isChecked():
            return [v.current_page()]
        if self.some.isChecked():
            try:
                return parse_pages(self.range_text.text(), v.page_count())
            except ValueError:
                return None
        return list(range(v.page_count()))

    def _marks_layout(self, i):
        """print_production.marks_layout of page i when crop marks are on, else None."""
        if not getattr(self, "marks", None) or not self.marks.isChecked():
            return None
        from . import print_production
        return print_production.marks_layout(self.view.doc[i])

    def sheet(self, i, extra=False):
        """(paper size in points, page box on the paper in points) for page i. With crop
        marks, what's fitted on the paper is the trim box with room for the marks around it
        (the page box can then reach past the paper: only the drawing out to the bleed box
        is printed)."""
        layout = self.printer.pageLayout()
        paper = layout.pageSize().size(QPageSize.Unit.Point)
        w, h = paper.width(), paper.height()
        page = self.view.doc[i].rect                      # as displayed (rotation applied)
        lay = None if extra else self._marks_layout(i)
        ext = lay["job"] if lay is not None else page
        beside = self._beside(i, extra)
        if beside is not None:
            ext = ext | beside
        mode = self.orientation.currentIndex()
        landscape = (ext.width > ext.height) if mode == 0 else mode == 2
        if landscape != (w > h):
            w, h = h, w
        m = layout.margins(QPageLayout.Unit.Point)
        area = QRectF(m.left(), m.top(), w - m.left() - m.right(), h - m.top() - m.bottom())
        if area.width() < 10 or area.height() < 10:
            area = QRectF(0, 0, w, h)
        pw, ph = ext.width, ext.height
        k = min(area.width() / pw, area.height() / ph)
        if self.size.currentIndex() == 1:
            k = min(1.0, k)                                # actual size, unless too big
        elif self.size.currentIndex() == 2:
            k = self.scale.value() / 100.0                 # exactly this scale, cut if too big
        bw, bh = pw * k, ph * k
        ebox = QRectF(area.x() + (area.width() - bw) / 2, area.y() + (area.height() - bh) / 2,
                      bw, bh)
        box = QRectF(ebox.x() + (page.x0 - ext.x0) * k, ebox.y() + (page.y0 - ext.y0) * k,
                     page.width * k, page.height * k)
        return QSizeF(w, h), box

    def _beside_mode(self):
        """0: markups outside pages left out, 1: on the same sheet, 2: on an extra sheet."""
        b = getattr(self, "beside", None)
        if b is None or not b.isEnabled() or not self.markups.isChecked():
            return 0
        return b.currentIndex()

    def _beside(self, i, extra=False):
        """The area page i's sheet takes in when its markups outside it print there (the
        page with them, beside_rect), else None: on its own sheet when they go on the same
        sheet, on its extra sheet when they go on an extra one."""
        mode = self._beside_mode()
        if mode == 0 or (mode == 1) == extra:
            return None
        return beside_rect(self.view.doc[i])

    def sheets(self, pages):
        """The sheets to print: (page, False) for each page, followed by (page, True), its
        extra sheet, when markups outside pages go on extra sheets and it has some."""
        out = []
        for i in pages or []:
            out.append((i, False))
            if self._beside(i, True) is not None:
                out.append((i, True))
        return out

    def _draw_beside(self, painter, i, target, dpi, going=lambda: True, extra=False):
        """The markups kept beside page i, where they are around the page drawn into target
        (the page itself is left as drawn), in bands as _draw_bands. False when canceled."""
        ext = self._beside(i, extra)
        if ext is None:
            return True
        from PySide6.QtGui import QPainterPath
        m = pymupdf.mupdf
        page = self.view.doc[i]
        dl = print_annots_list(page)
        k = dpi / 72.0
        outer = self._to_target(i, target, ext)
        clip = QPainterPath()
        clip.addRect(outer)
        inner = QPainterPath()
        inner.addRect(target)
        painter.save()
        painter.setClipPath(clip.subtracted(inner), Qt.IntersectClip)
        sy = outer.height() / max(1e-6, ext.height)
        rows = max(1, int(BAND_BYTES / max(1.0, ext.width * k * 4)))
        step = rows / k
        x0, x1 = int(math.floor(ext.x0 * k)), int(math.ceil(ext.x1 * k))
        y = ext.y0
        try:
            while y < ext.y1:
                if y > ext.y0 and not going():
                    return False
                y1 = min(ext.y1, y + step)
                iy0, iy1 = int(math.floor(y * k)), max(int(math.floor(y * k)) + 1,
                                                       int(math.ceil(y1 * k)))
                raw = m.fz_new_pixmap_with_bbox(m.fz_device_rgb(), m.FzIrect(x0, iy0, x1, iy1),
                                                m.FzSeparations(), 1)
                m.fz_clear_pixmap(raw)
                with print_lines(dpi, self._dark()):
                    dev = m.fz_new_draw_device(m.FzMatrix(k, 0, 0, k, 0, 0), raw)
                    try:
                        m.fz_run_display_list(dl.this, dev, m.FzMatrix(),
                                              m.FzRect(m.FzRect.Fixed_INFINITE), m.FzCookie())
                    finally:
                        m.fz_close_device(dev)
                pm = pymupdf.Pixmap(raw)
                img = QImage(pm.samples_mv, pm.width, pm.height, pm.stride,
                             QImage.Format_RGBA8888_Premultiplied)
                painter.drawImage(QRectF(outer.x() + (x0 / k - ext.x0) * sy,
                                         outer.y() + (iy0 / k - ext.y0) * sy,
                                         (x1 - x0) / k * sy, (iy1 - iy0) / k * sy), img)
                del img, pm
                y = y1
        finally:
            painter.restore()
        return True

    def _to_target(self, i, target, r):
        """Rect r (page as displayed) where it lands when the page is drawn into target."""
        page = self.view.doc[i].rect
        k = target.width() / max(1e-6, page.width)
        return QRectF(target.x() + (r.x0 - page.x0) * k, target.y() + (r.y0 - page.y0) * k,
                      r.width * k, r.height * k)

    def _draw_marks(self, painter, i, target, lay):
        """The crop marks of page i (lay: its marks layout) for the page drawn into target."""
        from PySide6.QtGui import QPen
        from . import print_production
        page = self.view.doc[i].rect
        k = target.width() / max(1e-6, page.width)
        pen = QPen(Qt.black, max(0.5, print_production.MARK_WIDTH * k))
        pen.setCapStyle(Qt.FlatCap)
        painter.setPen(pen)
        for x0, y0, x1, y1 in print_production.mark_lines(lay["trim"]):
            painter.drawLine(QPointF(target.x() + (x0 - page.x0) * k,
                                     target.y() + (y0 - page.y0) * k),
                             QPointF(target.x() + (x1 - page.x0) * k,
                                     target.y() + (y1 - page.y0) * k))

    def _changed(self, *_):
        self._apply_printer()
        self._cache = {}
        pages = self.pages()
        self.print_b.setEnabled(pages is not None and self.printer_box.isEnabled())
        self.range_text.setStyleSheet("" if pages is not None or not self.some.isChecked()
                                      else "background: #ffe0e0;")
        if pages:
            self._shown = min(self._shown, len(self.sheets(pages)) - 1)
        self._draw_preview()

    def _step(self, d):
        n = len(self.sheets(self.pages() or []))
        self._shown = max(0, min(n - 1, self._shown + d))
        self._draw_preview()

    # ---- preview ----------------------------------------------------------------------
    def _dark(self):
        return getattr(self, "dark_lines", None) is None or self.dark_lines.isChecked()

    def _page_image(self, i, dpi):
        k = int(dpi) / 72.0
        dl = print_list(self.view.doc[i], self.markups.isChecked())
        with print_lines(int(dpi), self._dark()):
            pm = dl.get_pixmap(matrix=pymupdf.Matrix(k, k))
        return QImage(pm.samples, pm.width, pm.height, pm.stride, QImage.Format_RGB888).copy()

    def _draw_preview(self):
        pages = self.pages()
        canvas = QPixmap(PREVIEW_W, PREVIEW_H)
        canvas.fill(QColor("#8a8a8a"))
        if not pages:
            self.picture.setPixmap(canvas)
            self.sheet_label.setText(tr("No pages") if pages == [] else tr("Check the page numbers"))
            self.prev_b.setEnabled(False)
            self.next_b.setEnabled(False)
            return
        sheets = self.sheets(pages)
        i, extra = sheets[min(self._shown, len(sheets) - 1)]
        paper, box = self.sheet(i, extra)
        k = min((PREVIEW_W - 20) / paper.width(), (PREVIEW_H - 20) / paper.height())
        ox = (PREVIEW_W - paper.width() * k) / 2
        oy = (PREVIEW_H - paper.height() * k) / 2
        target = QRectF(ox + box.x() * k, oy + box.y() * k, box.width() * k, box.height() * k)
        dpi = max(30, min(110, 72 * target.width() / max(1, self.view.doc[i].rect.width) * 1.5))
        img = self._page_image(i, dpi)
        p = QPainter(canvas)
        try:
            p.setRenderHint(QPainter.SmoothPixmapTransform)
            p.fillRect(QRectF(ox + 3, oy + 3, paper.width() * k, paper.height() * k),
                       QColor(0, 0, 0, 60))
            p.fillRect(QRectF(ox, oy, paper.width() * k, paper.height() * k), Qt.white)
            p.setClipRect(QRectF(ox, oy, paper.width() * k, paper.height() * k))
            lay = None if extra else self._marks_layout(i)
            if lay is not None:
                p.save()
                p.setClipRect(self._to_target(i, target, lay["content"]))
            if extra:
                p.setOpacity(EXTRA_PAGE_OPACITY)    # (the page faint: what's beside it is the point)
            p.drawImage(target, img)
            p.setOpacity(1.0)
            self._draw_links(p, i, target)
            if lay is not None:
                p.restore()
                self._draw_marks(p, i, target, lay)
            self._draw_beside(p, i, target, dpi, extra=extra)
        finally:
            p.end()
        self.picture.setPixmap(canvas)
        self.sheet_label.setText(
            (tr("Sheet {n} of {total} (page {page}: markups outside it)") if extra else
             tr("Sheet {n} of {total} (page {page})")).format(
                n=self._shown + 1, total=len(sheets), page=i + 1))
        self.prev_b.setEnabled(self._shown > 0)
        self.next_b.setEnabled(self._shown < len(sheets) - 1)

    # ---- printing ---------------------------------------------------------------------
    def _accept(self):
        pages = self.pages()
        if not pages:
            QMessageBox.information(self, tr("Print"), tr("Type pages like 1-3, 5 (this document "
                                                          "has {n} pages).").format(
                                        n=self.view.page_count()))
            return
        self._apply_printer()
        self.printer.setCopyCount(self.copies.value())
        if self.print_to(self.printer, pages):
            store_state(self.view, self.state())
            self.accept()

    def print_to(self, printer, pages):
        """Print pages on printer as previewed. True when done."""
        from PySide6.QtCore import QSettings
        QSettings().setValue("print_dark_lines", "true" if self._dark() else "false")
        v = self.view
        dpi = min(printer.resolution(), 600 if v.allowed(pymupdf.PDF_PERM_PRINT_HQ) else 150)
        painter = QPainter()
        # a big sheet or many pages take a while: show how far it is and let it be stopped
        # (the window keeps responding between pages and between strips of a page)
        progress = QProgressDialog(tr("Printing..."), tr("Cancel"), 0,
                                   len(self.sheets(pages)), self)
        progress.setWindowTitle(tr("Print"))
        progress.setWindowModality(Qt.WindowModal)
        progress.setMinimumDuration(400)
        progress.setAutoReset(False)
        try:
            return self._print_pages(printer, painter, pages, dpi, progress)
        finally:
            if painter.isActive():
                painter.end()
            progress.close()
            progress.deleteLater()

    def _print_pages(self, printer, painter, pages, dpi, progress=None):
        first = True

        def going():
            """Let the window respond; False once Cancel was clicked (the job is dropped)."""
            if progress is None:
                return True
            QApplication.processEvents()
            if progress.wasCanceled():
                printer.abort()
                return False
            return True
        sheets = self.sheets(pages)
        for n, (i, extra) in enumerate(sheets):
            if progress is not None:
                progress.setLabelText(tr("Printing page {n} of {total}...").format(
                    n=n + 1, total=len(sheets)))
                progress.setValue(n)
            if not going():
                return False
            paper, box = self.sheet(i, extra)
            orient = QPageLayout.Landscape if paper.width() > paper.height() else QPageLayout.Portrait
            printer.setPageOrientation(orient)              # each sheet turned as previewed
            if first:
                if not painter.begin(printer):
                    QMessageBox.critical(self, tr("Print"), tr("Could not start printing."))
                    return False
                first = False
            else:
                printer.newPage()
            res = printer.resolution() / 72.0
            target = QRectF(box.x() * res, box.y() * res, box.width() * res, box.height() * res)
            lay = None if extra else self._marks_layout(i)
            if lay is not None:
                # only the drawing out to the bleed box; the marks go outside the trim box
                painter.save()
                painter.setClipRect(self._to_target(i, target, lay["content"]))
            if extra:
                painter.setOpacity(EXTRA_PAGE_OPACITY)
            ok = self._draw_bands(painter, i, target, dpi, going)
            painter.setOpacity(1.0)
            if not ok:
                return False
            self._draw_links(painter, i, target)
            if lay is not None:
                painter.restore()
                self._draw_marks(painter, i, target, lay)
            if not self._draw_beside(painter, i, target, dpi, going, extra=extra):
                return False
        if progress is not None:
            progress.setValue(len(sheets))
        return True

    def _draw_links(self, painter, i, target):
        """Visible link borders, as on screen (MuPDF's rendering leaves them out). They
        print with the markups."""
        if not self.markups.isChecked():
            return
        from PySide6.QtGui import QPen
        page_rect = self.view.doc[i].rect
        k = target.width() / max(1e-6, page_rect.width)
        for r, ln in self.view.links(i):
            b = ln.get("kz_border")
            if not b:
                continue
            width, rgb, style = b
            painter.setPen(QPen(QColor.fromRgbF(*rgb), max(0.5, width * k),
                                Qt.DashLine if style == "D" else Qt.SolidLine))
            painter.setBrush(Qt.NoBrush)
            box = QRectF(target.x() + r.x0 * k, target.y() + r.y0 * k, r.width * k,
                         r.height * k)
            if style == "U":
                painter.drawLine(box.bottomLeft(), box.bottomRight())
            else:
                painter.drawRect(box)

    def _draw_bands(self, painter, i, target, dpi, going=lambda: True):
        """Draw page i into target in horizontal bands of at most BAND_BYTES each, so a big
        sheet at 600 dpi never needs one huge image in memory. going() is asked before each
        band; False (canceled) stops and returns False."""
        page = self.view.doc[i]
        dl = print_list(page, self.markups.isChecked())       # read once, drawn per band
        r = page.rect
        k = dpi / 72.0
        rows = max(1, int(BAND_BYTES / max(1.0, r.width * k * 3)))   # pixel rows per band
        step = rows / k                                                # in page points
        sy = target.height() / r.height
        y = r.y0
        while y < r.y1:
            if y > r.y0 and not going():
                return False
            y1 = min(r.y1, y + step)
            clip = pymupdf.Rect(r.x0, y, r.x1, y1)
            with print_lines(dpi, self._dark()):
                pm = dl.get_pixmap(matrix=pymupdf.Matrix(k, k), clip=clip)
            # (the pixels themselves, not a copy: pm stays until the band is drawn)
            img = QImage(pm.samples_mv, pm.width, pm.height, pm.stride, QImage.Format_RGB888)
            painter.drawImage(QRectF(target.x(), target.y() + (y - r.y0) * sy,
                                     target.width(), (y1 - y) * sy), img)
            del img, pm
            y = y1
        return True
