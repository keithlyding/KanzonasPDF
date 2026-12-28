"""File > Document properties...: the document's title, author, subject and keywords, to read
and change (one undo step), and what the file is: its size, pages, PDF version, the programs
that made it, its dates and its protection. The four go into the document information and,
when the file has XMP metadata, into that too, so the two say the same (a PDF/A file has to)."""

import datetime
import os
import re

import pymupdf
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (QDialog, QDialogButtonBox, QFormLayout, QGroupBox, QHBoxLayout,
                               QLabel, QLineEdit, QPushButton, QVBoxLayout)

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


# ---- suggested values: File > Document properties > Fill in, and Batch's Set document
# properties. A title from the first page's heading (else the file's name), the author from
# Edit > Author name for markups, and what kind of document it is as a keyword. A value the
# file already has is kept unless it's junk a program put there ("Untitled", "Microsoft Word -
# Document1.docx", "Administrator").
_JUNK_TITLE = re.compile(
    r"^(untitled|untitled document|new document|document|drawing|book|sheet|presentation|"
    r"powerpoint presentation|slide|scan|scanned document|img|image|dsc|noname|title|"
    r"anonymous|unknown|none|null|pdf)[\s_\-]*\d*$"
    r"|^microsoft (word|excel|powerpoint|office|visio|publisher)\b"
    r"|\.(pdf|docx?|xlsx?|pptx?|rtf|txt|odt|dwg|dxf|dgn|indd|vsdx?|pub|tiff?|jpe?g|png|bmp)$"
    r"|^[a-z]:\\|^/|\\\\", re.I)
_JUNK_AUTHOR = re.compile(
    r"^(administrator|admin|user|users|owner|author|unknown|default|guest|test|root|none|"
    r"null|pc|windows user|microsoft office user|office user|valued customer|"
    r"(desktop|laptop|win)-[a-z0-9]{4,})$", re.I)
_WORD = re.compile(r"[^\W_]")


def is_junk(key, value):
    """True when value is no real title or author (empty, punctuation, or a program's
    stand-in); Subject and Keywords only when empty."""
    v = " ".join((value or "").split())
    if not _WORD.search(v):
        return True
    if key == "title":
        return bool(_JUNK_TITLE.search(v))
    if key == "author":
        return bool(_JUNK_AUTHOR.match(v))
    return False


def heading(page):
    """The page's title: its biggest line (with the line or two under it in the same size),
    when it's clearly bigger than the text around it; else ''."""
    from . import bookmarks_auto as ba
    rows = [r for r in ba.page_rows(page, 0)
            if not r.toc and len(ba._LETTER.findall(r.text)) >= 3 and len(r.text) <= 150
            and not ba._PAGE_NO.match(r.text.strip())]
    if not rows:
        return ""
    weight = {}
    for r in rows:
        weight[round(r.size, 1)] = weight.get(round(r.size, 1), 0) + r.chars
    body = max(weight, key=weight.get)
    top = max(r.size for r in rows)
    if top < 1.2 * body:
        return ""                       # (all one size: no heading to tell apart)
    k = next(i for i, r in enumerate(rows) if r.size >= 0.97 * top)
    lines = [rows[k]]
    for r in rows[k + 1:k + 3]:
        last = lines[-1]
        if r.size >= 0.97 * top and r.alone and last.alone and \
                -0.5 * r.size <= r.rect.y0 - last.rect.y1 < 0.8 * r.size:
            lines.append(r)
        else:
            break
    return ba.title_case(" ".join(" ".join(r.text.split()) for r in lines))


def name_title(path):
    """A title from the file's name: 'Pump_Spec_rev2.pdf' -> 'Pump Spec rev2' ('' for a
    name that's no title, such as Document1)."""
    base = os.path.splitext(os.path.basename(path or ""))[0]
    t = " ".join(base.replace("_", " ").split())
    return "" if is_junk("title", t) else t


def my_name():
    """The name in Edit > Author name for markups, when one was set ('' otherwise: the login
    name it falls back to on markups is no author for a document)."""
    from . import annotations, paths
    return paths.stored_str(annotations._settings(), "author").strip()


# What kind of document it is, from its page size and words: (key, words that must be there
# (any one), clues (each one found counts); a letter needs one clue, the others two). The words are English with the main ones in the
# app's other languages.
_KINDS = (
    ("invoice", r"\b(invoice|factura|rechnung|facture|fattura)\b|发票",
     (r"invoice\s*(no|#|number|date)", r"bill(ed)?\s+to", r"due\s+date", r"amount\s+due",
      r"balance\s+due", r"payment\s+terms", r"\bnet\s+\d{2}\b", r"\bremit", r"\bsubtotal",
      r"\b(tax|vat|iva|mwst|tva)\b", r"\bqty\b|\bquantity\b", r"unit\s+price")),
    ("receipt", r"\b(receipt|recibo|quittung|beleg|re[çc]u|ricevuta|scontrino|ticket)\b|收据",
     (r"\bsubtotal", r"\btotal\b", r"\b(tax|vat|iva|mwst|tva)\b", r"\bchange\b", r"\bcash\b",
      r"\b(visa|mastercard|amex|debit|credit)\b", r"thank\s+you", r"\btip\b",
      r"\bauth(orization)?\b", r"\bcashier\b")),
    ("purchase order", r"purchase\s+order|orden\s+de\s+compra|bestellung|bon\s+de\s+commande"
     r"|ordine\s+d['’]acquisto",
     (r"\bp\.?\s?o\.?\s*(no|#|number)", r"ship\s+to", r"\bvendor\b|\bsupplier\b",
      r"delivery\s+date", r"unit\s+price", r"\bqty\b|\bquantity\b")),
    ("quote", r"\b(quotation|quote|estimate|presupuesto|cotizaci[óo]n|angebot|devis|"
     r"preventivo)\b",
     (r"valid\s+(until|for)", r"(quote|estimate)\s*(no|#|number|date)", r"\bexpires?\b",
      r"unit\s+price", r"\bsubtotal", r"\bqty\b|\bquantity\b")),
    ("statement", r"\bstatement\b|estado\s+de\s+cuenta|kontoauszug|relev[ée]\s+de\s+compte"
     r"|estratto\s+conto",
     (r"previous\s+balance", r"closing\s+balance|ending\s+balance|new\s+balance",
      r"account\s*(no|#|number)", r"statement\s+(date|period)", r"\bdeposits?\b",
      r"\bwithdrawals?\b")),
    ("contract", r"\b(agreement|contract|contrato|vertrag|contrat|contratto)\b|合同",
     (r"the\s+parties", r"\bhereby\b", r"\bwhereas\b", r"in\s+witness\s+whereof",
      r"governing\s+law", r"terms\s+and\s+conditions", r"\bshall\b.*\bshall\b",
      r"effective\s+date", r"\bsignature\b")),
    ("letter", r"^\s*(dear|estimad[oa]|sehr\s+geehrte|cher|ch[èe]re|gentile|egregio)\b",
     (r"\b(sincerely|regards|yours\s+truly|atentamente|mit\s+freundlichen|cordialement|"
      r"distinti\s+saluti)\b", r"\bre:\s")),
)
_MONEY = re.compile(r"[$€£¥]\s?\d|\b\d{1,3}(?:[,.]\d{3})*[.,]\d{2}\b")
_PHONE = re.compile(r"(\+?\d[\d\s().-]{7,}\d)")
_EMAIL = re.compile(r"\b[\w.+-]+@[\w-]+\.[\w.]+\b")
_DRAWING = re.compile(r"\b(sheet|scale|drawn|checked|approved|rev(ision)?|dwg|project\s+no|"
                      r"title\s+block)\b")


def kind_names():
    """{key: its name, as it goes into Keywords} (msgctxt "kind": Letter here is a letter one
    writes, not the paper size)."""
    return {"invoice": tr("Invoice", ctx="kind"), "receipt": tr("Receipt", ctx="kind"),
            "purchase order": tr("Purchase order", ctx="kind"), "quote": tr("Quote", ctx="kind"),
            "statement": tr("Statement", ctx="kind"), "contract": tr("Contract", ctx="kind"),
            "letter": tr("Letter", ctx="kind"), "business card": tr("Business card", ctx="kind"),
            "drawing": tr("Drawing", ctx="kind"), "form": tr("Form", ctx="kind")}


def kind_of(doc):
    """What kind of document doc is ('invoice', 'receipt', 'business card', 'drawing', ...),
    or '' when it isn't clear: two kinds as likely, or too few clues."""
    if not doc.page_count:
        return ""
    r = doc[0].rect
    short, long_ = sorted((r.width / 72, r.height / 72))
    if 1.8 <= short <= 2.4 and 3.1 <= long_ <= 3.8 and doc.page_count <= 2:
        return "business card"          # (3.5 x 2 in, or 85 x 55 mm; scanned or not)
    text = ""
    for i in range(min(3, doc.page_count)):
        text += doc[i].get_text() + "\n"
        if len(text) > 20000:
            break
    low = text.lower()
    if long_ >= 22 or (long_ >= 16.5 and len(_DRAWING.findall(low)) >= 2):
        return "drawing"                # (ANSI C / ARCH C and up; 11 x 17 with a title block)
    money = len(_MONEY.findall(text))
    narrow = r.width / 72 <= 4.5 and r.height >= 1.5 * r.width
    scores = {}
    for key, must, clues in _KINDS:
        found = re.search(must, low, re.M)
        hits = sum(1 for c in clues if re.search(c, low, re.M))
        if key == "receipt" and narrow and money:
            scores[key] = 10 + hits     # (a till roll's width, with prices)
        elif key == "receipt" and not found and hits >= 4 and money >= 3:
            scores[key] = hits
        elif found and hits >= (1 if key == "letter" else 2):
            scores[key] = hits + (1 if key in ("invoice", "receipt", "quote", "purchase order")
                                  and money >= 2 else 0)
    if scores:
        ranked = sorted(scores.items(), key=lambda kv: -kv[1])
        if len(ranked) > 1 and ranked[0][1] == ranked[1][1]:
            return ""                   # (as much an invoice as a quote: no guess)
        return ranked[0][0]
    try:
        widgets = sum(1 for p in doc for _w in p.widgets())
    except Exception:
        widgets = 0                     # (form fields that can't be read: not a form then)
    if widgets >= 3:
        return "form"
    return ""


def suggestions(doc, path=""):
    """{key: suggested value} for title, author and keywords (only those it can tell)."""
    title = ""
    if doc.page_count:
        try:
            title = heading(doc[0])
        except Exception:
            title = ""                  # (a page whose text can't be read: the file's name)
    if not title or is_junk("title", title):
        title = name_title(path)
    out = {}
    if title:
        out["title"] = title[:200]
    name = my_name()
    if name and not is_junk("author", name):
        out["author"] = name
    try:
        kind = kind_of(doc)
    except Exception:
        kind = ""                       # (text that can't be read: no kind)
    if kind:
        out["keywords"] = kind_names()[kind]
    return out


def with_keyword(now, word):
    """Keywords now with word added at the end (unchanged when it's there already)."""
    words = [w.strip() for w in re.split(r"[;,]", now or "") if w.strip()]
    if any(w.lower() == word.lower() for w in words):
        return (now or "").strip()      # (as it was written: no change to show)
    return ", ".join(words + [word])


def changes(meta, wanted, mode="missing", suggested=None):
    """What setting the properties would change: [(key, now, new, apply)]. wanted: {key:
    value} typed; suggested: {key: value} suggested (a typed one wins). apply is True where the
    file has none, or junk, or mode is "replace"; a suggested keyword is added to the
    keywords there (apply then too). A value the same as now isn't listed."""
    out = []
    suggested = suggested or {}
    for k in EDITABLE:
        now = " ".join((meta.get(k) or "").split()) if k != "keywords" else \
            (meta.get(k) or "").strip()
        typed = (wanted.get(k) or "").strip()
        if typed:
            new, apply = typed, mode == "replace" or is_junk(k, now)
        elif suggested.get(k) and k == "keywords":
            new, apply = with_keyword(now, suggested[k]), True
        elif suggested.get(k):
            new, apply = suggested[k], mode == "replace" or is_junk(k, now)
        else:
            continue
        if new != now:
            out.append((k, now, new, apply))
    return out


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
        self.edits, self.notes = {}, {}
        labels = {"title": tr("Title"), "author": tr("Author"), "subject": tr("Subject"),
                  "keywords": tr("Keywords")}
        can = view.doc.is_pdf and view.allowed(pymupdf.PDF_PERM_MODIFY)
        for k in EDITABLE:
            e = QLineEdit(meta.get(k) or "")
            e.setMinimumWidth(360)
            e.setReadOnly(not can)
            cell = QVBoxLayout()
            cell.setSpacing(0)
            cell.addWidget(e)
            note = QLabel()
            note.setVisible(False)
            note.linkActivated.connect(lambda _l, k=k: self._take(k))
            cell.addWidget(note)
            form.addRow(labels[k], cell)
            self.edits[k], self.notes[k] = e, note
        self.edits["keywords"].setPlaceholderText(tr("Separated by commas"))
        self.offers = {}
        if can:
            row = QHBoxLayout()
            self.b_fill = QPushButton(tr("Fill in"))
            self.b_fill.setToolTip(tr("Suggests a title from the first page, your name as "
                                      "author and the kind of document as a keyword"))
            self.b_fill.clicked.connect(self.fill_in)
            row.addWidget(self.b_fill)
            self.fill_note = QLabel()
            self.fill_note.setWordWrap(True)
            row.addWidget(self.fill_note, 1)
            form.addRow(row)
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

    def fill_in(self):
        """Fill in: an empty or junk box gets its suggestion (marked Suggested); one with a
        value of its own keeps it and offers the suggestion under it, a click away."""
        sug = suggestions(self.view.doc, getattr(self.view, "path", "") or "")
        self.offers = {}
        for k, e in self.edits.items():
            note = self.notes[k]
            new = sug.get(k)
            if k == "keywords" and new:
                new = with_keyword(e.text(), new)
            if not new or new == e.text().strip():
                note.setVisible(False)
                continue
            if k == "keywords" or is_junk(k, e.text()):
                e.setText(new)
                note.setText("<i>%s</i>" % tr("Suggested"))
            else:
                self.offers[k] = new
                note.setText(tr("Suggested: {value}").format(
                    value='<a href="take">%s</a>' % _html(new)))
            note.setVisible(True)
        if not sug:
            self.fill_note.setText(tr("Nothing to suggest: the first page has no heading and "
                                      "the file's name is no title."))
        elif "author" not in sug:
            self.fill_note.setText(tr("For your name as author, set Edit > Author name for "
                                      "markups."))
        else:
            self.fill_note.setText("")

    def _take(self, k):
        if k in self.offers:
            self.edits[k].setText(self.offers.pop(k))
            self.notes[k].setText("<i>%s</i>" % tr("Suggested"))

    def values(self):
        return {k: e.text().strip() for k, e in self.edits.items()}

    def changed(self):
        """The four as typed, when they differ from the document's; else None."""
        meta = self.view.doc.metadata or {}
        vals = self.values()
        if not self.editable or all(vals[k] == (meta.get(k) or "").strip() for k in EDITABLE):
            return None
        return vals


def _html(text):
    return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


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
