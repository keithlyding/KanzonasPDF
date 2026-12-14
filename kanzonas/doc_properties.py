"""File > Document properties...: the document's title, author, subject and keywords, to read
and change (one undo step), and what the file is: its size, pages, PDF version, the programs
that made it, its dates and its protection. The four go into the document information and,
when the file has XMP metadata, into that too, so the two say the same (a PDF/A file has to)."""

import datetime
import os
import re

import pymupdf
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (QDialog, QDialogButtonBox, QFormLayout, QGroupBox, QLabel,
                               QLineEdit, QVBoxLayout)

from .i18n import tr

EDITABLE = ("title", "author", "subject", "keywords")
# the document information keys set_metadata writes (the others it reads are worked out)
_INFO = ("title", "author", "subject", "keywords", "creator", "producer", "creationDate",
         "modDate", "trapped")
_DC = "http://purl.org/dc/elements/1.1/"
_PDF = "http://ns.adobe.com/pdf/1.3/"
_XMP = "http://ns.adobe.com/xap/1.0/"


def write(doc, props, now=None):
    """Set doc's title, author, subject and keywords (props: those keys; empty or missing
    takes one out) in its document information, its modification date to now, and the same
    in its XMP metadata when it has any (dc:title, dc:creator, dc:description, dc:subject,
    pdf:Keywords, xmp:ModifyDate, xmp:MetadataDate). The other properties stay as they were."""
    from .accessibility import _xml, _xmp_put
    from .pdfa import _xmp_date, pdf_date
    now = now or datetime.datetime.now().astimezone()
    old = doc.metadata or {}
    meta = {k: old[k] for k in _INFO if old.get(k)}
    vals = {k: (props.get(k) or "").strip() for k in EDITABLE}
    # (an empty one is taken out; set_metadata keeps one left out of meta as it was)
    meta.update(vals)
    meta["modDate"] = pdf_date(now)
    doc.set_metadata(meta)
    xmp = doc.get_xml_metadata() or ""
    if not xmp.strip():
        return                          # (none to keep in step: none is made)

    def alt(prop, text):
        return '<%s><rdf:Alt><rdf:li xml:lang="x-default">%s</rdf:li></rdf:Alt></%s>' % (
            prop, _xml(text), prop) if text else None

    words = [w.strip() for w in re.split(r"[;,]", vals["keywords"]) if w.strip()]
    stamp = _xmp_date(meta["modDate"])
    for prop, block, prefix, uri in (
            ("dc:title", alt("dc:title", vals["title"]), "dc", _DC),
            ("dc:creator", '<dc:creator><rdf:Seq><rdf:li>%s</rdf:li></rdf:Seq></dc:creator>'
             % _xml(vals["author"]) if vals["author"] else None, "dc", _DC),
            ("dc:description", alt("dc:description", vals["subject"]), "dc", _DC),
            ("dc:subject", '<dc:subject><rdf:Bag>%s</rdf:Bag></dc:subject>' % "".join(
                "<rdf:li>%s</rdf:li>" % _xml(w) for w in words) if words else None, "dc", _DC),
            ("pdf:Keywords", "<pdf:Keywords>%s</pdf:Keywords>" % _xml(vals["keywords"])
             if vals["keywords"] else None, "pdf", _PDF),
            ("xmp:ModifyDate", "<xmp:ModifyDate>%s</xmp:ModifyDate>" % stamp, "xmp", _XMP),
            ("xmp:MetadataDate", "<xmp:MetadataDate>%s</xmp:MetadataDate>" % stamp, "xmp",
             _XMP)):
        xmp = _xmp_put(xmp, prop, block, prefix, uri)
    doc.set_xml_metadata(xmp)


def date_text(pdf_date):
    """A PDF date ('D:20261007131500-05'00'') as the local date and time ('2026-10-07 13:15'),
    or '' when it can't be read."""
    from .pdfa import _xmp_date
    iso = _xmp_date(pdf_date)
    if not iso:
        return ""
    try:
        dt = datetime.datetime.fromisoformat(iso.replace("Z", "+00:00"))
    except ValueError:
        return ""
    if dt.tzinfo is not None:
        dt = dt.astimezone()
    return dt.strftime("%Y-%m-%d %H:%M")


def size_text(n):
    """A file size: '1.4 MB (1,452,331 bytes)'."""
    for unit, k in (("GB", 1 << 30), ("MB", 1 << 20), ("KB", 1 << 10)):
        if n >= k:
            return tr("{size} {unit} ({bytes} bytes)").format(
                size="%.1f" % (n / k), unit=unit, bytes="{:,}".format(n))
    return tr("{bytes} bytes").format(bytes=n)


def page_size_text(page):
    """The first page's size, in inches and millimeters: '8.5 x 11 in (216 x 279 mm)'."""
    r = page.rect
    w, h = r.width, r.height
    return "%s x %s in (%d x %d mm)" % (_num(w / 72), _num(h / 72), round(w / 72 * 25.4),
                                        round(h / 72 * 25.4))


def _num(x):
    return ("%.2f" % x).rstrip("0").rstrip(".")


def security_text(view):
    """What protection the file has: 'None', or its encryption and what it doesn't allow."""
    st = view.security_state()
    if not st["encrypted"]:
        return tr("None")
    perms = view._orig_enc["perms"] if getattr(view, "_orig_enc", None) is not None \
        else view.doc.permissions
    denied = [name for bit, name in (
        (pymupdf.PDF_PERM_PRINT, tr("Printing")),
        (pymupdf.PDF_PERM_MODIFY, tr("Changing the document")),
        (pymupdf.PDF_PERM_COPY, tr("Copying text and pictures")),
        (pymupdf.PDF_PERM_ANNOTATE, tr("Adding comments")),
        (pymupdf.PDF_PERM_FORM, tr("Filling in form fields")),
        (pymupdf.PDF_PERM_ASSEMBLE, tr("Inserting, deleting and rotating pages")))
        if not perms & bit]
    text = tr("Encrypted ({method})").format(method=st["method"])
    if denied:
        text += "\n" + tr("Not allowed:") + "\n" + "\n".join("  " + n for n in denied)
    return text


def facts(view):
    """[(label, text)] of what the document in view is, for the dialog."""
    doc = view.doc
    meta = doc.metadata or {}
    out = []
    path = getattr(view, "path", "") or ""
    if path:
        out.append((tr("File"), os.path.basename(path)))
        out.append((tr("Folder"), os.path.dirname(path)))
        try:
            out.append((tr("File size"), size_text(os.path.getsize(path))))
        except OSError:
            pass                        # (a new document not saved yet has no file)
    out.append((tr("Pages"), str(doc.page_count)))
    if doc.page_count:
        out.append((tr("Page size"), page_size_text(doc[0])))
    if meta.get("format"):
        out.append((tr("PDF version"), meta["format"].replace("PDF ", "")))
    out.append((tr("Application"), meta.get("creator") or "-"))
    out.append((tr("PDF producer"), meta.get("producer") or "-"))
    out.append((tr("Created"), date_text(meta.get("creationDate")) or "-"))
    out.append((tr("Modified"), date_text(meta.get("modDate")) or "-"))
    out.append((tr("Security"), security_text(view)))
    try:
        mo = re.search(r"pdfaid:part\s*(?:=\s*[\"']|>)\s*(\d)", doc.get_xml_metadata() or "")
    except Exception:
        mo = None                       # (XMP that can't be read: shown as not PDF/A)
    part = mo.group(1) if mo else None
    out.append((tr("PDF/A"), tr("PDF/A-{part}").format(part=part) if part else tr("No")))
    out.append((tr("Tagged (accessible)"), tr("Yes") if _tagged(doc) else tr("No")))
    return out


def _tagged(doc):
    try:
        kind, val = doc.xref_get_key(doc.pdf_catalog(), "MarkInfo/Marked")
    except Exception:
        return False                    # (no catalog to read: not a PDF)
    return kind == "bool" and val == "true"


class PropertiesDialog(QDialog):
    """The Document properties window: the four properties to change, the facts below."""

    def __init__(self, parent, view):
        super().__init__(parent)
        self.setWindowTitle(tr("Document properties"))
        self.view = view
        meta = view.doc.metadata or {}
        lay = QVBoxLayout(self)
        box = QGroupBox(tr("Description"))
        form = QFormLayout(box)
        self.edits = {}
        labels = {"title": tr("Title"), "author": tr("Author"), "subject": tr("Subject"),
                  "keywords": tr("Keywords")}
        can = view.doc.is_pdf and view.allowed(pymupdf.PDF_PERM_MODIFY)
        for k in EDITABLE:
            e = QLineEdit(meta.get(k) or "")
            e.setMinimumWidth(360)
            e.setReadOnly(not can)
            form.addRow(labels[k], e)
            self.edits[k] = e
        self.edits["keywords"].setPlaceholderText(tr("Separated by commas"))
        lay.addWidget(box)
        if not can:
            lay.addWidget(QLabel(tr("This PDF is protected against changes: its properties "
                                    "can be read but not changed.")))
        box = QGroupBox(tr("File"))
        form = QFormLayout(box)
        for label, text in facts(view):
            v = QLabel(text)
            v.setTextInteractionFlags(Qt.TextSelectableByMouse)
            v.setWordWrap(True)
            form.addRow(label, v)
        lay.addWidget(box)
        bb = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        bb.accepted.connect(self.accept)
        bb.rejected.connect(self.reject)
        lay.addWidget(bb)
        self.editable = can

    def values(self):
        return {k: e.text().strip() for k, e in self.edits.items()}

    def changed(self):
        """The four as typed, when they differ from the document's; else None."""
        meta = self.view.doc.metadata or {}
        vals = self.values()
        if not self.editable or all(vals[k] == (meta.get(k) or "").strip() for k in EDITABLE):
            return None
        return vals


def show(window, view):
    """Open the dialog over window for view's document; OK writes what changed, one undo
    step."""
    dlg = PropertiesDialog(window, view)
    if not dlg.exec():
        return False
    vals = dlg.changed()
    if vals is None:
        return False
    return bool(view.modify(lambda: write(view.doc, vals), []))
