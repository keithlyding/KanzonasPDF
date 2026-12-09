"""Document-wide page tools: headers & footers (page numbers, Bates numbers, dates),
watermarks, and file compression. All are written into the page content.

Header/footer tokens: {page} {pages} {date} {file} {bates}
"""

import os
import re
from datetime import date

import pymupdf
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (QDialog, QVBoxLayout, QGridLayout, QFormLayout, QLineEdit,
                               QLabel, QSpinBox, QDoubleSpinBox, QComboBox, QDialogButtonBox,
                               QCheckBox, QSlider, QHBoxLayout, QPushButton,
                               QFileDialog, QWidget)

from .properties import ColorButton
from . import annotations as A
from .i18n import tr

_ALIGN = {"left": pymupdf.TEXT_ALIGN_LEFT, "center": pymupdf.TEXT_ALIGN_CENTER,
          "right": pymupdf.TEXT_ALIGN_RIGHT}


def parse_pages(text, count):
    """'1-3, 5, 8-' -> [0, 1, 2, 4, 7, ...]; empty = all pages."""
    text = (text or "").strip()
    if not text:
        return list(range(count))
    out = set()
    for part in text.replace(" ", "").split(","):
        if not part:
            continue
        if "-" in part:
            a, b = part.split("-", 1)
            a = int(a) if a else 1
            b = int(b) if b else count
        else:
            a = b = int(part)
        if a < 1 or b > count or a > b:
            raise ValueError(tr("Page range {part} is outside 1-{count}.").format(part=part, count=count))
        out.update(range(a - 1, b))
    return sorted(out)


def _fill(template, i, total, file_name, bates):
    return (template.replace("{page}", str(i + 1)).replace("{pages}", str(total))
            .replace("{date}", date.today().strftime("%m/%d/%Y"))
            .replace("{file}", file_name).replace("{bates}", bates))


def add_header_footer(doc, spec, file_name):
    """spec: {"texts": {(where, align): template}, "size", "color", "margin", "pages",
              "bates_prefix", "bates_start", "bates_digits"}"""
    from . import tag_upkeep
    tagged = tag_upkeep.is_tagged(doc)
    total = doc.page_count
    color = A.to_rgb(spec.get("color") or "#000000")
    size = float(spec.get("size", 9))
    margin = float(spec.get("margin", 24))
    for n, i in enumerate(spec["pages"]):
        page = doc[i]
        bates = f"{spec.get('bates_prefix', '')}{spec.get('bates_start', 1) + n:0{spec.get('bates_digits', 6)}d}"
        disp = page.rect                                    # displayed size
        for (where, align), template in spec["texts"].items():
            if not template.strip():
                continue
            text = _fill(template, i, total, file_name, bates)
            h = size * 2.4                 # insert_textbox drops text that doesn't fit
            y0 = margin - size if where == "header" else disp.height - margin - size * 1.4
            box = pymupdf.Rect(margin, y0, disp.width - margin, y0 + h)
            box = box * page.derotation_matrix
            before = set(page.get_contents())
            rc = _put_line(page, box, text, size, color, align)
            if rc < 0:
                raise ValueError(tr("\"{text}\" doesn't fit across the page at {size} pt.").format(
                    text=text, size=f"{size:g}"))
            if tagged:
                # (a tagged document: headers, footers, page and Bates numbers are
                # pagination artifacts, which screen readers skip, not the page's text)
                _mark_pagination(page, before, "Header" if where == "header" else "Footer")


def _put_line(page, box, text, size, color, align):
    """Write a header or footer line in box (unrotated page space): Helvetica, as always, when
    the built-in PDF fonts can encode it (the WinAnsi code page); any other text (Arabic,
    Persian, Hebrew, Chinese, Greek, Cyrillic...) through MuPDF's HTML layout, which shapes it
    (Arabic letters joined, right to left) and takes each letter from a font that has it,
    embedded (issue #179: Arabic came out as dots). Returns what's left of the box's height,
    below 0 when the text doesn't fit."""
    from .text_edit import _winansi_ok
    if _winansi_ok(text):
        return page.insert_textbox(box, text, fontsize=size, fontname="helv", color=color,
                                   align=_ALIGN[align], rotate=page.rotation)
    hexcolor = "#%02x%02x%02x" % tuple(round(255 * c) for c in color)
    css = ("* {font-family: sans-serif; font-size: %gpx; color: %s; text-align: %s; "
           "margin: 0; line-height: 1.2}" % (size, hexcolor, align))
    return html_text(page, box, text, css, rotate=page.rotation)


def html_text(page, box, text, css, scale_low=1, rotate=0):
    """Write text (lines) in box through MuPDF's HTML layout (insert_htmlbox: shaped, each
    letter from a font that has it, embedded), for text the built-in PDF fonts can't write.
    What's left of the box's height, below 0 when it doesn't fit even at scale_low (then
    nothing is written). The text is also given as the drawing's ActualText (see
    actual_text): copied, searched and read aloud as typed."""
    import html
    before = set(page.get_contents())
    spare, _scale = page.insert_htmlbox(box, html.escape(text).replace("\n", "<br>"), css=css,
                                        scale_low=scale_low, rotate=rotate)
    if spare >= 0:
        actual_text(page, before, text)
    return spare


def actual_text(page, before, text):
    """Mark the content streams added to page since before (its content xrefs then) as a
    span whose ActualText is text (PDF 32000-1 14.9.4). MuPDF's layout writes Arabic and
    Persian as the joined letter shapes, some of them with no letter behind them (lam came
    back as U+01C4), so copying gave other characters and Find found nothing; readers take
    the ActualText instead (one span, never one inside another: see text_guard)."""
    doc = page.parent
    span = A.actual_text_span(text)
    for x in page.get_contents():
        if x not in before:
            doc.update_stream(x, span + doc.xref_stream(x) + b"\nEMC\n")


WM_BEGIN = b"/Artifact <</Subtype /Watermark /Type /Pagination >> BDC\n"
_WM_START = re.compile(rb"/Artifact\s*<<[^>]*?/Subtype\s*/Watermark\b[^>]*>>\s*BDC")
_MARK_OPS = re.compile(rb"(?<![A-Za-z0-9_])(BDC|BMC|EMC)(?![A-Za-z0-9_])")


def _mark_pagination(page, before, subtype):
    """Wrap the content streams just added to the page as a pagination artifact
    (/Artifact <</Type /Pagination /Subtype /Header>> BDC ... EMC: PDF 32000-1 14.8.2.2)."""
    doc = page.parent
    for x in page.get_contents():
        if x not in before:
            doc.update_stream(x, b"/Artifact <</Type /Pagination /Subtype /%s>> BDC\n"
                              % subtype.encode() + doc.xref_stream(x) + b"\nEMC\n")


def _shaped_watermark(page, spec, center, text, size):
    """A text watermark the built-in PDF fonts can't write (Arabic, Persian, Chinese, Greek,
    Cyrillic...; they're limited to the WinAnsi code page, issue #179): laid out by MuPDF's
    HTML layout (shaped, right to left where it should be, its fonts embedded) on a page of
    its own, then placed like the Helvetica one: bold, centered, turned by the angle, at the
    opacity asked."""
    import html
    color = A.to_rgb(spec.get("color") or "#ff0000")
    hexcolor = "#%02x%02x%02x" % tuple(round(255 * c) for c in color)
    src = pymupdf.open()
    sheet = src.new_page(width=size * (len(text) + 2) * 1.2, height=size * 3)
    sheet.insert_htmlbox(sheet.rect, html.escape(text), css=(
        "* {font-family: sans-serif; font-weight: bold; font-size: %gpx; color: %s; "
        "white-space: nowrap; margin: 0}" % (size, hexcolor)), scale_low=1)
    ink = None
    for b in sheet.get_text("dict")["blocks"]:
        ink = pymupdf.Rect(b["bbox"]) if ink is None else ink | pymupdf.Rect(b["bbox"])
    if ink is None:
        return
    ink &= sheet.rect
    if ink.is_empty:
        return
    sheet.set_cropbox(ink)
    angle = float(spec.get("angle", 45)) + page.rotation
    # the box the turned text takes up on the page, centered on center
    corners = [pymupdf.Point(x, y) * pymupdf.Matrix(-angle)
               for x in (-ink.width / 2, ink.width / 2) for y in (-ink.height / 2, ink.height / 2)]
    box = pymupdf.Rect(min(c.x for c in corners), min(c.y for c in corners),
                       max(c.x for c in corners), max(c.y for c in corners)) + \
        (center.x, center.y, center.x, center.y)
    before = set(page.get_contents())
    page.show_pdf_page(box, src, 0, rotate=angle, overlay=not spec.get("behind"))
    actual_text(page, before, text)
    opacity = float(spec.get("opacity", 0.25))
    if opacity < 1:
        gs = page._set_opacity(CA=opacity, ca=opacity)
        doc = page.parent
        for x in page.get_contents():
            if x not in before:
                doc.update_stream(x, b"q /%s gs\n" % gs.encode() + doc.xref_stream(x) + b"\nQ\n")


def _mark_watermark(page, before):
    """Wrap the content streams just added to the page as a watermark artifact (the standard
    marking Adobe Acrobat and PDF-XChange use), so Remove watermarks can find them later."""
    doc = page.parent
    for x in page.get_contents():
        if x not in before:
            doc.update_stream(x, WM_BEGIN + doc.xref_stream(x) + b"\nEMC\n")


def _strip_watermarks(data):
    """data without its watermark artifacts (marked-content blocks with /Subtype
    /Watermark, nested blocks included). Returns (new data, blocks removed)."""
    out, pos, n = [], 0, 0
    while True:
        m = _WM_START.search(data, pos)
        if not m:
            break
        depth, end = 1, None
        for t in _MARK_OPS.finditer(data, m.end()):
            depth += -1 if t.group(1) == b"EMC" else 1
            if depth == 0:
                end = t.end()
                break
        if end is None:                         # unbalanced: leave the rest alone
            break
        out.append(data[pos:m.start()])
        pos, n = end, n + 1
    out.append(data[pos:])
    return b"".join(out), n


def has_watermark(page):
    if any(a.type[0] == pymupdf.PDF_ANNOT_WATERMARK for a in A.each_annot(page)):
        return True
    return bool(_WM_START.search(page.read_contents()))


def remove_watermarks(doc, pages):
    """Remove watermarks (ours and other apps' marked watermarks, and watermark annotations)
    from the pages. Returns how many were removed."""
    total = 0
    for i in pages:
        page = doc[i]
        for a in list(page.annots(types=[pymupdf.PDF_ANNOT_WATERMARK])):
            page.delete_annot(a)
            total += 1
        xrefs = page.get_contents()
        # a background added with Document > Background keeps its own stream (merged into
        # the rest, Remove background could no longer find and take it out)
        from . import background
        bg = background.stream(page)
        rest = [x for x in xrefs if x != bg]
        if not rest:
            continue
        data, n = _strip_watermarks(b"\n".join(doc.xref_stream(x) or b"" for x in rest))
        if n:
            doc.update_stream(rest[0], data)
            if bg in xrefs:
                doc.xref_set_key(page.xref, "Contents", f"[{bg} 0 R {rest[0]} 0 R]")
            else:
                page.set_contents(rest[0])
            total += n
    return total


def add_watermark(doc, spec):
    """spec: {"text", "size", "color", "opacity", "angle", "pages", "behind"} or
    {"image": path, "opacity", "scale", "pages", "behind"}"""
    for i in spec["pages"]:
        page = doc[i]
        before = set(page.get_contents())
        _add_watermark_page(page, spec)
        _mark_watermark(page, before)


def _add_watermark_page(page, spec):
    disp = page.rect
    center = pymupdf.Point(disp.width / 2, disp.height / 2) * page.derotation_matrix
    if spec.get("image"):
        pm = pymupdf.Pixmap(spec["image"])
        if pm.alpha == 0:
            pm = pymupdf.Pixmap(pm, 1)              # add alpha channel
        pm.set_alpha(bytes([int(255 * spec.get("opacity", 0.3))]) * (pm.width * pm.height))
        w = disp.width * spec.get("scale", 0.5)
        h = w * pm.height / pm.width
        r = pymupdf.Rect(disp.width / 2 - w / 2, disp.height / 2 - h / 2,
                         disp.width / 2 + w / 2, disp.height / 2 + h / 2) * page.derotation_matrix
        page.insert_image(r, pixmap=pm, overlay=not spec.get("behind"), rotate=page.rotation)
        return
    text = spec["text"]
    size = float(spec.get("size", 72))
    from .text_edit import _winansi_ok
    if not _winansi_ok(text):
        _shaped_watermark(page, spec, center, text, size)
        return
    width = pymupdf.get_text_length(text, fontname="hebo", fontsize=size)
    start = center + (-width / 2, size * 0.35)
    angle = float(spec.get("angle", 45)) + page.rotation
    page.insert_text(start, text, fontsize=size, fontname="hebo",
                     color=A.to_rgb(spec.get("color") or "#ff0000"),
                     fill_opacity=spec.get("opacity", 0.25), stroke_opacity=spec.get("opacity", 0.25),
                     morph=(center, pymupdf.Matrix(angle)), overlay=not spec.get("behind"))


BLANK_DPI = 72          # blank-page check: the page drawn this small, in gray
BLANK_DARK = 128        # a pixel darker than this is ink (show-through and paper tint aren't)
BLANK_INK = 0.0003      # at most this share of ink pixels: blank (dust and specks; one
                        # line of text, a page number or a short signature is more)
BLANK_EDGE = 0.05       # the outer 5% is left out: a scanner's shadow along the edges


def is_blank(page):
    """True when the page has nothing worth keeping: no text, no markups or form fields, and
    drawn small almost no ink (a blank sheet through a scanner, specks and all). Made to keep
    a page when in doubt (Batch processing: Delete blank pages)."""
    if page.get_text("text").strip():
        return False
    if page.first_annot is not None or page.first_widget is not None:
        return False
    pm = page.get_pixmap(dpi=BLANK_DPI, colorspace=pymupdf.csGRAY, alpha=False, annots=True)
    w, h, stride = pm.width, pm.height, pm.stride
    dx, dy = int(w * BLANK_EDGE), int(h * BLANK_EDGE)
    samples = pm.samples
    dark = bytes(range(BLANK_DARK))
    ink = 0
    for y in range(dy, h - dy):
        row = samples[y * stride + dx:y * stride + w - dx]
        ink += len(row) - len(row.translate(None, dark))      # (pixels darker than BLANK_DARK)
    area = max(1, (w - 2 * dx) * (h - 2 * dy))
    return ink <= area * BLANK_INK


COMPRESS_EN = {"Same quality (pictures not reduced)": None,
               "Good quality (150 dpi images)": (200, 150, 80),
               "Smaller (100 dpi images)": (130, 100, 65),
               "Smallest (72 dpi images)": (90, 72, 50)}
# the choices as shown (in the user's language); compress() takes these or the English names
COMPRESS = dict(zip((tr("Same quality (pictures not reduced)"),
                     tr("Good quality (150 dpi images)"), tr("Smaller (100 dpi images)"),
                     tr("Smallest (72 dpi images)")), COMPRESS_EN.values()))


def compress(pdf_bytes, out_path, preset, password=None, protect=None):
    """Cut pictures down to the part of them that shows, downsample/recompress them (not with
    "Same quality"), subset fonts, drop unused objects. Protected bytes are opened with
    password and keep their encryption; protect: the save options of the protection to give
    the copy instead (DocumentView.copy_protection)."""
    setting = COMPRESS[preset] if preset in COMPRESS else COMPRESS_EN[preset]
    doc = pymupdf.open(stream=pdf_bytes, filetype="pdf")
    if doc.needs_pass and not doc.authenticate(password or ""):
        doc.close()
        raise PermissionError(tr("Wrong or missing password"))
    if protect is None:
        protect = {"encryption": pymupdf.PDF_ENCRYPT_KEEP} if \
            (doc.metadata or {}).get("encryption") else {}
    from . import shrink
    try:
        shrink.cut_hidden(doc)
    except Exception:
        pass  # (a drawing this can't follow: its pictures are left whole)
    if setting:
        threshold, target, quality = setting
        try:
            doc.rewrite_images(dpi_threshold=threshold, dpi_target=target, quality=quality)
        except Exception:
            pass  # (pictures MuPDF can't re-encode: the rest is compressed, the sizes shown real)
    try:
        doc.subset_fonts()
    except Exception:
        pass  # (fonts MuPDF can't subset are kept whole)
    # (garbage=4 merges equal objects: two markups alike without /P would become one,
    # shown on two pages)
    from .undo_journal import own_pages
    own_pages(doc, range(doc.page_count))
    doc.save(out_path, garbage=4, deflate=True, deflate_images=True, deflate_fonts=True,
             clean=True, use_objstms=1, **protect)
    doc.close()
    return len(pdf_bytes), os.path.getsize(out_path)


# ---- dialogs ----------------------------------------------------------------------
class HeaderFooterDialog(QDialog):
    def __init__(self, parent, page_count):
        super().__init__(parent)
        self.setWindowTitle(tr("Header, footer, page numbers & Bates numbering"))
        self.page_count = page_count
        lay = QVBoxLayout(self)
        lay.addWidget(QLabel(tr("Type text in any position. Tokens:") +
                             "  {page}  {pages}  {date}  {file}  {bates}"))
        grid = QGridLayout()
        self.edits = {}
        for c, align in enumerate((tr("Left"), tr("Center"), tr("Right"))):
            grid.addWidget(QLabel(align), 0, c + 1)
        for r, where in enumerate(("header", "footer")):
            grid.addWidget(QLabel(tr("Header") if where == "header" else tr("Footer")), r + 1, 0)
            for c, align in enumerate(("left", "center", "right")):
                e = QLineEdit()
                grid.addWidget(e, r + 1, c + 1)
                self.edits[(where, align)] = e
        lay.addLayout(grid)
        presets = QHBoxLayout()
        # the {tokens} in the texts put in stay as they are (they're filled in per page)
        for label, key, val in ((tr("Page X of Y"), ("footer", "center"),
                                 tr("Page {page} of {pages}")),
                                (tr("Bates number"), ("footer", "right"), "{bates}"),
                                (tr("Date"), ("header", "right"), "{date}")):
            b = QPushButton(label)
            b.clicked.connect(lambda _=False, k=key, v=val: self.edits[k].setText(v))
            presets.addWidget(b)
        presets.addStretch(1)
        lay.addLayout(presets)
        form = QFormLayout()
        self.size = QDoubleSpinBox()
        self.size.setRange(5, 48)
        self.size.setValue(9)
        self.color = ColorButton()
        self.color.set_color("#000000")
        self.margin = QDoubleSpinBox()
        self.margin.setRange(4, 144)
        self.margin.setValue(24)
        self.margin.setSuffix(" pt")
        self.pages = QLineEdit()
        self.pages.setPlaceholderText(tr("All pages (or e.g. 1-3, 5, 8-)"))
        self.prefix = QLineEdit("ABC")
        self.start = QSpinBox()
        self.start.setRange(0, 10 ** 8)
        self.start.setValue(1)
        self.digits = QSpinBox()
        self.digits.setRange(1, 12)
        self.digits.setValue(6)
        form.addRow(tr("Font size"), self.size)
        form.addRow(tr("Color"), self.color)
        form.addRow(tr("Margin from edge"), self.margin)
        form.addRow(tr("Pages"), self.pages)
        bates = QHBoxLayout()
        bates.addWidget(QLabel(tr("prefix")))
        bates.addWidget(self.prefix)
        bates.addWidget(QLabel(tr("start")))
        bates.addWidget(self.start)
        bates.addWidget(QLabel(tr("digits")))
        bates.addWidget(self.digits)
        form.addRow(tr("Bates numbering"), bates)
        lay.addLayout(form)
        btns = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        btns.accepted.connect(self._ok)
        btns.rejected.connect(self.reject)
        lay.addWidget(btns)
        self.spec = None
        self.error = QLabel()
        self.error.setStyleSheet("color: #c00;")
        lay.addWidget(self.error)

    def _ok(self):
        try:
            pages = parse_pages(self.pages.text(), self.page_count)
        except ValueError as e:
            self.error.setText(str(e))
            return
        texts = {k: e.text() for k, e in self.edits.items() if e.text().strip()}
        if not texts:
            self.error.setText(tr("Type something in at least one position."))
            return
        self.spec = {"texts": texts, "size": self.size.value(), "color": self.color.color(),
                     "margin": self.margin.value(), "pages": pages,
                     "bates_prefix": self.prefix.text(), "bates_start": self.start.value(),
                     "bates_digits": self.digits.value()}
        self.accept()


class WatermarkDialog(QDialog):
    def __init__(self, parent, page_count):
        super().__init__(parent)
        self.setWindowTitle(tr("Watermark"))
        self.page_count = page_count
        lay = QVBoxLayout(self)
        form = QFormLayout()
        self.kind = QComboBox()
        self.kind.addItem(tr("Text"), "text")
        self.kind.addItem(tr("Image"), "image")
        self.text = QComboBox()
        self.text.setEditable(True)
        # suggested watermark words (printed on the pages, in the user's language)
        self.text.addItems([tr("DRAFT"), tr("CONFIDENTIAL"), tr("COPY"), tr("PRELIMINARY"),
                            tr("NOT FOR CONSTRUCTION"), tr("SAMPLE"), tr("VOID")])
        self.image = QLineEdit()
        browse = QPushButton(tr("Browse..."))
        browse.clicked.connect(self._browse)
        img_row = QHBoxLayout()
        img_row.addWidget(self.image)
        img_row.addWidget(browse)
        self.size = QDoubleSpinBox()
        self.size.setRange(8, 400)
        self.size.setValue(80)
        self.color = ColorButton()
        self.color.set_color("#ff0000")
        self.angle = QSpinBox()
        self.angle.setRange(-90, 90)
        self.angle.setValue(45)
        self.angle.setSuffix("°")
        self.opacity = QSlider(Qt.Horizontal)
        self.opacity.setRange(5, 100)
        self.opacity.setValue(25)
        self.behind = QCheckBox(tr("Behind page content"))
        self.pages = QLineEdit()
        self.pages.setPlaceholderText(tr("All pages (or e.g. 1-3, 5)"))
        form.addRow(tr("Type"), self.kind)
        form.addRow(tr("Text"), self.text)
        form.addRow(tr("Image"), img_row)
        form.addRow(tr("Font size"), self.size)
        form.addRow(tr("Color"), self.color)
        form.addRow(tr("Angle"), self.angle)
        form.addRow(tr("Opacity"), self.opacity)
        form.addRow("", self.behind)
        form.addRow(tr("Pages"), self.pages)
        lay.addLayout(form)
        self.error = QLabel()
        self.error.setStyleSheet("color: #c00;")
        lay.addWidget(self.error)
        btns = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        btns.accepted.connect(self._ok)
        btns.rejected.connect(self.reject)
        lay.addWidget(btns)
        self.spec = None

    def _browse(self):
        path, _ = QFileDialog.getOpenFileName(self, tr("Watermark image"), "",
                                              tr("Images") + " (*.png *.jpg *.jpeg *.bmp)")
        if path:
            self.image.setText(path)
            self.kind.setCurrentIndex(self.kind.findData("image"))

    def _ok(self):
        try:
            pages = parse_pages(self.pages.text(), self.page_count)
        except ValueError as e:
            self.error.setText(str(e))
            return
        common = {"pages": pages, "opacity": self.opacity.value() / 100,
                  "behind": self.behind.isChecked()}
        if self.kind.currentData() == "image":
            if not os.path.isfile(self.image.text()):
                self.error.setText(tr("Choose an image file."))
                return
            self.spec = {**common, "image": self.image.text(), "scale": 0.5}
        else:
            if not self.text.currentText().strip():
                self.error.setText(tr("Type the watermark text."))
                return
            self.spec = {**common, "text": self.text.currentText().strip(),
                         "size": self.size.value(), "color": self.color.color(),
                         "angle": self.angle.value()}
        self.accept()


class PageChoice(QWidget):
    """Current page / All pages / Pages: [1-3, 7]."""

    def __init__(self, page_count, current, default_all=True):
        super().__init__()
        from PySide6.QtWidgets import QRadioButton
        self.page_count, self.current = page_count, current
        row = QHBoxLayout(self)
        row.setContentsMargins(0, 0, 0, 0)
        self.r_current = QRadioButton(tr("Current page ({n})").format(n=current + 1))
        self.r_all = QRadioButton(tr("All pages"))
        self.r_some = QRadioButton(tr("Pages:"))
        self.some = QLineEdit()
        self.some.setPlaceholderText(tr("e.g. 1-3, 7"))
        self.some.textEdited.connect(lambda _: self.r_some.setChecked(True))
        for w in (self.r_current, self.r_all, self.r_some, self.some):
            row.addWidget(w)
        (self.r_all if default_all else self.r_current).setChecked(True)

    def pages(self):
        """Chosen page indices (raises ValueError for a bad range)."""
        if self.r_current.isChecked():
            return [self.current]
        if self.r_all.isChecked():
            return list(range(self.page_count))
        if not self.some.text().strip():
            raise ValueError(tr("Type the pages, e.g. 1-3, 7."))
        return parse_pages(self.some.text(), self.page_count)


class BackgroundDialog(QDialog):
    """Document > Background...: solid color, gradient or picture behind the page content."""

    def __init__(self, parent, page_count, current):
        super().__init__(parent)
        from . import background as B
        self.setWindowTitle(tr("Background"))
        lay = QVBoxLayout(self)
        form = QFormLayout()
        self.kind = QComboBox()
        for key, label in (("color", tr("Solid color")), ("gradient", tr("Gradient")),
                           ("image", tr("Picture"))):
            self.kind.addItem(label, key)
        form.addRow(tr("Type"), self.kind)
        self.color = ColorButton()
        self.color.set_color("#fff7e0")
        self.color_label = QLabel(tr("Color"))
        form.addRow(self.color_label, self.color)
        self.color2 = ColorButton()
        self.color2.set_color("#c8daf0")
        form.addRow(tr("Second color"), self.color2)
        self.direction = QComboBox()
        for key, label in B.DIRECTIONS.items():
            self.direction.addItem(label, key)
        form.addRow(tr("Direction"), self.direction)
        self.image = QLineEdit()
        browse = QPushButton(tr("Browse..."))
        browse.clicked.connect(self._browse)
        img_row = QHBoxLayout()
        img_row.addWidget(self.image)
        img_row.addWidget(browse)
        form.addRow(tr("Picture"), img_row)
        self.fit = QComboBox()
        for key, label in B.FITS.items():
            self.fit.addItem(label, key)
        form.addRow(tr("Size"), self.fit)
        op_row = QHBoxLayout()
        self.opacity = QSlider(Qt.Horizontal)
        self.opacity.setRange(5, 100)
        self.opacity.setValue(100)
        self.op_label = QLabel("100%")
        self.opacity.valueChanged.connect(lambda v: self.op_label.setText(f"{v}%"))
        op_row.addWidget(self.opacity, 1)
        op_row.addWidget(self.op_label)
        form.addRow(tr("Opacity"), op_row)
        self.pages = PageChoice(page_count, current)
        form.addRow(tr("Apply to"), self.pages)
        lay.addLayout(form)
        note = QLabel(tr("The background goes behind everything on the page and replaces one "
                      "added here before. Document > Remove background takes it off again. "
                      "It can't show through a scanned page (the scan covers the whole page)."))
        note.setWordWrap(True)
        lay.addWidget(note)
        self.error = QLabel()
        self.error.setStyleSheet("color: #c00;")
        lay.addWidget(self.error)
        btns = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        btns.accepted.connect(self._ok)
        btns.rejected.connect(self.reject)
        lay.addWidget(btns)
        self._rows = {"color2": self.color2, "direction": self.direction,
                      "image": img_row, "fit": self.fit, "color": self.color}
        self._form = form
        self.kind.currentIndexChanged.connect(self._update)
        self._update()
        self.spec = None
        self.page_list = None

    def _show(self, field, on):
        w = self._form.labelForField(field)
        if isinstance(field, QHBoxLayout):
            for i in range(field.count()):
                field.itemAt(i).widget().setVisible(on)
        else:
            field.setVisible(on)
        if w is not None:
            w.setVisible(on)

    def _update(self):
        kind = self.kind.currentData()
        self._show(self.color, kind != "image")
        self.color_label.setText(tr("First color") if kind == "gradient" else tr("Color"))
        self._show(self.color2, kind == "gradient")
        self._show(self.direction, kind == "gradient")
        self._show(self._rows["image"], kind == "image")
        self._show(self.fit, kind == "image")
        self.adjustSize()

    def _browse(self):
        path, _ = QFileDialog.getOpenFileName(self, tr("Background picture"), "",
                                              tr("Images") + " (*.png *.jpg *.jpeg *.bmp *.tif *.tiff)")
        if path:
            self.image.setText(path)

    def _ok(self):
        try:
            pages = self.pages.pages()
        except ValueError as e:
            self.error.setText(str(e))
            return
        kind = self.kind.currentData()
        spec = {"kind": kind, "opacity": self.opacity.value() / 100}
        if kind == "image":
            if not os.path.isfile(self.image.text()):
                self.error.setText(tr("Choose a picture file."))
                return
            try:
                pymupdf.Pixmap(self.image.text())
            except Exception:
                self.error.setText(tr("That file isn't a picture KanzonasPDF can read."))
                return
            spec.update(image=self.image.text(), fit=self.fit.currentData())
        else:
            spec["color"] = self.color.color()
            if kind == "gradient":
                spec.update(color2=self.color2.color(), direction=self.direction.currentData())
        self.spec, self.page_list = spec, pages
        self.accept()
