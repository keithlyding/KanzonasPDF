"""Scrolling view of one open document, plus every editing operation on it."""

import atexit
import gc
import json
import math
import os
import re
import shutil
import sys
import time
from collections import OrderedDict
from concurrent.futures import ThreadPoolExecutor

import pymupdf
from PySide6.QtCore import Qt, Signal, QTimer, QObject, QEvent, QPoint, QPointF, QRectF
from PySide6.QtGui import (QColor, QGuiApplication, QPixmap, QPainter, QPen, QCursor, QImage,
                           QMouseEvent, QRegion)
from PySide6.QtWidgets import (QScrollArea, QWidget, QVBoxLayout, QGridLayout, QInputDialog,
                               QMessageBox, QLineEdit, QProgressDialog, QApplication,
                               QMenu, QHBoxLayout, QLabel, QPushButton)

from . import annotations, dialogs, hit_index, review, signatures, smart_forms, text_edit, \
    undo_journal
from .i18n import tr
from .inline_editor import InlineEditor
from .outside import page_outside_margins
from . import markup_layers, render_layers
from . import find_text, spaces
from .page_widget import PageWidget

PAGE_GAP = 12
CONTENT_BOX_PIXELS = 1600   # Fit to content measures the page in a render this long at most
# tools whose selection is the page's own content (Edit objects; Edit text, the text it
# selects with a click): Copy, Cut, Paste and Duplicate work on it as page content
OBJECT_TOOLS = ("editobjects", "edittext")
SPREAD_GAP = 6          # between the two pages of a spread (View > Page layout > Two pages)
# View > Page layout: one page at a time, pages one under the other, two side by side (one
# spread at a time), two side by side one under the other
PAGE_LAYOUTS = ("single", "continuous", "two", "two_continuous")
MIN_ZOOM, MAX_ZOOM = 0.1, 64.0     # 10% to 6400%, the same ceiling as Acrobat and PDF-XChange
# Qt refuses a widget larger than this on one side. A normal page still reaches 6400%;
# an oversized sheet stops a little earlier so the window can still hold it.
WIDGET_PX = 16_000_000
UNDO_LIMIT = 100          # (30 up to 1.15.15: the owner, 21 Nov 2026, "raise it to 100")
# The undo history also has a memory budget: per document, and for all open documents
# together (the oldest steps go first; the latest is always kept). What counts: MuPDF's
# journal of the changes, and the whole-document copies kept where it can't serve
UNDO_BYTES_PER_DOC = 256 * 1024 * 1024
UNDO_BYTES_TOTAL = 512 * 1024 * 1024
USE_JOURNAL = True        # undo through MuPDF's journal (False: a copy per edit, as up to 1.6)
PAGE_CACHE_PAGES = 24     # parsed per-page data kept for at most about this many pages
FREEZE_ITEMS = 20_000     # a drawing with this many objects is set aside from the collector


def _set_aside(objs):
    """A big drawing's objects (page_objects.Objects) stay until the page changes: hundreds
    of thousands of Python objects that each full pass of Python's garbage collector went
    through again (a quarter to half a second, at random moments: the pointer froze).
    gc.freeze() sets everything alive now aside from those passes; what is set aside is
    still freed as usual when nothing uses it any more, only a reference cycle among it
    waits for _collect_all (a page change that needs it, or closing the file)."""
    if objs is not None and len(objs.items) >= FREEZE_ITEMS:
        gc.collect(1)               # (the youngest garbage first: quick)
        gc.freeze()


def _collect_all():
    """gc.collect(), also of what _set_aside set aside."""
    gc.unfreeze()
    gc.collect()


def _page_held(doc):
    """Whether MuPDF still has one of doc's pages loaded and in use (by a Page, an Annot or a
    lower-level wrapper, perhaps only through a reference cycle). Only then can gc.collect()
    free a page before pages move: it goes through every object Python has, a second or more
    late in a long session or with a big sheet's drawings, so it isn't run for nothing.
    MuPDF's own list of loaded pages is read, as in DocumentView._stale_pages: PyMuPDF's
    Document._page_refs forgets its pages at each change of pages, while an Annot in a cycle
    can keep one alive (the random battery, seed 9, step 1157); a page MuPDF has let go of
    can stay in the list with no users (refs 0)."""
    try:
        p = doc.this.m_internal.open
        while p:
            if p.refs > 0:
                return True
            p = p.next
        return False
    except Exception:
        return True                 # (MuPDF's list isn't reachable: collect, as before)


atexit.register(gc.unfreeze)    # (Python's last collection skips what's set aside)


# Where the document was when last saved (or opened), in the undo and redo lists: the step
# on top of the undo list (_BOTTOM: none) and the one on top of the redo list (None: none).
# Undo or redo back there clears the unsaved-changes mark (the * on the tab; MrWorldAr,
# #217). Steps are told apart by identity; a step that comes back as a new object (a copy of
# the whole document) leaves the mark on, as does any change made outside modify.
_BOTTOM = object()

# The undo and redo lists hold three kinds of step: bytes (the whole document saved before
# the edit, as up to 1.6, where the journal can't serve), _JStep (entries in MuPDF's journal)
# and _DocStep (another document object to show instead: an edit that replaced it).
class _JStep:
    """An edit kept in MuPDF's journal (see undo_journal): the names of its entries, the
    trailer before and after (the journal doesn't keep it), and the pages to read again
    when it's undone or redone (None: all; structural: pages added, removed or moved)."""
    __slots__ = ("journal", "epoch", "names", "pages", "structural", "trailer")

    def __init__(self, journal, names, pages, structural, before, after):
        self.journal = journal
        self.epoch = journal.epoch
        self.names = list(names)
        self.pages = None if pages is None else set(pages)
        self.structural = bool(structural)
        self.trailer = journal.trailer_change(before, after) if before != after else None

    def join(self, names, pages, structural, before, after):
        """Another edit made part of this step (arrow-key nudges, one_undo_step)."""
        self.names += names
        self.pages = None if pages is None or self.pages is None else self.pages | set(pages)
        self.structural = self.structural or bool(structural)
        if before != after:
            old, new = self.journal.trailer_change(before, after)
            if self.trailer:
                old = dict(old, **self.trailer[0])      # (the values from before the step)
                new = dict(self.trailer[1], **new)
            self.trailer = (old, new)

    @property
    def valid(self):
        return self.journal.alive and self.epoch == self.journal.epoch


class _DocStep:
    """The document object to go back (or forward) to, with its journal; kept instead of a
    copy when an edit replaced the document (Apply redactions cleans the file so)."""
    __slots__ = ("doc", "journal", "cost")

    def __init__(self, doc, journal):
        self.doc = doc
        self.journal = journal
        try:
            self.cost = int(pymupdf._as_pdf_document(doc).m_internal.file_size) + \
                (journal.bytes if journal is not None else 0)
        except Exception:
            self.cost = 0

    @property
    def valid(self):
        return not getattr(self.doc, "is_closed", True)


_ERASER_CURSOR = None


def disk_stamp(path):
    """(modified time, size) of a file, to notice when it has changed on disk; None when it
    can't be read."""
    try:
        st = os.stat(path)
    except OSError:
        return None
    return st.st_mtime_ns, st.st_size


def eraser_cursor():
    """A drawn eraser icon; the hotspot is the bottom-left tip that does the erasing."""
    global _ERASER_CURSOR
    if _ERASER_CURSOR is None:
        pm = QPixmap(32, 32)
        pm.fill(Qt.transparent)
        p = QPainter(pm)
        p.setRenderHint(QPainter.Antialiasing)
        p.translate(16, 16)
        p.rotate(-45)
        p.setPen(QPen(QColor(40, 40, 40), 1.5))
        p.setBrush(QColor(240, 110, 130))
        p.drawRoundedRect(QRectF(-4, -6, 16, 12), 2, 2)     # pink rubber body
        p.setBrush(QColor(250, 250, 250))
        p.drawRoundedRect(QRectF(-12, -6, 8, 12), 2, 2)     # white tip
        p.end()
        _ERASER_CURSOR = QCursor(pm, 6, 26)
    return _ERASER_CURSOR


def is_svg(path, data):
    """Whether a picture file is an SVG drawing (by its name, or its start: <svg or <?xml)."""
    if os.path.splitext(path)[1].lower() in (".svg", ".svgz"):
        return True
    head = data[:512].lstrip(b"\xef\xbb\xbf \t\r\n").lower()
    return head.startswith(b"<svg") or (head.startswith(b"<?xml") and b"<svg" in data[:4096])


def svg_drawing(data):
    """An SVG drawing as a one-page PDF of its lines, shapes and text (MuPDF reads it: pictures
    it links to outside the file are left out), or None when it can't be read or draws
    nothing."""
    try:
        with pymupdf.open(stream=data, filetype="svg") as src:
            r = src[0].rect
            if src.page_count != 1 or r.width < 0.5 or r.height < 0.5:
                return None             # (no size: made into a whole empty page otherwise)
            pdf = pymupdf.open("pdf", src.convert_to_pdf())
    except Exception:
        return None                     # (not SVG, or broken: the caller says so)
    if not pdf[0].get_bboxlog():        # (what the page draws: lines, fills, text, pictures)
        pdf.close()
        return None
    return pdf


def link_border(doc, xref):
    """(width, (r, g, b), style) of a link's visible border, or None when it has none.
    style: "S" solid, "D" dashed, "U" underline."""
    if not xref:
        return None
    try:
        kind, w = doc.xref_get_key(xref, "BS/W")
        width = float(w) if kind in ("int", "float") else None
        if width is None:
            kind, arr = doc.xref_get_key(xref, "Border")
            nums = arr.strip("[]").split() if kind == "array" else []
            width = float(nums[2]) if len(nums) >= 3 else 0.0
        if width <= 0:
            return None
        kind, c = doc.xref_get_key(xref, "C")
        rgb = tuple(float(v) for v in c.strip("[]").split()) if kind == "array" else (0, 0, 0)
        if len(rgb) != 3:
            rgb = (0, 0, 0)
        style = doc.xref_get_key(xref, "BS/S")[1].lstrip("/") or "S"
        return width, rgb, style if style in ("S", "D", "U") else "S"
    except (ValueError, IndexError, RuntimeError):
        return None

class _busy:
    """The busy pointer while a command works (most take a fraction of a second; on a huge
    drawing it shows the program is at it)."""

    depth = 0

    def __enter__(self):
        _busy.depth += 1
        QApplication.setOverrideCursor(Qt.WaitCursor)

    def __exit__(self, *exc):
        _busy.depth -= 1
        QApplication.restoreOverrideCursor()
        return False


class OpenCanceled(Exception):
    """Opening was canceled by the user (a password prompt): no error to show."""


_JS_ACTION = re.compile(r"/S\s*/(JavaScript|Launch)\b")    # (Launch: runs a program)
# a script in another kind of action (a Rendition's /JS), or a web address that is one
_JS_KEY = re.compile(r"/JS\b|/URI\s*\(\s*javascript:", re.IGNORECASE)


def remove_scripts(doc):
    """Take every JavaScript action, Launch action (runs a program) and automatic action
    out of doc. PyMuPDF's scrub empties
    the JavaScript actions stored as objects of their own; one written straight into a
    catalog's /OpenAction, an /AA or a link's /A (a common way) stays, so this removes those
    too: /AA (actions run on opening, closing, printing, page visits...) goes wherever it is,
    an /OpenAction or /A only when it is (or leads to) JavaScript, and the document-level
    scripts (the /JavaScript name tree) go. So do the scripts scrub doesn't know: the /JS of
    any other action (a Rendition), javascript: web addresses, and an XFA form holding
    scripts (Acrobat runs them; KanzonasPDF shows the form's ordinary fields)."""
    for xref in range(1, doc.xref_length()):
        try:
            keys = doc.xref_get_keys(xref)
        except Exception:
            continue
        if "AA" in keys:
            doc.xref_set_key(xref, "AA", "null")
        if "JS" in keys:
            doc.xref_set_key(xref, "JS", "null")
        if "URI" in keys:
            kind, val = doc.xref_get_key(xref, "URI")
            if kind == "string" and val.strip().lower().startswith("javascript:"):
                doc.xref_set_key(xref, "URI", "null")
        for key in ("OpenAction", "A"):
            if key not in keys:
                continue
            kind, val = doc.xref_get_key(xref, key)
            if kind == "xref":
                try:
                    val = doc.xref_object(int(val.split()[0]))
                except Exception:
                    continue
            if kind in ("dict", "xref") and (_JS_ACTION.search(val) or "/Next" in val and
                                              "JavaScript" in val or _JS_KEY.search(val)):
                doc.xref_set_key(xref, key, "null")
        if "Names" in keys and doc.xref_get_key(xref, "Names/JavaScript")[0] != "null":
            doc.xref_set_key(xref, "Names/JavaScript", "null")
    _remove_xfa_scripts(doc)


def _remove_xfa_scripts(doc):
    """An XFA form (the catalog's /AcroForm /XFA) whose packets hold a <script> goes: its
    ordinary form fields stay (all KanzonasPDF fills in)."""
    remove_xfa(doc, lambda data: b"<script" in data.lower())


def remove_xfa(doc, test=None):
    """Remove the document's XFA form (the catalog's /AcroForm /XFA: the form again, as XML,
    with the values typed into it in its datasets packet) when test(the bytes of one of its
    packets) is true (None: always); its ordinary form fields stay (all KanzonasPDF fills
    in). True if it was removed."""
    cat = doc.pdf_catalog()
    kind, val = doc.xref_get_key(cat, "AcroForm/XFA")
    if kind == "null":
        return False
    parts = [int(n) for n in re.findall(r"(\d+) 0 R", val)]
    found = not parts or test is None   # (written in place, not as streams: unsure, so it goes)
    for x in parts:
        if found:
            break
        try:
            data = doc.xref_stream(x) if doc.xref_is_stream(x) else b""
        except Exception:
            data = None
        found = data is None or test(data or b"")
    if found:
        doc.xref_set_key(cat, "AcroForm/XFA", "null")
        if doc.xref_get_key(cat, "NeedsRendering")[0] != "null":
            doc.xref_set_key(cat, "NeedsRendering", "null")
    return found


def blank_appearance(doc, widget_xref):
    """Make an emptied text / choice field look empty. PyMuPDF doesn't redraw a field set
    to "" (its old text stayed on the page and in the file), so the field's normal
    appearance is written over with an empty one."""
    kind, val = doc.xref_get_key(widget_xref, "AP/N")
    if kind == "xref":
        doc.update_stream(int(val.split()[0]), b"/Tx BMC\nEMC\n")


def clear_form_data(doc):
    """Empty every form field (Sanitize > Data typed into form fields). The value is kept on
    the field, which is often a parent dictionary above the widget (KanzonasPDF's own fields
    since PyMuPDF 2.0, many Acrobat forms): PyMuPDF's scrub resets only the widget, so the
    value stayed in the file. Each widget is emptied through PyMuPDF (new appearance), then
    every field dictionary loses its /V."""
    for i in range(doc.page_count):
        page = doc[i]
        for w in list(page.widgets() or []):
            t = w.field_type
            try:
                if t in (pymupdf.PDF_WIDGET_TYPE_CHECKBOX, pymupdf.PDF_WIDGET_TYPE_RADIOBUTTON):
                    w.field_value = False
                elif t in (pymupdf.PDF_WIDGET_TYPE_TEXT, pymupdf.PDF_WIDGET_TYPE_COMBOBOX,
                           pymupdf.PDF_WIDGET_TYPE_LISTBOX):
                    w.field_value = ""
                else:
                    continue
                w.update()
                if t != pymupdf.PDF_WIDGET_TYPE_CHECKBOX and \
                        t != pymupdf.PDF_WIDGET_TYPE_RADIOBUTTON:
                    blank_appearance(doc, w.xref)
            except Exception:
                pass  # (a field PyMuPDF can't reset: left as it is)
    for xref in range(1, doc.xref_length()):
        try:
            keys = doc.xref_get_keys(xref)
        except Exception:
            continue
        if "V" in keys and ("FT" in keys or "T" in keys or "Kids" in keys):
            doc.xref_set_key(xref, "V", "null")
            if "RV" in keys:
                doc.xref_set_key(xref, "RV", "null")
    # (an XFA form keeps every value again in its datasets packet)
    remove_xfa(doc)


_ACTUAL_TEXT = re.compile(rb"/ActualText\s*")
_BDC_TAIL = re.compile(rb"[^<>()\[\]]*?>>\s*BDC")


def _actual_texts(data):
    """[(where the /ActualText key and its string are, the string, the drawing inside its
    sequence)] of the marked-content sequences of content stream data carrying ActualText
    in their own dictionary ("/Span <</ActualText (the words)>> BDC ... EMC")."""
    from .added_text import _end_of, _skip_string
    out = []
    for m in _ACTUAL_TEXT.finditer(data):
        i = m.end()
        if data[i:i + 1] == b"(":
            j = _skip_string(data, i)
        elif data[i:i + 1] == b"<" and data[i:i + 2] != b"<<":
            j = data.find(b">", i) + 1
            if j <= 0:
                continue
        else:
            continue
        tail = _BDC_TAIL.match(data, j)
        if tail is None:
            continue
        end = _end_of(data, tail.end())
        if end is None:
            continue
        out.append(((m.start(), j), data[i:j], data[tail.end():end[0]]))
    return out


def redact_page(page):
    """Apply the page's redaction marks (Apply redactions, Apply selected redactions): text,
    pictures and line art under them removed. A tagged span's ActualText (the words again,
    "/Span <</ActualText (Tagged secret words)>> BDC ... EMC") that a mark covered part of
    stayed: MuPDF takes the letters away and keeps their wrapper, and the page's text even
    read the words back. The page's drawing is cleaned first (as the clean-up after does
    anyway), so that each such sequence's drawing reads the same before and after unless a
    mark took something from it; one whose drawing changed loses its ActualText (what is left
    of its letters reads as itself)."""
    doc = page.parent
    before = []
    if any(b"/ActualText" in (doc.xref_stream(x) or b"") for x in page.get_contents()):
        page.clean_contents()
        for x in page.get_contents():
            before += _actual_texts(doc.xref_stream(x) or b"")
    page.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_PIXELS,
                          graphics=pymupdf.PDF_REDACT_LINE_ART_REMOVE_IF_TOUCHED,
                          text=pymupdf.PDF_REDACT_TEXT_REMOVE)
    if not before:
        return
    k = 0
    for x in page.get_contents():
        data = doc.xref_stream(x) or b""
        drop = []
        for where, text, inside in _actual_texts(data):
            # (in order: a sequence redaction emptied may be gone; one not found as it was,
            # whatever the reason, loses its ActualText too)
            j = next((j for j in range(k, len(before)) if before[j][1] == text), None)
            if j is None or before[j][2] != inside:
                drop.append(where)
            if j is not None:
                k = j + 1
        if drop:
            for a, b in reversed(drop):
                data = data[:a] + data[b:]
            doc.update_stream(x, data)


def forget_redacted(page, clean=True):
    """Take out what a page keeps of itself from before its redaction marks were applied:
    the marked-content wrappers of the text taken away (MuPDF's redaction leaves
    "/Span <</ActualText (the words)>> BDC EMC" around nothing, the words readable in the
    file; clean: the page's drawing is cleaned, which drops them), its thumbnail (a picture
    of the page as it was) and a program's private copy of it (/PieceInfo: Illustrator keeps
    its whole drawing there), and the title a table of contents page remembers
    (bookmarks_auto: it's drawn on the page, and may have been under a mark)."""
    from . import added_text, bookmarks_auto
    added_text.prune(page)              # (an added block's marker with nothing left in it)
    if clean:
        page.clean_contents()
    doc = page.parent
    bookmarks_auto.forget_title(page)
    for key in ("Thumb", "PieceInfo"):
        if doc.xref_get_key(page.xref, key)[0] != "null":
            doc.xref_set_key(page.xref, key, "null")


def remove_private_data(doc):
    """Remove every program's private data (/PieceInfo, on pages, drawings and the
    document): Illustrator keeps a whole copy of the drawing there, which no reader shows."""
    for xref in range(1, doc.xref_length()):
        try:
            if doc.xref_get_key(xref, "PieceInfo")[0] != "null":
                doc.xref_set_key(xref, "PieceInfo", "null")
        except Exception:
            continue


# keys whose strings are text people read (not styles, codes or KanzonasPDF's own data):
# structure tags' alternate text, ActualText, expansion and title, tooltips, notes and their
# rich text, titles, document information, page label prefixes (/P), destination names, file
# names, layer names, web addresses (a bookmark's, a button's) and form field values (also
# of a field on no page)
_TEXT_KEYS = {"Alt", "ActualText", "E", "T", "TU", "TM", "Contents", "RC", "Title", "Subj",
              "Subject", "Author", "Keywords", "Creator", "Producer", "P", "D", "Dest",
              "F", "UF", "Desc", "Name", "URI", "V", "DV", "RV"}
# arrays whose strings are text: name trees' names, a list field's values and options
_TEXT_ARRAYS = {"Names", "V", "DV", "Opt"}


# the document information keys Search & redact counts as properties (hidden_matches)
_INFO_COUNTED = {"Title", "Author", "Subject", "Keywords", "Creator", "Producer"}


def scrub_strings(doc, pat, clean, count=False):
    """Every text string in doc's objects that pat matches, replaced by clean(text): what
    Search & redact can't reach otherwise (a tagged PDF's alternate text and ActualText,
    a link's note, page labels, named destinations, layer names, web addresses, fields on
    no page...). Only strings people read are looked at (_TEXT_KEYS, _TEXT_ARRAYS, every
    string of the document information): a style (/DA) or KanzonasPDF's own data (/KZ...)
    holding the word "fill" stays as it is. Redaction marks keep their own text (a mark
    not applied yet keeps its term), and signatures and the encryption dictionary are left
    alone (their strings are binary).

    count: change nothing, and return how many such strings match, leaving out what
    hidden_matches counts in its own places (markups and fields on pages, bookmark titles,
    the standard properties)."""
    found = 0
    m = pymupdf.mupdf
    pdf = pymupdf._as_pdf_document(doc)
    skip = set()
    enc = m.pdf_dict_gets(m.pdf_trailer(pdf), "Encrypt")
    if m.pdf_is_indirect(enc):
        skip.add(m.pdf_to_num(enc))
    # (every string of the document information is text: a program's own keys, /Company say)
    info = m.pdf_dict_gets(m.pdf_trailer(pdf), "Info")
    info = m.pdf_to_num(info) if m.pdf_is_indirect(info) else 0
    for xref in range(1, doc.xref_length()):
        if xref in skip:
            continue
        try:
            obj = m.pdf_load_object(pdf, xref)
        except Exception:
            continue
        if not m.pdf_is_dict(obj):
            continue
        if m.pdf_to_name(m.pdf_dict_gets(obj, "Subtype")) == "Redact" or \
                m.pdf_to_name(m.pdf_dict_gets(obj, "Type")) in ("Sig", "DocTimeStamp") or \
                m.pdf_dict_gets(obj, "ByteRange").m_internal:
            continue
        if count and m.pdf_dict_gets(obj, "Subtype").m_internal and \
                m.pdf_dict_gets(obj, "Rect").m_internal:
            continue                            # (a markup, a field or a link on a page)
        outline = count and m.pdf_dict_gets(obj, "Title").m_internal and \
            m.pdf_dict_gets(obj, "Parent").m_internal
        todo = [(obj, "")]
        while todo:
            o, held_by = todo.pop()
            is_dict = m.pdf_is_dict(o)
            for i in range(m.pdf_dict_len(o) if is_dict else m.pdf_array_len(o)):
                key = m.pdf_to_name(m.pdf_dict_get_key(o, i)) if is_dict else held_by
                if key.startswith("KZ"):
                    continue                    # (KanzonasPDF's own data: _scrub_terms)
                val = m.pdf_dict_get_val(o, i) if is_dict else m.pdf_array_get(o, i)
                if m.pdf_is_indirect(val):
                    continue                    # (looked at as an object of its own)
                if m.pdf_is_string(val):
                    if not (xref == info and o is obj or
                            (key in _TEXT_KEYS if is_dict else key in _TEXT_ARRAYS)):
                        continue
                    text = m.pdf_to_text_string(val)
                    if count:
                        if o is obj and (outline and key == "Title" or
                                         xref == info and key in _INFO_COUNTED):
                            continue            # (counted as a bookmark or a property)
                        found += bool(pat.search(text))
                        continue
                    if pat.search(text):
                        new = m.pdf_new_text_string(clean(text))
                        if is_dict:
                            m.pdf_dict_put(o, m.pdf_dict_get_key(o, i), new)
                        else:
                            m.pdf_array_put(o, i, new)
                elif m.pdf_is_dict(val) or m.pdf_is_array(val):
                    todo.append((val, key))
    return found


def _xfa_has(pat):
    """A remove_xfa test: an XFA packet holding pat (&#84; and the like read as the
    characters they stand for)."""
    import html
    return lambda data: bool(pat.search(html.unescape(data.decode("utf-8", "replace"))))


def xfa_matches(doc, pat):
    """True when the document's XFA form holds pat (nothing is changed)."""
    cat = doc.pdf_catalog()
    kind, val = doc.xref_get_key(cat, "AcroForm/XFA")
    if kind == "null":
        return False
    test = _xfa_has(pat)
    for x in [int(n) for n in re.findall(r"(\d+) 0 R", val)]:
        try:
            if doc.xref_is_stream(x) and test(doc.xref_stream(x) or b""):
                return True
        except Exception:
            continue
    return False


class _not_busy:
    """A message box while a command works: the usual pointer over it, the busy one after."""

    def __enter__(self):
        self.n = _busy.depth
        for _ in range(self.n):
            QApplication.restoreOverrideCursor()

    def __exit__(self, *exc):
        for _ in range(self.n):
            QApplication.setOverrideCursor(Qt.WaitCursor)
        return False


class _AnnotShot:
    """What the hit test (DocumentView._annot_hit) reads of a markup, read once: moving the
    mouse over a page with thousands of markups then tests the ones near it without loading
    them again (loading one walks the page's list of markups: 6 ms each with 5,000). Its
    kind, flags and box are read with the page's list of boxes; the rest (full) when it is
    first needed. parent is set to the page only while testing (the measurement label test
    reads it); label (the tooltip's kind of markup) is read when first shown."""
    __slots__ = ("xref", "type", "flags", "rect", "full", "border", "vertices", "colors",
                 "info", "parent", "label", "arrays", "leader")

    def __init__(self, annot):
        self.xref = annot.xref
        self.type = annot.type
        self.flags = annot.flags
        self.rect = annot.rect
        self.full = False
        self.border = self.vertices = self.colors = self.info = None
        self.parent = None
        self.label = None
        self.arrays = None
        self.leader = None

    def fill(self, annot):
        self.border = annot.border
        self.vertices = annot.vertices
        self.arrays = None              # (long lines' points as arrays: DocumentView._near_path)
        self.colors = annot.colors
        self.info = annot.info
        # (a Line's /LL: a dimension, drawn away from its points: dimensions.hit)
        if annot.type[0] == pymupdf.PDF_ANNOT_LINE:
            from . import dimensions
            self.leader = dimensions.leader(annot)
        else:
            self.leader = 0.0
        self.full = True

    # markups the hit test finds by their box alone (notes, text boxes, stamps...)
    BY_BOX = frozenset((
        pymupdf.PDF_ANNOT_TEXT, pymupdf.PDF_ANNOT_FREE_TEXT, pymupdf.PDF_ANNOT_STAMP,
        pymupdf.PDF_ANNOT_FILE_ATTACHMENT, pymupdf.PDF_ANNOT_CARET,
        pymupdf.PDF_ANNOT_REDACT, pymupdf.PDF_ANNOT_SOUND))

    def decided(self, pt, tol):
        """True when the hit test can run on what's read so far: a box-only kind, a
        locked or hidden markup, or a point outside its box."""
        if self.full or self.type[0] in self.BY_BOX or (self.flags or 0) & (
                pymupdf.PDF_ANNOT_IS_LOCKED | pymupdf.PDF_ANNOT_IS_HIDDEN):
            return True
        return not (+self.rect + (-tol, -tol, tol, tol)).contains(pt)



def _annot_flags(doc, xref):
    """An annotation's /F flags, read without loading it."""
    kind, val = doc.xref_get_key(xref, "F")
    try:
        return int(float(val)) if kind == "int" or kind == "float" else 0
    except ValueError:
        return 0

def _spans_in(lines, line, d):
    """(rect, line of just its spans) of the spans of line, moved by d, found among the
    page's lines (as read now, joined to another line), or None."""
    want = [(s["text"], s["origin"][0] + d.x, s["origin"][1] + d.y) for s in line["spans"]
            if s["text"].strip()]
    if not want:
        return None
    found = []
    for text, x, y in want:
        hit = None
        for _r, ln in lines:
            hit = next((s for s in ln["spans"] if s["text"] == text and
                        abs(s["origin"][0] - x) < 1.5 and abs(s["origin"][1] - y) < 1.5),
                       None)
            if hit is not None:
                found.append((hit, ln["dir"]))
                break
        if hit is None:
            return None
    box = pymupdf.Rect()
    for s, _dir in found:
        box |= pymupdf.Rect(s["bbox"])
    return box, {"bbox": box, "dir": found[0][1], "spans": [s for s, _dir in found]}


def _spans_once(items):
    """items with no letters twice: the spans a text item shares with one before it (the
    same text at the same spot) taken out of it, and an item left with none dropped. Text
    restyled beside other text on its baseline can be read joined to it, and the other text,
    selected too, was then selected again as part of it: Properties read the joined line's
    strikethrough for one of the two only and showed it off (nightly battery, issue #225,
    seed 2026121603, tagged)."""
    seen, out = set(), []
    for it in items:
        if it["kind"] != "text":
            out.append(it)
            continue
        lines = []
        for _r, ln in it.get("lines") or []:
            spans = []
            for sp in ln["spans"]:
                key = (sp["text"], round(sp["origin"][0], 1), round(sp["origin"][1], 1))
                if not sp["text"].strip() or key not in seen:
                    spans.append(sp)
                    if sp["text"].strip():
                        seen.add(key)
            if not any(sp["text"].strip() for sp in spans):
                continue
            if len(spans) == len(ln["spans"]):
                lines.append((_r, ln))
                continue
            box = pymupdf.Rect()
            for sp in spans:
                box |= pymupdf.Rect(sp["bbox"])
            lines.append((box, dict(ln, bbox=tuple(box), spans=spans)))
        if not lines:
            continue
        if len(lines) == len(it["lines"]) and all(a is b for a, b in zip(lines, it["lines"])):
            out.append(it)
            continue
        box = pymupdf.Rect()
        for r, _ln in lines:
            box |= r
        part = dict(it, rect=box, quad=box.quad, lines=lines)
        part.pop("added", None)         # (part of an Add text block is no longer all of it)
        out.append(part)
    return out


def _text_kept(texts, item, lines):
    """The paragraph that is text item (read before an undo or redo) after it: the one with
    the same lines nearest to where it was (the step moved it back), else the one where it
    was (the step changed its words)."""
    def words(t):
        return [text_edit.line_text(ln) for _r, ln in t.get("lines") or []]
    r = pymupdf.Rect(item["rect"])
    at = _text_at(texts, r)
    if at is not None and words(at) == lines:
        return at
    same = [t for t in texts if words(t) == lines]
    if same:
        return min(same, key=lambda t: abs(t["rect"].x0 - r.x0) + abs(t["rect"].y0 - r.y0))
    return at


def _text_at(texts, r):
    """The text object (Edit objects) that is the paragraph expected at rect r after an edit:
    the one starting at its corner, else the one covering most of it. Written again, a line's
    box can come out a point or two off (another font's ascent; the owner, 11 Nov: text
    moved with the arrow keys was sometimes unselected mid-move)."""
    r = pymupdf.Rect(r)
    exact = [t for t in texts if abs(t["rect"].x0 - r.x0) < 1.5 and abs(t["rect"].y0 - r.y0) < 1.5]
    if exact:
        return exact[0]
    best, best_k = None, 0.5
    area = max(r.get_area(), 1e-6)
    for t in texts:
        tr_ = pymupdf.Rect(t["rect"])
        inter = tr_ & r
        if inter.is_empty:
            continue
        k = inter.get_area() / max(area, tr_.get_area(), 1e-6)     # (not a small one in it)
        if k > best_k:
            best, best_k = t, k
    return best


def _line_key(line):
    """A line of the page's text told from others: its words, where it starts, its size and
    font."""
    span = text_edit.main_span(line)
    o = line["spans"][0]["origin"]
    return (text_edit.line_text(line).strip(), round(o[0], 1), round(o[1], 1),
            round(span["size"], 1), span["font"])


class _Canvas(QWidget):
    """The gray canvas the pages lie on. In CAD mode a selection box or lasso can start (and
    end) on it, off the page: a sheet covered by one object (a background, a scan) leaves no
    empty paper to start a box on."""
    def __init__(self, view):
        super().__init__()
        self._view = view
        self.setMouseTracking(True)     # (a click, move, click box follows the pointer here)
        # its gray is its own: a style sheet with no selector here reached every widget made
        # on the pages, right-click menus included, which stayed this dark gray with the Light
        # theme (issue #175)
        self.setObjectName("kzCanvas")
        self.setAttribute(Qt.WA_StyledBackground, True)

    def _page_at(self, pos):
        """The page nearest to canvas point pos, and pos in that page's coordinates."""
        best = None
        for w in getattr(self._view, "pages", []):
            if not w.isVisible():
                continue
            g = w.geometry()
            dx = max(g.left() - pos.x(), 0, pos.x() - g.right())
            dy = max(g.top() - pos.y(), 0, pos.y() - g.bottom())
            d = dx + dy
            if best is None or d < best[0]:
                best = (d, w)
        if best is None:
            return None, None
        w = best[1]
        return w, QPointF(pos) - QPointF(w.pos())

    def mousePressEvent(self, e):
        from . import cad_grips, cad_select
        v = self._view
        hot = cad_grips.owner(v) if getattr(v, "doc", None) is not None else None
        if hot is not None and e.button() in (Qt.LeftButton, Qt.RightButton):
            # (a grip made hot by a click: this click places it, off the page too)
            self._fwd = hot
            self._send(hot, e, hot.mousePressEvent)
            return
        if e.button() == Qt.LeftButton and getattr(v, "doc", None) is not None:
            pk = v._cad_pick
            if pk is not None:
                w = pk["w"]
                pos = QPointF(w.mapFromGlobal(e.globalPosition()))
            else:
                w, pos = self._page_at(e.position())
            if w is not None and cad_select.active(w) and \
                    (v._cad_cmd is None or v._cad_cmd.selecting):
                cad_select.press(w, e, pos, w.to_pdf(pos), outside=True)
                self._down = w
                e.accept()
                return
        # anywhere else in the gray: the nearest page has it, as a point outside it, so a
        # markup can be drawn, put or moved there (issue #82); that page then makes room
        if getattr(v, "doc", None) is not None and not v.read_only:
            w, _pos = self._page_at(e.position())
            if w is not None:
                self._fwd = w
                self._send(w, e, w.mousePressEvent)
                return
        super().mousePressEvent(e)

    def _send(self, w, e, handler):
        """Hand mouse event e to page widget w, at its place in w's coordinates."""
        local = QPointF(w.mapFromGlobal(e.globalPosition()))
        ev = QMouseEvent(e.type(), local, e.globalPosition(), e.button(), e.buttons(),
                         e.modifiers())
        handler(ev)
        self.update_gray()              # (what's drawn out here: _paint_overlays)

    def mouseDoubleClickEvent(self, e):
        from . import cad_grips
        v = self._view
        hot = cad_grips.owner(v) if getattr(v, "doc", None) is not None else None
        if hot is not None:
            self._fwd = hot
            self._send(hot, e, hot.mouseDoubleClickEvent)
            return
        if getattr(v, "doc", None) is not None and not v.read_only and v._cad_pick is None:
            w, _pos = self._page_at(e.position())
            if w is not None:
                self._send(w, e, w.mouseDoubleClickEvent)
                return
        super().mouseDoubleClickEvent(e)

    def mouseMoveEvent(self, e):
        from . import cad_select
        w = getattr(self, "_down", None)
        if w is not None and e.buttons() and w._cad_down is not None:
            cad_select.move(w, e, QPointF(w.mapFromGlobal(e.globalPosition())))
            return
        if not e.buttons() and self._view._cad_pick is not None:
            cad_select.hover(self._view._cad_pick["w"], e)
            return
        fwd = getattr(self, "_fwd", None)
        if fwd is not None and e.buttons():
            self._send(fwd, e, fwd.mouseMoveEvent)
            return
        if not e.buttons() and getattr(self._view, "doc", None) is not None:
            w, _pos = self._page_at(e.position())
            if w is not None:           # (the cursor and what's under the pointer)
                self._send(w, e, w.mouseMoveEvent)
                # (the page's own cursor, or none: one kept here would show on the page too,
                # a text cursor left on blank paper, once the page unsets its own)
                if w.testAttribute(Qt.WA_SetCursor):
                    self.setCursor(w.cursor())
                else:
                    self.unsetCursor()
                return
        super().mouseMoveEvent(e)

    def mouseReleaseEvent(self, e):
        from . import cad_select
        w, self._down = getattr(self, "_down", None), None
        if w is not None and w._cad_down is not None:
            cad_select.release(w, e, QPointF(w.mapFromGlobal(e.globalPosition())))
            return
        fwd, self._fwd = getattr(self, "_fwd", None), None
        if fwd is not None:
            self._send(fwd, e, fwd.mouseReleaseEvent)
            return
        super().mouseReleaseEvent(e)

    def update_gray(self):
        """Repaint the gray shown between and around the pages (not the pages: they paint
        themselves), where a page's preview reaching past it is drawn."""
        area = self.visibleRegion()
        for w in getattr(self._view, "pages", []):
            if w.isVisible():
                area -= QRegion(w.geometry())
        if not area.isEmpty():
            self.update(area)

    def _paint_overlays(self, p):
        """What a page is drawing, placing or moving (its _paint_overlay), where it reaches
        into the gray: a stamp following the pointer, a box dragged off the page, a markup
        moved beside it (the owner, 11 Nov: markups put in the gray "disappear until I
        click"). The pages lie over this, so only the part in the gray shows."""
        v = self._view
        doc = getattr(v, "doc", None)
        if doc is None or doc.is_closed:
            return
        for w in getattr(v, "pages", []):
            if not w.isVisible() or w.index >= doc.page_count:
                continue
            if not (w.in_progress() or getattr(w, "_gray_had", False)):
                continue
            p.save()
            p.translate(QPointF(w.pos()))
            p.setRenderHint(QPainter.Antialiasing)
            try:
                w._paint_overlay(p, doc[w.index])
            except Exception:
                pass  # (an overlay that can't be drawn: the rest of the page is)
            p.restore()

    def paintEvent(self, e):
        super().paintEvent(e)
        from . import cad_select
        p = QPainter(self)
        try:
            cad_select.paint_outside(self._view, p)
            self._paint_overlays(p)
        finally:
            p.end()


def _capture_png(payload):
    """The PNG of a captured area (Capture area draws its picture when it's first wanted,
    Copy picture keeps the PNG)."""
    if payload.get("png") is None:
        from PySide6.QtCore import QBuffer, QByteArray, QIODevice
        data = QByteArray()
        buf = QBuffer(data)
        buf.open(QIODevice.OpenModeFlag.WriteOnly)
        payload["picture"]().save(buf, "PNG")
        buf.close()
        payload["png"] = bytes(data)
    return payload["png"]


def _capture_for(payload):
    """The captured snapshot's PDF bytes for pasting: its pictures cut to the area (not the
    rest of a scanned sheet in every paste), cut on a thread of its own since the capture
    (capture.start_cut); a paste before that's done waits for it."""
    if payload.get("cut") is None:
        cutting = payload.get("cutting")
        if cutting is None:
            from . import capture
            cutting = payload["cutting"] = capture.start_cut(payload["pdf"], payload["box"])
        busy = not cutting.ready()
        if busy:
            QApplication.setOverrideCursor(Qt.WaitCursor)
        try:
            payload["cut"] = cutting.result()
        finally:
            if busy:
                QApplication.restoreOverrideCursor()
    return payload["cut"]


class DocumentView(QScrollArea):
    _rulers = None                  # (top, left, corner) while View > Rulers is on
    _pointer = None                 # (page index, x, y): pointer_pos
    _orig_data = None               # original file bytes (signed / protected files only)
    _orig_enc = None                # original protection, to keep it when saving edits
    pageChanged = Signal(int)
    documentChanged = Signal()      # content edited (thumbnails / title need refresh)
    structureChanged = Signal()     # pages added / removed / reordered (undo, redo)
    pageResized = Signal(int)       # a page turned: its size as shown changed
    zoomChanged = Signal(float)
    statusMessage = Signal(str)
    searchChanged = Signal(int, int, bool)   # match shown (1-based, 0 = none), matches, still searching
    openFileRequested = Signal(str, int)      # a link to another PDF: path, page (0-based)
    selectionChanged = Signal()
    objectSelectionChanged = Signal()   # the page's objects selected (obj_sel) changed: Properties
    toolDefaultsChanged = Signal(str)     # a tool's default style was set (Set as Default)
    signedDocument = Signal()
    oneShotPlaced = Signal()        # a signature / initials / date was placed
    selectToolRequested = Signal()
    previousToolRequested = Signal()    # Escape: back to the mouse mode's tool
    calibrateRequested = Signal(int, float)    # page index, drawn length in points
    scaleChanged = Signal()
    scaleDialogRequested = Signal(int)      # page index: open Set scale for it (a banner's button)
    layersChanged = Signal()
    requestSignature = Signal(int, int)      # page index, signature field xref
    textToolPropsChanged = Signal()          # Edit text: the line's font / size to show
    # the open Edit text / Add text box's selected words' style for Properties to show
    # (InlineEditor.shown_format), or None when the box closes
    editorFormat = Signal(object)
    historyChanged = Signal()       # an undo or redo done: what can be undone / redone now
    # a box to type in opened or closed on a page (Add text, Edit text, a form field): what's
    # typed there isn't in the document yet, but Save applies it, so Save is offered meanwhile
    pendingChanged = Signal()
    pageLayoutChanged = Signal()    # View > Page layout changed (the menu's tick follows)
    pointerMoved = Signal()         # the pointer's place on a page (pointer_pos) changed
    linkAside = Signal(object)      # Ctrl+middle-click on a link to a page of this document:
    #                                 its place in a view-only tab or the split view
    jumpFrom = Signal(object)       # a jump (a link, bookmark, Go to page...) leaves this
    #                                 place (location()): Back comes back to it
    toolUsed = Signal()             # a markup drawn with Reuse off: back to the mouse mode's tool
    reuse_tools = True              # the status bar's Reuse (MainWindow sets it)

    def __init__(self, path, parent=None, doc=None):
        """doc: a new document not yet saved (File > New PDF); path is then the name Save
        suggests, and Save asks where to save it (see untitled)."""
        super().__init__(parent)
        self.path = os.path.abspath(path)
        self.untitled = doc is not None
        # the file as it was read, to notice a newer one (see MainWindow.open_file)
        self.disk_stamp = None if doc is not None else disk_stamp(self.path)
        if doc is not None:
            data = None
            self.doc = doc
        else:
            # Load from memory so the file is not locked on Windows and can be overwritten
            # on save.
            with open(self.path, "rb") as f:
                data = f.read()
            self.doc = pymupdf.open(stream=data, filetype="pdf")
        # Keep what's needed to save without losing the file's protection or signatures:
        # the original bytes (an unchanged file is saved as an exact copy) and its encryption.
        self._orig_data = data
        self._orig_enc = None
        if (self.doc.metadata or {}).get("encryption") or self.doc.needs_pass:
            self._orig_enc = {"needs_pass": bool(self.doc.needs_pass), "user_pw": None,
                              "owner_pw": None}
        if self.doc.needs_pass:
            rc, prompt = 0, tr("{name} is protected:").format(name=os.path.basename(path))
            for _try in range(3):           # a mistyped password can be typed again
                pw, ok = QInputDialog.getText(self, tr("Password required"), prompt,
                                              QLineEdit.Password)
                if not ok:
                    raise OpenCanceled()    # (Cancel: nothing to report)
                rc = self.doc.authenticate(pw)
                if rc:
                    break
                prompt = tr("Wrong password. {name} is protected:").format(
                    name=os.path.basename(path))
            if not rc:
                raise ValueError(tr("Wrong or missing password"))
            if rc & 2:
                self._orig_enc["user_pw"] = pw
            if rc & 4:
                self._orig_enc["owner_pw"] = pw
        if self.doc.page_count == 0:
            raise ValueError(tr("The PDF has no pages"))
        if self._orig_enc is not None:
            self._orig_enc["perms"] = self.doc.permissions
        try:
            signed = self.doc.get_sigflags() >= 1 or self._has_filled_signature()
        except Exception:
            signed = False
        if self._orig_enc is None and not signed:
            self._orig_data = None          # plain file: no need to keep a second copy
        self._owner_authorized = self._orig_enc is None or bool(self._orig_enc.get("owner_pw"))
        self._check_permissions()
        self._init_state()
        self._build_pages()
        self._fitted = False

    def _init_state(self):
        self.dirty = False
        self.zoom = 1.0
        self.tool = "select"
        # a Drawing tab tool picked (drawing.TOOLS): self.tool is then the markup tool whose
        # clicks, previews and snapping it uses, and what's drawn goes into the page itself
        self.drawing_tool = None
        self.selection = None          # (page index, annotation xref): the first one selected
        self.selected_model = None
        self.extra = []                # more selected xrefs on the same page, in click order
        self.markup_layer = None       # the layer (OCG xref) new markups go on (markup_layers)
        self.count_layer = None        # the one new Count markers go on: None as markup_layer,
        #                                0 none, else a layer's xref (counts.py, issue #107)
        self.show_comment_boxes = True
        self._inline = None
        self.sig_images = {}           # kind -> (png bytes, QPixmap)
        self._stamp_cache = {}
        self.signed = False
        self.security = None           # new security to apply when saving (see set_security)
        self.search_hits = {}
        self._search_groups = {}       # page index -> the matches among its hit rects
        self._search_list = []
        self._search_pos = -1
        self._search_text = None
        self._search_cur = None         # (page, match) shown now
        self._search_todo = None        # pages still to search (a search runs in slices)
        self._search_gen = 0            # bumped to stop a running search
        self._undo = []
        self._redo = []
        self._clean_mark = (_BOTTOM, None)  # as opened: nothing to undo or redo
        self._pan_origin = None
        self._clear_caches()
        self._fonts_added = False
        self._last_page = -1
        self.setWidgetResizable(False)
        self.setAlignment(Qt.AlignHCenter)
        self.setStyleSheet("QScrollArea { background: #525659; border: none; }")
        self.verticalScrollBar().valueChanged.connect(self._on_scroll)
        self._rulers = None             # (top, left, corner) while View > Rulers is on
        self._pointer = None            # (page index, x, y) in points as shown, or None
        self.horizontalScrollBar().valueChanged.connect(self._rulers_update)
        self.verticalScrollBar().valueChanged.connect(self._rulers_update)
        self.zoomChanged.connect(self._rulers_update)
        self.thumb_icons = OrderedDict()   # page xref -> [QIcon, still current, px wide] (page list)
        import weakref
        if DocumentView._views is None:
            DocumentView._views = weakref.WeakSet()
        DocumentView._views.add(self)       # (shared budgets: undo, thumbnails)

    # ---- page layout ----------------------------------------------------
    def page_count(self):
        return self.doc.page_count

    def _read_page_rects(self):
        """Each page's size as shown (what Page.rect gives), read from the page tree with
        MuPDF's own pdf_bound_page steps instead of loading every page (2,000 sheets: 0.1 s
        down to 0.02 s; a page with 5,000 markups isn't parsed just for its size)."""
        try:
            m = pymupdf.mupdf
            pdf = pymupdf._as_pdf_document(self.doc)
            rects = []
            for i in range(self.doc.page_count):
                box, ctm = m.FzRect(), m.FzMatrix()
                m.pdf_page_obj_transform_box(m.pdf_lookup_page_obj(pdf, i), box, ctm,
                                             m.FZ_CROP_BOX)
                r = pymupdf.Rect(m.fz_transform_rect(box, ctm))
                # (an unusable box: Page.rect makes one up, see Page.bound)
                rects.append(self.doc[i].rect if r.is_infinite or r.is_empty else r)
            return rects
        except Exception:               # (another PyMuPDF)
            return [p.rect for p in self.doc]

    def _warm_tags(self):
        """A tagged document's structure tree read once nothing happens for a moment
        (tag_upkeep keeps it between edits; an undo or redo makes it old): opened, or after
        undoing or redoing, the next edit doesn't wait for it. (Ctrl+Z held down reads it
        once, when it stops.)"""
        t = getattr(self, "_warm_timer", None)
        if t is None:
            t = self._warm_timer = QTimer(self)
            t.setSingleShot(True)
            t.setInterval(300)
            t.timeout.connect(self._warm_now)
        t.start()

    def _warm_now(self):
        doc = self.doc
        if doc is None or getattr(doc, "is_closed", True) or getattr(self, "_inline", None):
            return
        from . import tag_upkeep
        try:
            if tag_upkeep.is_tagged(doc):
                self._journal_now()     # (made now, not at the first edit: see tag_upkeep)
                tree = tag_upkeep.warm(doc)
                if tree is not None and len(tree.els) >= FREEZE_ITEMS // 4:
                    # (tens of thousands of objects kept: set aside from the collector's
                    # full passes, as a big drawing's are, see _set_aside)
                    gc.collect(1)
                    gc.freeze()
        except Exception:
            pass  # (the tags can't be read ahead: tag upkeep reads them when it needs them)

    def _build_pages(self):
        self._warm_tags()
        keep = self.verticalScrollBar().value()
        self.page_rects = self._read_page_rects()
        if self.zoom > self._zoom_cap():        # pages added at a high zoom: they must fit
            self.zoom = self._zoom_cap()
            self.zoomChanged.emit(self.zoom)
        old = getattr(self, "pages", None)
        lay = self.widget().layout() if old and self.widget() is not None else None
        if lay is not None:
            # reuse the page widgets: renumber them and add or remove the difference.
            # The page stack is hidden meanwhile: a widget added to a shown layout is shown
            # later on its own, and each of those lays out every page after it again
            # (500 pages inserted into 2,000: 9 s frozen); shown again, it's laid out once.
            container = self.widget()
            focus = QApplication.focusWidget()
            had_focus = focus is not None and container.isAncestorOf(focus)
            container.hide()
            n = self.doc.page_count
            for w in old[n:]:
                lay.removeWidget(w)
                w.hide()                # not painted again before deleteLater runs
                w.deleteLater()
            del old[n:]
            for i, w in enumerate(old):
                w.reuse(i)
            for i in range(len(old), n):
                w = PageWidget(self, i)
                if not self.two_up():
                    lay.addWidget(w, 0, Qt.AlignHCenter)
                old.append(w)
            if self.two_up():
                self._lay_out_pages(container)      # (a page's place in its spread changed)
            if self.paged():
                self._shown = self.spread_start(min(self._shown, n - 1))
                self._show_spread(None)
            container.show()
            container.adjustSize()
            if had_focus:
                self.setFocus()         # (hiding the pages took the keyboard focus away)
            self.verticalScrollBar().setValue(keep)
            return
        container = _Canvas(self)
        container.setStyleSheet("#kzCanvas { background: #525659; }")
        self.pages = [PageWidget(self, i) for i in range(self.doc.page_count)]
        self._canvas_margin = (PAGE_GAP, PAGE_GAP)
        self._lay_out_pages(container)
        self.setWidget(container)
        self.apply_canvas()
        container.adjustSize()
        self.verticalScrollBar().setValue(keep)

    # ---- View > Page layout: single page, continuous, two pages (spreads) ----------------
    page_layout = "continuous"
    cover_page = False      # two pages: the first page alone, on the right, like a book's cover
    _shown = 0              # single page / two pages: the (first) page shown

    def two_up(self):
        return self.page_layout in ("two", "two_continuous")

    def paged(self):
        """One page (or spread) at a time: the others are hidden."""
        return self.page_layout in ("single", "two")

    def spread_start(self, index):
        """The first page of the spread page index is in (index itself when one page is
        shown across)."""
        index = max(0, index)
        if not self.two_up():
            return index
        if self.cover_page:
            return 0 if index == 0 else index - (index + 1) % 2
        return index - index % 2

    def spread(self, index):
        """The pages shown side by side with page index, left to right."""
        s = self.spread_start(index)
        n = len(getattr(self, "pages", ()) or ()) or self.doc.page_count
        if not self.two_up() or self.cover_page and s == 0:
            return [s]
        return [p for p in (s, s + 1) if p < n]

    def _grid_cell(self, index):
        """(row, column) of a page in a two-page layout."""
        k = index + 1 if self.cover_page else index
        return k // 2, k % 2

    def page_after(self, index, step):
        """The page step pages (two-page layouts: spreads) after index, before it when
        step is negative; kept within the document."""
        n = self.page_count()
        if not self.two_up():
            return max(0, min(n - 1, index + step))
        if step >= n:
            return self.spread_start(n - 1)
        if step <= -n:
            return 0
        s = self.spread_start(min(max(index, 0), n - 1))
        for _ in range(abs(step)):
            if step > 0:
                nxt = s + len(self.spread(s))
                if nxt >= n:
                    break
                s = nxt
            elif s > 0:
                s = self.spread_start(s - 1)
        return s

    def _lay_out_pages(self, container):
        """Put the page widgets in a new layout for the page layout in use: a column, or a
        grid of spreads (the left page against the right one)."""
        import shiboken6
        old = container.layout()
        if old is not None:
            shiboken6.delete(old)       # (the pages stay: they belong to the container)
        if self.two_up():
            lay = QGridLayout(container)
            lay.setHorizontalSpacing(SPREAD_GAP)
            lay.setVerticalSpacing(PAGE_GAP)
            for i, w in enumerate(self.pages):
                r, c = self._grid_cell(i)
                lay.addWidget(w, r, c, (Qt.AlignRight if c == 0 else Qt.AlignLeft) | Qt.AlignTop)
        else:
            lay = QVBoxLayout(container)
            lay.setSpacing(PAGE_GAP)
            for w in self.pages:
                lay.addWidget(w, 0, Qt.AlignHCenter)
        mx, my = getattr(self, "_canvas_margin", (PAGE_GAP, PAGE_GAP))
        lay.setContentsMargins(mx, my, mx, my)
        return lay

    def _show_spread(self, before):
        """Single page / two pages: show the spread of self._shown and hide the others
        (before: the pages shown until now; None: look at every page)."""
        want = set(self.spread(self._shown)) if self.paged() else None
        todo = range(len(self.pages)) if before is None else set(before) | want
        for i in todo:
            if i < len(self.pages):
                vis = want is None or i in want
                if self.pages[i].isHidden() == vis:
                    self.pages[i].setVisible(vis)
        lay = self.widget().layout() if self.widget() is not None else None
        if lay is not None:
            lay.activate()              # (the shown pages placed now: their y is used next)
            self.widget().adjustSize()

    def _show_index(self, index):
        """Single page / two pages: make page index the one shown (no scrolling)."""
        if not self.paged() or not getattr(self, "pages", None):
            return
        start = self.spread_start(max(0, min(index, len(self.pages) - 1)))
        if start != self._shown or self.pages[start].isHidden():
            before = self.spread(self._shown)
            self._shown = start
            self._show_spread(before)

    def set_page_layout(self, layout, cover=None):
        """View > Page layout. The page in view stays in view; Fit to width / Fit to page fit
        the new layout."""
        if layout not in PAGE_LAYOUTS:
            layout = "continuous"
        cover = self.cover_page if cover is None else bool(cover)
        if layout == self.page_layout and cover == self.cover_page:
            return
        page = self.current_page() if getattr(self, "pages", None) else 0
        was_grid = self.two_up()
        self.page_layout, self.cover_page = layout, cover
        self.pageLayoutChanged.emit()
        if not getattr(self, "pages", None) or self.widget() is None:
            return
        container = self.widget()
        if was_grid or self.two_up():
            self._lay_out_pages(container)
        self._shown = self.spread_start(page)
        self._show_spread(None)
        if self.fit_mode == "width":
            self.fit_width()
        elif self.fit_mode == "page":
            self.fit_page()
        elif self.fit_mode == "markups":
            self.fit_markups()
        elif self.fit_mode == "content":
            self.fit_content()
        self.goto_page(page)
        if not self.fit_mode == "page":
            self.center_horizontally(page)

    def _at_page_edge(self, forward):
        """Single page / two pages: the bottom (forward) or top of the pages shown is in the
        window (with Free page movement the canvas goes on past it)."""
        bar = self.verticalScrollBar()
        ws = [self.pages[i] for i in self.spread(self.current_page())]
        if forward:
            bottom = max(w.y() + w.height() for w in ws)
            return bar.value() >= bar.maximum() or \
                bottom <= bar.value() + self.viewport().height()
        return bar.value() <= bar.minimum() or min(w.y() for w in ws) >= bar.value()

    def _paged_edge(self, forward):
        """Single page / two pages, scrolled to the bottom (top): the next (previous) page.
        True when it turned."""
        cur = self.current_page()
        if not self._at_page_edge(forward):
            return False
        nxt = self.page_after(cur, 1 if forward else -1)
        if nxt == cur:
            return False
        self.goto_page(nxt)
        if not forward:                 # (reading back up: its bottom first)
            ws = [self.pages[i] for i in self.spread(nxt)]
            bottom = max(w.y() + w.height() for w in ws)
            bar = self.verticalScrollBar()
            bar.setValue(max(bar.value(), int(bottom + PAGE_GAP - self.viewport().height())))
        return True

    def center_horizontally(self, index=None):
        """Scroll sideways so the page (two-page layouts: its spread) is centered in the
        window (needed in CAD mouse mode, where open canvas lies left and right of the
        pages)."""
        if not getattr(self, "pages", None):
            return
        index = self.current_page() if index is None else index
        # (as goto_page: a page remembered past the end of a file that got shorter)
        index = max(0, min(index, len(self.pages) - 1))
        ws = [self.pages[i] for i in self.spread(index)] if self.two_up() else [self.pages[index]]
        left = min(w.x() for w in ws)
        right = max(w.x() + w.width() for w in ws)
        mid = (left + right) / 2
        if self.page_layout == "two_continuous" and len(ws) == 1 and self.page_count() > 1:
            # a page alone in its spread (the cover, an odd last page): the middle of the
            # book, where the pages above and below meet
            mid = left - SPREAD_GAP / 2 if self._grid_cell(index)[1] == 1 else \
                right + SPREAD_GAP / 2
        bar = self.horizontalScrollBar()
        bar.setValue(int(mid - self.viewport().width() / 2))

    def apply_canvas(self):
        """CAD mouse mode or Free page movement: open canvas about a window wide around the
        pages, so the drawing can be dragged anywhere, even when it fits in the window (as in
        Bluebeam). The view stays where it was when the margin changes."""
        lay = self.widget().layout() if self.widget() is not None else None
        if lay is None:
            return
        vp = self.viewport()
        if self.free_pan:
            mx = max(PAGE_GAP, int(vp.width() * 0.9))
            my = max(PAGE_GAP, int(vp.height() * 0.9))
        else:
            mx = my = PAGE_GAP
        old = getattr(self, "_canvas_margin", (PAGE_GAP, PAGE_GAP))
        if (mx, my) == old:
            return
        h, v = self.horizontalScrollBar(), self.verticalScrollBar()
        hv, vv = h.value(), v.value()
        # the page shown keeps its place on the screen. (Zoomed out, the pages are narrower
        # than the window and centered in it: working from the scroll position alone put the
        # page at the far left when the margin grew)
        ref = None
        if getattr(self, "pages", None):
            ref = self.pages[max(0, min(self.current_page(), len(self.pages) - 1))]
            if not ref.isVisible():
                ref = None
        before = ref.mapTo(vp, QPoint(0, 0)) if ref is not None else None
        self._canvas_margin = (mx, my)
        lay.setContentsMargins(mx, my, mx, my)
        lay.activate()                  # (the pages placed in the new margins now)
        self.widget().adjustSize()
        if before is None:
            h.setValue(hv + mx - old[0])
            v.setValue(vv + my - old[1])
        else:
            h.setValue(ref.x() - before.x())
            v.setValue(ref.y() - before.y())

    def _relayout(self):
        for w in self.pages:
            w.update_size()
        self.widget().adjustSize()

    # Markups outside a page (issue #82, the owner, 11 Nov): the gray around the pages is as it
    # always was, and markups can be put anywhere in it; a page with markups beside it gets just
    # the room they need, on those sides (left and right alike, so the pages stay lined up).
    # View > Show markups (all of them), Show markups on the page, Show markups outside pages
    # (off: hidden, and the room closes up again)
    show_page_markups = True
    show_outside = True
    OUTSIDE_PAD = 18.0              # points of gray kept beyond the farthest markup outside

    def outside_margins(self, index):
        """(left, top, right, bottom) in points, as the page is shown: the room page index
        needs around it for its markups outside it (0 where none is needed, and all 0 with
        those markups hidden). Read from the file's /Annots and /Rect without loading the
        page; pop-ups and links don't count (other programs leave them off the page)."""
        if not (self.show_markups and self.show_outside):
            return (0.0, 0.0, 0.0, 0.0)
        cache = self.__dict__.setdefault("_margin_cache", {})
        got = cache.get(index)
        if got is None:
            try:
                got = page_outside_margins(self.doc, index)
            except Exception:
                got = (0.0, 0.0, 0.0, 0.0)
            if any(got):
                pad = self.OUTSIDE_PAD
                left, top, right, bottom = (m + pad if m > 0 else 0.0 for m in got)
                side = max(left, right)         # (the same on both sides: pages lined up)
                got = (side, top, side, bottom)
            cache[index] = got
        return got

    def forget_margins(self, pages=None):
        """The room around these pages (None: all) is worked out again; the pages whose room
        changed are laid out again. True when one did."""
        cache = self.__dict__.setdefault("_margin_cache", {})
        if pages is None:
            cache.clear()
            pages = range(len(getattr(self, "pages", [])))
        else:
            for i in pages:
                cache.pop(i, None)
        changed = False
        for i in pages:
            if 0 <= i < len(self.pages):
                w = self.pages[i]
                before = (w.width(), w.height())
                w.update_size()
                changed = changed or (w.width(), w.height()) != before
        if changed and self.widget() is not None:
            self.widget().adjustSize()
        return changed

    def set_outside_shown(self, page=None, outside=None):
        """View > Show markups on the page / outside pages (None: as it is)."""
        if page is not None:
            self.show_page_markups = bool(page)
        if outside is not None:
            self.show_outside = bool(outside)
        cur = self.current_page()
        self.refresh_markup_display()
        if self.forget_margins() and self.pages:
            self.goto_page(cur)

    def _on_scroll(self, *_):
        cur = self.current_page()
        if cur != self._last_page:
            old = self._last_page
            self._last_page = cur
            if 0 <= old < len(self.pages):
                self.pages[old].update()
            if 0 <= cur < len(self.pages):
                self.pages[cur].update()
            self.pageChanged.emit(cur)
            self._cad_prepare_soon()
        # Free rendered bitmaps for pages far from the viewport to keep memory low. Only the
        # pages that hold one are visited, so scrolling costs the same on 10 or 10,000 pages.
        lo, hi = max(0, cur - 4), cur + 6
        for i in [i for i in self._pix_pages if i < lo or i > hi]:
            self._pix_pages.discard(i)
            if i < len(self.pages):
                self.pages[i].drop_cache()
        self._trim_page_caches(cur)

    def _trim_page_caches(self, cur):
        """Forget parsed data (drawings, text, snap points, objects) for pages far from the
        current one, so a long session over a big file doesn't keep every page it visited."""
        keep = {cur}
        if self.text_sel:
            for i, _words in self.text_sel:
                keep.add(i)
        if self._text_drag:
            for i, _mode, _words in self._text_drag:
                keep.add(i)
        if self.obj_sel:
            keep.add(self.obj_sel[0])
        for cache in (self._dlists, self._alists, self._line_cache, self._row_cache,
                      self._added_cache, self._hover_para, self._word_cache, self._snap_markups,
                      self._obj_cache, self._snap_content, self._hit_cache, self._reading_cache):
            if len(cache) <= PAGE_CACHE_PAGES:
                continue
            for i in [i for i in cache
                      if abs(i - cur) > PAGE_CACHE_PAGES // 2 and i not in keep]:
                del cache[i]

    def current_page(self):
        if not getattr(self, "pages", None):
            return 0
        if self.paged():
            return min(self._shown, len(self.pages) - 1)
        mid = self.verticalScrollBar().value() + self.viewport().height() // 3
        pages = self.pages
        # pages are stacked top to bottom: binary-search for the first one reaching mid
        lo, hi = 0, len(pages)
        while lo < hi:
            m = (lo + hi) // 2
            w = pages[m]
            if w.y() + w.height() + PAGE_GAP // 2 >= mid:
                hi = m
            else:
                lo = m + 1
        return min(lo, len(pages) - 1)

    def goto_page(self, index, y_offset=0, remember=False):
        """Show the page, y_offset pixels below its top. remember: a jump Back comes back
        from (a link, a bookmark, Go to page, a search result...; not a step to the next page
        or a page shown again after an edit)."""
        index = max(0, min(index, len(self.pages) - 1))
        if remember:
            self._note_jump(index, y_offset)
        self._show_index(index)
        # (y_offset: from the page's top; its working space, if shown, is above it)
        self.verticalScrollBar().setValue(self.pages[index].y() - PAGE_GAP + int(y_offset)
                                          + int(self.pages[index].offset().y()))
        self._on_scroll()

    def location(self):
        """Where the view is: {"page", "y" (points from that page's top to the window's
        top), "x" (points scrolled sideways), "zoom"}; restore_location() goes back to it."""
        if not self.pages or self.doc is None:
            return None
        page = self.current_page()
        w = self.pages[page]
        top = self.verticalScrollBar().value()
        y = (top - (w.y() - PAGE_GAP + w.offset().y())) / self.zoom
        return {"page": page, "y": y, "x": self.horizontalScrollBar().value() / self.zoom,
                "zoom": self.zoom}

    def restore_location(self, loc):
        """Show a place location() gave (Back, Forward): its zoom, page and scroll."""
        if not self.pages or not loc:
            return
        if abs(loc.get("zoom", self.zoom) - self.zoom) > 1e-6:
            self.set_zoom(loc["zoom"])
        page = max(0, min(int(loc.get("page", 0)), len(self.pages) - 1))
        self.goto_page(page, loc.get("y", 0) * self.zoom)
        self.horizontalScrollBar().setValue(int(loc.get("x", 0) * self.zoom))

    def _note_jump(self, index, y_offset):
        """A jump is about to leave here: jumpFrom, unless it lands on the same page about
        where the window is now (a second click on the same link)."""
        here = self.location()
        if here is None:
            return
        same_page = here["page"] == index
        if same_page and abs(here["y"] * self.zoom - y_offset) < self.viewport().height() / 2:
            return
        self.jumpFrom.emit(here)

    def showEvent(self, e):
        super().showEvent(e)
        if not self._fitted:
            self._fitted = True
            QTimer.singleShot(0, self._initial_view)

    def _initial_view(self):
        import shiboken6
        if not shiboken6.isValid(self):
            return              # (queued with a timer: a split view replaced meanwhile)
        if not self.isVisible():
            # its tab went to the back before this ran (several files opened at once): the
            # page layout isn't updated while hidden, so wait until the tab is shown again
            self._fitted = False
            return
        state = getattr(self, "initial_state", None)
        try:                    # (remembered in the settings: anything could be there)
            page = int(state.get("page", 0)) if state and self.reopen_page else 0
            zoom = float(state.get("zoom", 1.0)) if state else 1.0
        except (TypeError, ValueError, OverflowError):
            page, zoom = 0, 1.0
        if not math.isfinite(zoom) or zoom <= 0:
            zoom = 1.0
        if state and state.get("layout") in PAGE_LAYOUTS:
            # (remembered per document, like the page and the zoom)
            self.set_page_layout(state["layout"], bool(state.get("cover")))
        mode = self.open_view
        if mode == "last" and state:
            self.set_zoom(zoom)
        elif mode == "width" or mode == "last":
            self.fit_width()
        elif mode == "actual":
            self.set_zoom(1.0)
        if mode == "page":
            self.goto_page(page)
            self.fit_page()
        else:
            self.goto_page(page)
            self.center_horizontally(page)

    @classmethod
    def mirror(cls, other):
        """A second, read-only view onto another view's document (split view)."""
        self = cls.__new__(cls)
        QScrollArea.__init__(self)
        self.path = other.path
        self.untitled = other.untitled
        self.doc = other.doc
        self._init_state()
        self.read_only = True
        self.sig_results = []
        self._source = other
        self._build_pages()
        self._fitted = False
        other.documentChanged.connect(self._mirror_changed)
        other.structureChanged.connect(self._mirror_structure)
        other.pageResized.connect(self._mirror_resized)
        # (a layer shown or hidden in the main view is shown or hidden here too: same document)
        other.layersChanged.connect(self._redraw_all)
        return self

    def unmirror(self):
        """Let go of the view it mirrors at once (a view-only tab closing): until deleteLater
        runs, a change to that document, or its closing, would reach this one and read a
        closed document."""
        src = getattr(self, "_source", None)
        if src is None:
            return
        import shiboken6
        if shiboken6.isValid(src):
            for sig, slot in ((src.documentChanged, self._mirror_changed),
                              (src.structureChanged, self._mirror_structure),
                              (src.pageResized, self._mirror_resized),
                              (src.layersChanged, self._redraw_all)):
                try:
                    sig.disconnect(slot)
                except (RuntimeError, TypeError):
                    pass                    # (not connected: nothing to let go of)
        self._search_gen = getattr(self, "_search_gen", 0) + 1     # (a Find running stops)
        self.hide()

    def _mirror_changed(self):
        # what this (read-only) split view read from the pages is old too: the text, the
        # markups under the pointer (a hover showed a moved note where it was), the objects
        self._clear_caches()
        for w in self.pages:
            w.invalidate()

    def _mirror_resized(self, index):
        if 0 <= index < len(self.pages):
            self.page_rects[index] = self._source.page_rects[index]
            if self.zoom > self._zoom_cap():    # (as _page_turned: the pages must still fit)
                self.zoom = self._zoom_cap()
                self.zoomChanged.emit(self.zoom)
                self._relayout()
            else:
                self.pages[index].update_size()
                self.widget().adjustSize()

    def _mirror_structure(self):
        page = self.current_page()
        self.doc = self._source.doc            # undo/redo replaces the document object
        self._clear_caches()
        self._build_pages()
        self.goto_page(min(page, self.doc.page_count - 1))

    # ---- zoom -------------------------------------------------------------
    fit_mode = None     # "width" / "page" / "markups" / "content" while the zoom follows the
    #                     window size

    def _zoom_cap(self):
        """Highest zoom for this file: 6400%, or less when a page, or all the pages stacked
        one under the other, would exceed Qt's widget size."""
        cap = MAX_ZOOM
        rects = getattr(self, "page_rects", None) or []
        tall = 0.0
        for i, r in enumerate(rects):
            # (a page with markups beside it: its room is part of its place on the screen)
            ml, mt, mr, mb = self.outside_margins(i) if getattr(self, "doc", None) is not None \
                else (0, 0, 0, 0)
            side = max(r.width + ml + mr, r.height + mt + mb, 1)
            cap = min(cap, WIDGET_PX / side)
            tall += r.height + mt + mb
        if rects:
            cap = min(cap, (WIDGET_PX - (len(rects) + 1) * PAGE_GAP) / max(tall, 1))
        return max(MIN_ZOOM, cap)

    def set_zoom(self, z, keep_fit=False):
        if not keep_fit:
            self.fit_mode = None       # a chosen zoom stays put when the window resizes
        z = max(MIN_ZOOM, min(self._zoom_cap(), z))
        if abs(z - self.zoom) < 1e-4:
            return
        vbar = self.verticalScrollBar()
        page = self.current_page()
        w = self.pages[page]
        frac = (vbar.value() - w.y()) / max(1, w.height())
        self.zoom = z
        self._relayout()
        w = self.pages[page]
        vbar.setValue(int(w.y() + frac * w.height()))
        self.zoomChanged.emit(z)

    def zoom_in(self):
        self.set_zoom(self.zoom * 1.2)

    def zoom_out(self):
        self.set_zoom(self.zoom / 1.2)

    def fit_width(self):
        widest = max((r.width for r in self.page_rects), default=612)
        avail = self.viewport().width() - 2 * PAGE_GAP - 4
        if not self.verticalScrollBar().isVisible():
            avail -= self.verticalScrollBar().sizeHint().width()
        if self.two_up() and len(self.page_rects) > 1:
            widest, avail = 2 * widest, avail - SPREAD_GAP     # (a spread across the window)
        self.set_zoom(avail / widest, keep_fit=True)
        self.fit_mode = "width"
        self.center_horizontally()

    def fit_page(self):
        r = self.page_rects[self.current_page()]
        avail_w = self.viewport().width() - 2 * PAGE_GAP
        avail_h = self.viewport().height() - 2 * PAGE_GAP
        page = self.current_page()
        width, height = r.width, r.height
        if self.two_up():                       # the whole spread in the window
            rects = [self.page_rects[i] for i in self.spread(page)]
            width = sum(x.width for x in rects)
            height = max(x.height for x in rects)
            avail_w -= SPREAD_GAP * (len(rects) - 1)
        self.set_zoom(min(avail_w / width, avail_h / height), keep_fit=True)
        self.fit_mode = "page"
        self.show_whole_page(page)

    def fit_markups(self):
        """Zoom > Fit to page and markups: the page in view with the markups kept beside it (its
        room around it) in the window, centered."""
        page = self.current_page()
        r = self.page_rects[page]
        avail_w = self.viewport().width() - 2 * PAGE_GAP
        avail_h = self.viewport().height() - 2 * PAGE_GAP
        rows = [page]
        if self.two_up():
            rows = list(self.spread(page))
            avail_w -= SPREAD_GAP * (len(rows) - 1)
        width = height = 0.0
        for i in rows:
            ml, mt, mr, mb = self.outside_margins(i)
            ri = self.page_rects[i]
            width += ri.width + ml + mr
            height = max(height, ri.height + mt + mb)
        del r
        self.set_zoom(min(avail_w / max(width, 1), avail_h / max(height, 1)), keep_fit=True)
        self.fit_mode = "markups"
        w = self.pages[page]
        self.verticalScrollBar().setValue(int(w.y() - (self.viewport().height() - w.height()) / 2))
        self.center_horizontally(page)
        self._on_scroll()

    def content_box(self, index):
        """What is drawn on page `index` (its content and, when shown, its markups), in page
        coordinates as shown, found in a small render of it: blank paper, a white background
        and empty margins are left out. None: nothing drawn. Kept until the page changes."""
        import numpy as np
        cache = self.__dict__.setdefault("_content_boxes", {})
        key = (self._gen, self.show_markups)
        hit = cache.get(index)
        if hit is not None and hit[0] == key:
            return hit[1]
        from .page_widget import check_content
        r = self.page_rects[index]
        s = min(2.0, CONTENT_BOX_PIXELS / max(r.width, r.height, 1))
        pw = self.pages[index]
        check_content(self, index)
        # the content as the page shows it, whole, when it has been drawn big enough (a sheet
        # of 60,000 lines: 1 s to render again)
        shown = [(k[1], pm) for k, pm in self._rc.renders.items()
                 if k[0] == index and k[2] is None and
                 max(pm.width, pm.height) >= CONTENT_BOX_PIXELS / 4]
        renders = [max(shown, key=lambda x: x[0])] if shown else \
            [(s, pw._display_list())]
        annots = pw._annots()
        if annots is not None:
            renders.append((s, annots))
        box = None
        for s, src in renders:
            pix = src if isinstance(src, pymupdf.Pixmap) else \
                src.get_pixmap(matrix=pymupdf.Matrix(s, s), alpha=False)
            a = np.frombuffer(pix.samples, np.uint8).reshape(pix.height, pix.width, pix.n)
            ink = (a < 240).any(axis=2)         # (anti-aliased paper edges stay out)
            rows = np.flatnonzero(ink.any(axis=1))
            if not len(rows):
                continue
            cols = np.flatnonzero(ink.any(axis=0))
            b = pymupdf.Rect(cols[0] / s, rows[0] / s, (cols[-1] + 1) / s, (rows[-1] + 1) / s)
            box = b if box is None else box | b
        if box is not None:
            box = box & pymupdf.Rect(0, 0, r.width, r.height)
        cache[index] = (key, box)
        return box

    def fit_content(self):
        """View > Fit to content (Ctrl+3): zoom so what is drawn on the page in view fills the
        window's width, its empty side margins left out (as Acrobat's Fit Visible), and keep
        the place on the page, as Fit to width does. A blank page: Fit to page."""
        page = self.current_page()
        box = self.content_box(page)
        if box is None or box.is_empty:
            self.fit_page()
            return
        pad = box.width * 0.02 + 4                      # a little paper either side
        box = pymupdf.Rect(box.x0 - pad, box.y0, box.x1 + pad, box.y1)
        avail = self.viewport().width() - 2 * PAGE_GAP - 4
        if not self.verticalScrollBar().isVisible():
            avail -= self.verticalScrollBar().sizeHint().width()
        self.set_zoom(avail / box.width, keep_fit=True)
        self.fit_mode = "content"
        self._center_box(page, box)
        # again once a scroll bar that the new zoom brings has taken its room
        QTimer.singleShot(0, lambda: self._center_box(page, box, later=True))

    def _center_box(self, page, box, later=False):
        """Scroll sideways so the middle of box (page points) is in the middle of the window."""
        import shiboken6
        if later and (not shiboken6.isValid(self) or self.fit_mode != "content" or
                      page >= len(self.pages)):
            return
        w = self.pages[page]
        mid = w.mapTo(self.widget(), w.shown_rect(box).center().toPoint())
        self.horizontalScrollBar().setValue(int(mid.x() - self.viewport().width() / 2))
        self._on_scroll()

    highlight_fields = True        # shade fillable form fields (View / Forms menu)
    show_markups = True            # Review > Show markups (off: the page as if unmarked)

    def redraw_pages(self):
        """Draw every page again from its content render or display list (after a display
        option changed, such as night mode); selections, search hits and caches of the page
        text are kept."""
        self._tiles.clear()
        self._small_previews.clear()
        for i in list(getattr(self, "_pix_pages", ())):
            if i < len(self.pages):
                self.pages[i].redraw()
        self._pix_pages = set()
        for pw in self.pages:
            pw.update()

    def refresh_markup_display(self):
        self.clear_selection()
        self._clear_caches()
        for pw in self.pages:
            pw.invalidate()

    # ---- drawing heavy pages without making the window wait -------------------------------
    progressive = True             # heavy pages: shown as they were (scaled) and drawn after
    _zooming = False               # a Ctrl+wheel zoom in progress (until ZOOM_SETTLE_MS after)
    ZOOM_SETTLE_MS = 150

    def _quick_zoom(self):
        """A wheel zoom step: until the wheel has stopped for ZOOM_SETTLE_MS, pages are shown
        as they were, scaled (instantly), not rendered at each step; then drawn sharp."""
        self._zooming = True
        t = getattr(self, "_settle_timer", None)
        if t is None:
            t = self._settle_timer = QTimer(self)
            t.setSingleShot(True)
            t.timeout.connect(self._zoom_settled)
        t.start(self.ZOOM_SETTLE_MS)

    def _zoom_settled(self):
        self._zooming = False
        for w in getattr(self, "pages", ()):
            if not w.visibleRegion().isEmpty():
                w.update()
        if getattr(self, "_render_wait", None):
            self._render_timer.start(0)

    def _note_render_cost(self, index, seconds):
        costs = getattr(self, "_costs", None)
        if costs is None:
            costs = self._costs = OrderedDict()
        costs[index] = seconds
        costs.move_to_end(index)
        while len(costs) > 64:
            costs.popitem(last=False)

    def _render_cost(self, index):
        """How long page index's content took to render last time (seconds); for a page not
        rendered yet, the most recent other page's (a heavy plan set's pages are alike)."""
        costs = getattr(self, "_costs", None)
        if not costs:
            return 0.0
        got = costs.get(index)
        return got if got is not None else next(reversed(costs.values()))

    def _render_later(self, widget):
        """widget showed a stand-in: draw it sharp once the event loop is free (a Ctrl+wheel
        zoom: once the wheel has stopped)."""
        wait = getattr(self, "_render_wait", None)
        if wait is None:
            wait = self._render_wait = []
            t = self._render_timer = QTimer(self)
            t.setSingleShot(True)
            t.timeout.connect(self._render_tick)
        if widget not in wait:
            wait.append(widget)
        if not self._zooming:
            self._render_timer.start(0)

    def _render_tick(self):
        """Draw one waiting page (the whole page, or its missing tiles in view), the one
        nearest the middle of the window first, then let the event loop run before the
        next: input stays responsive while a heavy drawing fills in."""
        wait = self._render_wait
        if self._zooming or self.doc.is_closed:
            return
        vp = self.viewport()
        mid = vp.rect().center()
        live = []
        for w in wait:
            try:
                if w.parent() is not None and not w.isHidden() and \
                        not w.visibleRegion().isEmpty():
                    live.append(w)
            except RuntimeError:            # (a page widget deleted meanwhile)
                pass
        wait[:] = []
        if not live:
            return

        def dist(w):
            c = w.mapTo(vp, w.visibleRegion().boundingRect().center())
            return (c - mid).manhattanLength()
        live.sort(key=dist)
        w = live.pop(0)
        try:
            w.render_step()
        except Exception:
            pass  # (a page MuPDF can't draw stays blank: the others are drawn)
        wait.extend(live)
        if wait:
            self._render_timer.start(0)

    # ---- objects: lock, hide, list (Objects panel) ---------------------------------------------
    def page_objects(self, index):
        """[(xref, label, locked, hidden)] for a page's markups, front (top) to back."""
        page = self.doc[index]
        order = annotations.annot_order(page)
        info = {}
        for an in annotations.each_annot(page):
            if an.type[0] == pymupdf.PDF_ANNOT_POPUP:
                continue
            m = annotations.read(an)
            name = annotations.LABELS.get(m["kind"], an.type[1]) if m else an.type[1]
            text = (an.info.get("content", "") or "").replace("\n", " ").strip()
            who = an.info.get("title", "")
            label = name + (f": {text[:40]}" if text else "") + (f"  ({who})" if who else "")
            f = an.flags or 0
            info[an.xref] = (an.xref, label, bool(f & pymupdf.PDF_ANNOT_IS_LOCKED),
                             bool(f & pymupdf.PDF_ANNOT_IS_HIDDEN))
        ordered = [info[x] for x in order if x in info] + [v for x, v in info.items() if x not in order]
        return list(reversed(ordered))

    def set_object_flags(self, index, xrefs, locked=None, hidden=None):
        """Lock / unlock and hide / show markups (one undo step)."""
        def do():
            for x in xrefs:
                f = _annot_flags(self.doc, x)
                if locked is not None:
                    f = f | pymupdf.PDF_ANNOT_IS_LOCKED if locked else f & ~pymupdf.PDF_ANNOT_IS_LOCKED
                if hidden is not None:
                    f = f | pymupdf.PDF_ANNOT_IS_HIDDEN if hidden else f & ~pymupdf.PDF_ANNOT_IS_HIDDEN
                # only the flags change: redrawing the markup (Annot.update) took a
                # measurement's label and a text box's border color away
                self.doc.xref_set_key(x, "F", str(f))
        if locked or hidden:
            self.clear_selection()
        self.modify(do, [index], permission=pymupdf.PDF_PERM_ANNOTATE)

    def lock_selected(self):
        if self.selection is None:
            return 0
        index, xrefs = self.selection[0], self.selected_xrefs()
        self.set_object_flags(index, xrefs, locked=True)
        return len(xrefs)

    def unlock_all(self):
        locked = {i: [x for x, _l, lk, _h in self.page_objects(i) if lk]
                  for i in range(self.doc.page_count)}
        locked = {i: x for i, x in locked.items() if x}
        if not locked:
            return 0

        def do():
            for i, xrefs in locked.items():
                for x in xrefs:            # (the flags alone, as set_object_flags)
                    self.doc.xref_set_key(
                        x, "F", str(_annot_flags(self.doc, x) & ~pymupdf.PDF_ANNOT_IS_LOCKED))
        self.modify(do, list(locked), permission=pymupdf.PDF_PERM_ANNOTATE)
        return sum(len(x) for x in locked.values())

    # ---- review: walk through, delete, flatten comments ---------------------------------------
    def review_items(self):
        """[(page, xref)] of every markup in reading order (page, then top to bottom)."""
        out = []
        for i in range(self.doc.page_count):
            # cached per page (cleared when the page changes): Next comment on a long
            # document used to reload every markup on every key press
            key = ("review", i)
            order = self._card_cache.get(key)
            if order is None:
                pg = self.doc[i]
                items = []
                linked = self.threads(i).links      # (replies go with their markup)
                for an in annotations.each_annot(pg):
                    if an.xref in linked or an.type[0] == pymupdf.PDF_ANNOT_POPUP or (an.flags or 0) & (
                            pymupdf.PDF_ANNOT_IS_LOCKED | pymupdf.PDF_ANNOT_IS_HIDDEN):
                        continue
                    r = an.rect * pg.rotation_matrix
                    items.append((round(r.y0 / 6), r.x0, an.xref))
                order = self._card_cache[key] = [x for _y, _x, x in sorted(items)]
            out += [(i, x) for x in order]
        return out

    def goto_markup(self, step):
        """Select the next (step=1) or previous (step=-1) markup, wrapping around."""
        if not self.show_markups:
            self.statusMessage.emit(tr("Markups are hidden (Review > Show markups)."))
            return None
        items = self.review_items()
        if not items:
            self.statusMessage.emit(tr("No comments or markups in this document."))
            return None
        cur = self.selection if self.selection in items else getattr(self, "_review_pos", None)
        if cur in items:
            k = (items.index(cur) + step) % len(items)
        else:
            page = self.current_page()
            after = [k for k, (i, _x) in enumerate(items) if i >= page]
            k = (after[0] if after else 0) if step > 0 else \
                ([k for k, (i, _x) in enumerate(items) if i < page] or [len(items)])[-1] % len(items)
        index, xref = items[k]
        self.reveal(index, xref)                   # (markups this app can't edit: shown only)
        self._review_pos = (index, xref)
        self.statusMessage.emit(tr("Markup {n} of {total} (page {page})").format(
            n=k + 1, total=len(items), page=index + 1))
        return index, xref

    def markup_authors(self):
        names = set()
        for i in range(self.doc.page_count):
            page = self.doc[i]          # (kept alive while its markups are read)
            for an in annotations.each_annot(page):
                if an.type[0] != pymupdf.PDF_ANNOT_POPUP:
                    names.add(an.info.get("title", "") or "")
        return sorted(names)

    def delete_markups(self, author=None, pages=None):
        """Delete markups (all, or only those by author) on pages (None: all). Returns count."""
        pages = range(self.doc.page_count) if pages is None else pages
        doomed = {}
        for i in pages:
            pg = self.doc[i]
            for an in pg.annots():
                if an.type[0] == pymupdf.PDF_ANNOT_POPUP:
                    continue
                if author is None or (an.info.get("title", "") or "") == author:
                    doomed.setdefault(i, []).append(an.xref)
            an = None                   # (no Annot held while they're deleted)
        if not doomed:
            return 0

        def do():
            from . import pdf_speed
            for i, xrefs in doomed.items():
                # (one walk of the page; a markup's replies go with it)
                pdf_speed.delete_many(self.doc[i], xrefs)
        self.clear_selection()
        self.modify(do, list(doomed), permission=pymupdf.PDF_PERM_ANNOTATE)
        return sum(len(x) for x in doomed.values())

    # ---- replies and review status (review.py) -----------------------------------------
    def threads(self, index):
        """review.Threads of a page (cached until the page changes): which markups are
        replies or statuses, and to what."""
        key = ("replies", index)
        t = self._card_cache.get(key)
        if t is None:
            t = self._card_cache[key] = review.Threads(self.doc[index])
        return t

    def thread_root(self, index, xref):
        """The markup a reply or status belongs to (the markup itself otherwise)."""
        return self.threads(index).root(xref)

    def is_reply(self, index, xref):
        return self.threads(index).is_linked(xref)

    def thread_text(self, index, xref):
        """A markup's thread as plain text: its status and replies (for the dialogs)."""
        t = self.threads(index)
        root = t.root(xref)
        from .markups_panel import _date
        lines = []
        for ln in t.states(root):
            lines.append(tr("{state} set by {name}, {date}").format(
                state=review.STATE_LABELS.get(ln.state, ln.state), name=ln.author or "?",
                date=_date(ln.modified or ln.created)))
        for depth, ln in t.replies(root):
            lines.append("    " * (depth - 1) + "\u21b3 " + tr("{name}, {date}:").format(
                name=ln.author or tr("(no name)"), date=_date(ln.modified or ln.created)) +
                " " + (ln.text or "").replace("\r", " ").replace("\n", " "))
        return "\n".join(lines)

    def reply_to(self, index, xref, text=None):
        """Add a reply to markup (or reply) xref, asking for its text. Returns its xref."""
        if text is None:
            thread = self.thread_text(index, xref)
            label = (thread + "\n\n" if thread else "") + tr("Your reply:")
            text, ok = dialogs.get_text(self, tr("Reply"), label)
            if not ok or not text.strip():
                return None
        made = []

        def do():
            made.append(review.add_reply(self.doc[index], xref, text))
        self.modify(do, [index], permission=pymupdf.PDF_PERM_ANNOTATE)
        return made[0] if made else None

    def edit_reply(self, index, xref, text=None):
        """Change a reply's text (asking for it)."""
        ln = self.threads(index).links.get(xref)
        if ln is None:
            return False
        if text is None:
            text, ok = dialogs.get_text(self, tr("Edit reply"), tr("Text:"), ln.text or "")
            if not ok or text == ln.text:
                return False
        return bool(self.modify(lambda: review.edit_reply(self.doc, xref, text), [index],
                                permission=pymupdf.PDF_PERM_ANNOTATE))

    def delete_reply(self, index, xref):
        """Delete a reply (with the replies to it) or a status."""
        if not self.is_reply(index, xref):
            return False
        from . import pdf_speed
        return bool(self.modify(lambda: pdf_speed.delete_many(self.doc[index], [xref]), [index],
                                permission=pymupdf.PDF_PERM_ANNOTATE))

    def set_review_status(self, index, xrefs, state):
        """Set a review status (review.REVIEW) or mark (review.MARKED) on these markups (the
        markups their replies belong to): one undo step."""
        t = self.threads(index)
        roots = list(dict.fromkeys(t.root(x) for x in xrefs))
        if not roots:
            return False
        return bool(self.modify(lambda: review.set_status(self.doc[index], roots, state),
                                [index], permission=pymupdf.PDF_PERM_ANNOTATE))

    def selected_status(self):
        """(review state, marked) of the first selected markup, or None."""
        if self.selection is None:
            return None
        index, xref = self.selection
        state, _ln, marked = self.threads(index).status(self.thread_root(index, xref))
        return state, marked

    def import_comments(self, recs):
        """Add markups read from an XFDF / FDF file (xfdf.py): one undo step. Returns its
        xfdf.Report, or None when the edit wasn't made."""
        from . import xfdf
        out = []
        self.clear_selection()
        if not self.modify(lambda: out.append(xfdf.import_records(self.doc, recs)), None,
                           permission=pymupdf.PDF_PERM_ANNOTATE):
            return None
        return out[0] if out else None

    def field_rects(self, index):
        """[(rect, required)] of fillable form fields on a page (cached until the next edit)."""
        cache = self._card_cache.setdefault(("fields", index), None)
        if cache is None:
            cache = []
            for w in self.doc[index].widgets():
                if w.field_type == pymupdf.PDF_WIDGET_TYPE_BUTTON:
                    continue
                cache.append((pymupdf.Rect(w.rect), bool(w.field_flags & 2)))
            self._card_cache[("fields", index)] = cache
        return cache

    # ---- grid and snapping (View menu; settings shared by all documents) -------------
    grid_on = False
    grid_spacing = 36.0            # points between grid lines
    grid_major = 4                 # every Nth line drawn darker
    snap_grid = False
    snap_objects = False
    snap_page = False              # page corners, edge middles, center and edges
    SNAP_PX = 9                    # snap distance on screen, pixels

    def _content_key(self, page):
        # (with a checksum: a nudge can rewrite a drawing's numbers and keep its length)
        import zlib
        doc = page.parent
        out = []
        for x in page.get_contents():
            raw = doc.xref_stream_raw(x) or b""
            out.append((x, len(raw), zlib.crc32(raw)))
        # the points read also depend on the crop box and on the layers shown (snapping to
        # where a line was before Crop, or to a hidden layer's lines)
        out.append(tuple(page.cropbox))
        try:
            out.append(tuple((c.get("number"), c.get("on")) for c in doc.layer_ui_configs()))
        except Exception:
            pass  # (no layers PyMuPDF can list: the key leaves them out)
        return tuple(out)

    def _content_snaps(self, index):
        from . import snapping
        page = self.doc[index]
        # [(content key, snapping.ContentIndex)], newest first: the one before an edit is
        # kept too, so an undo finds its points again instead of reading the drawing
        cached = self._snap_content.get(index)
        if cached and index in self._snap_recheck:
            self._snap_recheck.discard(index)
            key = self._content_key(page)
            hit = next((c for c in cached if c[0] == key), None)
            if hit is None:
                cached = None
            elif hit is not cached[0]:
                self._snap_content[index] = cached = [hit, cached[0]]
        if not cached:
            key = self._content_key(page)
            job = getattr(self, "_snap_job", None)
            idx = None
            if job is not None and job["key"] == (self._prep_key(index), key):
                # CAD mode was making them in idle time: finish that
                self._snap_job = None
                try:
                    for idx in job["steps"]:
                        pass
                except Exception:
                    idx = None
            if idx is None:
                idx = snapping.content_index(page)
            self._snap_store(index, key, idx)
            self._snap_recheck.discard(index)
            cached = self._snap_content[index]
        return cached[0][1]

    def _snap_store(self, index, key, idx):
        old = [c for c in (self._snap_content.get(index) or ()) if c[0] != key]
        self._snap_content[index] = [(key, idx)] + old[:1]

    def snap_point(self, index, pt, exclude=()):
        """Snap a PDF point: to the nearest object point within SNAP_PX, else to the page
        (corners, edge middles, center, edges), else to the grid. Returns (point, kind) with
        kind 'object', 'page' or 'grid', or None when nothing applies."""
        from . import snapping
        page = self.doc[index]
        if self.snap_objects:
            hit = self.snap_object_point(index, pt, exclude)
            if hit is not None:
                return hit, "object"
        if self.snap_page:
            hit = snapping.page_snap(page, pt, self.SNAP_PX / self.zoom)
            if hit is not None:
                return hit, "page"
        if self.snap_grid and self.grid_spacing > 0:
            return snapping.grid_snap(page, pt, self.grid_spacing), "grid"
        return None

    def snap_object_point(self, index, pt, exclude=(), content=True, skip=None):
        """The nearest point of a markup (but those in exclude) or, with content, of the
        page's drawing (but its points inside the PDF rect skip), within SNAP_PX of PDF
        point pt; None when none is that near."""
        from . import snapping
        tol = self.SNAP_PX / self.zoom
        if index not in self._snap_markups:
            self._snap_markups[index] = snapping.markup_index(self.doc[index])
        hits = [self._snap_markups[index].nearest(pt, tol, exclude)]
        if content:
            hits.append(self._content_snaps(index).nearest(pt, tol, skip=skip))
        hits = [h for h in hits if h is not None]
        return min(hits, key=lambda h: abs(h - pt)) if hits else None

    # CAD-style mouse (View menu): the wheel zooms around the cursor, like AutoCAD.
    # Holding the wheel (middle button) down and dragging pans in either mode.
    # Mouse mode (mouse_modes.py sets these from Preferences > Mouse)
    mouse_mode = "hand"         # "standard", "hand" or "cad"
    wheel_zoom = False          # CAD: the wheel zooms at the cursor, Ctrl+wheel scrolls
    plus_cursor = False         # CAD: a plus pointer with every tool but the Hand
    cad_select = False          # CAD: window / crossing boxes; clicks add, Shift takes out
    click_click = False         # CAD: click, move, click draws the selection box
    lasso = False               # CAD: holding the button and dragging draws a lasso
    type_to_line = False        # CAD: letters typed over the drawing go to the command line
    _cad_pick = None            # CAD: a click, move, click box in progress (cad_select.py)
    _cad_shape = None           # CAD: a shape started with a click, ended by the next (cad_draw.py)
    _cad_hot = None             # CAD: the page with a grip made hot by a click (cad_grips.py)
    _picked = {}                # what's selected -> when it was selected (_note_picks)
    _pick_n = 0
    space_pan = False           # Space held: a drag moves the page, with any tool
    free_pan = False            # Free page movement: the page can be dragged past its edges
    page_wheel = False          # one wheel step = one page when the page fits the window
    night_mode = False          # pages drawn with their lightness inverted (CAD night mode)
    show_scale_bar = False      # View > Show scale bar: a graphic scale on pages with a scale
    thin_lines = True           # Enhance thin lines: lines at least a pixel wide on screen
    line_weights = True         # View > Show line weights (off: every line thin, line_weights.py)

    @property
    def screen_look(self):
        """What the content renders on screen depend on besides the page (part of their key):
        Enhance thin lines, or "thin" with Show line weights off (every line thin, at least a
        pixel wide)."""
        return self.thin_lines if self.line_weights else "thin"
    untitled = False            # a new document never saved yet (File > New PDF)
    open_view = "width"         # zoom for newly opened files: width, page, actual, last
    reopen_page = True          # reopen files at the page they were left on

    def wheelEvent(self, e):
        delta = e.angleDelta()
        dy, dx = delta.y(), delta.x()
        if dy == 0 and dx == 0:          # a trackpad may send pixels instead of a notch
            pix = e.pixelDelta()
            dy, dx = pix.y(), pix.x()
        mods = e.modifiers()
        # Alt+wheel before the click: the see-through signature, initials or stamp grows or
        # shrinks (the notch may come on either axis: Qt turns Alt+wheel sideways on some
        # systems)
        if mods & Qt.AltModifier and self.resize_preview(dy or dx):
            e.accept()
            return
        shift = bool(mods & Qt.ShiftModifier)
        ctrl = bool(mods & Qt.ControlModifier)

        def scroll(bar, step):
            if step:
                bar.setValue(bar.value() - step)
            e.accept()

        # Shift+wheel always moves sideways: with CAD mouse on or off, and even when a
        # plain wheel step would turn the page. The notch may arrive on either axis.
        if shift:
            scroll(self.horizontalScrollBar(), dy or dx)
            return
        if dx and not dy:
            scroll(self.horizontalScrollBar(), dx)
            return
        if self.wheel_zoom and ctrl:
            # CAD mouse (Bluebeam-style): the wheel zooms; Ctrl+wheel scrolls up and down
            scroll(self.verticalScrollBar(), dy or dx)
            return
        if self.wheel_zoom:
            if dy:
                vp = self.viewport().mapFromGlobal(QCursor.pos())
                self._quick_zoom()
                self.zoom_at(self.zoom * 1.15 ** (dy / 120.0), vp)
            e.accept()
        elif ctrl:
            # zoom around the pointer, like CAD-style mouse, not around the window's center
            if dy:
                vp = self.viewport().mapFromGlobal(e.globalPosition().toPoint())
                self._quick_zoom()
                self.zoom_at(self.zoom * (1.2 if dy > 0 else 1 / 1.2), vp)
            e.accept()
        elif self.page_wheel and dy and self._page_fits():
            # one wheel step = one whole page (when the page fits in the window)
            self._wheel_acc = getattr(self, "_wheel_acc", 0) + dy
            if abs(self._wheel_acc) >= 120:         # touchpads send many small steps
                step = -1 if self._wheel_acc > 0 else 1
                self._wheel_acc = 0
                self.show_whole_page(self.page_after(self.current_page(), step))
            e.accept()
        elif self.paged() and dy and self._paged_wheel(dy):
            e.accept()
        else:
            super().wheelEvent(e)

    def _paged_wheel(self, dy):
        """Single page / two pages: the wheel at the bottom (top) of the page turns to the
        next (previous) one, after a full wheel step against the edge."""
        if not self._at_page_edge(dy < 0):
            self._edge_acc = 0
            return False
        self._edge_acc = getattr(self, "_edge_acc", 0) + abs(dy)
        if self._edge_acc >= 120:
            self._edge_acc = 0
            self._paged_edge(dy < 0)
        return True

    def _page_fits(self):
        if not getattr(self, "pages", None):
            return False
        # only when the whole page, top to bottom and side to side, is in the window
        # (the page itself: the working space around it, if shown, may reach past)
        area = self.pages[self.current_page()].page_area()
        vp = self.viewport()
        return area.height() <= vp.height() and area.width() <= vp.width()

    def show_whole_page(self, index):
        """Scroll so page `index` is centered top to bottom in the window."""
        index = max(0, min(index, len(self.pages) - 1))
        self._show_index(index)
        w = self.pages[index]
        area = w.page_area()            # (the page itself, inside its working space)
        self.verticalScrollBar().setValue(int(w.y() + area.y() -
                                              (self.viewport().height() - area.height()) / 2))
        self.center_horizontally(index)
        self._on_scroll()

    def zoom_at(self, z, vp_pos):
        """Zoom keeping the page point under vp_pos (viewport coordinates) where it is."""
        cont = self.widget()
        cpos = cont.mapFrom(self.viewport(), vp_pos)
        target = None
        for w in self.pages:
            if w.geometry().contains(cpos) and not w.isHidden():
                target = w
                break
        if target is None:
            self.set_zoom(z)
            return
        fx = (cpos.x() - target.x()) / max(1, target.width())
        fy = (cpos.y() - target.y()) / max(1, target.height())
        self.set_zoom(z)
        nx = target.x() + fx * target.width()
        ny = target.y() + fy * target.height()
        self.horizontalScrollBar().setValue(int(nx - vp_pos.x()))
        self.verticalScrollBar().setValue(int(ny - vp_pos.y()))

    # ---- hand tool --------------------------------------------------------
    def begin_pan(self, gpos):
        self._pan_origin = (gpos, self.horizontalScrollBar().value(),
                            self.verticalScrollBar().value())
        self.viewport().setCursor(Qt.ClosedHandCursor)

    def continue_pan(self, gpos):
        if self._pan_origin is None:
            return
        start, h, v = self._pan_origin
        d = gpos - start
        self.horizontalScrollBar().setValue(int(h - d.x()))
        self.verticalScrollBar().setValue(int(v - d.y()))

    def end_pan(self):
        self._pan_origin = None
        self._tool_cursor()

    def set_tool(self, tool):
        from . import cad_select
        # text typed in Edit text and not yet applied is applied, as Save and Undo do (the
        # next click on the page would otherwise only apply it)
        self.commit_pending()
        cad_select.drop(self)           # (a lasso held while the mode changed selects nothing)
        from . import cad_draw
        cad_draw.cancel(self)           # (a shape started with a click belongs to the old tool)
        if self._cad_cmd is not None:
            self._cad_cmd.cancel()
        from . import drawing
        self.drawing_tool = tool if drawing.base_tool(tool) else None
        tool = drawing.base_tool(tool) or tool
        self.tool = tool
        for w in getattr(self, "pages", []):
            # a stamp / signature preview or a shape half-drawn belongs to the old tool
            if w._ghost is not None or w._drag_start is not None or w._poly:
                w._ghost, w._drag_start, w._drag_now, w._poly = None, None, None, []
                w.update()
            if w._edit is not None or w._obj_edit is not None:
                # (a markup or object being dragged: the selection it moves goes below)
                w._edit = w._obj_edit = None
                w.update()
        keep = tool == "m_cutout" and self.selection is not None and not self.extra and \
            len(self.selected_xrefs()) == 1 and \
            all(m["kind"] in annotations.CUT_KINDS for _x, m in self.selected_models())
        if not keep:
            # (the Cut-out tool keeps the Area or Volume selected: its cut-outs go in it)
            self.clear_selection()
        self.clear_object_selection()
        self.clear_text_selection()
        self._tool_cursor()

    def _tool_cursor(self):
        self._cad_prepare_soon()            # (a tool or the mouse mode changed)
        tool = self.tool
        if tool == "eraser" and not self.plus_cursor:
            self.viewport().setCursor(eraser_cursor())
            return
        # (the text cursor with a tool that works on text; Select shows it only over text,
        # outside CAD mode (PageWidget hover, text_cursor_at): the owner, 12 Nov, in CAD mode,
        # "there should be no text cursor unless I've double-clicked on text to edit or have a
        # text tool"; 18 Nov, not in CAD mode, "When I'm selecting text ... the cursor is a hand
        # instead of the text cursor". The Hand is always a hand: it only views, 19 Nov, "I
        # want the hand to always show no matter what")
        text_cursor = ("edittext", "addtext", "highlight", "underline", "strikeout", "comment",
                       "redact")
        if self.space_pan:
            self.viewport().setCursor(Qt.OpenHandCursor)
            return
        cursors = {"hand": Qt.OpenHandCursor, "select": Qt.ArrowCursor,
                   **{t: Qt.IBeamCursor for t in text_cursor}}
        if self.plus_cursor and tool != "hand":
            cursors = {}                # CAD mouse: a plus, as in CAD programs
        self.viewport().setCursor(cursors.get(tool, Qt.CrossCursor))

    # ---- undo / modify ----------------------------------------------------
    def _snapshot(self):
        # a protected file's undo copies keep its encryption, so saving after an undo can
        # still keep the original passwords and permissions (see save)
        keep = self._orig_enc is not None and (self.doc.metadata or {}).get("encryption")
        opts = {"encryption": pymupdf.PDF_ENCRYPT_KEEP} if keep else {}
        # garbage=1 leaves out what nothing uses any more (a drawing an edit replaced, a big
        # sheet's 3 MB each time): no slower, and object numbers stay as they are
        opts["garbage"] = 1
        # written through a temporary file: tobytes hands MuPDF's output to Python in tiny
        # pieces, about three times slower, and a big plan set is copied on every edit
        import tempfile
        fd, tmp = tempfile.mkstemp(suffix=".pdf", prefix="kz-undo-")
        os.close(fd)
        try:
            self.doc.save(tmp, **opts)
            with open(tmp, "rb") as f:
                return f.read()
        except Exception:
            return self.doc.tobytes(**opts)
        finally:
            try:
                os.remove(tmp)
            except OSError:
                pass  # (already gone, or in use: left where it is)

    def _view_anchor(self):
        """Where the window is looking, as a fraction of the current page, so a rebuild
        (undo, redo) can put that same spot back instead of jumping to the top."""
        if not getattr(self, "pages", None):
            return None
        page = self.current_page()
        w = self.pages[page]
        return (page,
                (self.verticalScrollBar().value() - w.y()) / max(1, w.height()),
                self.horizontalScrollBar().value() - w.x())

    def _apply_view_anchor(self, anchor):
        import shiboken6
        if anchor is None or not shiboken6.isValid(self) or not getattr(self, "pages", None):
            return                      # (queued with a timer: the view may be gone by now)
        page, vfrac, h_off = anchor
        page = max(0, min(page, len(self.pages) - 1))
        self._show_index(page)
        w = self.pages[page]
        self.verticalScrollBar().setValue(int(w.y() + vfrac * w.height()))
        self.horizontalScrollBar().setValue(int(w.x() + h_off))
        self._on_scroll()

    def _open_snapshot(self, data):
        """A document opened from _snapshot bytes (unlocked with the file's passwords when
        it keeps its encryption)."""
        fresh = pymupdf.open(stream=data, filetype="pdf")
        # (the drawings compressed quickly since the last Save: Save packs them tightly)
        fresh._kz_quick = set(getattr(getattr(self, "doc", None), "_kz_quick", ()) or ())
        fresh._kz_packed = dict(getattr(getattr(self, "doc", None), "_kz_packed", None) or {})
        if fresh.needs_pass and self._orig_enc is not None:
            for pw in (self._orig_enc.get("owner_pw"), self._orig_enc.get("user_pw")):
                if pw and fresh.authenticate(pw):
                    break
        return fresh

    def _stale_pages(self):
        """True when MuPDF hands out a loaded page that is no longer the page at its
        number. MuPDF keeps each page that is still in use loaded under its number, and
        PyMuPDF's move_page rearranges the page tree without renumbering those: a page held
        through a move (e.g. by an Annot in a reference cycle with its Page) then comes back
        for the number it used to have, so the view would show it twice."""
        n = self.doc.page_count
        try:
            # only the pages MuPDF has loaded can be handed out stale: look at its list of
            # them instead of loading every page (2,000 sheets: 0.14 s; a page with
            # thousands of markups is parsed to be loaded)
            m = pymupdf.mupdf
            p = self.doc.this.m_internal.open
            while p:
                if p.chapter == 0 and 0 <= p.number < n and \
                        m.ll_pdf_to_num(m.ll_pdf_page_from_fz_page(p).obj) \
                        != self.doc.page_xref(p.number):
                    return True
                p = p.next
            return False
        except Exception:
            pass  # (MuPDF's list isn't reachable: every page is checked below)
        try:
            return any(pymupdf.mupdf.pdf_to_num(self.doc[i]._pdf_page().obj())
                       != self.doc.page_xref(i) for i in range(n))
        except Exception:               # (another PyMuPDF: don't block the edit)
            return False

    def _restore(self, data, dirty=True):
        """Show the document saved in data (undo, redo, a rolled-back edit); dirty: whether
        it then has unsaved changes."""
        self._show_doc(self._open_snapshot(data), None, dirty)

    def _show_doc(self, fresh, journal, dirty=True, close_old=True):
        """Show the document object fresh (with its journal, None: none yet) instead of the
        current one, which is closed unless close_old is False (a _DocStep keeps it)."""
        anchor = self._view_anchor()
        self._inline = None             # its widget goes with the rebuilt pages
        self.field_focus = None
        self._clear_caches()
        self.markups_changed = None
        self.selection = None
        self.selected_model = None
        self.extra = []
        old = self.doc
        self.doc = fresh
        self._journal = journal
        undo_journal.follow_layers(fresh)   # (one kept for undo may list other layers)
        from . import markups_panel
        markups_panel.carry_over(old, fresh)    # (the markups list reads only what differs)
        self.search_hits.clear()
        self._search_list = []
        self._search_text = None
        self._search_cur = None
        self._search_todo = None
        self._search_gen += 1
        self.searchChanged.emit(0, 0, False)
        self._build_pages()
        if close_old:
            old.close()
            self._prune_history()       # (steps kept in its journal went with it)
        self._apply_view_anchor(anchor)
        # a fit that was queued by the rebuild runs after this returns; put the spot back
        if anchor is not None:
            QTimer.singleShot(0, lambda a=anchor: self._apply_view_anchor(a))
        self.dirty = dirty
        self.thumbs_changed = None
        self.structureChanged.emit()
        self.selectionChanged.emit()

    def modify(self, fn, pages=None, structural=False, permission=pymupdf.PDF_PERM_MODIFY,
               changed=None):
        """Run an edit with an undo snapshot. pages = indices to repaint. Returns True when
        the edit was made (not refused or rolled back). changed: for a structural edit, the
        pages (indices once done) whose look changed, so the page list draws only those
        thumbnails again ([] when pages were only added, removed or moved; None: any)."""
        if getattr(self, "_source", None) is not None:
            # the split view shares the main view's document but not its undo history or
            # unsaved-changes mark: edits must go through the main view
            self.statusMessage.emit(
                tr("This tab is view-only: edit in the document's own tab.")
                if getattr(self, "view_only_tab", False) else
                tr("The split view is read-only: edit in the main view."))
            return
        if not self.allowed(permission):
            if getattr(self, "sig_results", None):
                with _not_busy():
                    QMessageBox.information(self, tr("Digitally signed document"),
                                            tr("This PDF is digitally signed, so it's read-only "
                                               "to keep the signature valid. Click \u201cEdit "
                                               "anyway\u201d in the banner if you really need to "
                                               "change it."))
            else:
                with _not_busy():
                    QMessageBox.information(self, tr("Protected document"),
                                            tr("This PDF is protected against changes. Use "
                                               "Protect > Unlock with password if you have its "
                                               "permissions password."))
            return
        self.commit_pending()           # a text edit in progress becomes its own undo step
        from . import cad_select
        cad_select.drop(self)
        was_clean = not self._dirty
        # a burst of arrow-key nudges is one undo step: later presses join the first one
        merge = getattr(self, "_merge_edit", False) and bool(self._undo)
        journal = self._journal_now()
        # the edit is kept in MuPDF's journal; without it, a copy of the whole document
        snap = None if merge or journal is not None else self._snapshot()
        # only the pages this edit touches lose their parsed drawings, text and snap points;
        # a structural change (pages added, removed, moved) or an unknown extent clears all
        if structural or pages is None:
            self._clear_caches()
            self.markups_changed = None             # the markups list re-reads everything
            self.drop_held()            # (what's held is numbered as the pages were)
        else:
            self._clear_page_caches(pages)
            self.drop_held(pages)
            if self.markups_changed is not None:
                self.markups_changed |= set(pages)
        was_dirty = self.dirty
        if structural and _page_held(self.doc):
            # a page kept loaded only by a reference cycle (an Annot and its Page) would
            # come back under its old number once pages move: free those first
            _collect_all()
        doc = self.doc
        # (an edit made while another one runs is part of that one, and of its undo step)
        nested = journal is not None and journal.busy
        if nested:
            journal = None
        elif journal is not None:
            before = journal.trailer()
            journal.begin()
        try:
            fn()
        except Exception as ex:
            if nested:
                raise                   # (the edit around it takes it all back)
            with _not_busy():
                QMessageBox.warning(self, tr("Edit failed"), str(ex))
            # rolled back: nothing changed
            if journal is not None:
                self._roll_back(doc, journal, before, was_dirty)
            else:
                self._restore(snap if snap is not None else self._undo.pop(), dirty=was_dirty)
            return
        if not nested:
            # fonts picked for right-to-left rows that nothing writes with (right_to_left.py)
            from . import right_to_left
            right_to_left.prune(doc)
            # the legends showing the markups changed (legend.py): drawn again in this same
            # undo step, so Undo and Redo bring them back with the markups and nothing has
            # to write to the document between an undo and a redo
            more = self._refresh_legends(pages, structural)
            if more and not structural and pages is not None:
                more -= set(pages)
                if more:
                    self._clear_page_caches(more)
                    if self.markups_changed is not None:
                        self.markups_changed |= more
                    pages = sorted(set(pages) | more)
            # a tagged document's tags follow the edit (tag_upkeep.py), in the same step
            more = self._refresh_tags(pages, structural, changed)
            if more and not structural and pages is not None:
                more -= set(pages)
                if more:
                    self._clear_page_caches(more)
                    pages = sorted(set(pages) | more)
        if journal is not None:
            self._record(doc, journal, before, merge, pages, structural)
        elif snap is not None:
            self._undo.append(snap)
            if self.doc is not doc:
                doc.close()             # (replaced by the edit: the copy is what undo uses)
        self._cad_prepare_soon()            # (in CAD mode: the changed page made ready again)
        undo_journal.follow_layers(self.doc)    # (an edit that added layers: see there)
        if not nested:
            del self._undo[:-UNDO_LIMIT]
            self._redo.clear()
            self._measure_journal()
            self._trim_history()
            self._follow_clean_mark(was_clean)
        self._keep_mark = True
        try:
            self.dirty = True
        finally:
            self._keep_mark = False
        # any edit can change the page text: the next Find searches again
        self._search_text = None
        self._search_todo = None
        self._search_gen += 1
        self.searchChanged.emit(0, 0, False)
        self._thumbs_stale(changed if structural else pages)
        if structural:
            if self._stale_pages():
                # something still holds a page from before the change: MuPDF renumbers the
                # pages it has loaded (as after an undo)
                try:
                    pymupdf.mupdf.pdf_sync_open_pages(pymupdf._as_pdf_document(self.doc))
                except Exception:
                    pass  # (not possible here: the check below opens the document afresh)
            if self._stale_pages():
                self._reopen()
            self._inline = None
            self.field_focus = None     # its page may be gone or moved
            page = self.current_page()
            self.search_hits.clear()
            self._search_list = []
            self._search_text = None
            self._search_cur = None
            self.selection = None
            self.selected_model = None
            self.extra = []
            self._build_pages()
            self.goto_page(min(page, self.doc.page_count - 1))
            self.structureChanged.emit()
            self.selectionChanged.emit()
        else:
            for i in pages or []:
                self.pages[i].invalidate()
            # (a markup put outside its page, moved back or deleted: the room around it)
            self.forget_margins(None if pages is None else
                                [i for i in pages if 0 <= i < len(self.pages)])
            self.documentChanged.emit()
        # (the pages drawn as opened afresh: see there)
        render_layers.refresh_blending(self.doc, None if structural else pages)
        return True

    def _refresh_tags(self, pages, structural, changed=None):
        """Keep a tagged document's structure tree in step with the pages the edit changed
        (tag_upkeep.refresh): the pages whose marking it changed. Never fails the edit."""
        from . import tag_upkeep
        try:
            return tag_upkeep.refresh(self.doc, pages, structural, changed)
        except Exception:
            import traceback
            traceback.print_exc()
            return set()

    def _refresh_legends(self, pages, structural):
        """Draw the legends again that the edit of pages changed (legend.refresh): the
        pages whose legend was drawn again. A legend that can't be drawn stays as it was:
        it never fails the edit."""
        from . import legend
        try:
            return legend.refresh(self.doc, pages, structural, self._legend_where,
                                  self._legend_sums, self._legend_items)
        except Exception:
            # (what was read for the legends may be half done: read it again next time)
            self._legend_where.clear()
            self._legend_sums.clear()
            self._legend_items.clear()
            return set()

    # ---- undo through MuPDF's journal (see undo_journal) ------------------------------
    _journal = None             # the journal of self.doc, started at its first edit
    _journal_bytes = 0          # what it held when last measured

    def _journal_now(self):
        """The journal to keep the next edit in (None: keep a copy of the document)."""
        j = self._journal
        if j is not None and j.doc is self.doc and not j.alive and \
                not getattr(self.doc, "is_closed", True):
            # repaired, or saved with its objects renumbered: its entries no longer match
            j.restart()
            self._prune_history()
        elif j is not None and (j.doc is not self.doc or not j.alive):
            self._journal = j = None
            self._prune_history()
        if j is None and USE_JOURNAL and undo_journal.usable():
            try:
                self._journal = j = undo_journal.Journal(self.doc)
            except Exception:
                self._journal = j = None
        return j

    def _record(self, doc, journal, before, merge, pages, structural):
        """The undo step for the edit just made (journal.begin ... now)."""
        if self.doc is not doc:
            # the edit replaced the document: undo shows the one before again, taken back
            # to how it was before the edit
            journal.abandon()
            journal.set_trailer(before, whole=True)
            self._journal = None        # (the new one's starts at its first edit)
            self._undo.append(_DocStep(doc, journal))
            return
        names = journal.end()
        after = journal.trailer()
        top = self._undo[-1] if merge else None
        if isinstance(top, _JStep) and top.journal is journal and top.valid:
            top.join(names, pages, structural, before, after)
        elif top is None:
            self._undo.append(_JStep(journal, names, pages, structural, before, after))
        # (else merged into a step that brings back a whole document: nothing to add)

    def _roll_back(self, doc, journal, before, dirty):
        """A failed edit: the document as it was before it."""
        if self.doc is not doc:
            fresh, self.doc = self.doc, doc
            try:
                fresh.close()
            except Exception:
                pass  # (already closed)
        journal.abandon()
        journal.set_trailer(before, whole=True)
        # (a big edit is kept in several entries: the first one made dropped MuPDF's
        # entries to redo, and taking the edit back doesn't bring them back. The steps to
        # redo that used them go, so Redo isn't offered for nothing)
        ahead, k = journal.ahead(), 0
        for i in range(len(self._redo) - 1, -1, -1):
            s = self._redo[i]
            if not isinstance(s, _JStep) or s.journal is not journal:
                break
            if not s.valid or ahead[k:k + len(s.names)] != s.names:
                del self._redo[:i + 1]
                break
            k += len(s.names)
        self._reread(None, True, dirty)

    def _reopen(self):
        """Something still holds a page from before a structural change: open the document
        afresh from its bytes (which follow the page tree). The document object as it is
        now stays for undo, taken back to before the edit."""
        old, journal = self.doc, self._journal
        data = self._snapshot()
        top = self._undo[-1] if self._undo else None
        keep = isinstance(top, _JStep) and top.journal is journal and top.valid and \
            journal.undo(top.names)
        if keep:
            if top.trailer:
                journal.set_trailer(top.trailer[0])
            self._undo[-1] = _DocStep(old, journal)
        self.doc = self._open_snapshot(data)
        self._journal = None
        from . import markups_panel
        markups_panel.carry_over(old, self.doc)
        if not keep:
            old.close()
            self._prune_history()

    def _measure_journal(self):
        j = self._journal
        self._journal_bytes = j.measure() if j is not None and j.alive else 0

    def _prune_history(self):
        """Drop the steps that can no longer be undone or redone (their journal or document
        is gone), with all those before them: undo goes back in order or not at all."""
        for steps in (self._undo, self._redo):
            bad = [i for i, s in enumerate(steps)
                   if isinstance(s, (_JStep, _DocStep)) and not s.valid]
            if bad:
                del steps[:bad[-1] + 1]

    def _reread(self, pages, structural, dirty=True):
        """The view after the document changed in place (an undo or redo kept in the
        journal, a rolled-back edit): what changed is read again, and the pages are made
        again only when pages were added, removed or moved (pages: None, any)."""
        undo_journal.follow_layers(self.doc)    # (layers an undone edit added go)
        anchor = self._view_anchor()
        self._inline = None
        self.field_focus = None
        self.selection = None
        self.selected_model = None
        self.extra = []
        self.search_hits.clear()
        self._search_list = []
        self._search_text = None
        self._search_cur = None
        self._search_todo = None
        self._search_gen += 1
        self.searchChanged.emit(0, 0, False)
        n = self.doc.page_count
        if structural or pages is None or n != len(self.pages):
            self._clear_caches()
            self.markups_changed = None
            self._build_pages()
            self._apply_view_anchor(anchor)
            if anchor is not None:
                QTimer.singleShot(0, lambda a=anchor: self._apply_view_anchor(a))
            self.thumbs_changed = None
        else:
            pages = [i for i in pages if 0 <= i < n]
            self._clear_page_caches(pages)
            if self.markups_changed is not None:
                self.markups_changed |= set(pages)
            for i in pages:
                self.pages[i].invalidate()
            self.forget_margins(pages)          # (a markup outside a page came or went)
            # (the page list draws the thumbnails in view again, as after an undo up to 1.6;
            # tests/test_speed_161_pages checks that)
            self.thumbs_changed = None
            rects = self._read_page_rects()
            for i in range(n):
                if rects[i] != self.page_rects[i]:
                    self._page_turned(i)        # (turned or cropped back)
        self.dirty = dirty
        self.structureChanged.emit()
        self.selectionChanged.emit()

    def _undo_step(self, step, way):
        """Undo (way -1) or redo (1) one step; returns the step that does the opposite, or
        None when it could not be done (its journal entries are gone)."""
        if isinstance(step, _JStep):
            journal = self._journal_now()
            if journal is not step.journal or not step.valid:
                return None
            if not (journal.undo(step.names) if way < 0 else journal.redo(step.names)):
                return None
            if step.trailer:
                journal.set_trailer(step.trailer[0 if way < 0 else 1])
            self._reread(step.pages, step.structural)
            return step
        if isinstance(step, _DocStep):
            back = _DocStep(self.doc, self._journal)
            self._show_doc(step.doc, step.journal, close_old=False)
            return back
        back = self._snapshot()
        self._restore(step)
        return back

    def _compact_journal(self):
        """Over the memory budget with only the latest step left: MuPDF can't forget the
        oldest entries of its journal, only all of them. The latest step becomes a copy of
        the document before it (one Save's worth of time) and the journal is emptied.
        True if that freed anything."""
        j = self._journal
        if j is None or not j.alive or not j.entries():
            return False
        top = self._undo[-1] if self._undo else None
        if isinstance(top, _JStep) and top.journal is j and top.valid and j.undo(top.names):
            if top.trailer:
                j.set_trailer(top.trailer[0])
            snap = self._snapshot()
            j.redo(top.names)
            if top.trailer:
                j.set_trailer(top.trailer[1])
            self._undo[-1] = snap
        j.discard()
        self._prune_history()
        self._measure_journal()
        return True

    thumbs_changed = None       # page xrefs whose look changed since the page list last
                                # took them (None: any page)

    def _thumbs_stale(self, pages):
        if pages is None:
            self.thumbs_changed = None
        elif self.thumbs_changed is not None:
            n = self.doc.page_count
            self.thumbs_changed |= {self.doc.page_xref(i) for i in pages if 0 <= i < n}

    def take_thumb_changes(self):
        """Pages (xrefs) whose thumbnails must be drawn again (None: all), and start counting
        afresh."""
        changed, self.thumbs_changed = self.thumbs_changed, set()
        return changed

    def can_undo(self):
        return bool(self._undo)

    def can_redo(self):
        return bool(self._redo)

    def commit_pending(self):
        """Apply a text edit still open in the on-page editor (typed but not yet confirmed
        with Enter), so Save, Undo, closing the tab or a page change doesn't drop it; and a
        value typed in a form field."""
        fin, self._field_finish = self._field_finish, None
        if fin is not None:
            try:
                fin()
            except RuntimeError:        # (its editor was already deleted)
                pass
        if self._inline is not None:
            try:
                self._inline.commit()   # clears _inline, then applies the edit
            except RuntimeError:        # its widget was already deleted
                pass
            self._inline = None

    def undo(self):
        from . import cad_select
        if self._cad_cmd is not None and self._cad_cmd.needs_selection:
            self._cad_cmd.cancel()      # (its selection is gone with the change)
        cad_select.drop(self)
        self.commit_pending()
        self._history_step(self._undo, self._redo, -1)

    def redo(self):
        from . import cad_select
        if self._cad_cmd is not None and self._cad_cmd.needs_selection:
            self._cad_cmd.cancel()
        cad_select.drop(self)
        self.commit_pending()
        self._history_step(self._redo, self._undo, 1)

    def _history_step(self, source, target, way):
        self._keep_mark = True
        try:
            self._history_move(source, target, way)
        finally:
            self._keep_mark = False

    def _history_move(self, source, target, way):
        self.drop_held()                # (the pages it was on may be other pages now)
        self._prune_history()
        if not source:
            return
        kept = self._selection_kept()
        layers = self._layer_keys()
        back = self._undo_step(source.pop(), way)
        if back is None:
            # (its entries in the journal are gone: it, and what's before it, can't be
            # undone any more)
            source.clear()
            self._reread(None, True, self.dirty)
        else:
            target.append(back)
        self._measure_journal()
        self._trim_history()
        self._warm_tags()
        render_layers.refresh_blending(self.doc)     # (drawn as opened afresh: see there)
        self._select_kept(kept)
        if self._layer_keys() != layers:
            # (a layer made or taken away, as the first drawing on the Drawing tab makes
            # one: the Layers panel lists them again)
            self.layersChanged.emit()
        self._follow_clean_mark(False)
        if self._at_clean_mark():
            self.dirty = False          # back where it was saved: nothing to save
        # (the view told of the change while the step was between the two lists: Redo
        # stayed grayed out after an undo, and Ctrl+Y did nothing. Found by
        # tests/battery_random.py)
        self.historyChanged.emit()

    def _layer_keys(self):
        """The document's layers (xref and name), to tell whether an undo or redo changed
        them."""
        try:
            return sorted((x, o.get("name")) for x, o in (self.doc.get_ocgs() or {}).items())
        except Exception:
            return []                   # (no layers can be read: none to list)

    def _selection_kept(self):
        """What's selected before an undo or redo, to select again after it (the owner,
        12 Nov: undo and redo unselected whatever was selected): the markups by xref, the
        drawing's own objects as they were read (and how many the page had)."""
        marks = (self.selection[0], self.selected_xrefs()) if self.selection else None
        objs = None
        if self.obj_sel is not None:
            index, items = self.obj_sel
            have = self._obj_cache.get(index)
            count = len(have.items) if have is not None and have.items is not None else None
            lines = [[text_edit.line_text(ln) for _r, ln in it.get("lines") or []]
                     if it["kind"] == "text" else None for it in items]
            objs = (index, list(items), count, lines)
        return marks, objs

    def _select_kept(self, kept):
        """Select again, after an undo or redo, what _selection_kept took that is still there:
        markups by xref (one the step took away stays unselected); shapes and pictures by
        their place in the drawing order and their box (a step that moved one back: its
        place; one that changed the order, Bring to front taken back: its box); text by its
        lines, near where it was."""
        marks, objs = kept
        n = self.doc.page_count
        if marks is not None and 0 <= marks[0] < n:
            self._set_selection(*marks)
        if objs is not None and 0 <= objs[0] < n:
            index, items, count, lines = objs
            now = self.content_objects(index)
            now = list(now.items) if now is not None and now.items is not None else []
            by_n = {o["n"]: o for o in now}

            def same_box(a, b):
                return all(abs(p - q) < 0.5 for p, q in zip(a["rect"], b["rect"]))
            texts = None
            again = []
            for it, want in zip(items, lines):
                if it["kind"] == "text":
                    if texts is None:
                        texts = self.text_objects(index)
                    found = _text_kept(texts, it, want)
                else:
                    o = by_n.get(it["n"])
                    found = o if o is not None and o["kind"] == it["kind"] and \
                        same_box(o, it) else None
                    if found is None:
                        found = next((o for o in now if o["kind"] == it["kind"] and
                                      same_box(o, it)), None)
                    if found is None and count == len(now) and o is not None and \
                            o["kind"] == it["kind"]:
                        found = o
                if found is not None and all(found is not x for x in again):
                    again.append(found)
            if again:
                self.select_objects(index, again)
        self.selectionChanged.emit()

    # every change bumps the revision, so autosave can tell whether anything changed since
    # its last backup
    revision = 0
    _dirty = False
    _clean_mark = None
    _keep_mark = False          # set while modify, undo or redo changes the document

    @property
    def _inline(self):
        """The open Add text / Edit text box (None when none is)."""
        return self.__dict__.get("_inline_box")

    @_inline.setter
    def _inline(self, ed):
        was = self.__dict__.get("_inline_box") is not None
        self.__dict__["_inline_box"] = ed
        if was != (ed is not None):
            self.pendingChanged.emit()

    @property
    def _field_finish(self):
        """Applies the value being typed in a form field (None when no field is open)."""
        return self.__dict__.get("_field_finish_fn")

    @_field_finish.setter
    def _field_finish(self, fn):
        was = self.__dict__.get("_field_finish_fn") is not None
        self.__dict__["_field_finish_fn"] = fn
        if was != (fn is not None):
            self.pendingChanged.emit()

    def _at_clean_mark(self):
        """Whether the undo and redo lists stand where they stood when the document was
        saved (or opened)."""
        mark = self._clean_mark
        if mark is None:
            return False
        top = self._undo[-1] if self._undo else _BOTTOM
        up = self._redo[-1] if self._redo else None
        return top is mark[0] and up is mark[1]

    def _set_clean_mark(self):
        """The document is saved as it is now."""
        top = self._undo[-1] if self._undo else _BOTTOM
        up = self._redo[-1] if self._redo else None
        # (a whole copy of the document isn't kept alive for this: no mark)
        self._clean_mark = None if isinstance(top, bytes) or isinstance(up, bytes) else \
            (top, up)

    def _follow_clean_mark(self, was_clean):
        """After an edit: from the saved state, the saved state is now "this new step undone";
        an edit that joined the step before it (or made none) can't be undone back there.
        A mark whose steps left the lists can't be reached again."""
        mark = self._clean_mark
        if mark is None:
            return
        top = self._undo[-1] if self._undo else _BOTTOM
        if was_clean:
            mark = None if top is mark[0] or isinstance(top, bytes) else (mark[0], top)
        if mark is not None:
            steps = self._undo + self._redo
            if not (mark[0] is _BOTTOM or any(x is mark[0] for x in steps)) or \
                    not (mark[1] is None or any(x is mark[1] for x in steps)):
                mark = None
        self._clean_mark = mark

    def has_unsaved(self):
        """Whether Save has anything to do: changes not saved yet, a document never saved, or
        text typed in a box on the page and not applied yet."""
        return self.dirty or self.untitled or self._inline is not None or \
            self._field_finish is not None

    @property
    def dirty(self):
        return self._dirty

    @dirty.setter
    def dirty(self, value):
        if value:
            self.revision += 1
            if not self._keep_mark:
                self._clean_mark = None     # a change undo can't take back to the saved one
            if self._cad_cmd is not None:
                # a change the command didn't make itself (Delete, a page rotated...): it
                # ends, once this change is done (cad_apply marks its own changes as seen)
                QTimer.singleShot(0, self._cad_check)
        self._dirty = bool(value)

    def _cad_check(self):
        import shiboken6
        if shiboken6.isValid(self) and self._cad_cmd is not None:
            self._cad_cmd.gone()

    markups_changed = None      # pages whose markups changed since the list last read them
                                # (None: all of them)

    def take_markup_changes(self):
        """Pages to re-read for the markups list (None: all), and start counting afresh."""
        changed, self.markups_changed = self.markups_changed, set()
        return changed

    _views = None                       # all open documents (weak), for the shared budget

    def history_bytes(self):
        """Memory the undo history holds: copies of the document, the documents kept by
        _DocStep, and the journal (as last measured)."""
        n = 0
        for s in self._undo + self._redo:
            if isinstance(s, _DocStep):
                n += s.cost
            elif not isinstance(s, _JStep):
                n += len(s)
        return n + (self._journal_bytes if self._journal is not None else 0)

    def _trim_history(self):
        """Keep undo/redo within UNDO_BYTES_PER_DOC for this document and UNDO_BYTES_TOTAL
        for all open documents, dropping the oldest steps first (redo's furthest first).
        The most recent undo step of each document is always kept."""
        import weakref
        if DocumentView._views is None:
            DocumentView._views = weakref.WeakSet()
        DocumentView._views.add(self)

        def drop_one(v):
            if v._redo:
                v._redo.pop(0)                  # the redo step furthest in the future
                return True
            if len(v._undo) > 1:
                v._undo.pop(0)                  # the oldest step
                return True
            # (what's left is in the journal, which can only be emptied as a whole)
            return v._compact_journal()
        while self.history_bytes() > UNDO_BYTES_PER_DOC and drop_one(self):
            pass
        views = [v for v in DocumentView._views if hasattr(v, "_undo")]
        while sum(v.history_bytes() for v in views) > UNDO_BYTES_TOTAL:
            # the biggest history first; one that can't give up a step (just its last undo
            # step left) is passed over, not the end of trimming
            if not any(drop_one(v) for v in sorted(views, key=lambda v: -v.history_bytes())):
                break

    # ---- caches (cleared on every change) ------------------------------------
    def _clear_caches(self):
        self._gen = getattr(self, "_gen", 0) + 1   # (anything read from the pages is old)
        self._margin_cache = {}        # page index -> its room for markups outside it
        self._dlists = {}              # page index -> parsed content, no markups (DisplayList)
        self._alists = {}              # page index -> its markups' DisplayList (None: none)
        self._tiles = OrderedDict()    # (page, scale, tx, ty) -> rendered tile, LRU
        self._img_info = {}            # page index -> its big pictures (PageWidget._predecode)
        self._img_big = {}             # page index -> render_layers.big_images
        self._small_previews = OrderedDict()   # page -> (small QPixmap, page rect): drop_cache
        self._decoded = set()          # (page, xref, size) big pictures decoded into MuPDF's store
        # the pages' content renders outlive this (an undo, a page moved): each is checked
        # against its page's content key before it's used again (page_widget.check_content)
        if not hasattr(self, "_rc"):
            from .render_layers import ContentCache
            self._rc = ContentCache()  # raw content renders and their content keys
        self._rc.recheck = set(self._rc.keys)
        self._line_cache = {}
        self._row_cache = {}           # page index -> text_edit.paragraph_rows (Edit text)
        self._added_cache = {}         # page index -> its marked blocks (added_text.find)
        self._hover_para = {}          # page index -> {line id: what a click there edits}
        self._word_cache = {}
        self._reading_cache = {}       # page index -> reading_text blocks (Reading view, Read aloud)
        self._hit_cache = {}           # page index -> {what: (list, hit_index lookup)}
        self._card_cache = {}
        self._fit_shapes = {}          # page index -> (stamp, form_detect.Shapes) (fit_field)
        self._legend_where = {}        # page index -> its legends' xrefs (legend.refresh)
        self._legend_sums = {}         # page index -> its markups counted (legend.page_summary)
        # markup xref -> (its object, what it adds to a legend): kept through any change, as
        # each is checked against its object's text before it's used (dropped at every page
        # added, moved or undone, a legend of the whole document read all its markups again:
        # 3 s for 10,000)
        items = getattr(self, "_legend_items", None)
        self._legend_items = items if items is not None and len(items) < 200000 else {}
        self.text_sel = None           # [(page index, selected character units), ...]
        self._text_drag = None         # [(page, mode, words)] while a text drag is in progress
        self._snap_markups = {}        # page index -> snapping.PointIndex of markup points
        self._obj_cache = {}           # page index -> page_objects.Objects (Edit objects)
        self._text_obj_cache = {}      # page index -> paragraphs of text (Edit objects)
        self._scale_cache = {}         # page index -> measure.get_scale (page_scale)
        self._scale_bars = {}          # page index -> (how it was drawn, QPixmap | None)
        self.obj_sel = None            # (page index, [objects]) selected with Edit objects
        # the drawing's own line work rarely changes: re-check it lazily instead of dropping it
        if not hasattr(self, "_snap_content"):
            self._snap_content = {}    # page index -> (content key, PointIndex)
        self._snap_recheck = set(self._snap_content)
        if not hasattr(self, "_pix_pages"):
            self._pix_pages = set()    # page indexes whose widget may hold a rendered bitmap

    def _clear_page_caches(self, pages):
        """Forget what's cached for these pages only (an edit that leaves the others as
        they were)."""
        self._gen = getattr(self, "_gen", 0) + 1
        pages = set(pages)
        for i in pages:
            # (the parsed content stays: the page's content key tells after the edit whether
            # it's still the same, see PageWidget.invalidate)
            self._alists.pop(i, None)
            self._line_cache.pop(i, None)
            self._row_cache.pop(i, None)
            self._added_cache.pop(i, None)
            self._hover_para.pop(i, None)
            self._word_cache.pop(i, None)
            self._reading_cache.pop(i, None)
            self._hit_cache.pop(i, None)
            self._snap_markups.pop(i, None)
            self._obj_cache.pop(i, None)
            self._text_obj_cache.pop(i, None)
            self._scale_cache.pop(i, None)
            self._scale_bars.pop(i, None)
            self._legend_where.pop(i, None)
            self._legend_sums.pop(i, None)
            for key in ("fields", "links", "fieldx", "annotx", "annothit", "review", "replies",
                        "spaces"):
                self._card_cache.pop((key, i), None)
            self._card_cache.pop(i, None)
            self._snap_recheck.add(i)
        for key in [k for k in self._tiles if k[0] in pages]:
            del self._tiles[key]
        self.text_sel = None
        self._text_drag = None
        self.obj_sel = None

    def _words(self, index):
        """Selectable text units: individual characters, so selections can start and end
        mid-word. Same tuple shape as PyMuPDF words: (x0, y0, x1, y1, text, block, line, n)."""
        if index not in self._word_cache:
            out = []
            flags = pymupdf.TEXTFLAGS_RAWDICT & ~pymupdf.TEXT_PRESERVE_IMAGES
            d = self.doc[index].get_text("rawdict", flags=flags)
            for bi, blk in enumerate(d["blocks"]):
                if blk.get("type") != 0:
                    continue
                for li, line in enumerate(blk["lines"]):
                    n = 0
                    for span in line["spans"]:
                        for ch in span["chars"]:
                            r = pymupdf.Rect(ch["bbox"])
                            if r.width <= 0:              # some spaces have no width
                                r.x1 = r.x0 + span["size"] * 0.25
                            if r.height <= 0:
                                continue
                            out.append((r.x0, r.y0, r.x1, r.y1, ch["c"], bi, li, n))
                            n += 1
            self._word_cache[index] = out
        return self._word_cache[index]

    read_mark = None    # Read aloud: (page, [sentence rects], [word rects]) shaded on the page

    def reading_blocks(self, index):
        """The page's text blocks in reading order (reading_text.read_page), read once."""
        got = self._reading_cache.get(index)
        if got is None:
            from . import reading_text
            got = self._reading_cache[index] = reading_text.read_page(self.doc[index])
        return got

    # ---- text selection (live, like a normal text cursor) ---------------------
    NEAR = 12   # points: how close to text a drag must start to select text

    def _lookup(self, index, what, seq, make):
        """make(seq), a hit_index lookup for seq (a list cached for page index), made once
        and kept until seq is replaced or the page changes."""
        cache = self._hit_cache.setdefault(index, {})
        got = cache.get(what)
        if got is None or got[0] is not seq:
            got = cache[what] = (seq, make(seq))
        return got[1]

    def _text_index(self, index):
        return self._lookup(index, "words", self._words(index), hit_index.TextIndex)

    def _word_near(self, index, pt, limit=None):
        """Index (in _words) of the character under pt, else the nearest one (heights count
        double), or None if that is farther than limit."""
        return self._text_index(index).near(pt, limit)

    @staticmethod
    def _reading_order(cands):
        """Order words as a reader would: rows top to bottom, then left to right."""
        cands = sorted(cands, key=lambda w: (w[1] + w[3]) / 2)
        rows, row_y, row_h = [], None, None
        for w in cands:
            yc, h = (w[1] + w[3]) / 2, w[3] - w[1]
            if row_y is None or abs(yc - row_y) > 0.5 * max(h, row_h):
                rows.append([w])
                row_y, row_h = yc, h
            else:
                rows[-1].append(w)
        return [w for row in rows for w in sorted(row, key=lambda w: w[0])]

    def _page_order(self, index):
        """All the page's characters in reading order (_reading_order, worked once)."""
        words = self._words(index)
        if not words:
            return []
        return [words[i] for i in self._text_index(index).reading_order()]

    def text_selection(self, index, a, b):
        """('text'|'box', words) for a drag from a to b.

        Starting on (or right next to) text selects like a text cursor: from the word under
        the start to the word under the mouse, in reading order, staying within the column
        of the start and end text. Starting away from text selects words inside the box."""
        # (worked from the page's characters as plain numbers, looked up once per page:
        # making a pymupdf.Rect of every character on each mouse move took 50-100 ms)
        words = self._words(index)
        if not words:
            return ("box", [])
        ti = self._text_index(index)
        si = ti.near(a, self.NEAR)
        if si is None:
            box = pymupdf.Rect(a, b).normalize()
            return ("box", [words[i] for i in ti.in_box(box)])
        ei = ti.near(b)
        ws, we = words[si], words[ei]
        if ws[5] == we[5]:                      # same text block: its own order
            first = ti.span[ws[5]][0]
            i, j = si - first, ei - first
            return ("text", words[first + min(i, j):first + max(i, j) + 1])
        # different blocks: geometric flow limited to the columns those blocks occupy
        return ("text", [words[i] for i in ti.flow(si, ei)])

    def text_selection_span(self, i0, a, i1, b, box=False):
        """[(page, mode, words)] for a drag from point a on page i0 to point b on page i1.

        One page keeps the usual selection. Across pages, text the drag started on is taken
        in reading order from that character through the character under the pointer, including
        every page in between. A drag that starts away from text (or Ctrl+drag) takes the words
        on each page that the drag covers."""
        a, b = pymupdf.Point(a), pymupdf.Point(b)
        if i0 == i1 and not box:
            mode, words = self.text_selection(i0, a, b)
            return [(i0, mode, words)]
        if i0 == i1:
            rect = pymupdf.Rect(a, b).normalize()
            words = self._words(i0)
            if not words:
                return [(i0, "box", [])]
            return [(i0, "box", [words[i] for i in self._text_index(i0).in_box(rect)])]
        started_on_text = bool(self._words(i0)) and self._word_near(i0, a, self.NEAR) is not None
        if box or not started_on_text:
            return self._box_span(i0, a, i1, b)
        return self._flow_span(i0, a, i1, b)

    def _flow_span(self, i0, a, i1, b):
        """Reading-order text from the press to the pointer, across page breaks."""
        def anchor(index, pt):
            words = self._words(index)
            if not words:
                return None
            i = self._word_near(index, pt)
            return None if i is None else words[i]

        w0, w1 = anchor(i0, a), anchor(i1, b)
        if i0 <= i1:
            first, first_w, last, last_w = i0, w0, i1, w1
        else:
            first, first_w, last, last_w = i1, w1, i0, w0
        spans = []

        def chunk(index, word, through_end):
            order = self._page_order(index)
            if not order or word is None:
                return
            try:
                i = order.index(word)
            except ValueError:
                spans.append((index, "text", order))
                return
            part = order[i:] if through_end else order[:i + 1]
            if part:
                spans.append((index, "text", part))

        chunk(first, first_w, True)
        for p in range(first + 1, last):
            order = self._page_order(p)
            if order:
                spans.append((p, "text", order))
        if last != first:
            chunk(last, last_w, False)
        return spans

    def _box_span(self, i0, a, i1, b):
        """Words on each page the drag crosses, from the start point toward the end point."""
        lo, hi = (i0, i1) if i0 <= i1 else (i1, i0)
        spans = []
        for p in range(lo, hi + 1):
            words = self._words(p)
            if p == i0 and i1 > i0:
                picked = [w for w in words if w[3] >= a.y]
            elif p == i0 and i1 < i0:
                picked = [w for w in words if w[1] <= a.y]
            elif p == i1 and i0 < i1:
                picked = [w for w in words if w[1] <= b.y]
            elif p == i1 and i0 > i1:
                picked = [w for w in words if w[3] >= b.y]
            else:
                picked = list(words)
            if picked:
                spans.append((p, "box", self._reading_order(picked)))
        return spans

    def page_point_from(self, origin, pos):
        """(page index, PDF point) under a point in a page widget's coordinates.

        The point may be outside that page (the drag crossed the gap). Pages are stacked, so
        the page is found by height, and the point is clamped onto it."""
        if not self.pages:
            return origin.index, origin.to_pdf(pos)
        content = self.widget().mapFromGlobal(origin.mapToGlobal(pos))
        y = content.y()
        pages = self.pages
        if self.paged():
            near = self.spread(self._shown)         # (the others are hidden)
        else:
            lo, hi = 0, len(pages)
            while lo < hi:
                m = (lo + hi) // 2
                w = pages[m]
                if w.y() + w.height() >= y:
                    hi = m
                else:
                    lo = m + 1
            if lo >= len(pages):
                best = len(pages) - 1
            elif y >= pages[lo].y() or lo == 0:
                best = lo
            else:
                prev = pages[lo - 1]
                best = lo - 1 if y - (prev.y() + prev.height()) <= pages[lo].y() - y else lo
            # (two pages side by side: the page beside it may be the nearer one)
            near = range(max(0, best - 2), min(len(pages), best + 3)) if self.two_up() \
                else [best]
        if len(near) > 1:
            def dist(i):
                g = pages[i].geometry()
                return max(g.left() - content.x(), 0, content.x() - g.right()) + \
                    max(g.top() - y, 0, y - g.bottom())
            best = min(near, key=dist)
        else:
            best = near[0]
        w = pages[best]
        local = w.mapFromGlobal(origin.mapToGlobal(pos))
        clamped = QPointF(min(max(local.x(), 0), max(0, w.width() - 1)),
                          min(max(local.y(), 0), max(0, w.height() - 1)))
        return best, w.to_pdf(clamped)

    def autoscroll_toward(self, global_pos):
        """Scroll a little when a drag is held against the top or bottom of the window,
        so the selection can reach the next page."""
        p = self.viewport().mapFromGlobal(global_pos)
        margin = 28
        if p.y() < margin:
            dy = p.y() - margin
        elif p.y() > self.viewport().height() - margin:
            dy = p.y() - (self.viewport().height() - margin)
        else:
            return
        dy = max(-28, min(28, dy))
        bar = self.verticalScrollBar()
        bar.setValue(int(bar.value() + dy))

    def _set_text_drag(self, spans):
        old = {s[0] for s in (self._text_drag or [])}
        self._text_drag = [s for s in (spans or []) if s[2]] or None
        new = {s[0] for s in (self._text_drag or [])}
        for i in old | new:
            if 0 <= i < len(self.pages):
                self.pages[i].update()

    _line_rects_last = (None, 0, [])

    @classmethod
    def line_rects(cls, words):
        """A box around each line of the selected characters, in the order they come (the
        last answer is kept: each repaint of a selection asks again)."""
        last, n, boxes = cls._line_rects_last
        if last is not words or n != len(words):
            boxes = hit_index.line_boxes(words)
            cls._line_rects_last = (words, len(words), boxes)
        return [pymupdf.Rect(b) for b in boxes]

    @staticmethod
    def _words_text(units):
        """Selected text: characters on a line join directly; lines are separated by newlines."""
        out, last = [], None
        for w in units:
            key = (w[5], w[6])
            if last is not None and key != last:
                out.append("\n")
            elif last is not None and len(w[4]) > 1:      # whole words (older callers)
                out.append(" ")
            out.append(w[4])
            last = key
        return "\n".join(line.strip() for line in "".join(out).split("\n"))

    # ---- copy, cut, paste ------------------------------------------------------
    def set_text_selection(self, index, words):
        self.set_text_spans([(index, words)] if words else [])

    def set_text_spans(self, spans):
        old = {i for i, _words in (self.text_sel or [])}
        clean = [(i, list(words)) for i, words in spans if words]
        self.text_sel = clean or None
        for i in old | {i for i, _words in clean}:
            if 0 <= i < len(self.pages):
                self.pages[i].update()

    def clear_text_selection(self):
        if self.text_sel:
            self.set_text_spans([])

    def select_all_text(self):
        index = self.current_page()
        words = self._words(index)
        self.set_text_selection(index, words)
        return len(self.selected_text())

    def cad_like(self):
        """The CAD mouse mode, or one of its ways on (the plus cursor, window and crossing
        selection): no text cursor over text, and the Hand only moves the page."""
        return self.mouse_mode == "cad" or self.plus_cursor or self.cad_select

    def text_cursor_at(self, index, pt):
        """True where the text cursor shows: on (or right next to) text a drag would select,
        outside CAD mode. The owner, 18 Nov 2026: "When I'm selecting text (not in cad
        mouse), the cursor is a hand instead of the text cursor"; in CAD mode the plus or the
        arrow stays (12 Nov: no text cursor there unless typing or with a text tool)."""
        if self.cad_like() or not self._words(index):
            return False
        return self._word_near(index, pt, self.NEAR) is not None

    def word_at(self, index, pt):
        """The characters of the word under pt (unrotated page point), or []."""
        words = self._words(index)
        i = self._word_near(index, pt, self.NEAR) if words else None
        if i is None or not words[i][4].strip():
            return []
        key = (words[i][5], words[i][6])
        a = b = i
        while a > 0 and (words[a - 1][5], words[a - 1][6]) == key and words[a - 1][4].strip():
            a -= 1
        while b + 1 < len(words) and (words[b + 1][5], words[b + 1][6]) == key and \
                words[b + 1][4].strip():
            b += 1
        return words[a:b + 1]

    def line_at(self, index, pt):
        """The characters of the line of text under pt, or []."""
        words = self._words(index)
        i = self._word_near(index, pt, self.NEAR) if words else None
        if i is None:
            return []
        key = (words[i][5], words[i][6])
        return [w for w in words if (w[5], w[6]) == key]

    def selected_text(self):
        if not self.text_sel:
            return ""
        return "\n\n".join(self._words_text(words) for _i, words in self.text_sel)

    def copy(self, threads=False):
        """Copy the selected text, the selected markups, or one picture selected with Edit
        objects. Returns what was copied. threads: the markups' replies and statuses go
        along (Cut: pasted, they come back with them)."""
        from . import clip
        if not self.require_permission(pymupdf.PDF_PERM_COPY, tr("Copying")):
            return None
        if self.text_sel:
            QGuiApplication.clipboard().setText(self.selected_text())
            return "text"
        fields = self.selected_fields()
        if fields:
            # form fields: pasted as new fields of the same kinds and settings (the owner,
            # 2 Dec 2026: Copy took the page's content under them instead)
            clip.put("fields", self._fields_payload(fields), "")
            return "fields"
        items = self.selected_objects()
        texts = [it for it in items if it["kind"] == "text"]
        if self.tool in OBJECT_TOOLS and items and len(texts) == len(items) and \
                self.selection is None:
            # the page's own text, with its styles: pasted as page text (and as plain text
            # into other programs)
            from . import added_text
            payload = self._page_text_payload(self.obj_sel[0], texts)
            if payload is not None:
                clip.put("pagetext", payload, added_text.plain(payload["blocks"]))
                return "pagetext"
        if self.tool in OBJECT_TOOLS and items:
            # the page's own pictures and shapes (and text, and in CAD mode the markups
            # selected with them): pasted as page content, here or in another document;
            # other programs get a picture of them
            models = self._models_for_clipboard() \
                if self.selection is not None and self.selection[0] == self.obj_sel[0] else []
            payload = self._transfer_payload(self.obj_sel[0], items, models)
            if payload is not None:
                from . import added_text
                image = None
                if payload["objects"] is not None:
                    from . import object_clip
                    from PySide6.QtGui import QImage
                    png = object_clip.picture(payload["objects"],
                                              payload["objects"]["disp_box"])
                    image = QImage.fromData(png) if png else None
                words = added_text.plain(payload["text"]["blocks"]) if payload["text"] else ""
                clip.put("pagecontent", payload, words, image=image)
                return "pagecontent"
        models = self._models_for_clipboard(threads=threads)
        if models:
            text = "\n".join(m.get("text", "") for m in models if m.get("text"))
            # the page's turn goes along: pasted on a page turned otherwise, they're turned
            # to look the same on screen (see paste)
            rot = self.doc[self.selection[0]].rotation
            clip.put("markups", [dict(m, page_rotation=rot) for m in models], text)
            return "markups"
        return None

    def _models_for_clipboard(self, keep=False, threads=False):
        """The selected markups as models to write elsewhere (keep: as they are, their author
        and date too, for a move; else as new copies). threads: each with its replies and
        statuses as review.thread_of gives them, under "thread"."""
        if self.selection is None:
            return []
        page = self.doc[self.selection[0]]
        out, xs = [], []
        found = review.Threads(page) if threads else None
        for x, m in self.selected_models():
            if m["kind"] in ("field", "redact"):
                continue
            m = annotations.copy(m)
            if m["kind"] == "image" and m.get("img"):
                from . import capture
                img = m.pop("img")
                if capture.is_form(self.doc, img):
                    # vector capture: same file pastes the vector drawing, others a picture
                    m["form"] = (id(self.doc), img)
                    m["image_bytes"] = page.load_annot(x).get_pixmap(dpi=200).tobytes("png")
                else:
                    m["image_bytes"] = annotations.image_bytes(self.doc, img)[0]
            if m["kind"] == "attach":
                an = page.load_annot(x)
                m["file_bytes"] = an.get_file()
                m["filename"] = an.file_info.get("filename", "attachment")
            if not keep:
                m.pop("author", None)
                m.pop("created", None)
                m["locked"] = False
            if found is not None:
                thread = review.thread_of(self.doc, found, x)
                if thread:
                    m["thread"] = thread
            oc = markup_layers.layer_of(self.doc, x)
            if oc:
                m["layer"] = (id(self.doc), oc)     # (a copy in this document: the same layer)
            out.append(m)
            xs.append(x)
        # a group copied whole is a group again where it's put: each member names its
        # primary's place in the list (_regroup)
        t = found if found is not None else review.Threads(page)
        if t.groups:
            for i, x in enumerate(xs):
                top = t.group_primary(x)
                if top != x and top in xs:
                    out[i]["group_of"] = xs.index(top)
        return out

    def _regroup(self, made, models):
        """The copies made from models (in order) grouped as the originals were, and on their
        layers (copies in the same document)."""
        for i, m in enumerate(models):
            j = m.get("group_of")
            if j is not None and i < len(made) and 0 <= j < len(made):
                annotations.set_group_link(self.doc, made[i], made[j])
            layer = m.get("layer")
            if layer and layer[0] == id(self.doc) and i < len(made):
                markup_layers.put(self.doc, [made[i]], layer[1])

    def _on_markup_layer(self, xrefs, kind=None):
        """New markups go on the layer chosen for them (inside the edit that made them);
        Count markers on the one picked in the Count's Properties, if one was."""
        layer = self.markup_layer
        if kind == "m_count" and self.count_layer is not None:
            layer = self.count_layer or None
        if layer and layer in (self.doc.get_ocgs() or {}):
            markup_layers.put(self.doc, xrefs, layer)

    def set_markup_layer(self, layer):
        self.markup_layer = layer or None

    def selection_layer(self):
        """The layer the selected markups are on (None: none, or not all on one)."""
        if self.selection is None:
            return None
        found = {markup_layers.layer_of(self.doc, x) for x in self.selected_xrefs()}
        return found.pop() if len(found) == 1 else None

    def move_selection_to_layer(self, layer):
        """Put the selected markups (their groups too) on layer, or on none. One undo step."""
        if self.selection is None or self.read_only:
            return False
        index, xrefs = self.selection[0], self.selected_xrefs()
        self.modify(lambda: markup_layers.put(self.doc, xrefs, layer), [index],
                    permission=pymupdf.PDF_PERM_ANNOTATE)
        self._set_selection(index, xrefs)
        self.layersChanged.emit()
        return True

    def new_markup_layer(self, name):
        """A new layer (one undo step); returns its xref."""
        made = {}

        def do():
            made["x"] = markup_layers.new_layer(self.doc, name)
        self.modify(do, None)
        if "x" in made:
            self._redraw_all()
            self.layersChanged.emit()
        return made.get("x")

    def duplicate_selected(self, offset=12):
        """Copies of the selected markups, offset down-right on screen; the copies are selected."""
        models = self._models_for_clipboard()
        if not models:
            return 0
        models = self._next_counts(models)
        index = self.selection[0]
        page = self.doc[index]
        m_ = page.derotation_matrix
        d = pymupdf.Point(offset, offset) * m_ - pymupdf.Point(0, 0) * m_
        made = []

        def do():
            pg = self.doc[index]
            for m in models:
                made.append(annotations.write(pg, annotations.moved(m, d)).xref)
            self._regroup(made, models)
        self.modify(do, [index], permission=pymupdf.PDF_PERM_ANNOTATE)
        if made:
            self._set_selection(index, made)
        return len(made)

    # ---- the page's own text: copy, paste, duplicate (Edit objects) ---------------------
    def _page_text_payload(self, index, texts):
        """Edit objects text items of page index as the clipboard keeps them: {"blocks":
        [{text, keys (a Style per character), width, step, and where it is as the page is
        shown: disp_origin, disp_box, disp_angle}], "fonts": the fonts they're drawn in}, or
        None when there are no words."""
        from . import added_text
        page = self.doc[index]
        rm = page.rotation_matrix
        blocks = []
        for it in sorted(texts, key=lambda it: (it["rect"].y0, it["rect"].x0)):
            if it.get("added") is not None:
                b = added_text.snapshot(page, it["added"])
            elif it["lines"]:
                b = added_text.snapshot_lines(page, [ln for _r, ln in it["lines"]])
            else:
                continue
            if not b["text"].strip():
                continue
            b["disp_origin"] = pymupdf.Point(b["origin"]) * rm
            b["disp_box"] = pymupdf.Rect(b["box"]) * rm
            b["disp_angle"] = (b["rotate"] - page.rotation) % 360
            blocks.append(b)
        if not blocks:
            return None
        keys = [k for b in blocks for k in b["keys"]]
        return {"blocks": blocks, "fonts": added_text.font_buffers(page, keys)}

    def _write_page_text(self, page, payload, delta):
        """Write the blocks of payload (_page_text_payload) on page as page text, each a
        marked block (added_text), moved by delta (a Point, as the pages are shown) from
        where they were. Returns (their origins, the fonts written in a standard font
        instead)."""
        from . import added_text
        origins, missing = [], set()
        for b in payload["blocks"]:
            origin = (pymupdf.Point(b["disp_origin"]) + delta) * page.derotation_matrix
            rotate = (b["disp_angle"] + page.rotation) % 360
            fonts, text, keys, miss = added_text.prepare(page, b["text"], b["keys"],
                                                         payload.get("fonts"))
            missing |= miss
            added_text.write(page, origin, rotate, text, keys, b["step"], b["width"],
                             fonts=fonts)
            origins.append(origin)
        return origins, missing

    def _select_written_text(self, index, origins, also=()):
        """Select with Edit objects the marked blocks written from origins (and also: other
        items)."""
        found = [it for it in self.text_objects(index) if it.get("added") is not None and
                 any(abs(it["added"].origin.x - o.x) < 0.05 and
                     abs(it["added"].origin.y - o.y) < 0.05 for o in origins)]
        self.obj_sel = None
        self.select_objects(index, list(also) + found)
        return found

    def _pasted_text_message(self, missing):
        if missing:
            self.statusMessage.emit(tr("{fonts} isn't in this document or installed here: "
                                       "used a standard font for it.").format(
                                           fonts=", ".join(sorted(missing))))
            return True
        return False

    def paste_page_text(self, index, pt, payload):
        """Paste page text copied with Edit objects (_page_text_payload) on page index, its
        top left corner at pt (unrotated page point): real page text, each block one added
        block (Edit text edits it whole). Returns True when it was pasted."""
        page = self.doc[index]
        corner = None
        for b in payload["blocks"]:
            r = pymupdf.Rect(b["disp_box"])
            corner = r if corner is None else corner | r
        delta = pymupdf.Point(pt) * page.rotation_matrix - corner.tl
        del page
        made = {}

        def do():
            made["origins"], made["missing"] = self._write_page_text(self.doc[index], payload,
                                                                     delta)
        if not self.modify(do, [index]) or "origins" not in made:
            return False
        self._fonts_added = True
        if self.tool in OBJECT_TOOLS:
            self._select_written_text(index, made["origins"])
        if not self._pasted_text_message(made["missing"]):
            self.statusMessage.emit(tr("Text pasted into the page (Ctrl+Z undoes it). Edit "
                                       "text changes it."))
        return True

    # ---- the page's own content (pictures, shapes, text) to another page or document ----
    def _objects_payload(self, index, items):
        """Edit objects pictures, shapes and groups of page index as the clipboard keeps them
        (object_clip.take, with "disp_box": where they are as the page is shown), or None."""
        from . import object_clip
        page = self.doc[index]
        ns = [it["n"] for it in items if it["kind"] != "text"]
        if not ns:
            return None
        got = object_clip.take(self.doc, page, ns, self.content_objects(index),
                               uid=self._clip_id())
        if got is None:
            return None
        box = None
        for it in items:
            if it["kind"] != "text":
                r = pymupdf.Rect(it["rect"]) * page.rotation_matrix
                box = r if box is None else box | r
        got["disp_box"] = box
        return got

    def _transfer_payload(self, index, items=(), models=()):
        """What Copy, Cut and CAD mode's Move and Copy take to another page or document: {"text":
        _page_text_payload, "objects": _objects_payload, "markups": ([models], their box as the
        page is shown, the page's turn) or None}, or None when there's nothing."""
        texts = [it for it in items if it["kind"] == "text"]
        shapes = [it for it in items if it["kind"] != "text"]
        out = {"text": self._page_text_payload(index, texts) if texts else None,
               "objects": self._objects_payload(index, shapes) if shapes else None,
               "markups": None}
        if models:
            page = self.doc[index]
            box = None
            for m in models:
                r = annotations.bounds(m) * page.rotation_matrix
                box = r if box is None else box | r
            out["markups"] = (list(models), box, page.rotation)
        if out["text"] is None and out["objects"] is None and out["markups"] is None:
            return None
        return out

    @staticmethod
    def _payload_box(payload):
        """The box around everything in a _transfer_payload, as its page was shown."""
        box = None
        boxes = [b["disp_box"] for b in (payload["text"] or {}).get("blocks", [])]
        if payload["objects"] is not None:
            boxes.append(payload["objects"]["disp_box"])
        if payload["markups"] is not None:
            boxes.append(payload["markups"][1])
        for r in boxes:
            r = pymupdf.Rect(r)
            box = r if box is None else box | r
        return box

    def _place_payload(self, index, payload, delta):
        """Inside modify: write payload (_transfer_payload) on page index, moved by delta (a
        Point, as the pages are shown) from where it was on its own page. Returns {"start":
        where the objects begin in the page's content, "origins": the text blocks', "missing":
        fonts written in a standard font instead, "xrefs": the markups'}."""
        from . import object_clip, pdfcoords
        pg = self.doc[index]
        made = {"origins": [], "missing": set(), "xrefs": []}
        objs = payload["objects"]
        if objs is not None:
            mat = objs["to_shown"] * pymupdf.Matrix(1, 0, 0, 1, delta.x, delta.y) * \
                pg.derotation_matrix * pdfcoords.to_pdf(pg)
            made["start"] = object_clip.put(self.doc, pg, objs, mat, uid=self._clip_id())
        if payload["text"] is not None:
            made["origins"], made["missing"] = self._write_page_text(pg, payload["text"], delta)
            self._fonts_added = True
        if payload["markups"] is not None:
            models, box, rot = payload["markups"]
            turn = (rot - pg.rotation) % 360
            models = [{k: v for k, v in m.items() if k != "page_rotation"} for m in models]
            if turn:
                models = [annotations.page_turned(m, turn) for m in models]
            now = None
            for m in models:
                r = annotations.bounds(m) * pg.rotation_matrix
                now = r if now is None else now | r
            want = pymupdf.Point(box.tl) + delta
            dm = pg.derotation_matrix
            d = (want - now.tl) * dm - pymupdf.Point(0, 0) * dm
            placed = self._next_counts(models)
            start = len(made["xrefs"])
            for m in placed:
                m = annotations.moved(m, d)
                form = m.pop("form", None)
                if form and form[0] == id(self.doc):
                    m["img"] = form[1]
                made["xrefs"].append(annotations.write(pg, m).xref)
            self._regroup(made["xrefs"][start:], placed)
        return made

    def _select_placed(self, index, made):
        """Select what _place_payload wrote: the page's objects with Edit objects (the
        markups too, in CAD mode)."""
        again = []
        if "start" in made:
            objs = self.content_objects(index)
            again = [it for it in (objs.items if objs else [])
                     if it.get("obj", {}).get("start", -1) >= made["start"]]
        if self.tool in OBJECT_TOOLS:
            self._select_written_text(index, made["origins"], again)
        if made["xrefs"]:
            self._set_selection(index, made["xrefs"])

    def transfer_selection(self, dest, delta, copy=False, label=None):
        """Move (or copy) what's selected, the page's own objects (Edit objects) and in CAD
        mode the markups with them, onto page dest, delta (a Point, as the pages are shown)
        from where it is on its own page: CAD mode's Move and Copy, and a selection dragged
        onto another page. One undo step for both pages. Returns True when it was done."""
        from . import page_objects
        src = self.obj_sel[0] if self.obj_sel else (self.selection[0] if self.selection
                                                     else None)
        if src is None or dest == src:
            return False
        if self.selection is not None and self.selection[0] != src:
            return False
        items = list(self.obj_sel[1]) if self.obj_sel else []
        models, xrefs = [], []
        if self.selection is not None:
            page = self.doc[src]
            found = annotations.load_annots(page, self.selected_xrefs())
            locked = {x for x, a in found.items() if (a.flags or 0) & pymupdf.PDF_ANNOT_IS_LOCKED}
            found.clear()
            del page
            kept = self._models_for_clipboard(keep=not copy)
            pairs = [(x, m) for x, m in self.selected_models()
                     if m["kind"] not in ("field", "redact")]
            for (x, _m), m in zip(pairs, kept):
                if copy or x not in locked:
                    models.append(m)
                    xrefs.append(x)
        payload = self._transfer_payload(src, items, models)
        if payload is None:
            return False
        texts = [it for it in items if it["kind"] == "text"]
        ns = [it["n"] for it in items if it["kind"] != "text"]
        objs = self._obj_cache.get(src)
        made = {}

        def do():
            if not copy and texts:
                # (refused before anything changes)
                text_edit.refuse_with_marks(self.doc[src], deleting=True)
            made.update(self._place_payload(dest, payload, delta))
            if copy:
                return
            pg = self.doc[src]
            if ns:
                page_objects.delete(pg, ns, objs)
            if texts:
                text_edit.delete_lines(pg, [ln for it in texts for _r, ln in it["lines"]])
            if xrefs:
                from . import pdf_speed
                # (their replies and statuses go with them: review.py)
                went = review.move_threads(pg, self.doc[dest],
                                           dict(zip(xrefs, made["xrefs"])))
                pdf_speed.delete_many(pg, [x for x in xrefs if x in went], keep_replies=True)
                pdf_speed.delete_many(pg, [x for x in xrefs if x not in went])
        pages = [dest] if copy else [src, dest]
        keep = (self.obj_sel, self.selection, list(self.extra))
        if not copy:
            self.obj_sel = None
            self.clear_selection()
        if not self.modify(do, pages) or not made:
            return False
        if copy:
            self.obj_sel = keep[0]
        else:
            self.obj_sel = None
            self._select_placed(dest, made)
        for i in pages:
            self.pages[i].update()
        self.selectionChanged.emit()
        if not self._pasted_text_message(made.get("missing")):
            self.statusMessage.emit(tr("{what} to page {n} (Ctrl+Z undoes it)").format(
                what=label or (tr("Copied") if copy else tr("Moved")), n=dest + 1))
        return True

    def paste_page_content(self, index, pt, payload):
        """Paste the page content copied with Edit objects (_transfer_payload) on page index,
        its top left corner at pt (unrotated page point): pictures and shapes as the page's own
        content again, text as added blocks, CAD mode's markups as markups. Returns True when
        it was pasted."""
        page = self.doc[index]
        delta = pymupdf.Point(pt) * page.rotation_matrix - self._payload_box(payload).tl
        del page
        made = {}

        def do():
            made.update(self._place_payload(index, payload, delta))
        if not self.modify(do, [index]) or not made:
            return False
        self._select_placed(index, made)
        if not self._pasted_text_message(made.get("missing")):
            self.statusMessage.emit(tr("Pasted into the page (Ctrl+Z undoes it)"))
        return True

    def duplicate_objects(self, offset=12):
        """Edit objects, Duplicate: copies of the selected text, pictures and shapes, offset
        down-right on screen, selected. Text is copied with its styles as page text (an added
        block); pictures and shapes are drawn again right after themselves. Returns how
        many."""
        from . import page_objects
        if self.obj_sel is None:
            return 0
        if not self.require_permission(pymupdf.PDF_PERM_COPY, tr("Duplicating")):
            return 0
        index, items = self.obj_sel
        texts = [it for it in items if it["kind"] == "text"]
        shapes = [it for it in items if it["kind"] != "text"]
        payload = self._page_text_payload(index, texts) if texts else None
        page = self.doc[index]
        m_ = page.derotation_matrix
        d = pymupdf.Point(offset, offset) * m_ - pymupdf.Point(0, 0) * m_
        del page
        ns = [it["n"] for it in shapes]
        want = [pymupdf.Rect(it["rect"]) + (d.x, d.y, d.x, d.y) for it in shapes]
        objs = self._obj_cache.get(index)
        made = {}

        def do():
            pg = self.doc[index]
            if ns:
                page_objects.copies(pg, ns, [pymupdf.Matrix(1, 0, 0, 1, d.x, d.y)], objs)
            if payload is not None:
                made["origins"], made["missing"] = self._write_page_text(
                    pg, payload, pymupdf.Point(offset, offset))
        if not ns and payload is None:
            return 0
        if not self.modify(do, [index]):
            return 0
        self._obj_cache.pop(index, None)
        if payload is not None:
            self._fonts_added = True
        again = []
        if ns:
            objs = self.content_objects(index)
            again = [it for it in (objs.items if objs else [])
                     if any(abs(it["rect"].x0 - r.x0) < 0.05 and abs(it["rect"].y0 - r.y0) < 0.05
                            and abs(it["rect"].x1 - r.x1) < 0.05 and
                            abs(it["rect"].y1 - r.y1) < 0.05 for r in want)]
        got = self._select_written_text(index, made.get("origins") or [], again)
        self.selectionChanged.emit()
        if not self._pasted_text_message(made.get("missing")):
            self.statusMessage.emit(tr("Duplicated (Ctrl+Z undoes it)"))
        return len(again) + len(got)

    def _line_dirs(self, index):
        """{(block, line): writing direction} for the units _words gives."""
        flags = pymupdf.TEXTFLAGS_RAWDICT & ~pymupdf.TEXT_PRESERVE_IMAGES
        d = self.doc[index].get_text("dict", flags=flags)
        return {(bi, li): line["dir"] for bi, blk in enumerate(d["blocks"])
                if blk.get("type") == 0 for li, line in enumerate(blk["lines"])}

    @staticmethod
    def _cut_band(word, direction):
        """Where cutting this letter takes it out: a thin band through its middle, along
        the line (as text_edit.removal_bands), a little inside its sides so its neighbors
        stay. A letter's box spans the font's full height, so in tightly set text it
        overlaps the lines above and below: a taller box would take their letters too."""
        r = pymupdf.Rect(word[:4])
        dx, dy = direction
        if abs(dx) >= abs(dy):
            mid, half, pad = (r.y0 + r.y1) / 2, max(0.5, r.height * 0.1), r.width * 0.08
            return pymupdf.Rect(r.x0 + pad, mid - half, r.x1 - pad, mid + half)
        mid, half, pad = (r.x0 + r.x1) / 2, max(0.5, r.width * 0.1), r.height * 0.08
        return pymupdf.Rect(mid - half, r.y0 + pad, mid + half, r.y1 - pad)

    def cut(self):
        """Cut the selected text (removed from the page) or the selected markups. Returns
        what was cut ("blocked": refused, and the user was told why)."""
        if self.text_sel:
            # taking the text out applies every redaction mark on its page: refuse, as
            # Edit text does, rather than apply marks the user hasn't applied yet
            for index, _words in self.text_sel:
                page = self.doc[index]
                if any(a.type[0] == pymupdf.PDF_ANNOT_REDACT for a in page.annots()):
                    QMessageBox.warning(self, tr("Cut"), tr(
                        "This page has pending redactions; cutting text would apply them. "
                        "Remove them first."))
                    return "blocked"
        # (a markup cut and pasted keeps its replies and statuses: they were lost)
        what = self.copy(threads=True)
        if what == "fields":
            # (only the fields: what else is selected stays, as Copy took only them)
            rev = self.revision
            for index, xref in self.selected_fields():
                self.then_in_same_step(rev, lambda i=index, x=xref: self.delete_field(i, x))
            if self.revision != rev:
                self.cad_fields = ()
                self.clear_selection()
            return what if self.revision != rev else "blocked"
        if what == "pagecontent":
            rev = self.revision
            self.delete_everything_selected()
            return what if self.revision != rev else "blocked"
        if what == "pagetext":
            # (the text copied, not the pictures or shapes selected with it)
            index, items = self.obj_sel
            self.obj_sel = (index, [it for it in items if it["kind"] == "text"])
            rev = self.revision
            self.delete_objects()
            return what if self.revision != rev else "blocked"
        if what == "text":
            spans = list(self.text_sel)

            def do():
                for index, words in spans:
                    pg = self.doc[index]
                    dirs = self._line_dirs(index)
                    for w in words:
                        pg.add_redact_annot(self._cut_band(w, dirs.get((w[5], w[6]), (1, 0))),
                                            fill=False)
                    pg.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_NONE,
                                        graphics=pymupdf.PDF_REDACT_LINE_ART_NONE,
                                        text=pymupdf.PDF_REDACT_TEXT_REMOVE)
                    from . import added_text
                    added_text.prune(pg)
            self.clear_text_selection()
            self.modify(do, [i for i, _words in spans])
        elif what == "markups":
            self.delete_selected()
        return what

    def paste_target(self):
        """(page index, PDF point) under the mouse, else the middle of the visible page."""
        for i, pw in enumerate(self.pages):
            local = pw.mapFromGlobal(QCursor.pos())
            if pw.isVisible() and pw.rect().contains(local):
                return i, pw.to_pdf(local)
        i = self.current_page()
        pw = self.pages[i]
        vis = pw.visibleRegion().boundingRect()
        c = vis.center() if not vis.isEmpty() else pw.rect().center()
        return i, pw.to_pdf(c)

    def _paste_capture_beside(self, index, rect, payload):
        """A capture pasted reaching past the page's edge, into the gray (to put sheets back
        together beside a page): page content shows only on the page, so it goes in as an
        image markup of the same drawing, selected to be moved."""
        from . import capture
        model = {"kind": "image", "props": self.tool_props("image"), "rect": rect,
                 "image_bytes": _capture_png(payload), "text": tr("Captured area")}
        made = {}

        def do():
            if payload.get("pdf"):
                model["img"] = capture.make_form(self.doc, _capture_for(payload),
                                                 payload["box"])
            made["xref"] = annotations.write(self.doc[index], model).xref
            self._on_markup_layer([made["xref"]])
        self.modify(do, [index])
        if "xref" in made:
            self.select_xref(index, made["xref"])
            self.statusMessage.emit(tr("Pasted as a markup: it reaches past the page's edge, "
                                       "where the page itself can't show it. Pasted on the "
                                       "page, it goes into the page."))
        return "capture"

    def paste(self):
        """Paste markups copied in this app, else a picture, else text (as a text box)."""
        from . import clip
        kind, payload = clip.get()
        if kind == "pages":
            return self.paste_pages(payload, self.current_page() + 1)
        index, pt = self.paste_target()
        page = self.doc[index]
        if kind == "capture":
            from . import capture
            disp = pymupdf.Point(pt) * page.rotation_matrix
            box = pymupdf.Rect(disp.x, disp.y, disp.x + payload["w"], disp.y + payload["h"])
            rect = box * page.derotation_matrix
            inside = page.rect.contains(box)
            del page
            if not inside:
                return self._paste_capture_beside(index, rect, payload)

            def do():
                # into the page itself, not a markup: Edit objects moves, resizes or deletes
                # it, and Erase content erases in it, as in the rest of the page
                pg = self.doc[index]
                if payload.get("pdf"):
                    # as it was: lines, text and pictures (sharp at any zoom and in print)
                    form = capture.place(pg, _capture_for(payload), payload["box"],
                                         rect, payload.get("opaque", False))
                    if payload.get("doc") == id(self.doc):
                        capture.share(self.doc, form, payload.get("known"))
                else:
                    pg.insert_image(rect, stream=_capture_png(payload), keep_proportion=False,
                                    rotate=pg.rotation, overlay=True)
            if self.modify(do, [index]):
                self.statusMessage.emit(tr("Pasted into the page. Edit objects (Shift+O) moves, "
                                           "resizes or deletes it; Ctrl+Z undoes it."))
            return "capture"
        if kind == "fields":
            del page
            return "fields" if self.paste_fields(index, pt, payload) else None
        if kind == "pagetext":
            del page
            return "pagetext" if self.paste_page_text(index, pt, payload) else None
        if kind == "pagecontent":
            del page
            return "pagecontent" if self.paste_page_content(index, pt, payload) else None
        if kind == "markups":
            turn = (payload[0].get("page_rotation", page.rotation) - page.rotation) % 360 \
                if payload else 0
            payload = [{k: v for k, v in m.items() if k != "page_rotation"} for m in payload]
            if turn:
                # copied from a page turned otherwise: turn them to look the same on screen
                # here (a text box keeps reading upright; its box turns with it)
                payload = [annotations.page_turned(m, turn) for m in payload]
            box = None
            for m in payload:
                box = annotations.bounds(m) if box is None else box | annotations.bounds(m)
            corner = pymupdf.Point(box.x0, box.y0) * page.rotation_matrix
            target = pymupdf.Point(pt) * page.rotation_matrix
            m_ = page.derotation_matrix
            d = (target - corner) * m_ - pymupdf.Point(0, 0) * m_
            made = []
            payload = self._next_counts(payload)

            def do():
                pg = self.doc[index]
                threads = []
                for m in payload:
                    m = annotations.moved(m, d)
                    form = m.pop("form", None)
                    thread = m.pop("thread", None)
                    if form and form[0] == id(self.doc):
                        m["img"] = form[1]          # vector capture copied in the same file
                    made.append(annotations.write(pg, m).xref)
                    if thread:
                        threads.append((made[-1], thread))
                for x, thread in threads:
                    review.put_thread(pg, x, thread)
                self._regroup(made, payload)
            self.modify(do, [index])
            if made:
                self._set_selection(index, made)
            return "markups"
        cb = QGuiApplication.clipboard()
        md = cb.mimeData()
        if md is not None and md.hasImage():
            from PySide6.QtGui import QImage
            img = QImage(cb.image())
            if not img.isNull():
                png = signatures.qimage_to_png(img)
                disp = pymupdf.Point(pt) * page.rotation_matrix
                w, h = img.width() * 72 / 150, img.height() * 72 / 150
                k = min(1.0, page.rect.width * 0.8 / w, page.rect.height * 0.8 / h)
                box = pymupdf.Rect(disp.x, disp.y, disp.x + w * k, disp.y + h * k)
                self._create(index, {"kind": "image", "props": self.tool_props("image"),
                                     "rect": box * page.derotation_matrix, "image_bytes": png,
                                     "text": tr("Pasted image")}, select=True)
                return "image"
        text = cb.text()
        if text.strip() and self.tool in OBJECT_TOOLS:
            # Edit objects (and Edit text) work on the page itself: text from another program goes into
            # the page, in Add text's font, size and color
            del page
            return "pagetext" if self.paste_page_text(index, pt, self._plain_payload(text)) \
                else None
        if text.strip():
            props = self.tool_props("textbox")
            size = float(props.get("fontsize", 11))
            lines = text.splitlines() or [text]
            width = max(pymupdf.get_text_length(t, fontname="helv", fontsize=size) for t in lines)
            disp = pymupdf.Point(pt) * page.rotation_matrix
            box = pymupdf.Rect(disp.x, disp.y, disp.x + min(max(width + 12, 60), 460),
                               disp.y + size * 1.35 * len(lines) + 10)
            self._create(index, {"kind": "textbox", "rect": box * page.derotation_matrix,
                                 "text": text, "props": props}, select=True)
            return "text"
        return None

    @staticmethod
    def _plain_payload(text):
        """Plain text (another program's) as _page_text_payload gives page text: one block in
        Add text's font, size and color, its line breaks kept."""
        from . import text_styles
        props = annotations.tool_props("addtext")
        size = float(props.get("fontsize") or 12)
        st = text_styles.add_style(props.get("font") or "", props.get("bold"),
                                   props.get("italic"), size,
                                   annotations.to_rgb(props.get("text_color")) or (0, 0, 0))
        text = "\n".join(text.replace("\r\n", "\n").replace("\r", "\n").split("\n"))
        lines = text.split("\n")
        width = max(pymupdf.get_text_length(t, fontname="helv", fontsize=size) for t in lines)
        box = pymupdf.Rect(0, 0, width, size * (1.2 * len(lines) - 0.2))
        return {"blocks": [{"text": text, "keys": [st] * len(text), "width": None,
                            "step": 1.2 * size, "disp_origin": pymupdf.Point(0, 0.85 * size),
                            "disp_box": box, "disp_angle": 0}], "fonts": {}}

    # ---- pages: copy, paste, duplicate ---------------------------------------------
    def pages_bytes(self, indices):
        """These pages as a PDF for the clipboard. Their links come along as they are; one
        to a page not copied is kept for a paste into this same document (see paste_pages
        and links.copy_page_links)."""
        from . import links, measure
        if not self.allowed(pymupdf.PDF_PERM_COPY):
            raise PermissionError(tr("Copying pages is not allowed."))
        out = pymupdf.open()
        pages = sorted(set(indices))
        for i in pages:
            out.insert_pdf(self.doc, from_page=i, to_page=i, links=False)
        measure.copy_scales(self.doc, out, zip(pages, range(len(pages))))
        links.copy_page_links(self.doc, list(zip(pages, range(len(pages)))), out,
                              park=self._clip_id())
        data = out.tobytes(garbage=3, deflate=True)
        out.close()
        return data

    def _clip_id(self):
        """Tells this document's pages on the clipboard from another one's."""
        if getattr(self, "_clip_uid", None) is None:
            import uuid
            self._clip_uid = uuid.uuid4().hex
        return self._clip_uid

    def paste_pages(self, data, at, copies_of=None):
        """Insert the PDF pages in data before page index at (== count: at the end).
        copies_of: the indices of the pages here they copy (Duplicate pages), whose tags a
        tagged document's copies get copies of (tag_upkeep). Their Count markers that would
        repeat a number of their group here take the group's next numbers (the owner, 3 Dec
        2026: duplicating a page "should give new markers"), and their numbered dots that
        would repeat one the next dot numbers ("make Dots renumber on duplicated pages too")."""
        from . import counts, dots, links, measure
        at = max(0, min(at, self.doc.page_count))
        n = {}

        def do():
            with pymupdf.open(stream=data, filetype="pdf") as other:
                n["n"] = other.page_count
                mine = {self.doc.page_xref(i) for i in range(self.doc.page_count)}
                # (this document's markers and dots read only when the pages bring some)
                found = counts.markers(self.doc) if counts.markers(other) else None
                found_dots = dots.numbered(self.doc) if dots.last_number(other) else None
                self.doc.insert_pdf(other, start_at=at, links=False)
                new_pages = range(at, at + other.page_count)
                plan = {}
                if found is not None:
                    plan = counts.numbered_on(found, counts.markers(self.doc, pages=new_pages))
                if found_dots is not None:
                    renumber = dots.numbered_on(found_dots, dots.numbered(self.doc, new_pages))
                    for (i, x), n_ in renumber.items():
                        page = self.doc[i]
                        m = annotations.read(page.load_annot(x))
                        del page
                        m["props"]["n"] = n_
                        plan.setdefault(i, []).append((x, m))
                for i, changes in plan.items():
                    page = self.doc[i]
                    annotations.replace_many(page, changes)
                    del page
                measure.copy_scales(other, self.doc,
                                    [(k, at + k) for k in range(other.page_count)])
                # links to pages that weren't copied work again when pasted back into the
                # document they were copied from (Duplicate pages)
                links.copy_page_links(
                    other, [(k, at + k) for k in range(other.page_count)], self.doc,
                    outside=lambda src, xref: xref if src == self._clip_id() and xref in mine
                    else None)
                if copies_of:
                    # (a copy shares its original's StructParents for now: the tags kept in
                    # step after the edit give it copies of the original's own)
                    for k, src in enumerate(copies_of[:n["n"]]):
                        key = self.doc.xref_get_key(self.doc.page_xref(src), "StructParents")
                        if key[0] == "int":
                            self.doc.xref_set_key(self.doc.page_xref(at + k), "StructParents",
                                                  key[1])
        self.modify(do, structural=True, changed=[])     # (the new pages are new to the list)
        self.goto_page(at)
        return "pages"

    def delete_pages(self, indices):
        indices = sorted(set(indices), reverse=True)
        if len(indices) >= self.doc.page_count:
            QMessageBox.information(self, tr("Delete pages"), tr("A PDF must keep at least one page."))
            return False

        def do():
            toc = self.doc.get_toc(False)
            fields = self._drop_page_fields(indices)
            # all at once: each delete_page walks every link and bookmark of the document
            # (0.2 to 0.4 s per page on a 2,000-sheet set), delete_pages does it once
            self.doc.delete_pages(indices)
            self._retarget_bookmarks(toc, set(indices), len(indices) + self.doc.page_count)
            self._forget_removed_fields(fields)
        return bool(self.modify(do, structural=True, changed=[]))   # (False when refused)

    def _retarget_bookmarks(self, toc, gone, old_count):
        """After pages were deleted: a bookmark to one of them (toc: the bookmarks from
        before) goes to the page that now follows it, or the last page, instead of nowhere."""
        for idx, (_lvl, _title, _page, dest) in enumerate(toc):
            if dest.get("kind") != pymupdf.LINK_GOTO or dest.get("page") not in gone:
                continue
            after = next((p for p in range(dest["page"] + 1, old_count) if p not in gone), None)
            new = self.doc.page_count - 1 if after is None else \
                after - sum(1 for g in gone if g < after)
            # (its own object written: set_toc_item reads the whole outline for each)
            from .bookmarks_auto import set_toc_dest
            set_toc_dest(self.doc, idx, dict(dest, page=new, to=pymupdf.Point(0, 0)))
            if not dest.get("color") and dest.get("xref"):
                self.doc.xref_set_key(dest["xref"], "C", "null")   # not grayed out

    def duplicate_pages(self, indices):
        """Copies of these pages right after the last of them."""
        if not self.require_permission(pymupdf.PDF_PERM_COPY, tr("Duplicating pages")):
            return
        data = self.pages_bytes(indices)
        return self.paste_pages(data, max(indices) + 1, copies_of=sorted(indices))

    # ---- tool styles --------------------------------------------------------
    def tool_props(self, tool):
        from . import drawing
        if self.drawing_tool is not None and drawing.base_tool(self.drawing_tool) == tool:
            props = annotations.tool_props(self.drawing_tool)
            if tool == "cloud":
                props["cloud"] = True
            return props
        return annotations.tool_props(tool) if tool in annotations.DEFAULTS else {}

    def tool_color(self, tool):
        if tool == "redact":
            return QColor(0, 0, 0)
        if tool == "erasecontent":
            return QColor(220, 0, 0)
        if tool == "capture":
            return QColor(0, 120, 215)
        return QColor(self.tool_props(tool).get("stroke") or "#0078d7")

    # ---- creating annotations -------------------------------------------------
    def _create(self, index, model, select=None):
        """Write a markup placed with a tool, in one undo step. It's selected (select None:
        except in CAD mode): Properties then shows and changes it, while the tool stays
        picked for the next one (the owner, 10 Nov: Properties changed the tool's style for
        the next markup, not the one just drawn, and seemed to do nothing). In CAD mode, as
        in AutoCAD, what's drawn isn't selected: a selection there shows grips, and the next
        line starting on its end would take a grip instead."""
        from . import drawing
        if self.drawing_tool is not None and drawing.makes(self.drawing_tool, model):
            return self._draw_into_page(index, model)
        if select is None:
            select = self.mouse_mode != "cad"
        made = {}

        def do():
            page = self.doc[index]
            # a text box or callout as tall as its text (issue #90)
            made["xref"] = annotations.write(page, annotations.fitted(page, model)).xref
            self._on_markup_layer([made["xref"]], model.get("kind"))
        self.modify(do, [index], permission=pymupdf.PDF_PERM_ANNOTATE)
        if "xref" in made and not DocumentView.reuse_tools:
            # Reuse off: the tool is put down, as Bluebeam does (first: a new tool clears the
            # selection, and what was drawn is selected below)
            self.toolUsed.emit()
        if select and "xref" in made:
            self.select_xref(index, made["xref"])
        if "xref" in made and model.get("kind") in annotations.MEASURES:
            self.note_unscaled(index, model["kind"])
        return made.get("xref")

    # ---- the Drawing tab: shapes written into the page itself (drawing.py) --------------
    def _draw_into_page(self, index, model):
        """Draw model (made by a Drawing tool as its markup tool makes a markup) into the
        page, on the drawing layer, in one undo step. Nothing is selected: Properties keeps
        showing the tool's style for the next one. Returns True when drawn."""
        from . import drawing
        if not drawing.draws(model):
            self.statusMessage.emit(tr("Nothing to draw: give the tool a line color or a fill "
                                       "in Properties"))
            return None
        had = drawing.layer_xref(self.doc) is not None
        made = {}

        def do():
            made["ok"] = drawing.draw(self.doc[index], model)
        if not self.modify(do, [index]) or not made.get("ok"):
            return None
        if not had:
            self._redraw_all()          # (a new layer: the Layers panel lists it)
        else:
            self._show_drawing_layer()
        if not DocumentView.reuse_tools:
            self.toolUsed.emit()
        self.statusMessage.emit(tr("Drawn into the page, on the layer {layer} (Ctrl+Z undoes "
                                   "it)").format(layer=drawing.LAYER))
        return True

    def _show_drawing_layer(self):
        """The drawing layer shown again when it's hidden, so what was just drawn on it shows
        (a viewing choice, as the Layers panel's)."""
        from . import drawing
        ocg = drawing.layer_xref(self.doc)
        if ocg is None or ocg not in markup_layers.hidden(self.doc):
            return
        for number, x in markup_layers.ui_layers(self.doc):
            if x == ocg:
                self.set_layer(number, True)

    def convertible_selection(self):
        """The selected markups Convert to drawing takes: [(xref, model)]."""
        from . import drawing
        if self.selection is None or self.read_only:
            return []
        return [(x, m) for x, m in self.selected_models() if drawing.convertible(m)]

    def convert_to_drawing(self):
        """Convert to drawing: the selected shape and line markups drawn into the page as
        they look, on the drawing layer, and taken off as markups. One undo step. Returns
        how many."""
        from . import drawing
        got = self.convertible_selection()
        if not got:
            self.statusMessage.emit(tr("Select a shape or line markup to convert (measurements, "
                                       "notes, stamps, text and highlights stay markups)"))
            return 0
        index = self.selection[0]
        xrefs = [x for x, _m in got]
        had = drawing.layer_xref(self.doc) is not None
        self.clear_selection()
        made = {}

        def do():
            made["done"] = drawing.convert(self.doc[index], xrefs)
        if not self.modify(do, [index], permission=pymupdf.PDF_PERM_MODIFY) or \
                not made.get("done"):
            return 0
        if not had:
            self._redraw_all()
        else:
            self._show_drawing_layer()
        n = len(made["done"])
        self.statusMessage.emit(tr("{n} markup(s) converted to drawing, on the layer {layer} "
                                   "(Ctrl+Z undoes it)").format(n=n, layer=drawing.LAYER))
        return n

    def drawing_names(self, index):
        """The names page index's content gives the drawing layer (drawing.layer_names),
        kept until the page changes."""
        from . import drawing
        key = ("drawnames", index)
        got = self._card_cache.get(key)
        if got is None or got[0] != getattr(self, "_gen", 0):
            got = self._card_cache[key] = (getattr(self, "_gen", 0),
                                           drawing.layer_names(self.doc[index]))
        return got[1]

    def objects_drawn(self):
        """Whether the page's own objects selected are all the Drawing tab's (on its layer)."""
        from . import drawing
        if self.obj_sel is None or not self.obj_sel[1]:
            return False
        index, items = self.obj_sel
        names = self.drawing_names(index)
        return bool(names) and all(drawing.on_layer((it.get("obj") or {}).get("ctx"), names)
                                   for it in items)

    def apply_text_tool(self, index, tool, a, b):
        self.apply_text_span(tool, (index, a), (index, b))

    def apply_text_span(self, tool, start, end, box=False):
        """Select or mark up the text from start (page, point) to end, across pages."""
        i0, a = start
        i1, b = end
        spans = self.text_selection_span(i0, a, i1, b, box=box)
        if tool == "redact":
            self._redact_text_spans(spans, a, b)
            return
        usable = [(i, words) for i, _mode, words in spans if words]
        if not usable:
            if tool != "select":
                self.statusMessage.emit(tr("No text there to mark up"))
            return
        if tool == "select":
            self.set_text_spans(usable)
            text = self.selected_text()
            if len(usable) > 1:
                msg = tr("{n} characters selected on {pages} pages: Ctrl+C to copy, Ctrl+X to cut")
            else:
                msg = tr("{n} characters selected: Ctrl+C to copy, Ctrl+X to cut")
            self.statusMessage.emit(msg.format(n=len(text), pages=len(usable)))
            return
        self._markup_spans(tool, usable)

    def _redact_text_spans(self, spans, a, b):
        if len(spans) == 1 and spans[0][1] == "box":
            rect = pymupdf.Rect(a, b).normalize()
            by_page = {spans[0][0]: [rect]} if rect.width > 1 and rect.height > 1 else {}
        else:
            by_page = {}
            for i, _mode, words in spans:
                rects = [r for r in self.line_rects(words) if r.width > 1 and r.height > 1]
                if rects:
                    by_page[i] = find_text.clear_of_other_lines(
                        self.doc[i].get_textpage(flags=find_text.FLAGS), rects)
        if not by_page:
            return

        def do():
            for i, rects in by_page.items():
                pg = self.doc[i]
                for r in rects:
                    an = pg.add_redact_annot(r, fill=(0, 0, 0))
                    an.set_colors(stroke=(0.85, 0, 0))
                    an.set_info(title=annotations.author(), content=tr("Redaction (not applied yet)"))
                    an.update()
        self.modify(do, list(by_page))

    def markup_text_selection(self, tool):
        """Right-click menu: highlight / underline / strike out / comment on / redact the
        selected text. A selection that crosses pages is marked on each page."""
        if not self.text_sel:
            return
        spans = [(i, "text", words) for i, words in self.text_sel]
        if tool == "redact":
            self._redact_text_spans(spans, None, None)
        else:
            self._markup_spans(tool, [(i, words) for i, words in self.text_sel])
        self.clear_text_selection()

    def _markup_spans(self, tool, spans):
        text = "\n\n".join(self._words_text(words) for _i, words in spans)
        note = ""
        if tool == "comment":
            note, ok = dialogs.get_text(self, tr("Comment"),
                                        tr("Comment on “{text}”:").format(text=text[:60]))
            if not ok:
                return

        def do():
            for index, words in spans:
                model = {"kind": tool, "props": self.tool_props(tool),
                         "quads": [r.quad for r in self.line_rects(words)],
                         "text": note if tool == "comment" else self._words_text(words)}
                self._on_markup_layer([annotations.write(self.doc[index], model).xref])
        self.modify(do, [i for i, _words in spans], permission=pymupdf.PDF_PERM_ANNOTATE)

    def _markup_words(self, index, tool, words, text):
        self._markup_spans(tool, [(index, words)])

    def apply_drag_tool(self, index, tool, a, b, is_click):
        page = self.doc[index]
        rect = pymupdf.Rect(a, b).normalize()
        if tool == "eraser":
            if is_click:
                self.apply_point_tool(index, "eraser", a)
                return
            xrefs = [an.xref for an in page.annots() if self._annot_in_box(an, rect)]
            if not xrefs:
                return

            def do():
                from . import pdf_speed
                pdf_speed.delete_many(page, xrefs)      # (with their replies)
            self.clear_selection()
            self.modify(do, [index])
            self.statusMessage.emit(tr("Erased {n} annotation(s)").format(n=len(xrefs)))
            return
        props = self.tool_props(tool)
        if tool == "link":
            size = float(annotations.tool_props("addtext").get("fontsize") or 12)
            if is_click or rect.width < 4 or rect.height < 4:
                ln = self.link_at(index, a)
                if ln is not None:
                    self.edit_link(index, ln)
                else:
                    # a click on the page: new link text there (it starts at the click,
                    # centered on it)
                    d = pymupdf.Point(a) * page.rotation_matrix + (0, size * 0.35)
                    self.add_link(index, None, rects=[pymupdf.Rect(a, a)], look="underline",
                                  text_at=(d * page.derotation_matrix, size))
                return
            if self._area_is_blank(index, rect):
                # a box over empty paper: new link text in it (as the page is shown)
                disp = (rect * page.rotation_matrix).normalize()
                size = min(size, max(6.0, disp.height * 0.7))
                d = pymupdf.Point(disp.x0, disp.y0 + (disp.height + size * 0.7) / 2)
                self.add_link(index, rect, look="underline",
                              text_at=(d * page.derotation_matrix, size))
            else:
                self.add_link(index, rect)
            return
        if tool in ("erasecontent", "capture", "crop", "findsimilar"):
            if is_click or rect.width < 2 or rect.height < 2:
                self.statusMessage.emit(tr("Drag a box around the area"))
                return
            if tool == "crop":
                scope = self._ask_pages_scope(tr("Crop pages"), tr("Crop to this box on which pages?"))
                if scope is not None:
                    self.crop_pages(index, rect, scope == "all")
                self.setFocus()         # so Escape still puts the Crop tool down
            elif tool == "capture":
                self.capture_area(index, rect)
            elif tool == "findsimilar":
                self.find_similar(index, rect)
            else:
                self.erase_content(index, rect)
            return
        disp = (rect * page.rotation_matrix).normalize()       # as the page is shown
        if tool == "legend":
            self.place_legend(index, rect, is_click or disp.width < 20 or disp.height < 10)
            return
        if tool == "textbox":
            if is_click or disp.width < 20 or disp.height < 10:
                c = pymupdf.Point(a) * page.rotation_matrix
                rect = pymupdf.Rect(c.x, c.y, c.x + 200, c.y + 40) * page.derotation_matrix
            text, ok = dialogs.get_text(self, tr("Text box"), tr("Text:"))
            if not ok or not text.strip():
                return
            self._create(index, {"kind": "textbox", "rect": rect, "text": text, "props": props})
            return
        if tool == "image":
            self.place_image(index, a, b, is_click)
            return
        if tool == "circle":
            # from the center to a point on the circle: an ellipse markup in a square
            r = abs(pymupdf.Point(b) - pymupdf.Point(a))
            if not is_click and r > 0.5:
                self._create(index, {"kind": "ellipse", "props": props,
                                     "rect": pymupdf.Rect(a.x - r, a.y - r, a.x + r, a.y + r)})
            return
        if tool == "placeholder":
            props = self.tool_props("placeholder")
            if is_click or disp.width < 12 or disp.height < 8:
                w, h = (160, 40) if props.get("for") == "signature" else (70, 30)
                c = pymupdf.Point(a) * page.rotation_matrix
                rect = pymupdf.Rect(c.x, c.y, c.x + w, c.y + h) * page.derotation_matrix
            self._create(index, {"kind": "placeholder", "props": props, "rect": rect})
            return
        if tool == "m_calibrate":
            if not is_click and abs(b - a) > 2:
                self.calibrateRequested.emit(index, abs(b - a))
            return
        if tool in ("m_length", "m_radius"):
            if not is_click:
                self._create(index, {"kind": tool, "props": props, "points": [a, b],
                                     "rect": pymupdf.Rect()})
            return
        if tool == "callout":
            text, ok = dialogs.get_text(self, tr("Callout"), tr("Text:"))
            if not ok or not text.strip():
                return
            to_disp = page.rotation_matrix
            ta, tb = pymupdf.Point(a) * to_disp, pymupdf.Point(b) * to_disp
            box = pymupdf.Rect(tb.x, tb.y, tb.x + 160, tb.y + 40)
            if tb.x < ta.x:                     # box to the left of the target
                box = pymupdf.Rect(tb.x - 160, tb.y, tb.x, tb.y + 40)
            self._create(index, {"kind": "callout", "props": props,
                                 "rect": box * page.derotation_matrix,
                                 "points": [a], "text": text})
            return
        if is_click:
            return
        if tool not in ("line", "arrow") and (rect.width <= 0 or rect.height <= 0):
            return      # a box with no height or width (its ends level, as snapping gives)
        kind = "rect" if tool in ("cloud", "mask", "areahighlight") else tool
        model = {"kind": kind, "props": props, "rect": rect}
        if tool in ("line", "arrow"):
            model["points"] = [a, b]
        self._create(index, model)

    def place_legend(self, index, rect, at_point=False):
        """A legend of the markups (legend.py) with its top-left corner (as shown) at rect's;
        a box dragged sets its width, its text sized to fit. Returns its xref."""
        from . import legend
        page = self.doc[index]
        props = self.tool_props("legend")
        # (the markups as counted for the legends already there: read only once)
        rows = legend.rows_for(self.doc, index, props.get("scope") or "page",
                               self._legend_summary)
        if not at_point:
            _ops, w, _h = legend.layout(rows, props)
            disp = (pymupdf.Rect(rect) * page.rotation_matrix).normalize()
            if w > 0:
                size = float(props.get("fontsize") or 9) * disp.width / w
                props["fontsize"] = round(max(4.0, min(72.0, size)), 1)
        del page
        return self._create(index, {"kind": "legend", "props": props, "rect": pymupdf.Rect(rect),
                                    "rows": rows})

    def _legend_summary(self, doc, index):
        """legend.page_summary of a page, kept between edits (as legend.refresh keeps it)."""
        from . import legend
        got = self._legend_sums.get(index)
        if got is None:
            got = self._legend_sums[index] = legend.page_summary(doc, index, self._legend_items)
        return got

    # ---- measurement ------------------------------------------------------------------
    def live_measure(self, index, tool, pts):
        from . import measure
        kind = "m_length" if tool == "m_calibrate" else tool
        if tool == "m_calibrate":
            return tr("{length} in on paper").format(length="%.2f" % (abs(pts[-1] - pts[0]) / 72))
        return measure.measure_text(kind, pts, self.doc[index], props=self.tool_props(tool))

    def place_count(self, index, pt):
        from . import counts
        props = dict(self.tool_props("m_count"))
        props["group"] = (props.get("group") or "").strip() or counts.DEFAULT_GROUP
        n = self._last_counts().get(props["group"], 0)
        # (not selected, unlike other markups: Properties keeps showing the Count tool's group,
        # next number and layer while you click item after item, issue #107)
        self._create(index, {"kind": "m_count", "props": props,
                             "points": [pt], "rect": pymupdf.Rect(), "n": n + 1}, select=False)

    def place_dot(self, index, pt):
        """A dot with the next number; its text asked for when the dot shows one."""
        props = dict(self.tool_props("dot"))
        text = ""
        if props.get("show") in ("text", "both"):
            text, ok = dialogs.get_text(self, tr("Numbered dot"), tr("Text beside the dot:"))
            if not ok:
                return
        props["n"] = self._last_dot() + 1
        # (not selected, as a count marker isn't: Properties keeps showing the Dot tool's
        # settings while you click dot after dot, so a change there applies to the next dots;
        # the owner, 21 Nov 2026: "I change to number inside the dot while numbering, and the
        # next number reverts to the old way")
        self._create(index, {"kind": "dot", "props": props, "points": [pt],
                             "rect": pymupdf.Rect(), "text": text.strip()}, select=False)

    def _last_dot(self):
        """The highest dot number in the document (0: none), read without loading the
        annotations (dots.last_number)."""
        from . import dots
        return dots.last_number(self.doc)

    def _last_counts(self):
        """{count group: its highest number} in the document."""
        from . import counts
        return counts.last_numbers(self.doc)

    def count_group_layer(self, group):
        """The layer a group's markers are on (None: none, or not all on one)."""
        from . import counts
        found = {markup_layers.layer_of(self.doc, x)
                 for _i, x, _m in counts.markers(self.doc, {group})}
        return found.pop() if len(found) == 1 else None

    def _commit_counts(self, by_page, select=None):
        """Write the Count markers in by_page ({page: [(xref, model)]}) in one undo step,
        across pages; select: the page whose selection is kept (its xrefs as they become)."""
        if not by_page:
            return
        sel = self.selected_xrefs() if self.selection and self.selection[0] == select else []
        made = {}

        def do():
            for i, changes in by_page.items():
                page = self.doc[i]
                for x, _old, new in annotations.replace_many(page, changes):
                    if i == select:
                        made[x] = new
                del page
        self.modify(do, sorted(by_page), permission=pymupdf.PDF_PERM_ANNOTATE)
        if sel:
            self._set_selection(select, [made.get(x, x) for x in sel])

    def update_selected_counts(self, props):
        """Properties changed for the selected Count markers: their style, group (each moved
        one takes the next number of its new group), number (with Keep the numbers in order
        the others of its group make room), and Keep the numbers in order (for the whole
        group; switched on, the group is numbered again with no gaps). One undo step."""
        from . import counts
        index = self.selection[0]
        mine = [(x, m) for x, m in self.selected_models() if m["kind"] == "m_count"]
        if not mine:
            return False
        first = self.selected_model
        props = dict(props)
        n = props.pop("n", None)
        changed = {k: v for k, v in props.items() if first["props"].get(k) != v}
        if "group" in changed:
            changed["group"] = (changed["group"] or "").strip() or counts.DEFAULT_GROUP
            if changed["group"] == counts.group_of(first):
                changed.pop("group")
        new_n = n if (n is not None and len(mine) == 1 and n != first.get("n")) else None
        if not changed and new_n is None:
            return True
        found = counts.markers(self.doc)
        where = {(i, x): k for k, (i, x, _m) in enumerate(found)}
        old_groups = {counts.group_of(m) for _x, m in mine}
        target = changed.get("group")
        last = counts.last_numbers(self.doc)
        edited = set()
        for x, m in mine:
            k = where.get((index, x))
            if k is None:
                continue
            m = annotations.copy(found[k][2])
            m["props"].update({key: v for key, v in changed.items() if key in m["props"]
                               and key != "order"})
            if target is not None:
                last[target] = m["n"] = last.get(target, 0) + 1
            found[k] = (index, x, m)
            edited.add(k)
        groups_now = {counts.group_of(found[k][2]) for k in edited}
        if "order" in changed:
            # (the group's setting: every marker of the group, on every page)
            for k, (i, x, m) in enumerate(found):
                if counts.group_of(m) in groups_now and m["props"].get("order", True) != \
                        changed["order"]:
                    m = annotations.copy(m)
                    m["props"]["order"] = changed["order"]
                    found[k] = (i, x, m)
                    edited.add(k)
        if new_n is not None:
            k = where[(index, mine[0][0])]
            i, x, m = found[k]
            g, old_n = counts.group_of(m), m.get("n", 0)
            ordered = counts.keeps_order([f[2] for f in found if counts.group_of(f[2]) == g])
            m = annotations.copy(m)
            m["n"] = new_n
            found[k] = (i, x, m)
            edited.add(k)
            if ordered:
                # the others make room: those between its old and new number move one place
                for j, (i2, x2, m2) in enumerate(found):
                    if j == k or counts.group_of(m2) != g:
                        continue
                    v = m2.get("n", 0)
                    shift = -1 if old_n < v <= new_n else 1 if new_n <= v < old_n else 0
                    if shift:
                        m2 = annotations.copy(m2)
                        m2["n"] = v + shift
                        found[j] = (i2, x2, m2)
                        edited.add(j)
        # the groups that keep their numbers in order, numbered again with no gaps: those a
        # marker left or joined, whose number changed, or that just switched it on (a color
        # changed renumbers nothing: an older document may have gaps from before)
        affected = set()
        if target is not None:
            affected |= old_groups | {target}
        if new_n is not None:
            affected.add(counts.group_of(found[where[(index, mine[0][0])]][2]))
        if changed.get("order"):
            affected |= groups_now
        tidy = [f for f in found if counts.group_of(f[2]) in affected]
        by_group = {}
        for f in tidy:
            by_group.setdefault(counts.group_of(f[2]), []).append(f[2])
        tidy = [f for f in tidy if counts.keeps_order(by_group[counts.group_of(f[2])])]
        by_page = {}
        for k in edited:
            i, x, m = found[k]
            by_page.setdefault(i, {})[x] = m
        for i, changes in counts.renumbered(tidy).items():
            for x, m in changes:
                by_page.setdefault(i, {})[x] = m
        self._commit_counts({i: list(d.items()) for i, d in by_page.items()}, select=index)
        return True

    def renumber_selected_counts(self):
        """Right-click > Renumber group: the groups of the selected Count markers numbered
        1, 2, 3... again, with no gaps, in the order of their numbers. One undo step."""
        from . import counts
        if self.selection is None or self.read_only:
            return False
        groups = {counts.group_of(m) for _x, m in self.selected_models()
                  if m["kind"] == "m_count"}
        return bool(groups) and self.renumber_count_group(groups)

    def renumber_count_group(self, groups):
        """A count group (or a set of them) numbered 1, 2, 3... again, with no gaps or
        repeats, in the order of their numbers; the selection kept. One undo step."""
        from . import counts
        if self.read_only or not groups:
            return False
        if isinstance(groups, str):
            groups = {groups}
        plan = counts.renumbered(counts.markers(self.doc, groups))
        if not plan:
            self.statusMessage.emit(tr("The numbers are already in order"))
            return True
        self._commit_counts(plan, select=self.selection[0] if self.selection else None)
        self.statusMessage.emit(tr("Numbered again with no gaps (Ctrl+Z undoes it)"))
        return True

    def _counts_after_delete(self, index, xrefs):
        """{page: [(xref, model)]}: the numbers the Count markers left in the groups of those
        being deleted take, for the groups that keep their numbers in order."""
        from . import counts
        xrefs = [x for x in xrefs if counts.is_marker(self.doc, x)]
        if not xrefs:
            return {}
        page = self.doc[index]
        found = annotations.load_annots(page, xrefs)
        groups = set()
        for x in xrefs:
            a = found.get(x)
            m = annotations.read(a) if a is not None and \
                a.type[0] == pymupdf.PDF_ANNOT_CIRCLE else None
            if m and m["kind"] == "m_count":
                groups.add(counts.group_of(m))
        found.clear()
        del page
        if not groups:
            return {}
        everyone = counts.markers(self.doc, groups)
        by_group = {}
        for _i, _x, m in everyone:
            by_group.setdefault(counts.group_of(m), []).append(m)
        keep = {g for g, ms in by_group.items() if counts.keeps_order(ms)}
        return counts.renumbered([f for f in everyone if counts.group_of(f[2]) in keep],
                                 skip={(index, x) for x in xrefs})

    def _next_counts(self, models):
        """Copies (Ctrl+D, paste) of Count markers take the next numbers of their group, and
        copies of dots the next dot numbers."""
        from . import counts as count_groups
        counts = any(m["kind"] == "m_count" for m in models)
        dots = any(m["kind"] == "dot" for m in models)
        if not counts and not dots:
            return models
        last = self._last_counts() if counts else {}
        last_dot = self._last_dot() if dots else 0
        out = []
        for m in models:
            if m["kind"] == "m_count":
                m = annotations.copy(m)
                group = count_groups.group_of(m)
                last[group] = m["n"] = last.get(group, 0) + 1
            elif m["kind"] == "dot":
                m = annotations.copy(m)
                last_dot += 1
                m["props"]["n"] = last_dot
            out.append(m)
        return out

    def page_scale_text(self, index):
        """'Scale: ...' for the status bar; when no scale is set and the sheet's title block
        says one, that is mentioned, since Set scale offers it."""
        from . import measure
        text = measure.describe(self.doc[index])
        if not measure.get_scale(self.doc[index])[3]:
            note = self.sheet_scale_note(index)
            if note and note["ratio"] is not None:
                text += "  |  " + tr("the sheet says {scale}: Measure > Set scale uses it").format(
                    scale=note["label"])
            elif note:
                text += "  |  " + tr("the sheet says NOT TO SCALE")
        return text

    def page_scale(self, index):
        """measure.get_scale for a page, read once (kept until the page changes)."""
        from . import measure
        got = self._scale_cache.get(index)
        if got is None:
            got = self._scale_cache[index] = measure.get_scale(self.doc[index])
        return got

    def scale_bar_pixmap(self, index, dpr, page_px):
        """The page's scale bar (scale_display.bar_pixmap) as it is shown now, None when it
        has no scale or is too small for one; made once per page, zoom and look."""
        m_per_pt, unit, _label, ok = self.page_scale(index)
        if not ok:
            return None
        key = (round(self.zoom, 6), dpr, page_px, self.night_mode, m_per_pt, unit)
        got = self._scale_bars.get(index)
        if got is None or got[0] != key:
            from . import scale_display
            got = self._scale_bars[index] = (key, scale_display.bar_pixmap(
                m_per_pt, unit, self.zoom, dpr, page_px, self.night_mode, self.font()))
        return got[1]

    def note_unscaled(self, index, kind):
        """The first measurement on a page with no scale (once per page of this document):
        a banner says measurements are in paper size, with a button for Set scale. Count and
        Angle don't depend on the scale and say nothing."""
        if kind in ("m_count", "m_angle") or self.page_scale(index)[3]:
            return
        seen = self.__dict__.setdefault("_unscaled_noted", set())
        key = self.doc[index].xref          # (the page, wherever it moves to)
        if key in seen:
            return
        seen.add(key)
        text = tr("Page {page} has no scale: measurements are in paper size until you set "
                  "one.").format(page=index + 1)
        b = getattr(self, "_banner", None)
        if b is not None and not b.isHidden() and getattr(self, "_banner_kind", None) != "scale":
            # (another banner says something that matters more: a status message instead)
            self.statusMessage.emit(text + " " + tr("Measure > Set scale sets one."))
            return
        bar = self.verticalScrollBar()
        was = b is not None and not b.isHidden()
        self.show_banner("\u26a0 " + text, "#ffe9c7", tr("Set scale..."),
                         lambda i=index: self.scaleDialogRequested.emit(i), closable=True)
        self._banner_kind = "scale"
        self._banner_page = key
        if not was:
            # the pages stay where they are on screen: the banner covers the top of the view
            bar.setValue(bar.value() + self._banner.height())

    def hide_banner(self):
        b = getattr(self, "_banner", None)
        if b is None or b.isHidden():
            return
        h = b.height()
        b.hide()
        self._banner_kind = None
        self._apply_margins()
        bar = self.verticalScrollBar()
        bar.setValue(bar.value() - h)

    def sheet_scale_note(self, index):
        """The scale note on the sheet (sheet_scale.sheet_scale), read once per page drawing:
        kept by the page and its content key, so a new drawing (Replace pages, Edit text on
        the title block, an undo) is read again (kept by the page alone, Read scales from
        title blocks and Set scale went on offering the old revision's scale)."""
        from . import sheet_scale
        cache = self.__dict__.setdefault("_sheet_scale_cache", {})
        page = self.doc[index]
        key = (page.xref, self._content_key(page))
        if key not in cache:
            if len(cache) > 4 * max(1, self.doc.page_count):
                cache.clear()               # (old drawings' notes don't pile up)
            try:
                cache[key] = sheet_scale.sheet_scale(page)
            except Exception:
                cache[key] = None
        return cache[key]

    def _sheet_note_kept(self, index, items):
        """Before an edit of the page's own objects items: the sheet's scale note as read
        for the page now, in a tuple, when the edit leaves the page's text as it was (no
        text among items, nor a group that may hold text) and the note was read; else None.
        _keep_sheet_note keeps it for the page after the edit (reading a big sheet's text
        again took a tenth of a second after every move)."""
        from . import page_objects
        cache = self.__dict__.get("_sheet_scale_cache")
        if not cache or any(it["kind"] == "text" or it["kind"] == "group" and
                            page_objects.holds_text(self.doc, it["xref"]) for it in items):
            return None
        page = self.doc[index]
        key = (page.xref, self._content_key(page))
        return (cache[key],) if key in cache else None

    def _keep_sheet_note(self, index, kept):
        """The note _sheet_note_kept gave, for the page's drawing as it is now."""
        if kept is not None:
            page = self.doc[index]
            self._sheet_scale_cache[(page.xref, self._content_key(page))] = kept[0]

    def set_page_scale(self, pages, m_per_pt, unit, label):
        """Apply one scale to pages and re-measure existing measurements on them."""
        self.set_page_scales({i: (m_per_pt, unit, label) for i in pages})

    def set_page_scales(self, scales):
        """{page index: (meters per point, unit, label)}: apply them all in one undo step and
        re-measure the existing measurements on those pages."""
        from . import measure
        scales = dict(scales)
        if not scales:
            return

        def do():
            for i, (m_per_pt, unit, label) in scales.items():
                pg = self.doc[i]
                measure.set_scale(pg, m_per_pt, unit, label)
                models = []
                for a in pg.annots():
                    m = annotations.read(a)
                    if m and m["kind"] in annotations.MEASURES and m["kind"] != "m_count":
                        models.append((a.xref, m))
                a = None
                # (written anew in one step that keeps their replies and their place in the
                # stacking order: deleted one by one, their review threads went with them)
                if models:
                    annotations.replace_many(pg, models, olds=dict(models), again=True)
        self.clear_selection()
        self.modify(do, list(scales))
        self._scale_notice_done()
        self.scaleChanged.emit()

    def _scale_notice_done(self):
        """The 'no scale' banner goes once its page has a scale."""
        if getattr(self, "_banner_kind", None) != "scale":
            return
        for i in range(self.doc.page_count):
            if self.doc.page_xref(i) == getattr(self, "_banner_page", None):
                if self.page_scale(i)[3]:
                    self.hide_banner()
                return
        self.hide_banner()

    def apply_poly(self, index, tool, pts):
        if tool == "curve":
            # the Curve tool: a line from the first click to the second, bent through the third
            model = {"kind": "line", "props": self.tool_props(tool), "points": pts[:2],
                     "rect": pymupdf.Rect()}
            if len(pts) > 2:
                model = annotations.bent(model, pts[2], 0.5 / max(self.zoom, 0.05))
            self._create(index, model)
            return
        if tool == "space":
            # (spaces.py: a named, see-through polygon)
            name = self.ask_space_name(spaces.next_name(self.doc))
            if not name:
                return
            self._create(index, {"kind": "polygon", "props": self.tool_props(tool),
                                 "points": pts, "rect": pymupdf.Rect(), "text": name})
            return
        if tool == "m_cutout":
            self.add_cutout(index, pts)
            return
        if tool == "m_dim":
            # (its two measured points, and its dimension line's middle: dimensions.py)
            from . import dimensions
            if len(pts) < 3 or abs(pymupdf.Point(pts[1]) - pymupdf.Point(pts[0])) < 0.5:
                return
            pts = dimensions.normalized(pts)
        self._create(index, {"kind": tool, "props": self.tool_props(tool), "points": pts,
                             "rect": pymupdf.Rect()})

    # ---- cut-outs: openings taken out of an Area or Volume (measure.cut_area) ----------
    def _cut_target(self, index, pts):
        """The Area or Volume a cut-out drawn at pts goes into: the one selected, else the
        smallest one on the page its middle is in. (xref, model) or None."""
        from . import measure
        if self.selection is not None and self.selection[0] == index:
            got = [(x, m) for x, m in self.selected_models()
                   if m["kind"] in annotations.CUT_KINDS]
            if len(got) == 1:
                return got[0]
        mid = pymupdf.Point(sum(q.x for q in pts) / len(pts), sum(q.y for q in pts) / len(pts))
        page = self.doc[index]
        best = None
        for a in annotations.each_annot(page):
            if not a.vertices or len(a.vertices) < 3 or not a.rect.contains(mid):
                continue
            m = annotations.read(a)
            if m is None or m["kind"] not in annotations.CUT_KINDS or \
                    not self._in_polygon(mid, [(q.x, q.y) for q in m["points"]]):
                continue
            size = abs(measure.area(m["points"]))
            if best is None or size < best[0]:
                best = (size, a.xref, m)
        return (best[1], best[2]) if best else None

    def add_cutout(self, index, pts):
        """The Cut-out tool: the outline drawn (page points) taken out of the Area or Volume
        selected, or the one it's drawn in, as one undo step; that measurement stays
        selected, its value net of its cut-outs."""
        pts = [pymupdf.Point(q) for q in pts]
        if len(pts) < 3:
            return False
        got = self._cut_target(index, pts)
        if got is None:
            self.statusMessage.emit(tr("Draw a cut-out inside an Area or Volume measurement, "
                                       "or select one first"))
            return False
        xref, model = got
        if model.get("locked"):
            self.statusMessage.emit(tr("That measurement is locked"))
            return False
        new = annotations.copy(model)
        new["holes"] = list(new.get("holes") or []) + [pts]
        self.select_xref(index, xref)
        self.commit_model(index, xref, new)
        self.statusMessage.emit(tr("Cut-out added (Ctrl+Z undoes it)"))
        return True

    def cutout_at(self, index, xref, pt):
        """The number of the selected Area's or Volume's cut-out at pt, or None."""
        page = self.doc[index]          # (kept alive while its markup is read)
        found = annotations.load_annots(page, [xref])
        m = annotations.read(found[xref]) if xref in found else None
        for k, h in enumerate((m or {}).get("holes") or ()):
            if self._in_polygon(pymupdf.Point(pt), [(q.x, q.y) for q in h]):
                return k
        return None

    def remove_cutouts(self, index, xref, which=None):
        """Take out the cut-out number which of an Area or Volume (None: all of them), so
        that part counts again; one undo step."""
        page = self.doc[index]          # (kept alive while its markup is read)
        found = annotations.load_annots(page, [xref])
        m = annotations.read(found[xref]) if xref in found else None
        if not m or not m.get("holes"):
            return
        new = annotations.copy(m)
        if which is None:
            new.pop("holes", None)
        else:
            new["holes"] = [h for k, h in enumerate(new["holes"]) if k != which]
            if not new["holes"]:
                new.pop("holes")
        self.commit_model(index, xref, new)

    # ---- Find similar: a symbol's matches placed as Count markers (visual_search.py) ---
    _find_job = None                    # the search running (one page a step), or None

    def ask_find_similar(self, groups, default):
        """{"scope": "page" or "all", "group", "sensitivity" (0-1), "turned"} from the Find
        similar dialog, or None. (Tests replace it.)"""
        from . import measure_ui
        dlg = measure_ui.FindSimilarDialog(self, groups, default, self.doc.page_count)
        return dlg.values() if dlg.exec() == dlg.DialogCode.Accepted else None

    def find_similar(self, index, rect):
        """Measure > Find similar: the symbol in rect (page index) searched for on that page or
        every page, a page a step from the event loop (a window shows how far it is and can
        stop it); what's found placed as Count markers of a group in one undo step."""
        from . import counts, visual_search as VS
        if self._find_job is not None:
            return
        page = self.doc[index]
        rect = pymupdf.Rect(rect)
        found = counts.markers(self.doc)
        groups, _last = counts.summary(self.doc, found)
        opts = self.ask_find_similar(sorted(groups), counts.next_group_name(self.doc))
        if not opts:
            return
        pages = [index] if opts["scope"] == "page" else list(range(self.doc.page_count))
        zoom = VS.zoom_for(page, rect)
        for i in pages:                 # (one zoom for all: the symbol's picture fits them)
            r = self.doc[i].rect
            zoom = min(zoom, max(0.25, (VS.PIXELS / max(1.0, r.width * r.height)) ** 0.5))
        tmpl = VS.template(page, rect, zoom)
        if tmpl is None:
            self.statusMessage.emit(tr("There's nothing in that box to look for: drag a box "
                                       "around one symbol"))
            return
        from PySide6.QtWidgets import QProgressDialog
        bar = QProgressDialog(tr("Finding similar symbols..."), tr("Stop"), 0, len(pages), self)
        bar.setWindowTitle(tr("Find similar"))
        bar.setMinimumDuration(400)
        # (the window's own reset when it reaches its end counts as no stop: a flag of ours)
        bar.setAutoReset(False)
        bar.setAutoClose(False)
        hits = {}
        self._find_job = {"pages": pages, "k": 0, "bar": bar, "stopped": False}
        bar.canceled.connect(lambda: self._find_job and self._find_job.update(stopped=True))

        def step():
            job = self._find_job
            if job is None:
                return
            if job["stopped"] or job["k"] >= len(pages):
                self._find_job = None
                bar.close()
                if not job["stopped"]:
                    self._place_found(hits, opts["group"], found)
                else:
                    self.statusMessage.emit(tr("Find similar stopped: nothing was placed"))
                return
            i = pages[job["k"]]
            got = VS.search_page(self.doc[i], tmpl, zoom, opts["sensitivity"], opts["turned"])
            if got:
                hits[i] = [r for r, _score in got]
            job["k"] += 1
            bar.setValue(job["k"])
            QTimer.singleShot(0, step)
        QTimer.singleShot(0, step)

    def _place_found(self, hits, group, found):
        """Count markers of group at the middles of hits ({page index: [Rect]}), numbered on
        from the group's highest, in one undo step; a match where the group has a marker
        already is left out (so searching again doesn't count a symbol twice)."""
        from . import counts
        have = {}
        for i, _x, m in found:
            if counts.group_of(m) == group:
                have.setdefault(i, []).append(m["points"][0])
        todo = {}
        for i, rects in hits.items():
            for r in rects:
                c = (r.tl + r.br) / 2
                near = max(r.width, r.height) / 2
                if any(abs(c - q) < near for q in have.get(i, ())):
                    continue
                todo.setdefault(i, []).append(c)
        n = sum(len(v) for v in todo.values())
        if not n:
            self.statusMessage.emit(tr("Find similar found nothing new to count"))
            return
        props = dict(annotations.tool_props("m_count"), group=group)
        look = counts.look_of(found, group)
        if look:
            props.update(look)
        start = counts.last_numbers(self.doc).get(group, 0)

        def do():
            k = start
            for i in sorted(todo):
                pg = self.doc[i]
                for c in todo[i]:
                    k += 1
                    annotations.write(pg, {"kind": "m_count", "props": dict(props),
                                           "points": [pymupdf.Point(c)], "n": k,
                                           "rect": pymupdf.Rect()})
        if self.modify(do, sorted(todo), permission=pymupdf.PDF_PERM_ANNOTATE):
            self.statusMessage.emit(tr(
                "Found {n} similar symbols on {pages} pages, counted as {group}: check them, "
                "delete any that aren't (Ctrl+Z takes them all back)").format(
                n=n, pages=len(todo), group=group))

    # ---- a Count group's quantities per item and waste (takeoff.group_setup) ----------
    def set_count_setup(self, group, items, waste):
        """Give Count group its quantities per counted item ([(name, qty, unit)]) and waste
        (percent), kept in the document (takeoff.set_group_setup); one undo step."""
        from . import takeoff
        return bool(self.modify(lambda: takeoff.set_group_setup(self.doc, group, items, waste),
                                [], permission=pymupdf.PDF_PERM_ANNOTATE))

    # ---- drops and rises on a Polylength (measure.drops_m) ----------------------------
    def poly_point_at(self, index, xref, pt, tol=None):
        """The number of the selected Polylength's point nearest pt (within tol page points,
        12 pixels by default), or None."""
        page = self.doc[index]          # (kept alive while its markup is read)
        found = annotations.load_annots(page, [xref])
        m = annotations.read(found[xref]) if xref in found else None
        if not m or m["kind"] != "m_poly":
            return None
        tol = tol if tol is not None else 12.0 / max(self.zoom, 0.05)
        best = min(range(len(m["points"])), key=lambda k: abs(m["points"][k] - pt),
                   default=None)
        if best is None or abs(m["points"][best] - pt) > tol:
            return None
        return best

    def ask_drop(self, default):
        """The length of a drop or rise, typed (meters), or None. (Tests replace it.)"""
        from PySide6.QtWidgets import QInputDialog
        from . import measure, measure_ui
        unit = measure.get_scale(self.doc[self.selection[0]])[1] if self.selection else "ft"
        text, ok = QInputDialog.getText(
            self, tr("Drop or rise"), tr("Vertical length at this point (12'-6\", 3.5...):"),
            text=default)
        while ok:
            try:
                metres = measure_ui.parse_length(text, unit)
                if metres > 0:
                    return metres
            except ValueError:
                pass                    # (not a length: asked again, saying so)
            text, ok = QInputDialog.getText(
                self, tr("Drop or rise"), tr("Couldn't read that length. Try 12'-6\" or 3.5:"),
                text=text)
        return None

    def set_drop(self, index, xref, point, metres):
        """Give point number point of a Polylength a drop or rise of metres (None or 0: take
        it off), counted in its total; one undo step."""
        from . import measure
        page = self.doc[index]
        found = annotations.load_annots(page, [xref])
        m = annotations.read(found[xref]) if xref in found else None
        if not m or m["kind"] != "m_poly" or m.get("locked"):
            return False
        new = annotations.copy(m)
        drops = [[k, d] for k, d in measure.drops_m(m["props"], len(m["points"])) if k != point]
        if metres:
            drops.append([int(point), float(metres)])
        new["props"]["drops"] = sorted(drops)
        self.commit_model(index, xref, new)
        return True

    # ---- spaces (spaces.py) ----------------------------------------------------------
    def ask_space_name(self, default, title=None):
        """The name for a space (None: cancelled). (Tests replace it.)"""
        from PySide6.QtWidgets import QInputDialog
        name, ok = QInputDialog.getText(self, title or tr("New space"),
                                        tr("Name of the space (a room, a zone...):"),
                                        text=default)
        name = name.strip()
        return name if ok and name else None

    def space_labels(self, index):
        """[(name, middle, unrotated page point)] of page index's spaces shown now: their
        names are written in them on screen (PageWidget)."""
        key = ("spaces", index)
        got = self._card_cache.get(key)
        if got is None:
            try:
                got = spaces.labels(self.doc[index])
            except Exception:
                got = []
            self._card_cache[key] = got
        return got

    def selected_space(self):
        """The xref of the one space selected, or None."""
        xs = self.selected_xrefs() if self.selection is not None else []
        if len(xs) == 1 and spaces.is_space(self.doc, xs[0]):
            return xs[0]
        return None

    def rename_space(self, xref=None, name=None):
        """Rename the space selected (or xref), asking for its name when none is given; one
        undo step. True when renamed."""
        xref = xref or self.selected_space()
        if xref is None or self.selection is None and xref is None:
            return False
        index = self.selection[0] if self.selection is not None else None
        if index is None:
            return False
        old = spaces._name(self.doc, xref)
        if name is None:
            name = self.ask_space_name(old, tr("Rename space"))
        if not name or name == old:
            return False

        def do():
            page = self.doc[index]
            a = page.load_annot(xref)
            a.set_info(content=name)
            a.update()
        self.modify(do, [index])
        self.select_xref(index, xref)
        return True

    # ---- the size of a signature, initials or stamp before it's placed ----------------
    # (Alt+wheel over the page: kept for every document until KanzonasPDF closes, not saved;
    # the usual size is File > Preferences > You for signatures, the stamp's own for stamps)
    PREVIEW_SCALE = {"signature": 1.0, "initials": 1.0, "stamp": 1.0}
    SCALE_MIN, SCALE_MAX, SCALE_STEP = 0.25, 4.0, 1.1

    def resize_preview(self, step):
        """Alt+wheel: grow (step > 0) or shrink the signature, initials or stamp under the
        pointer, by SCALE_STEP a notch (a trackpad's small steps add up to notches). True when
        the tool has such a preview (the wheel did this, nothing else)."""
        kind = self.tool if self.tool in self.PREVIEW_SCALE else None
        if kind is None:
            return False
        self._alt_wheel = getattr(self, "_alt_wheel", 0) + step
        notches = int(self._alt_wheel / 120)
        if notches:
            self._alt_wheel -= notches * 120
            scale = self.PREVIEW_SCALE[kind] * self.SCALE_STEP ** notches
            scale = min(self.SCALE_MAX, max(self.SCALE_MIN, scale))
            if abs(scale - 1) < 0.01:
                scale = 1.0             # (back to the usual size exactly)
            DocumentView.PREVIEW_SCALE[kind] = scale
            for pw in self.pages:
                if pw._ghost is not None:
                    pw.update()
            what = {"signature": tr("Signature"), "initials": tr("Initials"),
                    "stamp": tr("Stamp")}[kind]
            self.statusMessage.emit(tr("{what}: {percent}% of its usual size (Alt+wheel "
                                       "changes it)").format(what=what,
                                                             percent=round(scale * 100)))
        # Qt's menu bar opens its menus when Alt is let go with only a wheel turn between
        # (a mouse move or a click cancels that): a move where the pointer already is
        # cancels it, so letting go of Alt after resizing opens nothing
        here = self.mapFromGlobal(QCursor.pos())
        QApplication.sendEvent(self, QMouseEvent(QEvent.MouseMove, QPointF(here),
                                                 QPointF(QCursor.pos()), Qt.NoButton,
                                                 Qt.NoButton, Qt.AltModifier))
        return True

    # ---- stamps -----------------------------------------------------------------
    def stamp_preview(self):
        key = json.dumps(self.tool_props("stamp"), sort_keys=True) + annotations.author()
        if self._stamp_cache.get("key") != key:
            from . import stamps
            png, aspect = stamps.stamp_png(self.tool_props("stamp"), annotations.author())
            pm = QPixmap()
            if png:
                pm.loadFromData(png, "PNG")
            self._stamp_cache = {"key": key, "pm": pm if png else None, "aspect": aspect or 0.4}
        return self._stamp_cache["pm"]

    def stamp_rect(self, index, pt):
        """Unrotated rect for a stamp centered on unrotated point pt (upright on screen)."""
        from . import stamps
        self.stamp_preview()
        page = self.doc[index]
        w = (stamps.default_width(self.tool_props("stamp").get("label") or "")
             * self.PREVIEW_SCALE["stamp"])
        h = w * self._stamp_cache["aspect"]
        c = pymupdf.Point(pt) * page.rotation_matrix
        disp = pymupdf.Rect(c.x - w / 2, c.y - h / 2, c.x + w / 2, c.y + h / 2)
        return disp * page.derotation_matrix

    # ---- images and attached files ----------------------------------------------------
    IMAGE_FILTER = tr("Images") + " (*.png *.jpg *.jpeg *.bmp *.gif *.tif *.tiff *.svg *.svgz)"
    RISKY = (".exe", ".bat", ".cmd", ".com", ".msi", ".js", ".jse", ".vbs", ".vbe", ".ps1",
             ".scr", ".lnk", ".hta", ".wsf", ".jar", ".reg", ".pif", ".cpl",
             ".application", ".html", ".htm", ".msc", ".iso", ".dll")
    # the only kinds of file opened from a PDF (after asking): documents, pictures, media and
    # drawings. Anything else, including macro-enabled Office files, must be saved first.
    SAFE_OPEN = (".pdf", ".txt", ".csv", ".rtf", ".docx", ".xlsx", ".pptx", ".odt", ".ods",
                 ".odp", ".png", ".jpg", ".jpeg", ".gif", ".bmp", ".tif", ".tiff", ".webp",
                 ".mp3", ".wav", ".mp4", ".mov", ".avi", ".dwg", ".dxf", ".dwf", ".msg", ".eml")

    @staticmethod
    def safe_file_name(name):
        """A file name from a PDF made harmless for Windows: no folders, no ":stream" part,
        no trailing dots or spaces (Windows drops them, so "evil.exe." would become
        "evil.exe" after the type check), no characters Windows refuses."""
        name = re.split(r"[\\/]", str(name or ""))[-1].split(":")[0]
        name = re.sub(r'[<>"|?*\x00-\x1f]', "_", name).rstrip(". ")
        return name or "attachment"

    @staticmethod
    def _mark_downloaded(path):
        """Tag a file as from the internet (Mark of the Web), so Windows SmartScreen and
        Office Protected View treat it as untrusted. Windows (NTFS) only."""
        if os.name != "nt":
            return
        try:
            with open(path + ":Zone.Identifier", "w") as f:
                f.write("[ZoneTransfer]\r\nZoneId=3\r\n")
        except OSError:
            pass  # (not NTFS, or read-only: saved without Windows' download mark)

    def place_image(self, index, a, b, is_click):
        """Image tool: pick a picture and fit it in the dragged box (or natural size at the
        click), keeping its proportions. It becomes part of the page content. An SVG drawing
        goes in as its lines, shapes and text (sharp at any zoom), one group in Edit objects."""
        path = dialogs.open_file(self, tr("Insert image"), self.IMAGE_FILTER)
        if not path:
            return
        with open(path, "rb") as f:
            data = f.read()
        drawing = None
        if is_svg(path, data):
            drawing = svg_drawing(data)
            if drawing is None:
                QMessageBox.warning(self, tr("Insert image"),
                                    tr("That SVG file can't be read, or it draws nothing."))
                return
            iw, ih = drawing[0].rect.width, drawing[0].rect.height
            dpi_x = dpi_y = 72          # (its size is in points already)
        else:
            try:
                pm = pymupdf.Pixmap(data)
                iw, ih = pm.width, pm.height
                dpi_x, dpi_y = pm.xres or 150, pm.yres or 150
            except Exception:
                QMessageBox.warning(self, tr("Insert image"),
                                    tr("That file isn't an image this app can read."))
                return
        page = self.doc[index]
        to_disp, to_pdf = page.rotation_matrix, page.derotation_matrix
        pa, pb = pymupdf.Point(a) * to_disp, pymupdf.Point(b) * to_disp
        prect = page.rect                                   # displayed page size
        if is_click or abs(pb.x - pa.x) < 8 or abs(pb.y - pa.y) < 8:
            # natural size (at the image's own resolution, 150 dpi if unknown), within the page
            w, h = iw * 72.0 / max(dpi_x, 72), ih * 72.0 / max(dpi_y, 72)
            k = min(1.0, prect.width * 0.8 / w, prect.height * 0.8 / h)
            box = pymupdf.Rect(pa.x, pa.y, pa.x + w * k, pa.y + h * k)
        else:
            area = pymupdf.Rect(pa, pb).normalize()
            k = min(area.width / iw, area.height / ih)
            w, h = iw * k, ih * k
            box = pymupdf.Rect(area.x0, area.y0, area.x0 + w, area.y0 + h)
        # into the page itself, like Acrobat's Add Image: PDF viewers can't move or delete it
        # (only markups are theirs to edit); Edit objects moves, resizes and deletes it
        rect = box * to_pdf

        def do():
            pg = self.doc[index]
            if drawing is not None:
                # (turned with the page, as the picture is: it reads upright on screen)
                pg.show_pdf_page(rect, drawing, 0, keep_proportion=True, overlay=True,
                                 rotate=pg.rotation)
            else:
                pg.insert_image(rect, stream=data, keep_proportion=True, rotate=pg.rotation,
                                overlay=True)
        try:
            self.modify(do, [index])
        finally:
            if drawing is not None:
                drawing.close()
        self.statusMessage.emit(tr("Picture added to the page. Edit objects (Shift+O) moves, "
                                   "resizes or deletes it; Ctrl+Z undoes it."))

    def attach_file(self, index, pt):
        """Attach file tool: embed any file in the PDF, shown as an icon at pt."""
        path = dialogs.open_file(self, tr("Attach a file"))
        if not path:
            return
        size = os.path.getsize(path)
        if size > 50 * 1024 * 1024:
            if QMessageBox.question(self, tr("Attach file"),
                                    tr("{name} is {size} MB. The PDF will grow by about that "
                                       "much, which may be too large to email. Attach it "
                                       "anyway?").format(name=os.path.basename(path),
                                                         size="%.0f" % (size / 1e6))
                                    ) != QMessageBox.Yes:
                return
        with open(path, "rb") as f:
            data = f.read()
        model = {"kind": "attach", "props": self.tool_props("attach"),
                 "rect": pymupdf.Rect(pt, pt + (20, 20)), "file_bytes": data,
                 "filename": os.path.basename(path), "text": os.path.basename(path)}
        self._create(index, model, select=True)

    def attachments(self):
        """[(page index or None, xref or name, file name, size, description)]: files attached
        to markups on pages, and files embedded in the document itself."""
        out = []
        for i in range(self.doc.page_count):
            page = self.doc[i]
            for an in annotations.each_annot(page):
                if an.type[0] == pymupdf.PDF_ANNOT_FILE_ATTACHMENT:
                    info = an.file_info
                    out.append((i, an.xref, info.get("filename", ""), info.get("length", 0),
                                info.get("description", "")))
        for name in self.doc.embfile_names():
            info = self.doc.embfile_info(name)
            out.append((None, name, info.get("filename") or name, info.get("length", 0),
                        info.get("description", "")))
        return out

    def attachment_data(self, page_index, key):
        if page_index is None:
            return self.doc.embfile_get(key)
        page = self.doc[page_index]
        return page.load_annot(key).get_file()

    # ---- links in the PDF (web addresses, other pages, other files) -----------------------
    WEB_SCHEMES = ("http://", "https://", "mailto:", "ftp://")

    def links(self, index):
        """[(rect as displayed, link dict)] of the page's links (cached until the next edit)."""
        key = ("links", index)
        if key not in self._card_cache:
            try:
                lst = self.doc[index].get_links()
                for ln in lst:
                    ln["kz_border"] = link_border(self.doc, ln.get("xref"))
                self._card_cache[key] = [(pymupdf.Rect(ln["from"]), ln) for ln in lst]
            except Exception:
                self._card_cache[key] = []
        return self._card_cache[key]

    def link_at(self, index, pt):
        """The link under unrotated page point pt, or None."""
        lst = self.links(index)
        if not lst:
            return None
        disp = pymupdf.Point(pt) * self.doc[index].rotation_matrix
        # the smallest one: the words' link, not the link of a cloud drawn around them
        hits = [(abs(r), ln) for r, ln in lst if disp in r]
        return min(hits, key=lambda h: h[0])[1] if hits else None

    def link_to_follow(self, index, pt):
        """The link a click at pt follows (Hand tool, Ctrl+click with Select): on a markup,
        only a link made on that markup; a link merely under a markup (the PDF's own link on
        highlighted words) leaves the click to the markup, except with the Hand, which only
        views (it selects no markup, so the link under it is followed)."""
        link = self.link_at(index, pt)
        if link is None or not self.show_markups or self.tool == "hand":
            return link             # (the Hand selects no markup: the link under it is its)
        page, a = self._annot_under(index, pt)
        if a is None:
            return link
        from . import links
        try:
            own = links.attached(page, annotations.bounds(annotations.read(a)), "markup")
        except Exception:
            own = []
        return link if any(ln["xref"] == link.get("xref") for ln in own) else None

    def link_tip(self, link):
        k = link.get("kind")
        if k == pymupdf.LINK_URI:
            return link.get("uri", "")
        if k in (pymupdf.LINK_GOTO, pymupdf.LINK_NAMED) and link.get("page", -1) >= 0:
            return tr("Go to page {page}").format(page=link["page"] + 1)
        if k == pymupdf.LINK_NAMED:
            return link.get("name") or link.get("nameddest") or tr("Link")
        if k in (pymupdf.LINK_GOTOR, pymupdf.LINK_LAUNCH):
            return tr("Open {file}").format(file=link.get("file") or tr("file"))
        return tr("Link")

    def _go_to(self, page, to=None, space="page"):
        """Show page (index) from the point to on it, given in one of three ways, as PyMuPDF
        hands them back: "page", unturned and from the page's top (a bookmark's place); "shown",
        as the page is shown, turned (a link's); "pdf", the PDF's own numbers, from the page's
        bottom (a link through a named destination: the owner's link index, 19 Nov 2026,
        on pages that aren't turned)."""
        if not 0 <= page < self.doc.page_count:
            return
        y = 0
        if to is not None:
            # (a link's place turned again went past the bottom of a sheet turned a quarter,
            # and the next page filled the window; the owner, 19 Nov 2026: "it barely shows
            # the bottom of it and what I see is more of the page after")
            pg = self.doc[page]
            at = pymupdf.Point(to)
            if space == "pdf":
                at = at * pg.transformation_matrix
            if space != "shown":
                at = at * pg.rotation_matrix
            y = at.y * self.zoom - 20
            # never so far down that the page leaves the window (a place near its bottom: as
            # much of the page as fits, down to its bottom edge)
            room = pg.rect.height * self.zoom - self.viewport().height() + PAGE_GAP
            y = max(0, min(y, room))
        self.goto_page(page, y, remember=True)

    def keyReleaseEvent(self, e):
        if e.key() == Qt.Key_Space and not e.isAutoRepeat() and self.space_pan:
            self._set_space_pan(False)
            return
        super().keyReleaseEvent(e)

    def focusOutEvent(self, e):
        if self.space_pan:
            self._set_space_pan(False)      # (Space let go in another window: no stuck hand)
        super().focusOutEvent(e)

    def _set_space_pan(self, on):
        self.space_pan = on
        self._tool_cursor()
        for w in getattr(self, "pages", []):
            w.unsetCursor()                 # (the view's hand shows on every page)

    def is_attachment(self, index, xref):
        """True when the markup is a file attached to the page (the Hand opens it)."""
        try:
            page = self.doc[index]
            return page.load_annot(xref).type[0] == pymupdf.PDF_ANNOT_FILE_ATTACHMENT
        except Exception:
            return False                    # (gone, or not a markup: nothing to open)

    def link_in_this_document(self, link):
        """True for a link to a page of this document (what Ctrl+middle-click opens aside)."""
        return link is not None and link.get("kind") in (pymupdf.LINK_GOTO,
                                                         pymupdf.LINK_NAMED) and \
            0 <= link.get("page", -1) < self.doc.page_count

    def follow_link(self, link):
        """Click on a link: go to the page, open the web address (asking first, like Adobe
        and PDF-XChange, unless you said not to ask again), or open the other file."""
        from PySide6.QtCore import QUrl
        from PySide6.QtGui import QDesktopServices
        k = link.get("kind")
        if k in (pymupdf.LINK_GOTO, pymupdf.LINK_NAMED) and link.get("page", -1) >= 0:
            # (a named destination's place comes back as the PDF writes it, from the page's
            # bottom: read as from the top, a link to a page's top went to its bottom)
            self._go_to(link["page"], link.get("to"),
                        space="pdf" if k == pymupdf.LINK_NAMED else "shown")
            return
        if k == pymupdf.LINK_NAMED:
            name = (link.get("name") or "").lower()
            cur = self.current_page()
            target = {"nextpage": cur + 1, "prevpage": cur - 1, "firstpage": 0,
                      "lastpage": self.doc.page_count - 1}.get(name)
            if target is not None:
                self._go_to(target)
            return
        if k == pymupdf.LINK_URI:
            uri = (link.get("uri") or "").strip()
            if uri.lower().startswith("file:"):
                self._open_linked_file(QUrl(uri).toLocalFile(), -1, encoded=False)
                return
            if not uri.lower().startswith(self.WEB_SCHEMES):
                QMessageBox.information(self, tr("Link"),
                                        tr("KanzonasPDF doesn't open this kind of link:")
                                        + "\n" + uri[:300])
                return
            if not self._confirm_web(uri):
                return
            QDesktopServices.openUrl(QUrl(uri))
            return
        if k in (pymupdf.LINK_GOTOR, pymupdf.LINK_LAUNCH):
            self._open_linked_file(link.get("file") or "", link.get("page", -1))

    def _ask_link(self, current=None, text_choice=None, look="box"):
        from .link_dialog import LinkDialog
        dlg = LinkDialog(self, self.doc.page_count, current, text_choice, look)
        return dlg.result_value if dlg.exec() else None

    def _area_is_blank(self, index, rect):
        """Nothing under rect yet (no letters, pictures or shapes): a link drawn there brings
        its own text."""
        r = pymupdf.Rect(rect)
        if any(pymupdf.Rect(w[:4]).intersects(r) for w in self._words(index) if w[4].strip()):
            return False
        objs = self.content_objects(index)
        from .page_objects import overlap
        return not any(overlap(it["rect"], r) and not it.get("whole")
                       for it in (objs.items if objs is not None else []))

    def add_link(self, index, rect, target=None, rects=None, text_lines=False, look=None,
                 text_at=None):
        """Make rect (or rects, all acting as one; unrotated page coordinates) clickable.
        target: ("uri", address) or ("page", index), then optionally the look ("underline",
        "box", "none"; True / False = box / none) and the link's own text to write into the
        page; asked for when None. text_at: (baseline start, size) where its own text goes;
        when given, the window offers "Text to show"."""
        from . import links
        from .link_dialog import look_of
        rects = [pymupdf.Rect(r).normalize() for r in (rects or [rect])]
        if target is None:
            choice = {"text": "", "write": True} if text_at is not None else None
            target = self._ask_link(text_choice=choice, look=look or "box")
        if not target or target[0] == "delete":
            return
        how = look_of(target[2]) if len(target) > 2 else (look or "box")
        words = target[3] if len(target) > 3 else None
        text = None
        if words and text_at is not None:
            text = {"text": words, "origin": pymupdf.Point(text_at[0]), "size": text_at[1]}

        def do():
            links.add(self.doc[index], rects, target[:2], how, text, text_lines)
        self.modify(do, [index], permission=pymupdf.PDF_PERM_MODIFY if text
                    else pymupdf.PDF_PERM_ANNOTATE)
        if text:
            self._fonts_added = True
        self.statusMessage.emit(tr("Link added (Ctrl+Z undoes it)"))

    def _link_current(self, index, link):
        """(kind, value, look, text) of an existing link for the link window, the areas
        acting with it, and whether they're lines of text."""
        from . import links
        page = self.doc[index]
        grp = links.group(page, link.get("xref")) or []
        first = grp[0] if grp else {}
        look = first.get("look") or ("box" if link_border(self.doc, link.get("xref"))
                                     else "none")
        k = link.get("kind")
        value = link.get("page", 0) if k == pymupdf.LINK_GOTO else link.get("uri") or ""
        kind = "page" if k == pymupdf.LINK_GOTO else "uri"
        return (kind, value, look, first.get("text")), grp

    def edit_link(self, index, link, target=None):
        """Change where a link goes, how it looks or the text it wrote, or delete it (target
        ("delete",)). All the areas acting as one link change together."""
        from . import links
        current, grp = self._link_current(index, link)
        if target is None:
            choice = {"text": current[3], "write": True} if current[3] else None
            target = self._ask_link(current, choice)
        if not target:
            return
        page = self.doc[index]
        if not grp:
            grp = [{"xref": link.get("xref"), "under": None, "text": None, "group": None,
                    "look": None,
                    "rect": pymupdf.Rect(link["from"]) * page.derotation_matrix}]
        rects = [g["rect"] for g in grp]
        wrote = next((g["text"] for g in grp if g["text"]), None)
        origin = size = None
        if wrote:
            hit = [ln for r, ln in text_edit.text_lines(page)
                   if any(g["rect"].contains(pymupdf.Point((r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2))
                          for g in grp)]
            if hit:
                origin = pymupdf.Point(hit[0]["spans"][0]["origin"])
                size = max(s["size"] for s in hit[0]["spans"])
        on_text = any(g["under"] and g["under"][1] < g["rect"].y1 - 0.5 and
                      g["under"][3] < g["rect"].y1 - 0.5 for g in grp)
        from .link_dialog import look_of
        how = look_of(target[2]) if len(target) > 2 else current[2]
        words = target[3] if len(target) > 3 else wrote
        xrefs = {g["xref"] for g in grp}

        def do():
            pg = self.doc[index]
            mine = [ln for ln in links.read(pg) if ln["xref"] in xrefs]
            if not mine:
                raise ValueError(tr("The link is no longer on the page."))
            for g in mine:
                if not g["group"]:
                    g["text"] = None            # (a link from elsewhere wrote nothing)
            # its own text is rewritten only when it changed
            keep_text = not wrote or (words == wrote and target[0] != "delete")
            links.remove(pg, mine, keep_text=keep_text)
            if target[0] == "delete":
                return
            text = None
            if wrote and words and not keep_text and origin is not None:
                text = {"text": words, "origin": origin, "size": size}
            if text:
                links.add(pg, [], target[:2], how, text)
            else:
                gid = links.add(pg, rects, target[:2], how, None, on_text or bool(wrote),
                                [g.get("on") for g in grp])
                if wrote and keep_text:
                    # the same words stay: the new link keeps owning them
                    for ln in links.read(pg):
                        if ln["group"] == gid:
                            pg.parent.xref_set_key(ln["xref"], "KZText", links._pdf_string(wrote))
        self.modify(do, [index], permission=pymupdf.PDF_PERM_MODIFY if wrote
                    else pymupdf.PDF_PERM_ANNOTATE)
        self.statusMessage.emit(tr("Link deleted (Ctrl+Z undoes it)") if target[0] == "delete"
                                else tr("Link changed (Ctrl+Z undoes it)"))

    def remove_link_at(self, index, pt):
        """Right-click > Remove link: the link goes, what it was on stays (its own text,
        written by the link, goes with it)."""
        ln = self.link_at(index, pt)
        if ln is not None:
            self.edit_link(index, ln, ("delete",))

    def _selection_link_areas(self):
        """[(page index, rects, lines of text?, what each rect is)] for what's selected: text
        (each line), markups (each one's box) or the page's own objects (each one's box), and
        the look that suits it."""
        if self.text_sel:
            return [(i, [r for r in self.line_rects(words)], True, "text")
                    for i, words in self.text_sel], "underline"
        if self.selection is not None:
            index = self.selection[0]
            return [(index, [annotations.bounds(m) for _x, m in self.selected_models()],
                     False, "markup")], "none"
        if self.obj_sel is not None:
            index, items = self.obj_sel
            return [(index, [pymupdf.Rect(it["rect"]) for it in items], False,
                     [self._obj_on(it) for it in items])], "none"
        return [], "none"

    @staticmethod
    def _obj_on(item):
        """What a link on an Edit objects item is made on (links.ONS)."""
        return "text" if item["kind"] == "text" else "object"

    def add_link_to_selection(self):
        """Right-click > Add link...: the selected text, markups or objects become one link."""
        from . import links
        from .link_dialog import look_of
        areas, look = self._selection_link_areas()
        areas = [a for a in areas if a[1]]
        if not areas:
            self.statusMessage.emit(tr("Select text, markups or objects first"))
            return
        target = self._ask_link(look=look)
        if not target or target[0] == "delete":
            return
        how = look_of(target[2]) if len(target) > 2 else look

        def do():
            for index, rects, on_text, on in areas:
                links.add(self.doc[index], rects, target[:2], how, None, on_text, on)
        self.modify(do, [a[0] for a in areas], permission=pymupdf.PDF_PERM_ANNOTATE)
        self.clear_text_selection()
        self.statusMessage.emit(tr("Link added (Ctrl+Z undoes it)"))

    def _confirm_web(self, uri, parent=None):
        """Ask before opening uri (parent: the window to ask over, this view by default)."""
        from PySide6.QtWidgets import QCheckBox
        from . import paths
        s = paths.settings()
        if s.value("links_dont_ask", "false") == "true":
            return True
        box = QMessageBox(QMessageBox.Question, tr("Open link"),
                          tr("This document wants to open:\n\n{address}\n\nOpen it in your "
                             "browser (or email program)?").format(address=uri[:500]),
                          QMessageBox.Yes | QMessageBox.No, parent or self)
        box.setDefaultButton(QMessageBox.Yes)
        again = QCheckBox(tr("Don't ask again"))
        box.setCheckBox(again)
        if box.exec() != QMessageBox.Yes:
            return False
        if again.isChecked():
            s.setValue("links_dont_ask", "true")
        return True

    @staticmethod
    def _is_network_path(path):
        """A \\\\server\\share path, or a mapped network drive (Windows)."""
        p = str(path).replace("/", "\\")
        if p.startswith("\\\\"):
            return True
        if os.name == "nt" and len(p) >= 2 and p[1] == ":":
            try:
                import ctypes
                return ctypes.windll.kernel32.GetDriveTypeW(p[:2] + "\\") == 4   # DRIVE_REMOTE
            except (AttributeError, OSError):
                return False
        return False

    def _open_linked_file(self, path, page, encoded=True):
        """A link to another file: PDFs open here (at the page, or at the link's named
        destination); other files with the program Windows uses for them, after asking;
        programs and scripts are refused. A file that isn't where the link says is looked for
        from this document's folder (link_paths.find_moved): drawing indexes are often made on
        another person's computer, or their folders moved."""
        from PySide6.QtCore import QUrl
        from PySide6.QtGui import QDesktopServices
        from . import link_paths
        if not path:
            return
        # MuPDF hands file names back percent-encoded ("Framing%20Plan.pdf"), also for the
        # plain /F strings CAD exporters write, with "#nameddest=..." after a named destination
        path, dest = link_paths.split_link(path, encoded)
        if not path:
            return
        written = path
        if not os.path.isabs(path) and self.path:
            path = os.path.join(os.path.dirname(self.path), path)
        path = os.path.normpath(path)
        if self._is_network_path(path):
            # even checking that it exists makes Windows send your sign-in to that computer
            if QMessageBox.question(
                    self, tr("Link"),
                    (tr("This link points to a file on another computer:\n\n{path}\n\nOpening "
                        "it sends your Windows sign-in to that computer. Open it?")
                     if os.name == "nt" else
                     tr("This link points to a file on another computer:\n\n{path}\n\n"
                        "Open it?")).format(path=path),
                    QMessageBox.Yes | QMessageBox.No, QMessageBox.No) != QMessageBox.Yes:
                return
        if not link_paths.there(path):
            found = link_paths.find_moved(written, self.path)
            if found is None:
                text = tr("The linked file isn't there:\n{path}").format(path=path)
                user = link_paths.other_user(path) if sys.platform == "win32" else None
                if user:
                    text += "\n\n" + tr(
                        "The link was made on another computer or by another person: it "
                        "points into the Windows user folder of {user}, not yours.").format(
                            user=user)
                if self.path:
                    text += "\n\n" + tr(
                        "KanzonasPDF also looked for it from this document's folder, as the "
                        "link's last folders and file name, and didn't find it.")
                QMessageBox.information(self, tr("Link"), text)
                return
            self.statusMessage.emit(
                tr("Opened {found} (the link points to {path}, which isn't there)").format(
                    found=found, path=path))
            path = found
        ext = os.path.splitext(path)[1].lower()
        if ext == ".pdf":
            if dest and page < 0:
                page = link_paths.named_page(path, dest)
            self.openFileRequested.emit(path, page)
            return
        if ext in self.RISKY or ext not in self.SAFE_OPEN:
            QMessageBox.warning(self, tr("Link"),
                                tr("This link would open a program, a script or a file with "
                                   "macros, which KanzonasPDF doesn't do from a PDF:\n{path}")
                                .format(path=path))
            return
        if QMessageBox.question(self, tr("Open file"),
                                tr("This document wants to open:\n\n{path}\n\nOpen it?")
                                .format(path=path)) == QMessageBox.Yes:
            QDesktopServices.openUrl(QUrl.fromLocalFile(path))

    def open_attachment(self, page_index, key, name):
        """Open an attached file with the program Windows uses for it."""
        import tempfile
        from PySide6.QtCore import QUrl
        from PySide6.QtGui import QDesktopServices
        name = self.safe_file_name(name)
        if os.path.splitext(name)[1].lower() not in self.SAFE_OPEN:
            QMessageBox.warning(
                self, tr("Open attached file"),
                tr("{name} could be a program, a script or a file with macros. KanzonasPDF "
                   "doesn't open that kind of file from a PDF.\n\n"
                   "Use Save as and open it yourself if you trust it.").format(name=name))
            return None
        if QMessageBox.question(self, tr("Open attached file"),
                                tr("Open {name}?\n\nOnly open files from people you trust.")
                                .format(name=name)) \
                != QMessageBox.Yes:
            return None
        folder = tempfile.mkdtemp(prefix="kzattach")
        path = os.path.join(folder, name)
        with open(path, "wb") as f:
            f.write(self.attachment_data(page_index, key))
        self._mark_downloaded(path)
        QDesktopServices.openUrl(QUrl.fromLocalFile(path))
        return path

    def save_attachment(self, page_index, key, name, path=None):
        path = path or dialogs.save_file(self, tr("Save attached file"), self.safe_file_name(name))
        from .main_window import MainWindow
        if path and MainWindow._refuse_open_file(self, path):
            return None
        if path:
            with open(path, "wb") as f:
                f.write(self.attachment_data(page_index, key))
        return path

    def delete_attachment(self, page_index, key):
        if page_index is None:
            self.modify(lambda: self.doc.embfile_del(key), [], permission=pymupdf.PDF_PERM_ANNOTATE)
        else:
            page = self.doc[page_index]
            self.clear_selection()
            self.modify(lambda: page.delete_annot(page.load_annot(key)), [page_index], permission=pymupdf.PDF_PERM_ANNOTATE)

    def place_stamp(self, index, pt):
        from . import stamps
        props = self.tool_props("stamp")
        label = props.get("label") or ""
        if not label.startswith(stamps.FORM_PREFIX):
            self._create(index, {"kind": "stamp", "props": props,
                                 "rect": self.stamp_rect(index, pt)})
            return
        values = stamps.ask_form_values(self, label)        # PO #, date ordered, ...
        if values is None:
            return
        page = self.doc[index]
        self._create(index, {"kind": "stamp", "props": props, "detail": "\n".join(values),
                             "rect": self._form_stamp_rect(page, label, values, props,
                                                           pymupdf.Point(pt) * page.rotation_matrix)})

    @staticmethod
    def _form_stamp_rect(page, label, values, props, center):
        """Unrotated rect for a fill-in stamp centered on a display point, sized to its text."""
        from . import stamps
        png, aspect = stamps.render_form(stamps.form_fields(label), values,
                                         props.get("stroke") or "#c00000")
        img = QImage.fromData(png)
        w = img.width() / stamps.SCALE * 0.75 * DocumentView.PREVIEW_SCALE["stamp"]
        h = w * aspect
        disp = pymupdf.Rect(center.x - w / 2, center.y - h / 2, center.x + w / 2, center.y + h / 2)
        return disp * page.derotation_matrix

    def apply_ink(self, index, pts):
        self._create(index, {"kind": "ink", "props": self.tool_props("ink"),
                             "strokes": [pts], "rect": pymupdf.Rect()})

    def apply_point_tool(self, index, tool, pt):
        page = self.doc[index]
        if tool == "attach":
            self.attach_file(index, pt)
            return
        if tool == "note":
            text, ok = dialogs.get_text(self, tr("Sticky note"), tr("Note:"))
            if not ok or not text.strip():
                return
            self._create(index, {"kind": "note", "props": self.tool_props("note"),
                                 "rect": pymupdf.Rect(pt, pt + (20, 20)), "text": text})
        elif tool == "eraser":
            target = self._annot_at(page, pt, self._hit_tol())
            if target is None:
                return
            xref = target.xref
            target = None
            self.clear_selection()
            from . import pdf_speed
            renumber = self._counts_after_delete(index, [xref])     # (counts.py)

            def do():
                pdf_speed.delete_many(page, [xref])
                for i, changes in renumber.items():
                    pg = self.doc[i]
                    annotations.replace_many(pg, changes)
                    del pg
            self.modify(do, sorted({index} | set(renumber)),
                        permission=pymupdf.PDF_PERM_ANNOTATE)

    # ---- hit testing --------------------------------------------------------------
    @staticmethod
    def _seg_dist(p, a, b):
        ax, ay, bx, by = a[0], a[1], b[0], b[1]
        dx, dy = bx - ax, by - ay
        L = dx * dx + dy * dy
        t = 0 if L == 0 else max(0, min(1, ((p.x - ax) * dx + (p.y - ay) * dy) / L))
        cx, cy = ax + t * dx, ay + t * dy
        return ((p.x - cx) ** 2 + (p.y - cy) ** 2) ** 0.5

    @classmethod
    def _near_path(cls, p, pts, tol, shot=None, k=0):
        """Some piece of the line through pts (a list of (x, y)) passes within tol of p.
        A long one (an arc, a bent line, a pen stroke: hundreds of points) is measured in
        one step, from its points as an array kept with the hit test's shot (stroke k):
        a piece at a time in Python, 80 arcs under the pointer took 28 ms a move."""
        n = len(pts)
        if n < 24:
            return any(cls._seg_dist(p, pts[k], pts[k + 1]) <= tol for k in range(n - 1))
        import numpy as np
        kept = getattr(shot, "arrays", None) if shot is not None else None
        a = kept.get(k) if kept is not None else None
        if a is None:
            a = np.asarray(pts, dtype=float)[:, :2]
            if isinstance(shot, _AnnotShot):
                if shot.arrays is None:
                    shot.arrays = {}
                shot.arrays[k] = a
        d = a[1:] - a[:-1]
        L = (d * d).sum(axis=1)
        w = (p.x - a[:-1, 0]) * d[:, 0] + (p.y - a[:-1, 1]) * d[:, 1]
        t = np.clip(np.divide(w, L, out=np.zeros_like(w), where=L != 0), 0, 1)
        cx = a[:-1, 0] + t * d[:, 0]
        cy = a[:-1, 1] + t * d[:, 1]
        return bool((((p.x - cx) ** 2 + (p.y - cy) ** 2) ** 0.5 <= tol).any())

    @classmethod
    def _annot_hit(cls, annot, pt, tol=4.0):
        """Precise hit test: strokes must be clicked near the line, not anywhere in their box."""
        t = annot.type[0]
        if t == pymupdf.PDF_ANNOT_POPUP:
            return False
        if (annot.flags or 0) & (pymupdf.PDF_ANNOT_IS_LOCKED | pymupdf.PDF_ANNOT_IS_HIDDEN):
            return False                   # locked / hidden: clicks go through to what's below
        if not (+annot.rect + (-tol, -tol, tol, tol)).contains(pt):
            return False
        width = (annot.border or {}).get("width") or 1
        tol = tol + width
        if t == pymupdf.PDF_ANNOT_INK:
            for k, stroke in enumerate(annot.vertices or []):
                if len(stroke) == 1 and cls._seg_dist(pt, stroke[0], stroke[0]) <= tol:
                    return True
                if cls._near_path(pt, stroke, tol, annot, k):
                    return True
            return False
        if t == pymupdf.PDF_ANNOT_LINE:
            # a dimension (/LL): its extension lines, dimension line and label
            ll = getattr(annot, "leader", None)
            if ll is None:
                from . import dimensions
                ll = dimensions.leader(annot)
            if ll:
                from . import dimensions
                return dimensions.hit(pt, annot.vertices or [], ll, tol, cls._seg_dist)
        if t in (pymupdf.PDF_ANNOT_LINE, pymupdf.PDF_ANNOT_POLY_LINE):
            v = annot.vertices or []
            clouds = (annot.border or {}).get("clouds", 0) or 0
            if t == pymupdf.PDF_ANNOT_POLY_LINE and clouds > 0:
                tol += clouds * 4 + width / 2      # an open cloud: its bumps are on it too
            return cls._near_path(pt, v, tol, annot)
        if t in (pymupdf.PDF_ANNOT_HIGHLIGHT, pymupdf.PDF_ANNOT_UNDERLINE,
                 pymupdf.PDF_ANNOT_STRIKE_OUT, pymupdf.PDF_ANNOT_SQUIGGLY):
            v = annot.vertices or []
            for k in range(0, len(v) - 3, 4):
                if pymupdf.Quad(v[k:k + 4]).rect.contains(pt):
                    return True
            return False
        if t in (pymupdf.PDF_ANNOT_SQUARE, pymupdf.PDF_ANNOT_CIRCLE, pymupdf.PDF_ANNOT_POLYGON):
            return cls._shape_hit(annot, pt, tol, width)
        return annot.rect.contains(pt)

    @staticmethod
    def _is_space(annot):
        """A space (spaces.py): picked by its outline only, filled as it is, so a press
        inside it draws or selects what's in the room."""
        try:
            return spaces.is_space(annot.parent.parent, annot.xref)
        except Exception:
            return False

    @classmethod
    def _shape_hit(cls, annot, pt, tol, width):
        """Rectangles, ellipses and polygons (clouds, areas): a filled one is hit anywhere
        inside, an unfilled one only near its outline (or on its measurement label), so a
        press inside a room outline draws or selects what's in the room, like Bluebeam."""
        t = annot.type[0]
        filled = bool((annot.colors or {}).get("fill"))
        rd = cls._annot_rd(annot)
        cloud = (annot.border or {}).get("clouds", 0) or 0
        if t == pymupdf.PDF_ANNOT_POLYGON:
            v = annot.vertices or []
            if len(v) < 2:
                return annot.rect.contains(pt)
            inside = cls._in_polygon(pt, v)
            if filled and inside and not cls._is_space(annot):
                return True
            d = min(cls._seg_dist(pt, v[k], v[(k + 1) % len(v)]) for k in range(len(v)))
            # cloud bumps lie outside the outline, up to the /RD margin
            if d <= tol or (not inside and cloud and d <= tol + max(rd)):
                return True
        else:
            r = annot.rect
            inner = pymupdf.Rect(r.x0 + rd[0], r.y0 + rd[1], r.x1 - rd[2], r.y1 - rd[3])
            if t == pymupdf.PDF_ANNOT_SQUARE:
                if filled and inner.contains(pt):
                    return True
                hole = inner + (tol, tol, -tol, -tol)
                if hole.is_empty or not hole.contains(pt):
                    return True
            else:
                cx, cy = (inner.x0 + inner.x1) / 2, (inner.y0 + inner.y1) / 2
                a, b = max(inner.width / 2, 1e-6), max(inner.height / 2, 1e-6)
                dx, dy = pt.x - cx, pt.y - cy
                k = ((dx / a) ** 2 + (dy / b) ** 2) ** 0.5
                if filled and k <= 1:
                    return True
                # distance to the ellipse along the ray from its center
                d = abs(1 - 1 / k) * (dx * dx + dy * dy) ** 0.5 if k else min(a, b)
                if d <= tol or (k > 1 and cloud and d <= tol + max(rd)):
                    return True
        return cls._label_hit(annot, pt, tol)

    @staticmethod
    def _in_polygon(pt, v):
        inside = False
        for k in range(len(v)):
            (x0, y0), (x1, y1) = v[k - 1], v[k]
            if (y0 > pt.y) != (y1 > pt.y) and \
                    pt.x < x0 + (pt.y - y0) * (x1 - x0) / (y1 - y0):
                inside = not inside
        return inside

    @staticmethod
    def _label_hit(annot, pt, tol):
        """The point is on an area / perimeter / volume measurement's label."""
        doc = annot.parent.parent
        try:
            typ, val = doc.xref_get_key(annot.xref, annotations.KZ_KEY)
            stored = json.loads(val) if typ == "string" else {}
        except (ValueError, RuntimeError):
            return False
        kind = stored.get("kind")
        content = annot.info.get("content", "")
        if kind not in annotations.CLOSED_MEASURES or ": " not in content or not annot.vertices:
            return False
        from . import measure
        page = annot.parent
        anchor, _angle = measure.label_anchor(kind, annot.vertices, page)
        size = float(stored.get("props", {}).get("fontsize", 9))
        lines = content.split(": ", 1)[1].split(", ")
        w = max(pymupdf.get_text_length(s, fontname="helv", fontsize=size) for s in lines) / 2 + 2
        h = size * 1.2 * len(lines) / 2 + 1
        if page.rotation % 180:
            w, h = h, w
        return abs(pt.x - anchor.x) <= w + tol and abs(pt.y - anchor.y) <= h + tol

    @classmethod
    def _annot_at(cls, page, pt, tol=4.0):
        """Smallest annotation actually under the point (so big shapes don't swallow clicks)."""
        hits = [an for an in annotations.each_annot(page)
                if not an.irt_xref and cls._annot_hit(an, pt, tol)]
        if not hits:
            return None
        return min(hits, key=lambda an: an.rect.get_area())

    def _annot_boxes(self, index):
        """[(rect, xref)] of a page's annotations, cached until the page changes, so moving
        the mouse over a page with thousands of markups doesn't load every one of them."""
        key = ("annotx", index)
        boxes = self._card_cache.get(key)
        if boxes is None:
            page = self.doc[index]              # keep the Page alive while reading its annots
            shots = {}
            off = markup_layers.hidden(self.doc)    # (a markup on a hidden layer isn't shown)
            for a in annotations.each_annot(page):
                if a.type[0] != pymupdf.PDF_ANNOT_POPUP and not (
                        off and markup_layers.layer_of(self.doc, a.xref) in off):
                    shots[a.xref] = _AnnotShot(a)
            # plain numbers: building and testing pymupdf.Rect objects is slow in Python
            boxes = [(tuple(shot.rect), x) for x, shot in shots.items()]
            self._card_cache[key] = boxes
            self._card_cache[("annothit", index)] = shots
        return boxes

    def _hit_tol(self):
        """How near (in page points) a press must be to a markup's line: 4 screen pixels."""
        return 4.0 / max(self.zoom, 0.05)

    def _annot_shot_under(self, index, pt, tol=None):
        """The markup _annot_at would find at pt, as an _AnnotShot (or None). Only the
        markups whose box is near the point are tested, each from what was read of it the
        first time it was near (loading a markup walks the page's list of them: 6 ms each
        with 5,000). The last answer is kept: one mouse move asks several times."""
        if tol is None:
            tol = self._hit_tol()
        boxes = self._annot_boxes(index)
        key = (id(self.doc), index, pt.x, pt.y, tol)
        memo = getattr(self, "_annot_memo", None)
        if memo is not None and memo[0] == key and memo[1] is boxes:
            return memo[2]
        px, py = pt.x, pt.y
        near = [x for (x0, y0, x1, y1), x in boxes
                if x0 - tol <= px <= x1 + tol and y0 - tol <= py <= y1 + tol]
        linked = self.threads(index).links if near else None
        if linked:                      # (replies and statuses go with their markup)
            near = [x for x in near if x not in linked]
        page = self.doc[index]
        shots = self._card_cache.setdefault(("annothit", index), {})
        missing = [x for x in near if x not in shots or not shots[x].decided(pt, tol)]
        if missing:
            for x, an in annotations.load_annots(page, missing).items():
                shot = shots.get(x)
                if shot is None:
                    shot = shots[x] = _AnnotShot(an)
                shot.fill(an)
        hits = []
        for x in near:
            shot = shots.get(x)
            if shot is None:
                continue
            shot.parent = page              # (what the measurement label test reads)
            try:
                if self._annot_hit(shot, pt, tol):
                    hits.append(shot)
            finally:
                shot.parent = None
        best = min(hits, key=lambda an: an.rect.get_area()) if hits else None
        self._annot_memo = (key, boxes, best)
        return best

    def _annot_under(self, index, pt, tol=None):
        """Like _annot_at, but loads only the annotation found (see _annot_shot_under).
        Returns (page, annot): keep the page alive while using the annot."""
        shot = self._annot_shot_under(index, pt, tol)
        page = self.doc[index]
        return page, (page.load_annot(shot.xref) if shot is not None else None)

    def annot_at(self, index, pt):
        """xref of the annotation under pt, or None. (Returns an id, not an Annot: an Annot
        becomes unusable once its Page object is garbage collected.)"""
        if not self.show_markups:
            return None
        if not (self.show_page_markups and self.show_outside):
            cb = self.doc[index].cropbox
            on_page = 0 <= pt.x <= cb.width and 0 <= pt.y <= cb.height
            if not (self.show_page_markups if on_page else self.show_outside):
                return None
        shot = self._annot_shot_under(index, pt)
        return shot.xref if shot is not None else None

    def _shot_label(self, index, shot):
        if shot.label is None:
            page = self.doc[index]
            a = page.load_annot(shot.xref)
            if not shot.full:
                shot.fill(a)
            model = annotations.read(a)
            shot.label = annotations.LABELS.get(model["kind"], a.type[1]) if model \
                else a.type[1]
        return shot.label

    def annot_label(self, index, pt):
        """The kind of markup under pt ("Cloud", "Highlight"...), or ""."""
        shot = self._annot_shot_under(index, pt)
        return "" if shot is None else self._shot_label(index, shot)

    def annot_tooltip(self, index, pt):
        shot = self._annot_shot_under(index, pt)
        if shot is None:
            return ""
        label = self._shot_label(index, shot)       # (reads the rest of it too)
        content = shot.info.get("content", "")
        return f"{label}: {content}" if content else label

    @staticmethod
    def _annot_in_box(annot, box):
        """For drag-erase: the annotation lies entirely inside the box,
        or (for pen strokes and lines) any of its points is inside."""
        if annot.type[0] == pymupdf.PDF_ANNOT_POPUP or (annot.flags or 0) & (
                pymupdf.PDF_ANNOT_IS_LOCKED | pymupdf.PDF_ANNOT_IS_HIDDEN) or annot.irt_xref:
            return False                # (a reply goes with its markup)
        if box.contains(annot.rect):
            return True
        if annot.type[0] in (pymupdf.PDF_ANNOT_INK, pymupdf.PDF_ANNOT_LINE,
                             pymupdf.PDF_ANNOT_POLY_LINE):
            pts = annot.vertices or []
            if pts and isinstance(pts[0], list):
                pts = [p for stroke in pts for p in stroke]
            return any(box.contains(pymupdf.Point(p)) for p in pts)
        return False

    # ---- Arrange > Group / Ungroup, Flip (1.12) --------------------------------------------
    def can_group(self):
        """Two or more markups selected that aren't already one group, or two or more of the
        drawing's own shapes, pictures and groups that can be one (group_problem)."""
        return self.group_problem() is None

    def group_problem(self):
        """Why Group can't group what's selected (shown as its tooltip; "" when there's
        nothing to say: nothing selected, the file read only), or None when it can. A PDF
        keeps markups and the page's own drawing apart: the two together can't be one group
        (the owner chose that, 12 Nov: Group stays grayed for a mix, saying why)."""
        if self.read_only:
            return ""
        objs = self.obj_sel[1] if self.obj_sel is not None else []
        if self.selection is not None and objs:
            return tr("Markups and the page's own objects can't be one group: group the "
                      "markups, or the page's objects, on their own.")
        if self.selection is not None:
            xrefs = self.selected_xrefs()
            if len(xrefs) < 2:
                return tr("Select two or more markups to group them.")
            t = self.threads(self.selection[0])
            if len({t.group_primary(x) for x in xrefs}) <= 1:
                return tr("The selected markups are already one group.")
            return None
        if not objs:
            return ""
        index = self.obj_sel[0]
        key = (getattr(self, "_gen", 0), id(self.doc), index,
               tuple((it["kind"], it["n"]) for it in objs))
        cached = getattr(self, "_group_problem", None)
        if cached is None or cached[0] != key:
            from . import page_objects
            have = self._obj_cache.get(index)
            if have is None and any(it["kind"] != "text" for it in objs):
                have = self.content_objects(index)
            cached = self._group_problem = (key, page_objects.group_problem(have, objs))
        return cached[1]

    def can_ungroup(self):
        if self.read_only:
            return False
        if self.obj_sel is not None and self.selection is None:
            return any(it["kind"] == "group" for it in self.obj_sel[1])
        if self.selection is None:
            return False
        t = self.threads(self.selection[0])
        return any(x in t.groups or len(t.group(x)) > 1 for x in self.selected_xrefs())

    def group_selection(self):
        """Group the selected markups (as one group: groups among them are merged), the first
        selected the group's primary (PDF 1.6 groups: /IRT and /RT /Group, which Acrobat
        reads as a group too). One undo step."""
        if not self.can_group():
            return False
        if self.selection is None:
            return self.group_objects()
        index, xrefs = self.selection[0], self.selected_xrefs()
        primary = xrefs[0]

        def do():
            for x in xrefs:
                annotations.set_group_link(self.doc, x, None if x == primary else primary)
        self.modify(do, [index], permission=pymupdf.PDF_PERM_ANNOTATE)
        self._set_selection(index, xrefs)
        self.statusMessage.emit(tr("{n} markups grouped").format(n=len(xrefs)))
        return True

    def ungroup_selection(self):
        if not self.can_ungroup():
            return False
        if self.selection is None:
            self.ungroup_objects()
            return True
        index, xrefs = self.selection[0], self.selected_xrefs()

        def do():
            for x in xrefs:
                if annotations.group_link(self.doc, x):
                    annotations.set_group_link(self.doc, x, None)
        self.modify(do, [index], permission=pymupdf.PDF_PERM_ANNOTATE)
        self._set_selection(index, xrefs)           # (still selected, each on its own now)
        self.statusMessage.emit(tr("Ungrouped"))
        return True

    def group_objects(self):
        """Group the selected shapes, pictures, groups and text of the page's own drawing into
        one group (a Form XObject: page_objects.group; the text written again inside it),
        selected afterwards. One undo step."""
        from . import page_objects
        index, items = self.obj_sel
        ns = [it["n"] for it in items if it["kind"] != "text"]
        lines = [ln for it in items if it["kind"] == "text" for _r, ln in it["lines"]]
        made = {}
        before = self._obj_cache.get(index)
        # (grouping draws everything where it was: the text too, unless text is put in it)
        note = None if lines else self._sheet_note_kept(
            index, [it for it in items if it["kind"] != "group"])

        def do():
            made["xref"], used, made["objs"] = page_objects.group(
                self.doc[index], ns, lines, before)
            if any(u.startswith("KZ") for u in used):
                self._fonts_added = True
            self._keep_sheet_note(index, note)
        self.obj_sel = None
        if not self.modify(do, [index]) or "xref" not in made:
            self._reselect_objects(index, items)
            return False
        self._obj_cache.pop(index, None)
        if isinstance(made["objs"], page_objects.Objects):
            # worked out from the page's objects as read before (reading a big sheet
            # again took seconds)
            self._obj_cache[index] = made["objs"]
            _set_aside(made["objs"])
        objs = self.content_objects(index)
        mine = [it for it in (objs.items if objs else [])
                if it["kind"] == "group" and it.get("xref") == made["xref"]]
        self.select_objects(index, mine)
        self.pages[index].update()
        self.selectionChanged.emit()
        self.statusMessage.emit(tr("{n} objects grouped (Ctrl+Z undoes it)").format(
            n=len(items)))
        return True

    def flip_selection(self, horizontal=True):
        """Mirror what's selected (markups, or the drawing's objects with Edit objects) across
        its middle as the page is shown: left for right (horizontal) or top for bottom; a
        group flips as one. One undo step (CAD mode's Mirror, two clicks fewer)."""
        what = self.cad_targets()
        if what is None or self.read_only:
            return False
        kind, index, items = what
        page = self.doc[index]
        pts = [pymupdf.Point(p) * page.rotation_matrix
               for line in self.cad_outlines(index, kind, items) for p in line]
        if not pts:
            return False
        xs, ys = [p.x for p in pts], [p.y for p in pts]
        mid = pymupdf.Point((min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2)     # (as shown)
        a, b = (mid - (0, 1), mid + (0, 1)) if horizontal else (mid - (1, 0), mid + (1, 0))
        from .cad_commands import mirror
        m = mirror(a * page.derotation_matrix, b * page.derotation_matrix)
        if m is None:
            return False
        self.cad_apply(tr("Flipped horizontally") if horizontal else tr("Flipped vertically"),
                       m)
        return True

    # ---- selecting and editing existing annotations ----------------------------
    def select_xref(self, index, xref, add=False):
        """Select one annotation. add=True (Ctrl+click) adds it to / removes it from the
        selection instead; the first one selected stays the alignment reference. A reply or
        review status selects the markup it belongs to."""
        if xref:
            xref = self.thread_root(index, xref)
        group = self.threads(index).group(xref) if xref else [xref]
        if add and self.selection is not None and self.selection[0] == index and xref:
            xrefs = self.selected_xrefs()
            if xref in xrefs:                   # (a group comes off, or goes on, whole)
                xrefs = [x for x in xrefs if x not in group]
            else:
                xrefs += [x for x in group if x not in xrefs]
            self._set_selection(index, xrefs)
            return True
        if len(group) > 1:                      # a grouped markup: its whole group
            self._set_selection(index, group)
            return self.selection is not None
        page = self.doc[index]
        annot = page.load_annot(xref) if xref else None
        if annot is not None and (annot.flags or 0) & pymupdf.PDF_ANNOT_IS_LOCKED:
            annot = None                # locked: it can't be selected (nor moved or deleted)
        model = annotations.read(annot) if annot else None
        old = self.selection
        self.selection = (index, xref) if model else None
        self.selected_model = model
        self.extra = []
        self._note_picks()
        for i in {index, old[0] if old else index}:
            if 0 <= i < len(self.pages):
                self.pages[i].update()
        self.selectionChanged.emit()
        return model is not None

    def _set_selection(self, index, xrefs):
        """Select these xrefs (in order) on one page; unreadable ones are skipped (a reply or
        status: the markup it belongs to)."""
        page = self.doc[index]
        t = self.threads(index)
        if t.links:
            xrefs = list(dict.fromkeys(t.root(x) for x in xrefs))
        if t.groups:                            # (a grouped markup brings its group)
            xrefs = list(dict.fromkeys(y for x in xrefs for y in t.group(x)))
        keep, first = [], None
        found = annotations.load_annots(page, xrefs)
        for x in xrefs:
            try:
                m = annotations.read(found[x]) if x in found else None
            except Exception:
                m = None
            if m is not None and x not in keep:
                keep.append(x)
                first = first or m
        old = self.selection
        if not keep:
            self.selection, self.selected_model, self.extra = None, None, []
        else:
            self.selection = (index, keep[0])
            self.selected_model = first
            self.extra = keep[1:]
        self._note_picks()
        for i in {index, old[0] if old else index}:
            if 0 <= i < len(self.pages):
                self.pages[i].update()
        self.selectionChanged.emit()

    def selected_xrefs(self):
        if self.selection is None:
            return []
        return [self.selection[1]] + list(self.extra)

    def selected_models_to_paint(self):
        """selected_models() for painting: read again only when the selection or the document
        changed (with thousands selected, reading them on every repaint took most of a
        second, and the pointer lagged). Read only: change the models of selected_models()."""
        key = (getattr(self, "_gen", 0), id(self.doc), self.selection, tuple(self.extra))
        cached = getattr(self, "_paint_models", None)
        if cached is None or cached[0] != key:
            cached = self._paint_models = (key, self.selected_models())
        return cached[1]

    def selected_models(self):
        """[(xref, model)] for everything selected, first-selected first."""
        if self.selection is None:
            return []
        page = self.doc[self.selection[0]]
        out = []
        xrefs = self.selected_xrefs()
        found = annotations.load_annots(page, xrefs)
        for x in xrefs:
            try:
                m = annotations.read(found[x]) if x in found else None
            except Exception:
                m = None
            if m is not None:
                out.append((x, m))
        return out

    @classmethod
    def _annot_geometry(cls, annot):
        """(lines, closed outline or None, filled) of a markup, for CAD selection regions:
        the lines it draws (or its box), and for rectangles, ellipses and polygons the outline
        whose inside a crossing region can be on."""
        t = annot.type[0]
        v = annot.vertices or []
        r = annot.rect
        box = [[r.tl, r.tr, r.br, r.bl, r.tl]]
        if t == pymupdf.PDF_ANNOT_INK and v:
            return [list(s) for s in v], None, False
        if t in (pymupdf.PDF_ANNOT_LINE, pymupdf.PDF_ANNOT_POLY_LINE) and v:
            return [list(v)], None, False
        if t in (pymupdf.PDF_ANNOT_HIGHLIGHT, pymupdf.PDF_ANNOT_UNDERLINE,
                 pymupdf.PDF_ANNOT_STRIKE_OUT, pymupdf.PDF_ANNOT_SQUIGGLY) and v:
            quads = [pymupdf.Quad(v[k:k + 4]).rect for k in range(0, len(v) - 3, 4)]
            return [[q.tl, q.tr, q.br, q.bl, q.tl] for q in quads], "quads", True
        if t not in (pymupdf.PDF_ANNOT_SQUARE, pymupdf.PDF_ANNOT_CIRCLE,
                     pymupdf.PDF_ANNOT_POLYGON):
            return box, "box", True
        filled = bool((annot.colors or {}).get("fill"))
        if t == pymupdf.PDF_ANNOT_POLYGON and len(v) >= 2:
            outline = list(v) + [v[0]]
        else:
            rd = cls._annot_rd(annot)
            inner = pymupdf.Rect(r.x0 + rd[0], r.y0 + rd[1], r.x1 - rd[2], r.y1 - rd[3])
            if t == pymupdf.PDF_ANNOT_SQUARE:
                outline = [inner.tl, inner.tr, inner.br, inner.bl, inner.tl]
            else:
                cx, cy = (inner.x0 + inner.x1) / 2, (inner.y0 + inner.y1) / 2
                a, b = inner.width / 2, inner.height / 2
                outline = [(cx + a * math.cos(k * math.pi / 24),
                            cy + b * math.sin(k * math.pi / 24)) for k in range(49)]
        return [outline], "outline", filled

    @classmethod
    def _annot_picked(cls, annot, region, crossing):
        """A CAD selection region (page_objects.Box or Lasso) takes this markup: a window one
        lying entirely inside it; a crossing one also when its line or outline runs through
        the region, or the region is on its filling, its highlighted words, or (text boxes,
        notes, stamps and the like) anywhere on it."""
        from .page_objects import Box, overlap
        if not overlap(annot.rect + (-1, -1, 1, 1), region.bounds):
            return False
        lines, closed, filled = cls._annot_geometry(annot)
        if region.contains_rect(annot.rect) if isinstance(region, Box) else \
                region.contains_lines(lines):
            return True
        if not crossing:
            return False
        if region.touches_lines(lines):
            return True
        if closed in ("box", "quads") or filled:
            inner = pymupdf.Point(region.inner_point())
            return any(cls._in_polygon(inner, line[:-1]) for line in lines)
        return False

    @staticmethod
    def _annot_rd(annot):
        """The markup's /RD margins (cloud bumps, line width) as [left, top, right, bottom]."""
        try:
            typ, val = annot.parent.parent.xref_get_key(annot.xref, "RD")
            rd = [float(x) for x in val.strip("[]").split()] if typ == "array" else []
        except (ValueError, RuntimeError):
            rd = []
        return rd if len(rd) == 4 else [0.0] * 4

    def cad_select_region(self, index, region, crossing=False, remove=False):
        """CAD mode, Select tool: a window (a box dragged left to right, or a lasso drawn
        rightward) takes the markups lying entirely inside it, a crossing one (leftward) the
        ones it touches; region is a page_objects.Box or Lasso. They are added to what's
        selected (Shift: taken out of it). A region that takes no markups takes text the
        same way: characters inside it, or touched. Returns what it took."""
        found = self.cad_markups_in(index, region, crossing)
        if found:
            have = self.selected_xrefs() if self.selection is not None and \
                self.selection[0] == index else []
            if remove:
                self._set_selection(index, [x for x in have if x not in found])
            else:
                self._set_selection(index, have + [x for x in found if x not in have])
            return "markups"
        words = self.cad_text(index, region, crossing)
        have = [ws for i, ws in (self.text_sel or []) if i == index]
        have = set(have[0]) if have else set()
        took = set(words)
        keep = have - took if remove else have | took
        self.set_text_selection(index, [w for w in self._words(index) if w in keep])
        return "text" if words else None

    def cad_markups_in(self, index, region, crossing=False):
        """The markups (xrefs) a CAD region takes: entirely inside a window, touched by a
        crossing one."""
        page = self.doc[index]
        found = []
        if self.show_markups:
            for an in annotations.each_annot(page):
                if an.type[0] == pymupdf.PDF_ANNOT_POPUP or (an.flags or 0) & (
                        pymupdf.PDF_ANNOT_IS_LOCKED | pymupdf.PDF_ANNOT_IS_HIDDEN):
                    continue
                if self._annot_picked(an, region, crossing) and annotations.read(an) is not None:
                    found.append(an.xref)
        return found

    def cad_fields_in(self, index, region, crossing=False):
        """The form fields (xrefs) a CAD region takes: entirely inside a window, touched by a
        crossing one (a signature field placed on a drawing, the owner, 1 Dec 2026)."""
        from .page_objects import Box, overlap
        found = []
        for w in self.doc[index].widgets():
            r = pymupdf.Rect(w.rect)
            if not overlap(r + (-1, -1, 1, 1), region.bounds):
                continue
            corners = [(r.x0, r.y0), (r.x1, r.y0), (r.x1, r.y1), (r.x0, r.y1), (r.x0, r.y0)]
            if region.contains_rect(r) if isinstance(region, Box) else \
                    region.contains_lines([corners]):
                found.append(w.xref)
            elif crossing and region.touches_rect(r):
                found.append(w.xref)
        return found

    def _field_preview_steps(self, index, region, crossing):
        """The form fields part of cad_preview_steps: their boxes, as they'd be taken."""
        page = self.doc[index]
        rects = {w.xref: pymupdf.Rect(w.rect) for w in page.widgets()}
        for x in self.cad_fields_in(index, region, crossing):
            r = rects[x]
            yield [[r.tl, r.tr, r.br, r.bl, r.tl]], []

    def cad_preview(self, index, region, crossing=False, limit=3000):
        """What a CAD region would take if finished now, for the live highlight while it's
        drawn: (outlines [[Point...]], text rects) in page coordinates, at most limit
        outlines."""
        out, rects = [], []
        for lines, more in self.cad_preview_steps(index, region, crossing):
            out += lines
            rects += more
            if len(out) >= limit:
                break
        return out[:limit], rects

    def cad_preview_steps(self, index, region, crossing=False):
        """cad_preview a little at a time: yields (outlines, text rects) for each thing looked
        at (often nothing), so the highlight can be worked out in short slices."""
        if self.tool == "select":
            took = False
            for lines, _r in self._markup_preview_steps(index, region, crossing):
                took = took or bool(lines)
                yield lines, []
            yield from self._field_preview_steps(index, region, crossing)
            if not took:
                yield [], self.line_rects(self.cad_text(index, region, crossing))
            return
        from .page_objects import overlap
        yield from self._markup_preview_steps(index, region, crossing)    # (the markups too)
        yield from self._field_preview_steps(index, region, crossing)     # (form fields)
        objs = self.content_objects(index)
        for it, taken in (objs.pick_steps(region, crossing) if objs is not None else ()):
            yield (self.object_lines(index, it) if taken else []), []
        for it in self.text_objects(index):
            if overlap(it["rect"], region.bounds) and (
                    region.contains_rect(it["rect"]) or crossing and any(
                        region.touches_rect(r) for r, _ln in it["lines"])):
                r = it["rect"]
                yield [[r.tl, r.tr, r.br, r.bl, r.tl]], []

    def _markup_preview_steps(self, index, region, crossing):
        """The markups part of cad_preview_steps: one step per markup (with thousands on a
        page, reading them all in one step froze the pointer for over a second)."""
        if not self.show_markups:
            return
        page = self.doc[index]              # (kept alive while its markups are read)
        shown = 0
        for an in annotations.each_annot(page):
            lines = []
            if shown < 3000 and an.type[0] != pymupdf.PDF_ANNOT_POPUP and not (an.flags or 0) & (
                    pymupdf.PDF_ANNOT_IS_LOCKED | pymupdf.PDF_ANNOT_IS_HIDDEN) and \
                    self._annot_picked(an, region, crossing):
                m = annotations.read(an)
                if m is not None:
                    lines = self.cad_outlines(index, "markups", [(an.xref, m)])
                    shown += 1
            yield lines, []

    def cad_text(self, index, region, crossing=False):
        """The characters a CAD region takes: inside a window, touched by a crossing one."""
        from .page_objects import overlap
        out = []
        for w in self._words(index):
            r = pymupdf.Rect(w[:4])
            if not overlap(r, region.bounds):
                continue
            if region.touches_rect(r) if crossing else region.contains_rect(r):
                out.append(w)
        return out

    def select_in_box(self, index, box, add=False):
        """Select the markups lying entirely inside box. Returns how many."""
        page = self.doc[index]
        found = []
        for an in annotations.each_annot(page):
            if an.type[0] == pymupdf.PDF_ANNOT_POPUP or (an.flags or 0) & (
                    pymupdf.PDF_ANNOT_IS_LOCKED | pymupdf.PDF_ANNOT_IS_HIDDEN):
                continue
            if box.contains(an.rect) and annotations.read(an) is not None:
                found.append(an.xref)
        if add and self.selection is not None and self.selection[0] == index:
            found = self.selected_xrefs() + [x for x in found if x not in self.selected_xrefs()]
        if found:
            self._set_selection(index, found)
        fields = [w.xref for w in page.widgets() if box.contains(w.rect)]
        self.take_fields(index, fields, add)
        return len(found) + len(fields)

    def take_fields(self, index, xrefs, add=False):
        """Form fields a selection box took (with Select or Edit objects, the owner, 1 Dec
        2026: a box didn't take a signature field): kept in cad_fields, the first one shown
        selected when nothing else is; Delete takes them all away."""
        had = [f for f in self.cad_fields if f[0] == index] if add else []
        keep = had + [(index, x) for x in xrefs if (index, x) not in had]
        if keep and self.selection is None and self.obj_sel is None:
            r = self.doc[index].load_widget(keep[0][1]).rect
            self.select_field_at(index, pymupdf.Point((r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2))
        self.cad_fields = tuple(keep)

    def reveal(self, index, xref):
        """Scroll to an annotation and select it (used by the markups list). A locked one
        is only shown: it can't be selected, so it can't be moved, resized or deleted."""
        page = self.doc[index]
        try:
            annot = page.load_annot(xref)
            r = annot.rect * page.rotation_matrix
            locked = bool((annot.flags or 0) & pymupdf.PDF_ANNOT_IS_LOCKED)
        except Exception:
            return
        self.goto_page(index, max(0, r.y0 * self.zoom - self.viewport().height() / 3),
                       remember=True)
        if locked:
            self.clear_selection()
            self.statusMessage.emit(self.locked_note())
            return
        if self.tool != "select":
            self.selectToolRequested.emit()
        self.select_xref(index, xref)

    @staticmethod
    def locked_note():
        return tr("This markup is locked. Untick Lock in the Objects panel (or use Arrange > "
                  "Unlock all markups) to move, resize or delete it.")

    def markup_locked(self, index, xref):
        """True when annotation xref on page index is locked."""
        try:
            page = self.doc[index]
            return bool((page.load_annot(xref).flags or 0) & pymupdf.PDF_ANNOT_IS_LOCKED)
        except Exception:
            return False

    cad_fields = ()         # form fields a CAD box or lasso took: (page, xref)

    def clear_selection(self):
        self.cad_fields = ()
        self.drop_held()
        self._drop_markups()

    def _drop_markups(self):
        """The markups unselected (what's held on other pages stays)."""
        if self.selection is None:
            return
        old = self.selection
        self.selection = None
        self.selected_model = None
        self.extra = []
        self._note_picks()
        if 0 <= old[0] < len(self.pages):
            self.pages[old[0]].update()
        self.selectionChanged.emit()

    def commit_model(self, index, xref, model):
        """Replace annotation xref with a new version (one undo step); keep it selected."""
        if model["kind"] == "field":
            self._commit_field(index, xref, model)
            return
        self.commit_models(index, [(xref, model)])

    def commit_models(self, index, changes, olds=None):
        """Replace several annotations in one undo step, keeping their stacking order and
        the selection (with the new xrefs). olds: {xref: model} as just read (not read
        again)."""
        changes = [(x, m) for x, m in changes if m["kind"] != "field"]
        if not changes:
            return
        sel = self.selected_xrefs() if self.selection and self.selection[0] == index else []
        made = {}

        def do():
            from . import links
            page = self.doc[index]
            known = links.read(page)        # read once; follow() keeps them current
            models = dict(changes)
            for x, old, new in annotations.replace_many(page, changes, olds):
                made[x] = new
                if old is not None and known:
                    links.follow(page, annotations.bounds(old), annotations.bounds(models[x]),
                                 on="markup", known=known)
        self.modify(do, [index], permission=pymupdf.PDF_PERM_ANNOTATE)
        if made and sel and all(made.get(x, x) == x for x in sel) and \
                self.selection is not None and self.selected_xrefs() == sel:
            # moved where they are: the same markups stay selected (reading them all again
            # to select them took as long as the move)
            first = dict(changes).get(sel[0])
            if first is not None:
                self.selected_model = first
            if 0 <= index < len(self.pages):
                self.pages[index].update()
            self.selectionChanged.emit()
        elif made:
            self._set_selection(index, [made.get(x, x) for x in sel] or list(made.values()))

    def default_tool_of_selected(self):
        """The tool whose default style Set as Default would set from the selected markup
        (one markup, not a form field), or None."""
        from . import tool_chest
        m = self.selected_model
        if self.selection is None or self.extra or m is None or m["kind"] == "field":
            return None
        tool = tool_chest.tool_for(m)
        return tool if tool in annotations.DEFAULTS else None

    def selected_callout(self):
        """(page, xref, model) of the one callout selected, else None."""
        m = self.selected_model
        if self.read_only or self.extra or self.selection is None or m is None or \
                m["kind"] != "callout":
            return None
        return self.selection[0], self.selection[1], m

    def add_callout_leader(self, at=None):
        """Right-click > Add leader (the owner, 23 Nov: "add leaders to callouts", as
        Bluebeam's Add Leader): one more leader on the selected callout, pointing at at (page
        coordinates: where it was right-clicked). Right-clicked on the callout's box, or
        with no point, it points away from the box on the side across from its first
        leader. One undo step."""
        sel = self.selected_callout()
        if sel is None:
            return False
        index, xref, m = sel
        box = pymupdf.Rect(m["rect"])
        if at is None or (box + (-4, -4, 4, 4)).contains(at):
            c = (box.tl + box.br) / 2
            away = c - m["points"][0]
            n = abs(away) or 1.0
            at = c + away / n * (max(box.width, box.height) / 2 + 40)
        new = annotations.copy(m)
        new["points"] = list(m["points"]) + [pymupdf.Point(at)]
        self.commit_models(index, [(xref, new)], olds={xref: m})
        self.statusMessage.emit(tr("Leader added: drag its end to point it elsewhere"))
        return True

    def remove_callout_leader(self, near):
        """Right-click > Remove leader: the selected callout's leader whose end is nearest
        near (page coordinates), one of those added (its first stays). One undo step."""
        sel = self.selected_callout()
        if sel is None or len(sel[2]["points"]) < 2:
            return False
        index, xref, m = sel
        k = min(range(1, len(m["points"])), key=lambda i: abs(m["points"][i] - near))
        new = annotations.copy(m)
        new["points"] = [q for i, q in enumerate(m["points"]) if i != k]
        self.commit_models(index, [(xref, new)], olds={xref: m})
        return True

    def set_selected_as_default(self):
        """Right-click > Set as Default: the selected markup's style becomes its tool's
        default style, for the next markups made with it (as Bluebeam's Set as Default)."""
        tool = self.default_tool_of_selected()
        if tool is None:
            return False
        base = annotations.DEFAULTS[tool]
        props = dict(annotations.tool_props(tool))
        for k, v in self.selected_model["props"].items():
            # (a Polylength's drops are where its own points are: not a style for the next)
            if k in base and k not in ("rotation", "drops") and annotations._fits(base[k], v):
                props[k] = v
        annotations.set_tool_props(tool, props)
        self.toolDefaultsChanged.emit(tool)
        self.statusMessage.emit(tr("This style is now the default for {tool}").format(
            tool=annotations.LABELS.get(tool, tool)))
        return True

    def update_selected_props(self, props):
        if self.selection is None or self.selected_model is None or \
                self.selected_model["kind"] == "field":
            return
        if self.selected_model["kind"] == "m_count":
            self.update_selected_counts(props)      # (its group and number too: counts.py)
            return
        old = self.selected_model["props"]
        changed = {k: v for k, v in props.items() if old.get(k) != v}
        if not changed:
            return
        given = self._dot_text_for(changed, old)
        out = []
        for x, m in self.selected_models():
            if m["kind"] == "field":
                continue
            m = annotations.copy(m)
            keys = {k: v for k, v in changed.items() if k in m["props"] and k != "rotation"}
            if not keys and "rotation" not in changed:
                continue
            m["props"].update(keys)
            if given and x in given[0]:
                m["text"] = given[1]
            if m["kind"] == "stamp" and ("name" in keys or "date" in keys):
                m["detail"] = None              # redrawn with / without name and date
            if "rotation" in changed and "rotation" in m["props"]:
                m = annotations.rotated(m, changed["rotation"])
            if annotations.fits_text(m) and (set(keys) & {"fit", "fontsize", "font", "width",
                                                          "stroke", "line_height"} or
                                             "rotation" in changed):
                m = annotations.fitted(self.doc[self.selection[0]], m)      # (issue #90)
            out.append((x, m))
        self.commit_models(self.selection[0], out)

    def _dot_text_for(self, changed, old):
        """A dot switched in Properties to show a text, with none yet, asks for it, as a new
        dot does (the owner, 8 Dec 2026: "When, for a numbered dot, I choose text, nothing
        comes up"; it showed only once the dot was double-clicked). Returns ({xrefs of the
        selected dots without a text}, the text) or None."""
        from . import dots
        if self.selected_model["kind"] != "dot" or "show" not in changed or \
                not dots.shows_text(changed) or dots.shows_text(old):
            return None
        blank = {x for x, m in self.selected_models()
                 if m["kind"] == "dot" and not (m.get("text") or "").strip()}
        if not blank:
            return None
        text, ok = dialogs.get_text(self, tr("Numbered dot"), tr("Text beside the dot:"))
        return (blank, text.strip()) if ok and text.strip() else None

    def can_fit_to_text(self):
        return not self.read_only and any(
            m["kind"] in annotations.FIT_KINDS for _x, m in self.selected_models())

    def fit_selected_to_text(self):
        """Right-click > Fit box to text (issue #90): the selected text boxes and callouts made
        as tall as their text and as narrow as its longest line (its lines breaking where they
        did), and from then on as tall as their text. One undo step."""
        if self.selection is None or self.read_only:
            return False
        index = self.selection[0]
        page = self.doc[index]
        out = []
        for x, m in self.selected_models():
            if m["kind"] not in annotations.FIT_KINDS:
                continue
            m = annotations.copy(m)
            m["props"]["fit"] = True
            m["rect"] = annotations.fitted_rect(page, m, tight=True)
            out.append((x, m))
        del page
        if not out:
            return False
        self.commit_models(index, out)
        self.statusMessage.emit(tr("Fitted to the text (Ctrl+Z undoes it)"))
        return True

    def fit_selected_text_to_box(self):
        """Right-click > Fit text to box: the selected text boxes' and callouts' text made as
        large as fits in their boxes as they are (the box no longer follows its text). One
        undo step."""
        if self.selection is None or self.read_only:
            return False
        index = self.selection[0]
        page = self.doc[index]
        out = [(x, annotations.text_fitted_to_box(page, m)) for x, m in self.selected_models()
               if m["kind"] in annotations.FIT_KINDS and (m.get("text") or "").strip()]
        del page
        if not out:
            return False
        self.commit_models(index, out)
        self.statusMessage.emit(tr("Text sized to fill the box (Ctrl+Z undoes it)"))
        return True

    NUDGE = {"": 1.0, "shift": 10.0, "ctrl": 0.1}     # points per arrow-key press

    def nudge(self, dx, dy, step):
        """Move the selected markups, or the pictures / shapes selected with Edit objects, by
        (dx, dy) * step points as seen on screen. Presses less than 1.5 s apart are one undo
        step. Returns True if something moved."""
        import time
        if self.obj_sel is not None and self.selection is not None and \
                self.selection[0] != self.obj_sel[0]:
            # (objects on one page and a markup on another: the keys move the objects, the
            # markup is let go. Random battery, seed 31: both moved as CAD mode's selection,
            # which is on one page, and the text was unselected)
            self.clear_selection()
        if self.obj_sel is not None:
            index = self.obj_sel[0]
        elif self.selection is not None:
            index = self.selection[0]
        else:
            return False
        page = self.doc[index]
        m_ = page.derotation_matrix
        d = pymupdf.Point(dx * step, dy * step) * m_ - pymupdf.Point(0, 0) * m_
        key = ("obj", index, tuple(it["n"] for it in self.obj_sel[1])) if self.obj_sel else \
            ("annot", index)
        now = time.monotonic()
        last = getattr(self, "_last_nudge", (None, 0.0, -1))
        # (presses in a row only: another edit between them starts a new undo step)
        self._merge_edit = last[0] == key and now - last[1] < 1.5 and \
            last[2] == self.revision
        try:
            what = self.cad_targets() if self.obj_sel is not None and \
                self.selection is not None else None
            if what is not None and what[0] == "both":
                # CAD mode's selection of the drawing's objects and markups: both move
                if self.cad_apply(tr("Moved"), pymupdf.Matrix(1, 0, 0, 1, d.x, d.y)) is False:
                    return False            # (it would take the text past the page's edge)
            elif self.obj_sel is not None:
                r = self.selected_objects_rect()
                if self.move_objects(r + (d.x, d.y, d.x, d.y)) is False:
                    return False            # (it would leave the page: said why)
            else:
                have = [(x, m) for x, m in self.selected_models()
                        if m["kind"] != "field" and annotations.movable(m)]
                if not have:
                    return False
                self.commit_models(index, [(x, annotations.moved(m, d)) for x, m in have],
                                   olds=dict(have))
        finally:
            self._merge_edit = False
        # (the selection as the press leaves it: the next press continues the series even when
        # the objects were taken anew, a moved paragraph given its own item over another one)
        key = ("obj", self.obj_sel[0], tuple(it["n"] for it in self.obj_sel[1])) \
            if self.obj_sel else key
        # (the time it ended: the gap to the next press is the user's own, however long this
        # one took. Taken when it began, a press slower than the gap on a big page (or a slow
        # computer: the nightly battery, seed 2026112402) made the next one a new undo step)
        self._last_nudge = (key, time.monotonic(), self.revision)
        self.statusMessage.emit(tr("Moved {step} pt (Shift+arrow: 10 pt, Ctrl+arrow: 0.1 pt; "
                                   "Ctrl+Z undoes the whole series)").format(step="%g" % step))
        return True

    def delete_selected(self):
        if self.selection is None:
            return
        index, xref = self.selection
        if self.selected_model and self.selected_model["kind"] == "field" and not self.extra:
            self.delete_field(index, xref)
            return
        page = self.doc[index]
        xrefs = self.selected_xrefs()
        found = annotations.load_annots(page, xrefs)   # (one walk: one lookup each took minutes)
        xrefs = [x for x in xrefs
                 if not (x in found and (found[x].flags or 0) & pymupdf.PDF_ANNOT_IS_LOCKED)]
        found.clear()
        if not xrefs:
            self.clear_selection()
            self.statusMessage.emit(self.locked_note())
            return
        replies = [x for x in self.threads(index).descendants(xrefs)
                   if self.threads(index).links[x].role == "reply"]
        if replies:
            with _not_busy():
                answer = QMessageBox.question(
                    self, tr("Delete"),
                    tr("Delete the markup and its {n} replies?").format(n=len(replies))
                    if len(xrefs) == 1 else
                    tr("Delete the {count} markups and their {n} replies?").format(
                        count=len(xrefs), n=len(replies)))
            if answer != QMessageBox.Yes:
                return
        self.clear_selection()
        # (a Count group that keeps its numbers in order closes the gap: counts.py)
        renumber = self._counts_after_delete(index, xrefs)

        def do():
            from . import links, pdf_speed
            boxes = []
            found = annotations.load_annots(page, xrefs)
            for x in xrefs:
                try:
                    boxes.append(annotations.bounds(annotations.read(found[x])))
                except Exception:
                    continue
            found.clear()
            # all in one look through the page (one at a time took minutes for thousands)
            pdf_speed.delete_many(page, xrefs)
            known = links.read(page)
            mine = {}                   # the links made for them go too
            for box in boxes:
                for ln in links.attached(page, box, "markup", known=known):
                    mine[ln["xref"]] = ln
            if mine:
                links.remove(page, list(mine.values()), keep_text=True)
            for i, changes in renumber.items():
                pg = self.doc[i]
                annotations.replace_many(pg, changes)
                del pg
        self.modify(do, sorted({index} | set(renumber)), permission=pymupdf.PDF_PERM_ANNOTATE)

    # ---- arrange: align, distribute, stacking order -------------------------------
    def _display_bounds(self, page, model):
        return annotations.bounds(model) * page.rotation_matrix

    def _note_picks(self):
        """Number what's selected in the order it was selected, markups and the drawing's
        objects together: Align to first / last selected go by it (the objects' own list is
        in drawing order, and markups were always taken before objects: the owner, 14 Nov
        2026, "aligning with first selected object isn't working"). Each newly selected one
        gets the next number; what's no longer selected is forgotten."""
        keys = []
        if self.selection is not None:
            keys += [("markup", self.selection[0], x) for x in self.selected_xrefs()]
        if self.obj_sel is not None:
            keys += [("object", self.obj_sel[0], it["n"]) for it in self.obj_sel[1]]
        old, new = self._picked, {}
        for k in keys:
            if k in old:
                new[k] = old[k]
            else:
                self._pick_n += 1
                new[k] = self._pick_n
        self._picked = new

    def _arrange_items(self):
        """What Align / Distribute move: the selected markups and the drawing's own objects
        selected with Edit objects (CAD mode selects both), any mix of kinds, on one page.
        Returns (page index, [(kind, key, box as seen on screen)]) with kind "markup" (key:
        (xref, model)) or "object" (key: the Edit objects item); (None, []) for nothing."""
        index, out = None, []
        if self.selection is not None:
            index = self.selection[0]
            out = [("markup", (x, m), None) for x, m in self.selected_models()
                   if annotations.movable(m)]
        if self.obj_sel is not None and self.obj_sel[1] and index in (None, self.obj_sel[0]):
            index = self.obj_sel[0]
            out += [("object", it, None) for it in self.obj_sel[1]]
        # form fields (selected with a box or Ctrl+click: the owner, 2 Dec 2026)
        out = [o for o in out if not (o[0] == "markup" and o[1][1].get("kind") == "field")]
        fields = [f for f in self.selected_fields() if index in (None, f[0])]
        if fields:
            index = fields[0][0]
            out += [("field", x, None) for _i, x in fields if _i == index]
        if not out:
            return None, []
        page = self.doc[index]
        rot = page.rotation_matrix
        boxes = []
        units = {}                      # group primary -> its entry (a group is one unit)
        threads = self.threads(index) if self.selection is not None else None
        for kind, key, _b in out:
            if kind == "markup":
                box = self._display_bounds(page, key[1])
                primary = threads.group_primary(key[0]) if threads is not None else None
                if primary is not None and len(threads.group(key[0])) > 1:
                    # (Arrange > Group, 1.12: aligned and distributed as one, its markups
                    # keeping their places in it; the owner, 11 Nov)
                    unit = units.get(primary)
                    if unit is None:
                        unit = units[primary] = ["markups", [key], pymupdf.Rect(box)]
                        boxes.append(unit)
                    else:
                        unit[1].append(key)
                        unit[2] |= box
                    continue
                boxes.append((kind, key, box))
            elif kind == "field":
                boxes.append((kind, key, pymupdf.Rect(page.load_widget(key).rect) * rot))
            else:
                boxes.append((kind, key, pymupdf.Rect(key["rect"]) * rot))
        # in the order they were selected (what was selected some other way, after an edit
        # read the page again: in the order it's listed, after the rest)
        self._note_picks()

        def when(b):
            if b[0] == "field":
                return float("inf")         # (in the order they were selected: kept so)
            if b[0] == "object":
                return self._picked.get(("object", index, b[1]["n"]), float("inf"))
            keys = [k[0] for k in b[1]] if b[0] == "markups" else [b[1][0]]
            return min(self._picked.get(("markup", index, x), float("inf")) for x in keys)
        boxes.sort(key=when)
        return index, [tuple(b) for b in boxes]

    def _arrange_move(self, index, moves, label):
        """moves: [(kind, key, (dx, dy) as seen on screen)] from _arrange_items: the
        markups and the drawing's objects each move by their own offset, as one undo step."""
        page = self.doc[index]
        to_pdf = page.derotation_matrix
        o = pymupdf.Point(0, 0) * to_pdf
        marks, objs, fields = [], {}, []
        for kind, key, (dx, dy) in moves:
            d = pymupdf.Point(dx, dy) * to_pdf - o
            if kind == "field":
                fields.append((key, d))
            elif kind == "markup":
                marks.append((key[0], annotations.moved(key[1], d)))
            elif kind == "markups":     # (a group: all of it by the same offset)
                marks += [(x, annotations.moved(m, d)) for x, m in key]
            else:
                objs[key["n"]] = (key, d)
        del page
        if fields:
            # (form fields: their boxes moved, in the same step as the rest)
            keep = self.selected_fields()
            rev = self.revision
            self.then_in_same_step(rev, lambda: self._move_fields(index, fields))
            if not marks and not objs:
                self.statusMessage.emit(label)
                self.cad_fields = tuple(keep)
                return
            if marks and not objs:
                self.then_in_same_step(rev, lambda: self.commit_models(index, marks))
                return
        if not objs:
            self.commit_models(index, marks)
            return
        if marks and self._both_refused():
            return
        from . import links, page_objects
        rev = self.revision
        cache = self._obj_cache.get(index)

        def move_shapes(page, ns):
            # the ones with the same offset together: one pass over the drawing each
            groups = {}
            for n in ns:
                if n in objs:
                    d = objs[n][1]
                    groups.setdefault((d.x, d.y), []).append(n)
            got = cache
            for (dx, dy), group in groups.items():
                got = page_objects.transform(page, group, pymupdf.Matrix(1, 0, 0, 1, dx, dy),
                                             got)
            return got

        def move_text(page, texts):
            rects = []
            for it in texts:
                d = objs[it["n"]][1] if it["n"] in objs else pymupdf.Point(0, 0)
                if it["n"] in objs:
                    self._move_text_lines(page, [ln for _r, ln in it["lines"]], (d.x, d.y),
                                          scan=self._scan_lines_alone([it]))
                rects.append(it["rect"] + (d.x, d.y, d.x, d.y))
            return rects

        def move_links(page):
            moved = 0
            for it, d in objs.values():
                r = pymupdf.Rect(it["rect"])
                moved += links.follow(page, r, r + (d.x, d.y, d.x, d.y), on=self._obj_on(it))
            return bool(moved)
        self._carried = set()
        self._objects_edit(label, move_shapes, text_fn=move_text, links_fn=move_links)
        # (the markups on moved text went with it: not moved a second time)
        carried, self._carried = self._carried, set()
        marks = [(x, m) for x, m in marks if x not in carried]
        if marks:
            kept = self.obj_sel
            self.then_in_same_step(rev, lambda: self.commit_models(index, marks))
            if kept is not None and self.obj_sel is None:
                self._reselect_objects(*kept)

    def align(self, how, ref="first"):
        """how: left, hcenter, right, top, vmiddle, bottom (as seen on screen).
        ref: first selected (default), last selected, selection bounds, or page. Works on
        the selected markups and the drawing's objects together (any mix of kinds)."""
        index, items = self._arrange_items()
        if not items or (len(items) < 2 and ref != "page"):
            self.statusMessage.emit(tr("Select two or more items to align (or align to the page)."))
            return
        page = self.doc[index]
        boxes = [b for _k, _key, b in items]
        if ref == "page":
            target = pymupdf.Rect(page.rect)
        elif ref == "last":
            target = boxes[-1]
        elif ref == "selection":
            target = pymupdf.Rect(boxes[0])
            for b in boxes[1:]:
                target |= b
        else:
            target = boxes[0]
        del page
        moves = []
        for kind, key, b in items:
            dx = dy = 0.0
            if how == "left":
                dx = target.x0 - b.x0
            elif how == "right":
                dx = target.x1 - b.x1
            elif how == "hcenter":
                dx = (target.x0 + target.x1 - b.x0 - b.x1) / 2
            elif how == "top":
                dy = target.y0 - b.y0
            elif how == "bottom":
                dy = target.y1 - b.y1
            elif how == "vmiddle":
                dy = (target.y0 + target.y1 - b.y0 - b.y1) / 2
            if abs(dx) > 1e-3 or abs(dy) > 1e-3:
                moves.append((kind, key, (dx, dy)))
        if moves:
            self._arrange_move(index, moves, tr("Aligned"))

    def distribute(self, axis):
        """Equal gaps between the selected markups and objects, horizontally ('h') or
        vertically ('v'); the two outermost stay put."""
        index, items = self._arrange_items()
        if len(items) < 3:
            self.statusMessage.emit(tr("Select three or more items to distribute."))
            return
        lo = (lambda b: b.x0) if axis == "h" else (lambda b: b.y0)
        size = (lambda b: b.width) if axis == "h" else (lambda b: b.height)
        items.sort(key=lambda t: lo(t[2]) + size(t[2]) / 2)
        first, last = items[0][2], items[-1][2]
        span = lo(last) + size(last) - lo(first)
        gap = (span - sum(size(t[2]) for t in items)) / (len(items) - 1)
        pos = lo(first)
        moves = []
        for kind, key, b in items:
            d = pos - lo(b)
            pos += size(b) + gap
            if abs(d) > 1e-3:
                moves.append((kind, key, (d, 0.0) if axis == "h" else (0.0, d)))
        if moves:
            self._arrange_move(index, moves, tr("Distributed"))

    def arrange(self, how):
        """how: front, back, forward, backward (stacking order of the selected markups, or of
        the page's own pictures and shapes selected with Edit objects)."""
        if self.obj_sel is not None and self.selection is None:
            self.arrange_objects(how)
            return
        if self.selection is None:
            return
        index = self.selection[0]
        sel = self.selected_xrefs()

        def do():
            page = self.doc[index]
            order = annotations.annot_order(page)
            chosen = [x for x in order if x in sel]
            rest = [x for x in order if x not in sel]
            if how == "front":
                new = rest + chosen
            elif how == "back":
                new = chosen + rest
            else:
                new = list(order)
                idx = range(len(new) - 2, -1, -1) if how == "forward" else range(1, len(new))
                for i in idx:
                    j = i + 1 if how == "forward" else i - 1
                    if new[i] in sel and new[j] not in sel:
                        new[i], new[j] = new[j], new[i]
            annotations.set_annot_order(page, new)
        self.modify(do, [index], permission=pymupdf.PDF_PERM_ANNOTATE)
        self._set_selection(index, sel)

    def edit_annot_text(self, index, xref):
        if self.is_reply(index, xref):
            self.edit_reply(index, xref)
            return
        page = self.doc[index]
        model = annotations.read(page.load_annot(xref))
        if model is None:
            return
        if not annotations.text_editable(model):
            what = annotations.LABELS.get(model["kind"], tr("markup")).lower()
            self.statusMessage.emit(tr("The {what}'s text is generated, so it can't be edited: "
                                       "add a note or a text box to comment on it").format(
                                           what=what))
            return
        from . import stamps
        label = model["props"].get("label") or ""
        if model["kind"] == "stamp" and label.startswith(stamps.FORM_PREFIX):
            # fill-in stamp: change the values; the stamp grows or shrinks to fit them
            values = stamps.ask_form_values(self, label, (model.get("detail") or "").split("\n"))
            if values is None or "\n".join(values) == model.get("detail"):
                return
            disp = model["rect"] * page.rotation_matrix
            model["detail"] = "\n".join(values)
            model["rect"] = self._form_stamp_rect(page, label, values, model["props"],
                                                  (disp.tl + disp.br) / 2)
            self.commit_model(index, xref, model)
            return
        title = annotations.LABELS.get(model["kind"], tr("Annotation"))
        thread = self.thread_text(index, xref)      # (its status and replies, shown above)
        text, ok = dialogs.get_text(self, tr("Edit {what}").format(what=title),
                                    (thread + "\n\n" if thread else "") + tr("Text:"),
                                    model.get("text", ""))
        if not ok or text == model.get("text", ""):
            return
        model["text"] = text
        self.commit_model(index, xref, annotations.fitted(page, model))   # (issue #90)

    def edit_annot_at(self, index, pt):
        xref = self.annot_at(index, pt)
        if xref is None:
            return
        page = self.doc[index]
        an = page.load_annot(xref)
        if an.type[0] == pymupdf.PDF_ANNOT_FILE_ATTACHMENT:     # double-click opens the file
            self.open_attachment(index, xref, an.file_info.get("filename", "attachment"))
            return
        self.edit_annot_text(index, xref)

    def comment_cards(self, index):
        """[(anchor rect, text, xref)] for comments on this page (cached)."""
        if not self.show_markups:
            return []
        if index not in self._card_cache:
            cards = []
            page = self.doc[index]
            # only text markups can be comments: pick them from the page's list of markups
            # (no reading), then read just those (a page with 5,000 boxes: 0.4 s before)
            kinds = (pymupdf.PDF_ANNOT_HIGHLIGHT, pymupdf.PDF_ANNOT_UNDERLINE,
                     pymupdf.PDF_ANNOT_STRIKE_OUT, pymupdf.PDF_ANNOT_SQUIGGLY)
            xrefs = [x for x, k, *_ in page.annot_xrefs() if k in kinds]
            loaded = annotations.load_annots(page, xrefs) if xrefs else {}
            for x in xrefs:
                a = loaded.get(x)
                if a is None or a.type[0] not in kinds:
                    continue
                m = annotations.read(a)
                if m and m["kind"] == "comment":
                    cards.append((annotations.bounds(m), m.get("text", ""), a.xref))
            self._card_cache[index] = cards
        return self._card_cache[index]

    def escape_selection(self):
        """Escape in CAD mode: everything selected (markups, the drawing's objects, text) is
        unselected. True if anything was."""
        if self.obj_sel is None and not self.text_sel and self.selection is None and \
                not self.held:
            return False
        self.clear_object_selection()
        self.clear_text_selection()
        self.clear_selection()
        return True

    def keyPressEvent(self, e):
        if e.key() == Qt.Key_Escape:
            from . import cad_grips
            if cad_grips.cancel(self):
                return          # (CAD mode: a hot grip or a selection picked up goes back)
        if self._cad_cmd is not None and e.key() in (Qt.Key_Escape, Qt.Key_Return,
                                                     Qt.Key_Enter):
            if e.key() == Qt.Key_Escape:
                self._cad_cmd.cancel()
            else:
                self._cad_cmd.enter_key()
            return
        if e.key() == Qt.Key_Escape:
            from . import cad_select, cad_draw
            if cad_select.cancel(self):
                # (a box started by a click on empty space goes, and in CAD mode what's
                # selected with it: one Escape clears it all, as in AutoCAD; the owner, 14 Nov
                # 2026, "escape is not always unselecting objects")
                if self.cad_select:
                    self.escape_selection()
                return
            if cad_draw.cancel(self):
                return
        drawing = [w for w in self.pages if w._poly]
        if drawing and e.key() in (Qt.Key_Return, Qt.Key_Enter, Qt.Key_Escape):
            drawing[0].finish_poly(cancel=e.key() == Qt.Key_Escape)
            return
        if drawing and e.key() == Qt.Key_Backspace:
            drawing[0]._poly.pop()          # (takes back the last point clicked)
            drawing[0].update()
            return
        if e.key() in (Qt.Key_Delete, Qt.Key_Backspace) and (
                self.selection is not None or self.obj_sel is not None or self.held):
            self.delete_everything_selected()
            return
        if e.key() == Qt.Key_Escape and self.cad_select and self.escape_selection():
            return              # (CAD mouse: clicks and boxes only add to the selection)
        if e.key() == Qt.Key_Escape and self.obj_sel is not None:
            self.clear_object_selection()
            return
        if e.key() == Qt.Key_Escape and self.text_sel is not None:
            self.clear_text_selection()
            return
        if e.key() == Qt.Key_Space and not e.modifiers() and self.field_focus is None:
            # hold Space and drag: the page moves, with any tool (as in Acrobat); typing in a
            # box isn't here (the box has the keys), and Space on a form field still ticks it
            if not e.isAutoRepeat():
                self._set_space_pan(True)
            return
        if self.field_focus is not None and self.tool in ("hand", "select") and \
                e.key() in (Qt.Key_Space, Qt.Key_Return, Qt.Key_Enter) and not self.read_only:
            self.fill_field(*self.field_focus)
            return
        if e.key() == Qt.Key_Escape and self.field_focus is not None:
            old = self.field_focus
            self.field_focus = None
            self.pages[old[0]].update()
            return
        if e.key() == Qt.Key_Escape:
            if self.selection is not None:
                self.clear_selection()
                return
            # nothing selected: whatever tool is picked, Escape goes back to the default
            # tool (Preferences > Start-up: Hand or Select)
            self.previousToolRequested.emit()
            return
        arrows = {Qt.Key_Left: (-1, 0), Qt.Key_Right: (1, 0), Qt.Key_Up: (0, -1),
                  Qt.Key_Down: (0, 1)}
        mods = e.modifiers() & (Qt.ShiftModifier | Qt.ControlModifier | Qt.AltModifier)
        mod = {Qt.NoModifier: "", Qt.ShiftModifier: "shift",
               Qt.ControlModifier: "ctrl"}.get(mods)
        if e.key() in arrows and mod is not None and \
                (self.selection is not None or self.obj_sel is not None):
            if self.nudge(*arrows[e.key()], self.NUDGE[mod]):
                return
        if e.key() in (Qt.Key_Left, Qt.Key_Right) and not e.modifiers():
            # previous / next page (use Shift+arrows or the scrollbar to scroll sideways)
            self.goto_page(self.page_after(self.current_page(),
                                           1 if e.key() == Qt.Key_Right else -1))
            return
        if self.paged() and not e.modifiers() and e.key() in (
                Qt.Key_PageDown, Qt.Key_PageUp, Qt.Key_Down, Qt.Key_Up) and \
                self._paged_edge(e.key() in (Qt.Key_PageDown, Qt.Key_Down)):
            return              # (single page / two pages: past the edge, the next page)
        if e.key() in (Qt.Key_Home, Qt.Key_End) and \
                e.modifiers() in (Qt.NoModifier, Qt.ControlModifier):
            # first / last page (View > Go to), as in other PDF readers
            self.goto_page(0 if e.key() == Qt.Key_Home else self.page_count() - 1,
                           remember=True)
            return
        if e.key() in (Qt.Key_Left, Qt.Key_Right) and e.modifiers() == Qt.ShiftModifier:
            bar = self.horizontalScrollBar()
            bar.setValue(bar.value() + (1 if e.key() == Qt.Key_Right else -1) * bar.singleStep() * 3)
            return
        super().keyPressEvent(e)

    # ---- editing existing text --------------------------------------------
    def _lines(self, index):
        if index not in self._line_cache:
            self._line_cache[index] = text_edit.text_lines(self.doc[index])
        return self._line_cache[index]

    def _line_at(self, index, pt):
        """text_edit.line_at on the page's lines, looking only at those near pt."""
        lines = self._lines(index)
        near = self._lookup(index, "lines", lines,
                            lambda ls: hit_index.BoxIndex(r for r, _ln in ls))
        return text_edit.line_at([lines[i] for i in near.near(pt.x, pt.y, 2)], pt)

    def text_line_rect(self, index, pt):
        hit = self._line_at(index, pt)
        return hit[0] if hit else None

    def text_target_rect(self, index, pt, one_line=False):
        """What a click with Edit text at pt edits, for the outline under the pointer: the
        whole paragraph (see edit_text_at), or the line (one_line: Alt held)."""
        hit = self._line_at(index, pt)
        if hit is None:
            return None
        rect, line = hit
        if not one_line:
            blk = self._added_block(index, line)
            if blk is not None:
                return blk.rect             # (text Add text wrote: all of it)
        if one_line or self.doc[index].rotation or \
                text_edit.line_rotation(line) % 360:
            return rect
        key = id(line)
        cache = self._hover_para.setdefault(index, {})
        if key not in cache:
            para = self._paragraph_of(index, line)
            box = pymupdf.Rect(rect)
            for ln in para or []:
                box |= pymupdf.Rect(ln["bbox"])
            cache[key] = box
        return cache[key]

    def move_text_line(self, index, pt, offset):
        """Edit text tool, press on a line and drag: move it by offset (PDF points) without
        changing its text or font; comments and highlights on it move along."""
        self.commit_pending()
        hit = self._line_at(index, pt)
        if hit is None or not (offset[0] or offset[1]):
            return
        _rect, line = hit
        from . import text_styles
        styled = text_styles.read_line(self.doc[index], line)
        self._apply_text_edit(index, line, text_edit.line_text(line), offset, None,
                              keep_font=True,
                              runs=text_styles.runs_of(styled.text, styled.keys),
                              decor=styled.decor)
        self.statusMessage.emit(tr("Moved the line (Ctrl+Z undoes it)"))

    def _added_blocks(self, index):
        """The page's marked blocks (added_text: what Add text wrote, each remembered as one
        block), cached until the page changes."""
        if index not in self._added_cache:
            from . import added_text
            page = self.doc[index]
            blocks = added_text.find(page, self._lines(index)) \
                if added_text.has_markers(page) else []
            # (and which block each line is in: the pointer over Edit text asks often)
            self._added_cache[index] = (blocks, {id(ln): b for b in blocks
                                                 for _r, ln in b.lines})
        return self._added_cache[index][0]

    def _added_block(self, index, line):
        """The marked block holding line, when it reads upright on screen (what Edit text
        opens whole), or None."""
        from . import added_text
        blocks = self._added_blocks(index)
        blk = self._added_cache[index][1].get(id(line)) if blocks else None
        if blk is None and blocks:
            blk = added_text.block_of(blocks, line)     # (a line read another time)
        if blk is None or (blk.props["rotate"] - self.doc[index].rotation) % 360:
            return None
        return blk

    def _edit_block(self, index, blk, pt):
        """Edit text on text Add text wrote (a marked block, added_text): all of it opens in a
        box of the width it wraps to (or as wide as its lines, when it didn't wrap), its line
        breaks kept and each word in its own style, and it's written back as one block, from
        where it started."""
        from . import added_text, text_styles
        page = self.doc[index]
        styled, starts = added_text.contents(page, blk)
        old = styled.text
        main = styled.main
        size = main.size
        box = blk.rect
        w = self.pages[index]
        chosen = self._edit_font()
        picked = self._edit_size()
        annotations.set_tool_props("edittext", dict(annotations.tool_props("edittext"),
                                                    fontsize=round(picked or size, 2)))
        self.textToolPropsChanged.emit()
        lines = blk.lines
        hint = text_edit.font_family_hint(lines[0][1])
        width = blk.props["width"]
        ed = InlineEditor(w, w.to_screen(box), old, chosen[0] if chosen else hint,
                          (picked or size) * self.zoom, click=w.to_screen_pt(pt),
                          runs=text_styles.runs_of(styled.text, styled.keys), zoom=self.zoom,
                          base=main._replace(size=round(size, 2)))
        from .inline_editor import MARGIN
        ed.min_height = int(w.to_screen(box).height() + 2 * MARGIN + 4)
        if width:
            ed.fix_width(width * self.zoom)
        cur = ed.text.textCursor()
        cur.setPosition(min(len(old), added_text.index_at(starts, old, pt)))
        ed.text.setTextCursor(cur)
        ed.kz_tool, ed.kz_line_size = "edittext", size
        self._inline = ed
        self._hook_editor(ed)
        self._see_through(ed, w, [ln for _r, ln in lines])
        self.statusMessage.emit(tr("Editing the text you added: all of it, as one block. "
                                   "Alt+double-click edits a single line."))

        def finished():
            self._inline = None
            annotations.reset_tool_props("edittext")
            self.textToolPropsChanged.emit()

        def done(text, dx, dy, wrap_px):
            new_size = self._edit_size()
            font = self._edit_font()
            runs = self._typed_runs(ed, text, styled)
            finished()
            if new_size is not None and abs(new_size - size) < 0.06:
                new_size = None
            wrap = wrap_px / self.zoom if wrap_px else width
            if text == old and not dx and not dy and wrap == width and font is None and \
                    new_size is None and not text_styles.restyled(styled, runs):
                return
            m = self.doc[index].derotation_matrix
            v = pymupdf.Point(dx / self.zoom, dy / self.zoom) * m - pymupdf.Point(0, 0) * m
            made = {}

            def do():
                from . import links
                pg = self.doc[index]
                made["font"], made["box"] = added_text.rewrite(
                    pg, blk, text, runs, wrap, (v.x, v.y), font, new_size, styled)
                if v.x or v.y:
                    links.follow(pg, box, box + (v.x, v.y, v.x, v.y), foreign=True)
            self.modify(do, [index])
            if "box" not in made:
                self.statusMessage.emit(tr("The text wasn't changed."))
                return
            if (made.get("font") or "").startswith("KZ"):
                self._fonts_added = True
            if font and not (made.get("font") or "").startswith("KZF") and text.strip():
                self.statusMessage.emit(tr("{font} isn't installed in that style or lacks "
                                           "some of these characters; kept the text's own "
                                           "font.").format(font=font[0]))
                return
            bounds = self.doc[index].rect * self.doc[index].derotation_matrix
            if not made["box"].is_empty and not bounds.contains(made["box"]):
                self.statusMessage.emit(tr("The text now runs past the edge of the page. "
                                           "Ctrl+Z undoes it; drag a side of the box to "
                                           "change its width."))
                return
            self.statusMessage.emit(tr("Text rewritten (Ctrl+Z undoes it). Alt+double-click edits a "
                                       "single line."))
        ed.committed.connect(done)
        ed.canceled.connect(finished)

    def _paragraph_of(self, index, line):
        """The lines of the paragraph holding line (text_edit.paragraph_at), on an
        unrotated page: what a click with Edit text rewrites. None: edit the line."""
        if self.doc[index].rotation:
            return None
        lines = self._lines(index)
        if index not in self._row_cache:
            self._row_cache[index] = text_edit.paragraph_rows(lines)
        return text_edit.paragraph_at(lines, line, self._row_cache[index])

    @staticmethod
    def _bands(rows):
        """The letters' bands of text lines: [(x0, top, x1, bottom)] around each baseline
        (line boxes are taller than the letters and overlap at a tight line spacing)."""
        out = []
        for r, ln in rows:
            size = text_edit.main_span(ln)["size"]
            base = ln["spans"][0]["origin"][1]
            out.append((r.x0, base - 0.7 * size, r.x1, base + 0.15 * size))
        return out

    def _edit_paragraph(self, index, lines, pt):
        """Edit text on a paragraph: type in a box of the paragraph's width; the words
        rewrap as you type and the paragraph is rewritten in its font, size, line spacing and
        alignment."""
        old = text_edit.paragraph_text(lines)
        lay = text_edit.paragraph_layout(lines)
        size = lay["span"]["size"]
        box = pymupdf.Rect()
        for ln in lines:
            box |= pymupdf.Rect(ln["bbox"])
        # the other text on the page, to tell whether the rewritten paragraph runs into it
        mine = {id(sp) for ln in lines for sp in ln["spans"]}
        others = self._bands([(r, ln) for r, ln in self._lines(index)
                              if text_edit.visible(ln) and
                              not any(id(sp) in mine for sp in ln["spans"])])
        w = self.pages[index]
        chosen = self._edit_font()
        picked = self._edit_size()
        annotations.set_tool_props("edittext", dict(annotations.tool_props("edittext"),
                                                    fontsize=round(picked or size, 2)))
        self.textToolPropsChanged.emit()
        from . import text_styles
        # each word's own style (bold, italic, color, size, underline...), shown and kept
        styled = text_styles.read_paragraph(self.doc[index], lines)
        ed = InlineEditor(w, w.to_screen(box), old,
                          chosen[0] if chosen else text_edit.font_family_hint(lines[0]),
                          (picked or size) * self.zoom, click=w.to_screen_pt(pt),
                          runs=text_styles.runs_of(styled.text, styled.keys), zoom=self.zoom,
                          base=styled.main._replace(size=round(size, 2)))
        # the box covers the whole paragraph while you type, also when the screen font fits
        # its words on fewer lines than the page does
        from .inline_editor import MARGIN
        ed.min_height = int(box.height * self.zoom + 2 * MARGIN + 4)
        ed.fix_width((lay["right"] - min(lay["left"], lay["first_left"])) * self.zoom)
        # the cursor goes where the page was clicked (the editor's font wraps a little
        # differently from the page's, so the place on screen can be another word)
        cur = ed.text.textCursor()
        cur.setPosition(min(len(old), text_edit.paragraph_index(lines, pt)))
        ed.text.setTextCursor(cur)
        ed.kz_tool, ed.kz_line_size = "edittext", size
        self._inline = ed
        self._hook_editor(ed)
        self._see_through(ed, w, lines)
        self.statusMessage.emit(tr("Editing the paragraph: the words rewrap as you type. "
                                   "Alt+double-click edits a single line."))

        def finished():
            self._inline = None
            annotations.reset_tool_props("edittext")
            self.textToolPropsChanged.emit()

        def done(text, dx, dy, wrap_px):
            new_size = self._edit_size()
            font = self._edit_font()
            runs = self._typed_runs(ed, text, styled)
            finished()
            if new_size is not None and abs(new_size - size) < 0.06:
                new_size = None
            wrap = wrap_px / self.zoom if wrap_px else None
            if wrap is not None:
                # the box spans a first line set out before its number too; the body wraps
                # to the rest
                wrap -= max(0.0, lay["left"] - lay["first_left"])
                if abs(wrap - lay["width"]) < 4:
                    wrap = None                 # the paragraph's own width

            def paras(t):
                return [" ".join(p.split()) for p in t.split("\n")]
            if paras(text) == paras(old) and not dx and not dy and \
                    wrap is None and font is None and new_size is None and \
                    not text_styles.restyled(styled, runs):
                return
            offset = (dx / self.zoom, dy / self.zoom)
            made = {}

            def do():
                from . import links
                pg = self.doc[index]
                made["font"], made["box"], made["bases"] = text_edit.replace_paragraph(
                    pg, lines, text, wrap, font, new_size, offset, runs=runs,
                    decor=styled.decor)
                if offset[0] or offset[1]:
                    links.follow(pg, box, box + (offset[0], offset[1], offset[0], offset[1]),
                                 foreign=True)
            self.modify(do, [index])
            if "box" not in made:
                # it failed (and said why) or was refused: nothing changed
                self.statusMessage.emit(tr("The paragraph wasn't changed."))
                return
            if (made.get("font") or "").startswith("KZ"):
                self._fonts_added = True
            new_box, bases = made["box"], made["bases"]
            sz = new_size or size
            page_rect = self.doc[index].rect
            if bases and new_box.y1 > page_rect.y1 + 0.5:
                self.statusMessage.emit(tr("The paragraph now runs past the bottom of the "
                                           "page. Ctrl+Z undoes it; drag a side of the box "
                                           "wider to keep it shorter."))
                return
            x0, x1 = new_box.x0, new_box.x1
            near = [o for o in others if o[0] < x1 - 0.5 and o[2] > x0 + 0.5 and
                    o[1] < new_box.y1 and o[3] > new_box.y0]
            if any(min(o[3], b + 0.15 * sz) - max(o[1], b - 0.7 * sz) > 0.5
                   for b in bases for o in near):
                self.statusMessage.emit(tr("The paragraph grew and now overlaps text below "
                                           "it. Ctrl+Z undoes it; drag a side of the box "
                                           "wider to keep it shorter."))
                return
            self.statusMessage.emit(tr("Paragraph rewritten (Ctrl+Z undoes it). Alt+double-click "
                                       "edits a single line."))
        ed.committed.connect(done)
        ed.canceled.connect(finished)

    @staticmethod
    def _typed_runs(ed, text, styled):
        """[(text, Style)] of what was typed in the on-page editor ed: its words' styles, or,
        when text isn't what the editor holds, the styles of the words kept from styled
        (text_styles.Styled, as read from the page)."""
        from . import text_styles
        runs = None
        try:
            if ed.text.toPlainText() == text:
                runs = ed.styled_runs()
            ed.close_bar()
        except RuntimeError:                # (its widget was already deleted)
            runs = None
        if runs is None:
            keys = text_styles.restyle(styled.text, styled.keys, text, styled.main)
            runs = text_styles.runs_of(text, keys)
        return runs

    def edit_text_at(self, index, pt, one_line=False):
        """Edit text tool, click: edit the paragraph there (words rewrap), or, with
        one_line (Alt+double-click), a scanned page, sideways text or a lone line, just the line."""
        self.commit_pending()          # finish the edit already in progress first
        if not self.allowed(pymupdf.PDF_PERM_MODIFY):
            self.modify(lambda: None, [index])      # says why, before any typing
            return
        hit = self._line_at(index, pt)
        if hit is None:
            self.statusMessage.emit(tr("No text there. Click on a line of text to edit it."))
            return
        page = self.doc[index]
        if any(a.type[0] == pymupdf.PDF_ANNOT_REDACT for a in page.annots()):
            QMessageBox.warning(self, tr("Edit text"), tr("This page has pending redactions; "
                                "editing text would apply them. Remove them first."))
            return
        rect, line = hit
        old = text_edit.line_text(line)
        w = self.pages[index]
        upright = (text_edit.line_rotation(line) + page.rotation) % 360 == 0
        size = text_edit.main_span(line)["size"]
        if not one_line and text_edit.visible(line):
            blk = self._added_block(index, line)
            if blk is not None:
                self._edit_block(index, blk, pt)        # (text Add text wrote: all of it)
                return
        try:
            from . import scan_text
            scan = scan_text.analyze(page, line, old)     # a line on a scanned page?
        except Exception:
            scan = None
        if not one_line and not scan and upright:
            para = self._paragraph_of(index, line)
            if para is not None:
                self._edit_paragraph(index, para, pt)
                return
        hint = text_edit.font_family_hint(line)
        from . import text_styles
        if scan:
            # show and write it as the scan looks: the matched font, size and color
            size = scan["size"]
            hint = scan["label"] if scan["font"] and scan["font"][5] else scan["kind"]
            styled = None               # (written as the scan looks)
        else:
            styled = text_styles.read_line(page, line)
            if styled.main.stretch != 1.0:
                size = styled.main.size     # (stretched letters: their height)
        chosen = self._edit_font()
        # Properties shows this line's size while it's edited (a size picked there before
        # clicking the line applies to it); whatever is picked applies to this line only
        picked = self._edit_size()
        annotations.set_tool_props("edittext", dict(annotations.tool_props("edittext"),
                                                    fontsize=round(picked or size, 2)))
        self.textToolPropsChanged.emit()
        new_size = picked
        box = w.to_screen(rect)
        if not upright:
            # sideways text: type in an upright box laid over the middle of the line (it
            # can't run along the line); the text keeps its direction on the page
            c = box.center()
            bw = max(160.0, min(w.width() - 8.0, len(old) * size * 0.6 * self.zoom + 24))
            bh = size * self.zoom * 1.4
            box = QRectF(c.x() - bw / 2, c.y() - bh / 2, bw, bh)
            box.moveLeft(max(0.0, min(box.left(), w.width() - bw)))
            box.moveTop(max(0.0, min(box.top(), w.height() - bh)))
        base = styled.main._replace(size=round(size, 2)) if styled else None
        if scan and scan.get("stretch", 1.0) != 1.0 and not chosen:
            # (a condensed or wide typeface in the scan: typed narrower or wider, as written)
            base = text_styles.Style(size=round(new_size or size, 2), bold=bool(scan["bold"]),
                                     stretch=scan["stretch"])
        ed = InlineEditor(w, box, old, chosen[0] if chosen else hint,
                          (new_size or size) * self.zoom,
                          click=w.to_screen_pt(pt) if upright else None,
                          bold=bool(scan and scan["bold"] and not chosen),
                          runs=text_styles.runs_of(styled.text, styled.keys) if styled else None,
                          zoom=self.zoom, base=base, tools=styled is not None)
        if not upright:
            # the box is upright, the line isn't: put the cursor where the click falls along
            # the line instead (not the whole line selected, which typing would replace)
            cur = ed.text.textCursor()
            cur.setPosition(min(len(old), text_edit.line_index(line, pt)))
            ed.text.setTextCursor(cur)
        ed.kz_tool, ed.kz_line_size = "edittext", size
        self._inline = ed
        self._hook_editor(ed)
        if upright and not scan:
            # (a scanned line's letters are the picture's: they can't be taken off it)
            self._see_through(ed, w, [line])

        def finished():
            self._inline = None
            annotations.reset_tool_props("edittext")     # the next line keeps its own
            self.textToolPropsChanged.emit()

        def done(text, dx, dy, wrap_px):
            new = self._edit_size()
            font = self._edit_font()
            runs = self._typed_runs(ed, text, styled) if styled else None
            finished()
            if new is not None and abs(new - size) < 0.06:
                new = None              # the size shown is the line's own: keep it exactly
            if not upright:
                wrap_px = None          # the box's width isn't along the line
            if text == old and not dx and not dy and wrap_px is None and \
                    font is None and new is None and \
                    not (styled and text_styles.restyled(styled, runs)):
                return
            # screen movement -> PDF (unrotated) points
            m = self.doc[index].derotation_matrix
            v = pymupdf.Point(dx / self.zoom, dy / self.zoom) * m - pymupdf.Point(0, 0) * m
            wrap = wrap_px / self.zoom if wrap_px else None
            self._apply_text_edit(index, line, text, (v.x, v.y), wrap, size=new, scan=scan,
                                  font=font, runs=runs,
                                  decor=styled.decor if styled else ())
        ed.committed.connect(done)
        ed.canceled.connect(finished)

    def replace_text(self, find, repl, match_case=False, whole_words=False, pages=None):
        """Replace find with repl in the page text (pages: indices, None = all) as one undo
        step. Returns (matches replaced, lines rewritten, pages skipped because they have
        pending redaction marks)."""
        from .replace_dialog import pattern
        self.commit_pending()
        if not find or not self.allowed(pymupdf.PDF_PERM_MODIFY):
            if find:
                self.modify(lambda: None, [])       # says why it's not allowed
            return 0, 0, []
        rx = pattern(find, match_case, whole_words)
        todo, skipped = {}, []
        for i in (range(self.doc.page_count) if pages is None else pages):
            page = self.doc[i]
            if not rx.search(re.sub(r"\s+", " ", page.get_text())):
                continue                # quick test before reading the page's lines
            hits = [(line, text_edit.line_text(line)) for _r, line in self._lines(i)]
            hits = [(line, t) for line, t in hits if rx.search(t)]
            if not hits:
                continue
            if any(a.type[0] == pymupdf.PDF_ANNOT_REDACT for a in page.annots()):
                skipped.append(i)
                continue
            todo[i] = hits
        self.replace_overruns = []
        if not todo:
            return 0, 0, skipped
        count = {"found": 0, "lines": 0}
        # the page's other text, to tell afterwards whether a longer line now runs into it
        # (a line is rewritten in place: it doesn't rewrap, as Edit text on one line)
        others = {}
        for i, hits in todo.items():
            mine = {id(line) for line, _t in hits}
            others[i] = [(r, ln) for r, ln in self._lines(i)
                         if id(ln) not in mine and text_edit.visible(ln)]

        def do():
            for i, hits in todo.items():
                page = self.doc[i]
                for line, text in hits:
                    new, n = rx.subn(lambda _m: repl, text)
                    text_edit.replace_line(page, line, new)
                    count["found"] += n
                    count["lines"] += 1
        if not self.modify(do, list(todo)):
            return 0, 0, skipped
        self._fonts_added = True
        self.replace_overruns = [i for i in todo if self._text_overruns(i, others[i])]
        if self.replace_overruns:
            self.statusMessage.emit(tr(
                "Replaced {n} (Ctrl+Z undoes it). On page {pages} the new text runs into "
                "other text or past the edge of the page.").format(
                    n=count["found"], pages=", ".join(str(i + 1) for i in self.replace_overruns)))
        else:
            self.statusMessage.emit(tr("Replaced {n} (Ctrl+Z undoes it)").format(
                n=count["found"]))
        return count["found"], count["lines"], skipped

    replace_overruns = []       # pages where the last Replace text ran into text / off the page

    def _text_overruns(self, index, others):
        """After lines on page index were rewritten: True when a rewritten line now runs
        past the edge of the page or into the page's other text. others: [(rect, line)] of
        the page's text the edit left alone, read before it."""
        page = self.doc[index]
        bounds = page.rect * page.derotation_matrix         # (text is in unrotated space)
        kept = [pymupdf.Rect(r) for r, _ln in others]
        theirs = self._bands([(r, ln) for r, ln in others
                              if abs(ln["dir"][1]) < 1e-3 and ln["dir"][0] > 0])

        def same(r):
            return any(abs(r.x0 - k.x0) < 0.3 and abs(r.y0 - k.y0) < 0.3 and
                       abs(r.x1 - k.x1) < 0.3 and abs(r.y1 - k.y1) < 0.3 for k in kept)
        for r, ln in self._lines(index):
            if same(r) or not text_edit.visible(ln):
                continue                    # not rewritten
            if r.x0 < bounds.x0 - 0.5 or r.x1 > bounds.x1 + 0.5 or \
                    r.y0 < bounds.y0 - 0.5 or r.y1 > bounds.y1 + 0.5:
                return True
            if abs(ln["dir"][1]) >= 1e-3 or ln["dir"][0] <= 0:
                continue                    # (only level text is checked against its neighbors)
            x0, top, x1, bottom = self._bands([(r, ln)])[0]
            if any(min(x1, o[2]) - max(x0, o[0]) > 0.5 and min(bottom, o[3]) - max(top, o[1]) > 0.5
                   for o in theirs):
                return True
        return False

    def _markups_on_lines(self, page, lines):
        """_markups_on_line for many lines, the page's markups read once."""
        boxes = [pymupdf.Rect(ln["bbox"]) for ln in lines]
        if not boxes:
            return []
        out = []
        for an in annotations.each_annot(page):
            if self._on_box(an, boxes):
                out.append(an.xref)
        return out

    @staticmethod
    def _on_box(an, boxes):
        t = an.type[0]
        if t in (pymupdf.PDF_ANNOT_HIGHLIGHT, pymupdf.PDF_ANNOT_UNDERLINE,
                 pymupdf.PDF_ANNOT_STRIKE_OUT, pymupdf.PDF_ANNOT_SQUIGGLY):
            v = an.vertices or []
            quads = [pymupdf.Quad(v[k:k + 4]).rect for k in range(0, len(v) - 3, 4)]
            # all of its marked area lies on one of these lines (mostly overlapping it)
            return bool(quads) and any(
                all(q.get_area() > 0 and (q & box).get_area() >= 0.5 * q.get_area()
                    for q in quads) for box in boxes)
        if t == pymupdf.PDF_ANNOT_TEXT:
            r = an.rect
            return any((box + (-4, -4, 4, 4)).contains(pymupdf.Point(r.x0, r.y0))
                       for box in boxes)
        return False

    def _markups_on_line(self, page, line):
        """xrefs of text markups (highlight, underline, comments...) and sticky notes sitting
        on this line of text: they travel with it when the text is moved."""
        return self._markups_on_lines(page, [line])

    def add_text_at(self, index, pt):
        """Add text tool: type at pt; the text is written into the page itself (like
        Acrobat's Add Text), so PDF viewers can't change it and Edit text can."""
        self.commit_pending()
        if not self.allowed(pymupdf.PDF_PERM_MODIFY):
            self.modify(lambda: None, [index])      # says why it's not allowed
            return
        props = annotations.tool_props("addtext")
        size = float(props.get("fontsize") or 12)
        family = props.get("font") or ""
        page = self.doc[index]
        w = self.pages[index]
        top = pymupdf.Point(pt) * page.rotation_matrix          # displayed coordinates
        # (as wide as one letter: the box grows and shrinks with what's typed)
        disp = pymupdf.Rect(top.x, top.y - size * 0.85, top.x + size * 0.6, top.y + size * 0.35)
        from . import text_styles
        start = text_styles.add_style(family, props.get("bold"), props.get("italic"), size,
                                      annotations.to_rgb(props.get("text_color")) or (0, 0, 0))
        # (the font is each word's own, in its style: one picked in Properties while typing
        # changes the words selected, or all of them)
        ed = InlineEditor(w, w.to_screen(disp * page.derotation_matrix), "",
                          "sans", size * self.zoom, zoom=self.zoom, base=start)
        ed.kz_tool = "addtext"
        self._inline = ed
        self._hook_editor(ed)
        self._see_through(ed, w)

        def done(text, dx, dy, wrap_px):
            self._inline = None
            runs = None
            try:
                if ed.text.toPlainText() == text:
                    runs = ed.styled_runs()
                ed.close_bar()
            except RuntimeError:
                runs = None
            if not text.strip():
                return
            # the size can be changed in Properties while typing
            size = float(annotations.tool_props("addtext").get("fontsize") or 12)
            if runs is not None and abs(size - start.size) > 0.001:
                ratio = size / start.size       # (every word scaled alike)
                runs = [(t, k._replace(size=round(k.size * ratio, 2))) for t, k in runs]
            m = self.doc[index].derotation_matrix
            v = pymupdf.Point(dx / self.zoom, dy / self.zoom) * m - pymupdf.Point(0, 0) * m
            origin = pymupdf.Point(pt) + v
            wrap = wrap_px / self.zoom if wrap_px else None
            used = {}

            def do():
                used["font"] = text_edit.add_text(
                    self.doc[index], origin, text, family, props.get("bold"), props.get("italic"),
                    size, annotations.to_rgb(props.get("text_color")) or (0, 0, 0), wrap,
                    runs=runs)
            self.modify(do, [index])
            font = used.get("font") or ""
            if font.startswith("KZ"):
                self._fonts_added = True
            # (the font most of it is in: one picked in Properties while typing, or the tool's)
            shown = text_styles.main_style(*text_styles.keys_of(runs)).family if runs \
                else family
            if shown and not font.startswith("KZF") and font:
                self.statusMessage.emit(tr("{font} isn't installed in that style or lacks "
                                           "some of these characters; used a standard font.")
                                        .format(font=shown))
            elif font:
                self.statusMessage.emit(tr("Text added to the page. Edit text changes it; "
                                           "Ctrl+Z undoes it."))
        ed.committed.connect(done)
        ed.canceled.connect(lambda: setattr(self, "_inline", None))

    def _edit_size(self):
        """Font size chosen for Edit text in Properties (points), or None = keep each
        line's own size."""
        return float(annotations.tool_props("edittext").get("fontsize") or 0) or None

    def _see_through(self, ed, w, lines=()):
        """Add text and Edit text type in a see-through box over the page (its lines, text
        and markups show under it, to line the words up with them); the text being edited
        is taken off the picture of the page under it while the box is open. A box typed
        enlarged (small text zoomed out) stays white, as does one whose old text can't be
        taken off the picture (see PageWidget.text_pictures)."""
        if ed.enlarged():
            return
        if lines:
            got = w.text_pictures(lines)
            if got is None:
                return
            ed.kz_cover = (got[1], got[2])
        ed.see_through()
        # (the page drawn again without the cover once the box closes, moved or not)
        ed.committed.connect(lambda *_a: w.update())
        ed.canceled.connect(w.update)
        w.update()

    def _hook_editor(self, ed):
        """Properties follows the style of the words selected in the box (and changes them)."""
        ed.formatShown.connect(self.editorFormat)
        self.editorFormat.emit(ed.shown_format())

    def text_tool_props_changed(self):
        """Properties changed while Add text / Edit text is open on the page: show the text
        at the new size right away (it's written at that size when you finish)."""
        ed = self._inline
        tool = getattr(ed, "kz_tool", None)
        if ed is None or tool is None:
            return
        if tool == "addtext":
            size = float(annotations.tool_props("addtext").get("fontsize") or 12)
        else:
            size = self._edit_size() or ed.kz_line_size
        ed.set_pixel_size(size * self.zoom)

    def _edit_font(self):
        """(family, bold, italic) chosen for Edit text in Properties, or None = keep each
        line's own font."""
        p = annotations.tool_props("edittext")
        return (p["font"], bool(p.get("bold")), bool(p.get("italic"))) if p.get("font") else None

    def _apply_text_edit(self, index, line, new, offset, wrap, keep_font=False, size=None,
                         scan="auto", font=None, runs=None, decor=()):
        used = {}
        font = None if keep_font else font

        def do():
            page = self.doc[index]
            moving = []
            if offset[0] or offset[1]:
                for x in self._markups_on_line(page, line):
                    m = annotations.read(page.load_annot(x))
                    if m is not None:
                        moving.append((x, m))
            info = {}
            used["font"] = text_edit.replace_line(page, line, new, offset, wrap, font,
                                                  None if keep_font else size, scan, info,
                                                  runs=runs, decor=decor)
            used["scan"] = info.get("scan")
            d = pymupdf.Point(offset)
            if d.x or d.y:
                from . import links
                old = pymupdf.Rect(line["bbox"])
                links.follow(page, old, old + (d.x, d.y, d.x, d.y), on="text")
            changes = []
            for x, m in moving:
                if "quads" in m:
                    m = annotations.copy(m)
                    m["quads"] = [pymupdf.Quad(q.ul + d, q.ur + d, q.ll + d, q.lr + d)
                                  for q in m["quads"]]
                else:
                    m = annotations.moved(m, d)
                changes.append((x, m))
            if changes:                     # (moved where they are; a note keeps its replies)
                annotations.replace_many(page, changes, olds=dict(moving))
            used["moved"] = len(moving)
        self.modify(do, [index])
        wanted = font
        font = used.get("font") or ""
        sc = used.get("scan")
        if font.startswith("KZ"):
            self._fonts_added = True
        if sc and not (wanted and font.startswith("KZF")):
            if not new.strip():
                self.statusMessage.emit(tr("Removed the line from the scan (Ctrl+Z undoes it)."))
            elif sc.get("unsure"):
                self.statusMessage.emit(tr("The scanned letters didn't match their "
                                           "recognized text, so the font couldn't be told: used "
                                           "Helvetica. Pick a font in Properties to change it."))
            elif font.startswith("KZM") or font in ("helv", "hebo", "heit", "hebi", "tiro",
                                                    "tibo", "tiit", "tibi", "cour", "cobo",
                                                    "coit", "cobi"):
                shown = " ".join([sc["label"]] + ([tr("Bold")] if sc["bold"] else []) +
                                 ([tr("Italic")] if sc["italic"] else []))
                if wanted:
                    msg = tr("{wanted} isn't installed in that style or lacks some of these "
                             "characters. Matched the scan: {font}, {size} pt, in the scan's "
                             "color.")
                elif sc.get("stretch", 1.0) != 1.0:
                    msg = tr("Matched the scan: {font}, {size} pt, {width}% wide (the scan's "
                             "letters are narrower or wider), in the scan's color.")
                else:
                    msg = tr("Matched the scan: {font}, {size} pt, in the scan's color.")
                self.statusMessage.emit(msg.format(wanted=wanted[0] if wanted else "",
                                                   font=shown, size="%g" % sc["size"],
                                                   width="%d" % round(
                                                       100 * sc.get("stretch", 1.0))))
            return
        if font.startswith("KZF"):
            self._fonts_added = True
            self.statusMessage.emit(tr("Edited in {font}.").format(font=wanted[0]))
        elif wanted and new.strip():
            self.statusMessage.emit(tr("{font} isn't installed in that style or lacks some of "
                                       "these characters; kept the line's own font.")
                                    .format(font=wanted[0]))
            if font.startswith("KZS") or font == "KZUni":
                self._fonts_added = True
        elif font.startswith("KZS") or font == "KZUni":
            self._fonts_added = True
            self.statusMessage.emit(tr("Edited using the installed copy of the original font.")
                                    if font.startswith("KZS") else
                                    tr("The original font lacks some of these characters; used "
                                       "a Unicode font for this line."))
        elif font and not font.startswith("KZ"):
            self.statusMessage.emit(tr("Original font isn't available for these characters; "
                                       "used the closest standard font."))

    # ---- redaction ---------------------------------------------------------------------
    def mark_redactions(self, index, rects):
        def do():
            pg = self.doc[index]
            for r in rects:
                a = pg.add_redact_annot(r, fill=(0, 0, 0))
                a.set_colors(stroke=(0.85, 0, 0))
                a.set_info(title=annotations.author(), content=tr("Redaction (not applied yet)"))
                a.update()
        self.modify(do, [index])

    def _search_every_layer(self, text):
        """{page index: rects} of text on every page, in the layers hidden too and outside
        the page's visible area (a page cropped keeps all it had): searching only reads what
        is shown, and a hidden layer's copy of the words (a plan's notes, a draft's) or the
        words cropped away stayed in the file after Search & redact. Searched in a copy
        without the layers' settings, where everything shows, with no clip (redaction then
        removes it from any layer, and outside the visible area too)."""
        doc = self.doc
        copy = None
        if doc.xref_get_key(doc.pdf_catalog(), "OCProperties")[0] != "null":
            copy = self._open_snapshot(self._snapshot())
            copy.xref_set_key(copy.pdf_catalog(), "OCProperties", "null")
        src = copy or doc
        try:
            out = {}
            for i in range(src.page_count):
                rects, tp = find_text.search(src[i], text, flags=find_text.FLAGS,
                                             clip=pymupdf.INFINITE_RECT())
                out[i] = find_text.clear_of_other_lines(tp, rects)
            return out
        finally:
            if copy is not None:
                copy.close()

    def search_redact(self, text):
        hits = self._search_every_layer(text)
        hits = {i: h for i, h in hits.items() if h}
        if hits:
            def do():
                for i, rects in hits.items():
                    pg = self.doc[i]
                    for r in rects:
                        a = pg.add_redact_annot(r, fill=(0, 0, 0))
                        a.set_colors(stroke=(0.85, 0, 0))
                        a.set_info(title=annotations.author(),
                                   content=self.REDACT_TAG + text)
                        a.update()
            self.modify(do, list(hits))
        return sum(len(h) for h in hits.values())

    def erase_content(self, index, rect):
        """Erase content tool: permanently remove the page's own text, images and line art
        inside rect; lines crossing the edge are cut there (see erase.py). Undo works."""
        from . import erase
        page = self.doc[index]
        if any(a.type[0] == pymupdf.PDF_ANNOT_REDACT for a in page.annots()):
            QMessageBox.information(self, tr("Erase content"),
                                    tr("This page has redaction marks that aren't applied yet. "
                                       "Apply or remove them first (erasing would apply them "
                                       "too)."))
            return
        self.clear_selection()
        lost = []
        self.modify(lambda: erase.erase(self.doc[index], rect, lost), [index])
        if lost:
            # (a hatch or other pattern fill crossing the box couldn't be put back around it:
            # said, not passed over as a clean erase)
            self.statusMessage.emit(tr("Erased the content inside the box, but a patterned "
                                       "fill crossing its edge couldn't be kept around it "
                                       "(Ctrl+Z undoes it)"))
        else:
            self.statusMessage.emit(tr("Erased the content inside the box (Ctrl+Z undoes it)"))

    def capture_area(self, index, rect):
        """Capture tool (Bluebeam Snapshot): copy what's in the box, markups included. Ctrl+V
        here pastes it into the page at the same size as what it is: lines and text as
        drawing, a scanned sheet as a picture at its own resolution (capture.py); a picture
        of it also pastes into Word, email and so on."""
        if not self.require_permission(pymupdf.PDF_PERM_COPY,
                                       tr("Copying pictures or page content")):
            return
        from . import clip
        from PySide6.QtGui import QImage
        page = self.doc[index]
        area = (pymupdf.Rect(rect) * page.rotation_matrix) & page.rect    # as displayed
        if area.is_empty:
            return
        from . import capture
        payload = {"w": area.width, "h": area.height}
        dpi = 300 if area.width * area.height < 200_000 else 200
        try:
            payload["pdf"], payload["box"], payload["known"], payload["opaque"] = \
                capture.take(page, area)
            # (which document it's from: a paste into it shares what's already there,
            # capture.share, each object checked to be the same; a Document can't be
            # weakly referenced, and holding it would keep a closed one in memory)
            payload["doc"] = id(self.doc)
            # its pictures are cut to the area while nothing waits on it (a 600 dpi scan's
            # decoding takes most of a second): ready by the time it's pasted
            payload["cutting"] = capture.start_cut(payload["pdf"], payload["box"])
        except Exception:
            # (the picture alone still pastes: drawn now, the page may change)
            from .render_layers import sync_transparency
            sync_transparency(page)     # (drawn as a page opened afresh: see there)
            pix = page.get_pixmap(clip=area, dpi=dpi, annots=True, alpha=False)
            img = QImage(pix.samples_mv, pix.width, pix.height, pix.stride,
                         QImage.Format.Format_RGB888).copy()
            payload["picture"] = lambda: img
        if "picture" not in payload:
            # the picture for other programs (and for a paste as a picture) is drawn when
            # it's first asked for, not now, from the snapshot with its pictures cut (only
            # the area of a scanned sheet decoded)
            got = {}

            def drawn():
                if "img" not in got:
                    got["img"] = capture.picture(_capture_for(payload), payload["box"],
                                                 dpi)
                return got["img"]
            payload["picture"] = drawn
        clip.put("capture", payload, image=payload["picture"])
        self.statusMessage.emit(tr("Captured: Ctrl+V pastes it into a page, as it is here (and "
                                   "as a picture into Word or email)"))

    # ---- Edit objects: the page's own pictures and shapes ------------------
    def content_objects(self, index):
        """Editable objects of page `index` (cached until the next edit)."""
        cache = self._obj_cache
        if index not in cache:
            from . import page_objects
            QApplication.setOverrideCursor(Qt.WaitCursor)
            read = getattr(self, "_prep_read", None)
            try:
                if read is not None and read["key"] == self._prep_key(index):
                    # CAD mode was already reading this page in idle time: finish that
                    # instead of starting over (half of a big sheet may be read already)
                    self._prep_read = None
                    for _ in read["steps"]:
                        pass
                    cache[index] = read["objs"]
                else:
                    cache[index] = page_objects.Objects(self.doc[index])
            except Exception:
                cache[index] = None
            finally:
                QApplication.restoreOverrideCursor()
            _set_aside(cache[index])
        return cache[index]

    TEXT_N = 10 ** 9                   # Edit objects numbers text paragraphs from here

    def _text_again(self, index, item, rect, texts_now, k=0, at=None):
        """The text item selected again after an edit moved it to rect: its own lines, where
        they are now. Moved onto other text, the page's paragraphs take both in as one (the
        owner, 11 Nov: arrow keys carried the block a paragraph passed over along with it):
        then an item of just its lines is made. at: [(rect, text)] where each of its lines
        is now, when the edit knows (a restyle: its lines grew apart)."""
        d = pymupdf.Point(rect.x0 - item["rect"].x0, rect.y0 - item["rect"].y0)
        now = self._lines(index)
        mine = []
        olds = item.get("lines") or []
        if at is not None:
            olds = [(r, {"text": t}) for r, t in at]
            d = pymupdf.Point(0, 0)
        for rr, ln in olds:
            want = pymupdf.Rect(rr) + (d.x, d.y, d.x, d.y)
            text = ln["text"] if at is not None else text_edit.line_text(ln)
            hits = [h for h in now if text_edit.line_text(h[1]) == text and
                    abs(h[0].x0 - want.x0) < 2 and abs(h[0].y0 - want.y0) < 2]
            # (the last: what's written again is put after the page's other text, and a copy
            # of it lying there, untouched, comes first)
            hit = (hits[-1] if at is not None else hits[0]) if hits else None
            if hit is None and at is not None:
                return self._text_again(index, item, rect, texts_now, k)
            if hit is None:
                # moved up to another line, the page reads them as one (a page number put
                # beside its leader dots: random battery, seed 31): its own spans in it
                hit = _spans_in(now, ln, d)
            if hit is None:
                return _text_at(texts_now, rect)
            mine.append(hit)
        cand = _text_at(texts_now, rect)
        ids = {id(ln) for _r, ln in mine}
        if cand is not None and {id(ln) for _r, ln in cand["lines"]} == ids:
            return cand
        if not mine:
            return cand
        box = pymupdf.Rect()
        for rr, _ln in mine:
            box |= rr
        return {"kind": "text", "rect": box, "quad": box.quad, "lines": mine,
                "n": self.TEXT_N + 10 ** 6 + k}

    def text_objects(self, index):
        """The page's visible text as Edit objects items, one per paragraph: kind "text",
        "rect", "lines" [(rect, line)] (cached until the next edit)."""
        if index not in self._text_obj_cache:
            # what Add text wrote is one item each (all of its lines, as it was written);
            # the rest of the text in paragraphs as the lines stack
            added = [b for b in self._added_blocks(index) if any(
                text_edit.visible(ln) for _r, ln in b.lines)]
            mine = {id(ln) for b in added for _r, ln in b.lines}
            items = [{"kind": "text", "rect": b.rect, "quad": b.rect.quad,
                      "lines": [h for h in b.lines if text_edit.visible(h[1])], "added": b}
                     for b in added]
            rest = [h for h in self._lines(index) if id(h[1]) not in mine]
            items += [{"kind": "text", "rect": box, "quad": box.quad, "lines": blk}
                      for box, blk in text_edit.text_blocks(rest)]
            items += [{"kind": "text", "rect": box, "quad": box.quad, "lines": blk,
                       "scan": True}
                      for box, blk in text_edit.text_blocks(self._scan_text(index, rest),
                                                            hidden=True)]
            for i, it in enumerate(items):
                it["n"] = self.TEXT_N + i
            self._text_obj_cache[index] = items
        return self._text_obj_cache[index]

    def hint_other_tool(self, index, pt, tool):
        """A click that picked nothing with one tool on what the other one picks says so in
        the status bar (the owner, 9 Dec 2026: "I like the hint idea as a first step for edit
        vs select"): Select on the page's own lines or pictures, Edit objects on a markup.
        Returns the message shown, or None."""
        if self.cad_like():
            return None                 # (CAD mode picks both kinds with either tool)
        msg = None
        if tool == "select":
            item = None if self.text_cursor_at(index, pt) else self.object_at(index, pt)
            if item is not None and item.get("kind") != "text":
                msg = tr("That's part of the page itself: Edit objects picks it (Select "
                         "picks markups and text).")
        elif tool == "editobjects" and self.annot_at(index, pt) is not None:
            msg = tr("That's a markup: Select picks it (Edit objects picks the page's own "
                     "text, lines and pictures).")
        if msg:
            self.statusMessage.emit(msg)
        return msg

    def _scan_text(self, index, lines):
        """Of lines ([(rect, line)]), the invisible ones lying on a picture: a scan's
        recognized text (OCR), written over the words it read. Edit objects and CAD mode
        pick it as the page's text, as you see it in the scan (the owner, 10 Dec 2026: on a
        scanned and OCR'd drawing, hover, click and lasso found nothing; only a double-click
        did, as Edit text reads every line). Invisible text on no picture (a CAD program's
        searchable copy of the text it drew as lines) is still left out: a click there
        takes the lines drawn."""
        hidden = [(r, ln) for r, ln in lines if not text_edit.visible(ln)]
        if not hidden:
            return []
        try:
            if not self.doc[index].get_images():
                return []           # (no picture on the page: no need to read its objects)
        except Exception:
            return []               # (pictures MuPDF can't list: none to lie on)
        objs = self.content_objects(index)
        pics = [it["quad"] for it in (objs.items if objs is not None and objs.items else [])
                if it["kind"] == "picture"]
        return [(r, ln) for r, ln in hidden
                if any(pymupdf.Point((r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2) in q for q in pics)]

    def object_at(self, index, pt):
        """The topmost picture or shape under PDF point pt, or None. Text comes first: what
        you click on a word is the text, even over a filled shape or picture."""
        pad = 2 / self.zoom
        texts = self.text_objects(index)
        near = self._lookup(index, "texts", texts,
                            lambda t: hit_index.BoxIndex(it["rect"] for it in t))
        hits = [it for it in (texts[i] for i in near.near(pt.x, pt.y, pad))
                if (it["rect"] + (-pad, -pad, pad, pad)).contains(pt)]
        if hits:
            t = min(hits, key=lambda it: it["rect"].get_area())
            return self._group_holding(index, t) or t
        objs = self.content_objects(index)
        return objs.at(pt, 4 / self.zoom) if objs is not None else None

    def _group_holding(self, index, text):
        """The drawing group (Form XObject) Edit objects text item text lies in, or None: the
        smallest group around it, but one filling the page. The page's text reads the same
        inside a group as outside it, so the text in a group (Arrange > Group with text, a
        label in a CAD block, a flattened stamp's words) is picked with its group, as one
        object, not on its own (the owner, 12 Nov: text grouped with lines)."""
        key = (getattr(self, "_gen", 0), id(self.doc), index)
        cached = getattr(self, "_group_boxes", None)
        if cached is None or cached[0] != key:
            objs = self.content_objects(index)
            groups = [it for it in (objs.items if objs is not None and objs.items else [])
                      if it["kind"] == "group" and not it.get("whole")]
            cached = self._group_boxes = (key, groups)
        r = pymupdf.Rect(text["rect"])
        best = None
        for g in cached[1]:
            if (g["rect"] + (-1, -1, 1, 1)).contains(r) and (
                    best is None or g["rect"].get_area() < best["rect"].get_area()):
                best = g
        return best

    def _with_groups(self, index, found, texts):
        """found (objects) and texts, each text lying in a group replaced by that group (once;
        see _group_holding)."""
        out = list(found)
        have = {it["n"] for it in out}
        for t in texts:
            g = self._group_holding(index, t)
            if g is None:
                out.append(t)
            elif g["n"] not in have:
                out.append(g)
                have.add(g["n"])
        return out

    def objects_in(self, index, box):
        """What a selection box takes: the pictures and shapes inside it, or, when it holds
        none (a box around text alone), the text paragraphs inside it. So a box around a CAD
        detail still selects its line work to resize or rotate, labels left alone."""
        objs = self.content_objects(index)
        box = pymupdf.Rect(box)
        found = objs.inside(box) if objs is not None else []
        return found or self._with_groups(
            index, [], [it for it in self.text_objects(index) if box.contains(it["rect"])])

    def cad_objects(self, index, region, crossing=False):
        """What a CAD selection region (page_objects.Box or Lasso) takes with Edit objects, as
        in CAD programs: a window, the pictures, shapes and text lying entirely inside it; a
        crossing one, also the ones it touches."""
        from .page_objects import overlap
        objs = self.content_objects(index)
        found = objs.pick(region, crossing) if objs is not None else []
        texts = []
        for it in self.text_objects(index):
            if not overlap(it["rect"], region.bounds):
                continue
            if region.contains_rect(it["rect"]) or crossing and any(
                    region.touches_rect(r) for r, _ln in it["lines"]):
                texts.append(it)
        return self._with_groups(index, found, texts)

    # ---- CAD mode: the page made ready while nothing happens -------------------------------
    PREP_WAIT = 600             # ms without a new reason before preparing starts
    PREP_SLICE = 0.03           # seconds of preparing at a time
    # the mouse buttons pressed on this view's pages and not yet let go (page_widget: added
    # by a press, taken off by its release and by a move that has them up): the idle
    # preparation waits for them. Qt's own state (QApplication.mouseButtons) can stay "held"
    # when a release never reaches the window (let go outside it, a press left without its
    # release), and a move's buttons say so too: CAD mode's preparation then waited for good
    held_buttons = Qt.MouseButton.NoButton

    def _cad_prepare_soon(self):
        """In CAD mode, read the page's objects and their lines in short slices while you
        aren't doing anything, so the first box, lasso, highlight or command on a big
        drawing starts at once instead of reading the drawing first."""
        if not self.cad_select or getattr(self, "doc", None) is None:
            return
        t = getattr(self, "_prep_timer", None)
        if t is None:
            t = self._prep_timer = QTimer(self)
            t.setSingleShot(True)
            t.timeout.connect(self._cad_prepare_step)
        t.start(self.PREP_WAIT)

    def _cad_prepare_step(self):
        if not self.cad_select or getattr(self, "doc", None) is None or self.doc.is_closed or \
                not getattr(self, "pages", None):
            return
        from . import cad_grips
        if self.held_buttons != Qt.NoButton or cad_grips.owner(self) is not None:
            # a mouse button held (a drag, a box), or a grip or the selection following the
            # pointer after a click (cad_grips.py): not now. A slice run between two mouse
            # moves made each move of a drag on a big sheet wait for it (41 ms a move on the
            # owner's 174,000-object sheet, 23 Nov); it goes on once it's placed
            self._prep_timer.start(self.PREP_WAIT)
            return
        index = self.current_page()
        job = getattr(self, "_prep_job", None)
        objs = self._obj_cache.get(index)
        if job is None or job["index"] != index or job["objs"] is not objs or objs is None:
            # first the page's objects (read in slices too: a 60,000-line sheet takes
            # seconds), then its text (quick), then their lines in slices
            if objs is None:
                if index in self._obj_cache:
                    return                  # (nothing it can read: no more tries)
                self._prepare_read(index)
                return
            self.text_objects(index)
            if objs is not None:
                objs.at_index()             # (what finds the object under the pointer)
            shapes = [it for it in (objs.items if objs is not None else ())
                      if it["kind"] == "shape" and "lines" not in it]
            self._prep_job = {"index": index, "objs": objs, "todo": iter(shapes)}
            if shapes or self.snap_objects:
                self._prep_timer.start(0)
            return
        end = time.monotonic() + self.PREP_SLICE
        # (the collector paused meanwhile: a big drawing's outlines are hundreds of
        # thousands of points, which it went through again and again)
        enabled = gc.isenabled()
        gc.disable()
        try:
            for it in job["todo"]:
                objs.lines(it)
                if time.monotonic() > end:
                    self._prep_timer.start(0)   # more next time round, after any input
                    return
        finally:
            if enabled:
                gc.enable()
        if not job.get("set_aside"):
            job["set_aside"] = True
            _set_aside(objs)                # (the outlines too, now they're all read)
        self._prepare_snaps(index, end)

    def _prepare_snaps(self, index, end):
        """With Snap to objects on, the page's snap points made ready in idle time too, last
        (MuPDF reads the drawing for them in one go; sorting them is done in slices)."""
        from . import snapping
        if not self.snap_objects:
            return
        if self._snap_content.get(index) and index not in self._snap_recheck:
            return                          # (ready)
        if time.monotonic() >= end:
            self._prep_timer.start(0)       # (next time round)
            return
        page = self.doc[index]
        job = getattr(self, "_snap_job", None)
        if job is None or job["key"][0] != self._prep_key(index):
            key = self._content_key(page)
            cached = self._snap_content.get(index)
            if cached and any(c[0] == key for c in cached):
                self._content_snaps(index)  # (one it made before: an undo)
                return
            job = self._snap_job = {"key": (self._prep_key(index), key),
                                    "steps": snapping.content_index_steps(page)}
        try:
            while True:
                idx = next(job["steps"])
                if idx is not None:
                    self._snap_job = None
                    self._snap_store(index, job["key"][1], idx)
                    self._snap_recheck.discard(index)
                    return
                if time.monotonic() >= end:
                    break
        except Exception:
            self._snap_job = None
            return
        self._prep_timer.start(0)           # more next time round, after any input

    def _prep_key(self, index):
        """What an idle read of page index is good for: the same page of the same document,
        not edited since (the cache is a new one after a change)."""
        return (index, id(self.doc), getattr(self, "revision", 0), id(self._obj_cache))

    def _prepare_read(self, index):
        """One slice of reading page index's objects in idle time; they go into the cache
        when done, unless the page changed (or was read another way) meanwhile."""
        from . import page_objects
        key = self._prep_key(index)
        read = getattr(self, "_prep_read", None)
        if read is None or read["key"] != key:
            try:
                objs, steps = page_objects.Objects.steps(self.doc[index])
            except Exception:
                return
            read = self._prep_read = {"key": key, "objs": objs, "steps": steps}
        end = time.monotonic() + self.PREP_SLICE
        try:
            while time.monotonic() < end:
                next(read["steps"])
        except StopIteration:
            self._prep_read = None
            if index not in self._obj_cache:
                self._obj_cache[index] = read["objs"]
                _set_aside(read["objs"])
        except Exception:
            self._prep_read = None
            self._obj_cache.setdefault(index, None)     # (as content_objects does)
            return
        self._prep_timer.start(0)           # more next time round, after any input

    # ---- CAD tab commands (cad_commands.py) ----------------------------------------------
    _cad_cmd = None             # the CAD command running, or None

    def cad_targets(self, only=None):
        """What a CAD command works on: ("objects", page, items) for the drawing's own objects
        selected with Edit objects, ("markups", page, [(xref, model)]) for selected markups,
        ("both", page, {"objects": items, "markups": [(xref, model)]}) when CAD mode's
        selection holds both on one page, or None. only: "objects" or "markups", that part
        alone."""
        objs = mark = None
        if self.obj_sel is not None and self.obj_sel[1]:
            objs = ("objects", self.obj_sel[0], list(self.obj_sel[1]))
        if self.selection is not None:
            models = [(x, m) for x, m in self.selected_models() if m["kind"] != "field"]
            if models:
                mark = ("markups", self.selection[0], models)
        if only == "objects":
            return objs
        if only == "markups":
            return mark
        if objs and mark and objs[1] == mark[1]:
            return "both", objs[1], {"objects": objs[2], "markups": mark[2]}
        return objs or mark

    def cad_outlines(self, index, kind, items):
        """The selection's outlines in page coordinates, for a command's preview."""
        out = []
        if kind == "both":
            return self.cad_outlines(index, "objects", items["objects"]) + \
                self.cad_outlines(index, "markups", items["markups"])
        if kind == "objects":
            for it in items:
                out += self.object_lines(index, it)
            return out
        for _x, m in items:
            if "strokes" in m:
                out += [list(s) for s in m["strokes"]]
            elif "points" in m and m["kind"] in annotations.POINTED:
                pts = list(annotations.path_points(m))
                out.append(pts + pts[:1] if m["kind"] in ("polygon", "m_area", "cloud")
                           else pts)
            elif "quads" in m:
                out += [[q.ul, q.ur, q.lr, q.ll, q.ul] for q in m["quads"]]
            else:
                pts = annotations.outline(m) if annotations.turned(m) else None
                if pts is None:
                    r = annotations.bounds(m)
                    pts = [r.tl, r.tr, r.br, r.bl]
                out.append(list(pts) + [pts[0]])
        return out

    def cad_apply(self, label, mat, copies=None, keep=False):
        try:
            with _busy():
                what = self.cad_targets()
                rev = self.revision
                if what is not None and what[0] == "both" and self._both_refused():
                    out = None              # (neither half of the selection changes)
                elif what is not None and what[0] == "both":
                    # the drawing's objects and the markups, as one undo step
                    self._carried = set()
                    out = self._cad_apply(label, mat, copies, keep, only="objects")
                    kept = self.obj_sel
                    # (the markups on the moved text went with it: not moved again)
                    carried, self._carried = self._carried, set()
                    if out is not False:    # (refused: the markups stay put too)
                        self.then_in_same_step(
                            rev, lambda: self._cad_apply(label, mat, copies, keep,
                                                         only="markups", skip=carried))
                    if kept is not None and self.obj_sel is None:
                        # (changing the markups dropped the page's objects as read before:
                        # the same ones are selected again, so Copy goes on with both)
                        self._reselect_objects(*kept)
                else:
                    out = self._cad_apply(label, mat, copies, keep, what=what)
        except Exception:
            if self._cad_cmd is not None:   # (a command that failed doesn't go on)
                self._cad_cmd.finish()
            raise
        self._cad_seen()
        return out

    def _cad_seen(self):
        """The running command made this change itself (Copy goes on after it): it isn't a
        change to the document under it."""
        if self._cad_cmd is not None:
            self._cad_cmd.rev = getattr(self, "revision", 0)

    def _reselect_objects(self, index, items):
        """Select again the objects items (read before the page changed) as the page is read
        now: shapes and pictures by their place in the drawing order, text by its own lines
        where they are (or by its spot)."""
        objs = self.content_objects(index)
        by_n = {it["n"]: it for it in (objs.items if objs else [])}
        texts = self.text_objects(index) if any(it["kind"] == "text" for it in items) else []
        again = []
        for k, it in enumerate(items):
            if it["kind"] == "text":
                # (by its own lines, _text_again: text moved onto other text is read with it as
                # one paragraph, and an item of just its own lines was selected. Looked for by
                # its box, it was lost, or the other text came along: a markup moved with it
                # by the arrow keys left it unselected after the first press, random battery,
                # seed 12, tagged)
                found = self._text_again(index, it, it["rect"], texts, k)
                if found is not None and all(found is not t for t in again):
                    again.append(found)
            elif it["n"] in by_n:
                again.append(by_n[it["n"]])
        self.select_objects(index, _spans_once(again))

    def _both_refused(self):
        """A selection of the drawing's objects and markups together: True (saying why) when
        the file allows changing only one of them, so neither half is changed alone."""
        for perm in (pymupdf.PDF_PERM_MODIFY, pymupdf.PDF_PERM_ANNOTATE):
            if not self.allowed(perm):
                self.modify(lambda: None, permission=perm)      # (says why)
                return True
        return False

    def then_in_same_step(self, rev, fn):
        """Run fn; its edits join the edit made since revision rev (one Ctrl+Z undoes both).
        If nothing was changed since rev, fn's edits are a step of their own (they mustn't
        join an older, unrelated one)."""
        if self.revision != rev:
            with self.one_undo_step():
                return fn()
        return fn()

    def one_undo_step(self):
        """with view.one_undo_step(): the edits made in it join the edit just before (one
        Ctrl+Z undoes them together), as a burst of arrow-key nudges does."""
        view = self

        class _Joined:
            def __enter__(self):
                self.was = getattr(view, "_merge_edit", False)
                view._merge_edit = True

            def __exit__(self, *exc):
                view._merge_edit = self.was
                return False
        return _Joined()

    def _cad_apply(self, label, mat, copies=None, keep=False, only=None, what=None, skip=()):
        """A CAD command's change to the selection, as one undo step: mat (a Matrix in page
        coordinates) moves / turns / scales / mirrors it; copies (a list of matrices) adds a
        copy for each instead. The drawing's own text only moves."""
        from . import cad_commands, page_objects
        if what is None:                    # (cad_apply passes what it has read already)
            what = self.cad_targets(only)
        if what is None:
            return
        kind, index, items = what
        mats = copies if copies is not None else [mat]
        moving_only = all(cad_commands.is_translation(m) for m in mats)
        texts_moved = [it for it in (items if kind == "objects" else
                                     items["objects"] if kind == "both" else [])
                       if it["kind"] == "text"] if moving_only else []
        if texts_moved:
            # the page's text stays on the page (past its edge, letters are lost at the next
            # move: see move_objects), in CAD mode's moves and arrow keys too
            page = self.doc[index]
            shown = (page.rect * page.derotation_matrix) + (-0.5, -0.5, 0.5, 0.5)
            del page
            if any(not shown.contains(pymupdf.Rect(it["rect"]) + (m.e, m.f, m.e, m.f))
                   for m in mats for it in texts_moved):
                self.statusMessage.emit(tr("The page's own text can't go past the edge of "
                                           "the page, nor its pictures and shapes off it "
                                           "altogether (markups can)."))
                return False
        if kind == "objects":
            texts = [it for it in items if it["kind"] == "text"]
            shapes = [it for it in items if it["kind"] != "text"]
            objs = self._obj_cache.get(index)
            if texts and not moving_only:
                self.statusMessage.emit(tr("The drawing's text can be moved or copied here, "
                                           "not turned, scaled or mirrored: it stays where it "
                                           "is (Edit text changes it)."))
            if copies is not None:
                # the text copied too, with its styles, as page text (added blocks)
                payload = self._page_text_payload(index, texts) \
                    if texts and moving_only else None
                if not shapes and payload is None:
                    return
                self.obj_sel = (index, shapes + (texts if payload is not None else []))
                # many copies of many objects (an array): by reference, as one group placed
                # again and again (fast, and the file stays small)
                big = len(copies) > 20 and len(copies) * len(shapes) > 400
                make = page_objects.block_copies if big else page_objects.copies
                placed = {}
                text_fn = None
                if payload is not None:
                    rm = self.doc[index].rotation_matrix
                    shifts = [pymupdf.Point(m.e, m.f) * rm - pymupdf.Point(0, 0) * rm
                              for m in mats]

                    def write_texts(pg, _texts):
                        for d in shifts:
                            self._write_page_text(pg, payload, d)
                        self._fonts_added = True
                    text_fn = write_texts
                self._objects_edit(label, lambda pg, ns: make(pg, ns, copies, objs, placed),
                                   keep=False, text_fn=text_fn, takes_text=False)
                if keep:
                    # the originals stay selected (Copy goes on placing copies of them), where
                    # the copying left them in the drawing order
                    now = set(placed.get("originals", ()))
                    objs = self.content_objects(index)
                    again = [it for it in (objs.items if objs else []) if it["n"] in now]
                    self.obj_sel = (index, again) if again else None
                    self.pages[index].update()
                return
            if texts and moving_only:
                d = pymupdf.Point(mat.e, mat.f)

                def move_text(page, texts):
                    self._move_text_lines(page, [ln for it in texts for _r, ln in it["lines"]],
                                          (d.x, d.y), self._blocks_of(texts),
                                          self._scan_lines_alone(texts))
                    return [it["rect"] + (d.x, d.y, d.x, d.y) for it in texts]
                self._objects_edit(label, lambda pg, ns: page_objects.transform(pg, ns, mat, objs),
                                   text_fn=move_text)
                return
            if not shapes:
                return
            self.obj_sel = (index, shapes)
            self._objects_edit(label, lambda pg, ns: page_objects.transform(pg, ns, mat, objs))
            return
        # markups
        items = [(x, m) for x, m in items if x not in skip]
        if not items:
            return
        usable = [(x, m) for x, m in items
                  if moving_only or m["kind"] not in annotations.MARKUP]
        if len(usable) < len(items):
            self.statusMessage.emit(tr("Highlights and other text markups stay on their words: "
                                       "they can only be moved or copied."))
        if not usable:
            return
        if copies is None:
            self.commit_models(index, [(x, annotations.transformed(m, mat)) for x, m in usable],
                               olds=dict(usable))
            self.statusMessage.emit(tr("{what} (Ctrl+Z undoes it)").format(what=label))
            return
        models = self._next_counts([m for _x, m in usable])
        made = []

        def do():
            pg = self.doc[index]
            for c in copies:
                for m in models:
                    made.append(annotations.write(pg, annotations.transformed(m, c)).xref)
        self.modify(do, [index], permission=pymupdf.PDF_PERM_ANNOTATE)
        self.statusMessage.emit(tr("{what} (Ctrl+Z undoes it)").format(what=label))

    def _trimmable_annots(self, page):
        """The markups Trim sees: shown, not hidden or locked."""
        if not self.show_markups:
            return
        for an in annotations.each_annot(page):
            if an.type[0] == pymupdf.PDF_ANNOT_POPUP or (an.flags or 0) & (
                    pymupdf.PDF_ANNOT_IS_LOCKED | pymupdf.PDF_ANNOT_IS_HIDDEN):
                continue
            yield an

    def cad_trim(self, index, pt, edges=None):
        with _busy():
            out = self._cad_trim(index, pt, edges)
        self._cad_seen()
        return out

    def _cad_trim(self, index, pt, edges=None):
        """Trim at pt (the CAD tab): the clicked line of the drawing, or line markup, loses
        the part between the nearest lines crossing it (or its end). A rectangle, polygon or
        cloud markup is cut at its corners too (_trim_shape). edges: the cutting edges
        chosen first (polylines in page coordinates), else every line cuts. True if it
        changed."""
        from . import page_objects, trim
        tol = 6 / self.zoom
        page = self.doc[index]
        objs = self.content_objects(index)
        best = None                         # (distance, what, ...)
        near = []
        if objs is not None:
            # every stroked line near the click, not only the topmost: the nearest one is cut
            # (a click just beside a crossing means the line it's on)
            for item in objs.items:
                r = item["rect"]
                pad = tol + item.get("width", 0) / 2 + (trim.BAR_MAX / 2 if item["fill"] else 0)
                # stroked lines, and lines drawn as thin filled bars (some CAD programs
                # write every line that way)
                if item["kind"] == "shape" and (item["stroke"] and not item["fill"] or
                                                item["fill"] and not item["stroke"]) and \
                        r.x0 - pad <= pt.x <= r.x1 + pad and r.y0 - pad <= pt.y <= r.y1 + pad:
                    near.append(item)
        nearest = None                      # (distance, item, subpath number, bar or None)
        for item in near:
            for k, poly in enumerate(objs.lines(item)):
                if len(poly) < 2:
                    continue
                bar = None
                if item["fill"]:
                    bar = trim.bar(poly)
                    if bar is None:
                        continue            # (a filled shape that isn't a line)
                    poly = bar["line"]
                reach = tol + (bar["half"] if bar else item.get("width", 0) / 2)
                _s, d = trim.project(poly, trim._cum(poly), pt)
                if d <= reach and (nearest is None or d < nearest[0]):
                    nearest = (d, item, k, bar)
        if nearest is not None:
            d, item, k, bar = nearest
            state, parts, paint = page_objects.subpaths(objs.data, item["obj"])
            mat = item["obj"]["ctm"] * objs.tm
            if k < len(parts):
                shown = objs.lines(item)[k]         # (the same subpath, already on the page)
                poly = shown if len(shown) == len(parts[k][1]) else \
                    [q * mat for q in parts[k][1]]
                curve, closed = None, parts[k][2]
                if bar is not None:
                    poly, closed = bar["line"], False
                elif page_objects.has_curves(parts[k][0]):
                    # a curve stays a curve: found finely, cut exactly (page_objects.segments)
                    got = page_objects.segments(parts[k][0])
                    if got is not None:
                        segs, closed = got
                        fine, starts = page_objects.flatten(segs)
                        curve = (segs, starts)
                        poly = [q * mat for q in fine]
                best = (d, "object", item, k, poly, closed, state, parts, paint, mat,
                        bar, curve)
        refused = None                      # (distance, why) the nearest shape that can't be
        for an in self._trimmable_annots(page):
            m = annotations.read(an)
            if m is None:
                continue
            shape = self._trim_outline(page, an, m)
            if shape is not None:
                # a rectangle, polygon or cloud (its bumps are in reach), or what's left of one
                poly = shape["poly"]
                _s, d = trim.project(poly, trim._cum(poly), pt)
                if d > tol + shape["reach"]:
                    continue
                if shape.get("why"):
                    if refused is None or d < refused[0]:
                        refused = (d, shape["why"])
                elif best is None or d < best[0]:
                    best = (d, "shape", an.xref, 0, poly, shape["closed"], m, shape)
                continue
            if m["kind"] == "ellipse":
                # a circle or an ellipse (not filled, no cloud: _trim_outline): cut where
                # lines cross it; what's left is an arc (of an ellipse: a polyline along it)
                g = self._ellipse_geom(page, an, m)
                if g is None:
                    continue
                poly = g["poly"]
                _s, d = trim.project(poly, trim._cum(poly), pt)
                if d <= tol and (best is None or d < best[0]):
                    best = (d, "curve", an.xref, 0, poly, True, m, g)
                continue
            if m["kind"] not in ("line", "arrow", "polyline", "ink", "arc"):
                continue
            if m["kind"] == "arc" or m.get("bend") is not None:
                # an arc or a bent line stays one: its parts are arcs / bent lines of the same
                # curve (_curve_parts)
                from . import curves
                poly = [pymupdf.Point(q) for q in curves.path(m)]
                if len(poly) < 2:
                    continue
                _s, d = trim.project(poly, trim._cum(poly), pt)
                if d <= tol and (best is None or d < best[0]):
                    best = (d, "curve", an.xref, 0, poly, False, m, None)
                continue
            strokes = m["strokes"] if m["kind"] == "ink" else [m["points"]]
            for k, poly in enumerate(strokes):
                poly = [pymupdf.Point(q) for q in poly]
                if len(poly) < 2:
                    continue
                _s, d = trim.project(poly, trim._cum(poly), pt)
                if d <= tol and (best is None or d < best[0]):
                    best = (d, "markup", an.xref, k, poly, False, m)
        if refused is not None and (best is None or refused[0] < best[0]):
            self.statusMessage.emit(refused[1])
            return False
        if best is None:
            self.statusMessage.emit(tr("Trim: no line there. Click on a line or curve of the "
                                       "drawing, or on a line, arrow, arc, curve, circle, "
                                       "rectangle, polygon or cloud markup (filled shapes and "
                                       "pictures aren't trimmed)."))
            return False
        poly = best[4]
        r = pymupdf.Rect(poly[0], poly[0])
        for q in poly[1:]:
            r |= q
        r += (-1, -1, 1, 1)
        cutters = []
        if edges is not None:
            # only the cutting edges chosen (the line being cut isn't one of its own edges)
            def same(a, b):
                return len(a) == len(b) and all(abs(p.x - q.x) + abs(p.y - q.y) < 0.01
                                                for p, q in zip(a, b))
            cutters = [list(e) for e in edges if not same(list(e), list(poly))]
        elif objs is not None:
            for it in objs.items:
                if it["kind"] != "shape" or not page_objects.overlap(it["rect"], r):
                    continue
                for k, line in enumerate(objs.lines(it)):
                    if best[1] == "object" and it is best[2] and k == best[3]:
                        continue
                    cutters.append(line)
        for an in self._trimmable_annots(page) if edges is None else ():
            if best[1] in ("markup", "shape", "curve") and an.xref == best[2]:
                continue
            if not page_objects.overlap(an.rect, r):
                continue
            lines, _closed, _filled = self._annot_geometry(an)
            cutters += lines
        if best[1] == "markup" and edges is None:
            m = best[6]
            others = (m["strokes"] if m["kind"] == "ink" else [])
            cutters += [list(s) for j, s in enumerate(others) if j != best[3]]
        if edges is not None and not trim.crosses(poly, cutters):
            # (AutoCAD too: with cutting edges chosen, a line crossing none stays whole)
            self.statusMessage.emit(tr("Trim: that line doesn't cross a cutting edge, so it "
                                       "stays. (To let every line cut, start Trim with nothing "
                                       "selected and press Enter.)"))
            return False
        if best[1] == "shape":
            return self._trim_shape(index, pt, best, cutters)
        if best[1] == "curve":
            return self._trim_curve(index, pt, best, cutters)
        if best[1] == "object" and (best[10] is not None or best[11] is not None):
            return self._trim_object_exact(index, pt, best, cutters, objs)
        pieces = trim.trim(poly, best[5], pt, cutters)
        if pieces is None:
            self.statusMessage.emit(tr("Trim: that's where lines cross. Click on the part of "
                                       "the line to cut away, a little to one side."))
            return False
        if best[1] == "object":
            _d, _w, item, k, _poly, _closed, state, parts, paint, mat = best[:10]
            inv = ~mat
            new = [p_[0] if j != k else [[q * inv for q in pc] for pc in pieces]
                   for j, p_ in enumerate(parts)]

            fresh = {}

            def do():
                fresh["objs"] = page_objects.rewrite_path(self.doc[index], item["n"], state,
                                                          new, paint, objs)
            self.clear_object_selection()
            self.modify(do, [index])
            got = fresh.get("objs")
            if isinstance(got, page_objects.Objects):
                # the page's objects, worked out without reading the drawing again; the
                # trimmed one's lines are known too
                got_item = next((it for it in got.items if it["n"] == item["n"]), None)
                if got_item is not None and pieces:
                    lines = objs.lines(item)
                    got_item["lines"] = lines[:k] + [list(pc) for pc in pieces] + lines[k + 1:]
                self._obj_cache[index] = got
                _set_aside(got)
        else:
            _d, _w, xref, k, _poly, _closed, m = best
            models = []
            if m["kind"] == "ink":
                strokes = [s for j, s in enumerate(m["strokes"]) if j != k] + pieces
                if strokes:
                    n = annotations.copy(m)
                    n["strokes"] = [[pymupdf.Point(q) for q in s] for s in strokes]
                    models.append(n)
            else:
                for pc in pieces:
                    n = annotations.copy(m)
                    n["points"] = [pymupdf.Point(q) for q in pc]
                    if m["kind"] in ("line", "arrow") and len(pc) > 2:
                        n["points"] = [pc[0], pc[-1]]
                    if m["kind"] == "arrow" and abs(n["points"][-1] - m["points"][1]) > 1e-3:
                        n = self._as_line(n)        # (the head stays on the part at the tip)
                    models.append(n)

            self._trim_replace(index, xref, models)
        self.statusMessage.emit(tr("Trimmed (Ctrl+Z undoes it)"))
        return True

    @staticmethod
    def _trim_outline(page, an, m):
        """How Trim sees a closed shape markup (rectangle, polygon, a cloud of either or an
        ellipse cloud) or what's left of one (an open cloud, a polyline made from a
        rectangle or polygon): {"poly" (page coordinates; a closed one's first point again
        at its end, in the order its cloud's arcs go), "closed", "corners" (they cut),
        "cloud" (clouds.closed_cloud / open_shape, or None), "reach" (how far from its line
        a click still finds it)}, {"why", "poly", "reach"} for one it can't trim, or None
        for any other markup (lines, polylines and pen strokes: _cad_trim)."""
        from . import clouds, pdfcoords
        kind = m["kind"]
        width = float(m["props"].get("width", 1) or 0)
        if kind == "opencloud":
            cloud = clouds.open_shape(page, m)
            if not cloud["centers"]:
                return None
            return {"poly": [pymupdf.Point(q) for q in m["points"]], "closed": False,
                    "corners": bool(m.get("sides")), "cloud": cloud,
                    "reach": cloud["radius"] + width / 2}
        if kind == "polyline" and m.get("sides"):
            return {"poly": [pymupdf.Point(q) for q in m["points"]], "closed": False,
                    "corners": True, "cloud": None, "reach": 0.0}
        if kind not in ("rect", "polygon", "ellipse") or not m["props"].get("stroke"):
            return None
        shape = clouds.closed_shape(page, an)
        if shape is None:
            return None
        back = pdfcoords.to_page(page)
        poly = [pymupdf.Point(v) * back for v in shape["verts"]]
        cloud = clouds.closed_cloud(shape) if shape["clouds"] else None
        reach = shape["width"] / 2 + (cloud["radius"] if cloud else 0.0)
        if m["props"].get("fill"):
            return {"poly": poly, "reach": reach,
                    "why": tr("Trim: a filled shape can't be trimmed (set its fill to none in "
                              "Properties first).")}
        if cloud is None and (not shape["corners"] or kind == "ellipse"):
            return None             # (a circle or an ellipse: _cad_trim cuts it as a curve)
        return {"poly": poly, "closed": True, "corners": shape["corners"], "cloud": cloud,
                "reach": reach}

    @staticmethod
    def _as_line(model):
        """An arrow's part away from its tip: the same line without the head."""
        n = annotations.copy(model)
        props = dict(annotations.DEFAULTS["line"])
        props.update({k: v for k, v in model["props"].items() if k in props})
        n["kind"], n["props"] = "line", props
        return n

    @staticmethod
    def _ellipse_geom(page, an, m):
        """A circle or ellipse markup as Trim sees it: {"poly" (page coordinates, closed,
        ELLIPSE_STEPS equal steps of its angle), "at" (angle -> point), "circle"}."""
        from . import clouds, pdfcoords
        if annotations.turned(m):
            r = pymupdf.Rect(m["rect"])
            c = pymupdf.Point((r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2)
            rx, ry, rot = r.width / 2, r.height / 2, annotations.angle(m)
        else:
            shape = clouds.closed_shape(page, an)
            if shape is None:
                return None
            back = pdfcoords.to_page(page)
            pts = [pymupdf.Point(v) * back for v in shape["verts"]]
            box = pymupdf.Rect(pts[0], pts[0])
            for q in pts[1:]:
                box |= q
            c = pymupdf.Point((box.x0 + box.x1) / 2, (box.y0 + box.y1) / 2)
            rx, ry, rot = box.width / 2, box.height / 2, 0.0
        if rx <= 0 or ry <= 0:
            return None

        def at(t):
            q = pymupdf.Point(c.x + rx * math.cos(t), c.y + ry * math.sin(t))
            return annotations.rotate_point(q, c, rot) if rot else q
        n = DocumentView.ELLIPSE_STEPS
        return {"poly": [at(2 * math.pi * k / n) for k in range(n)] + [at(0.0)], "at": at,
                "circle": abs(rx - ry) <= 0.005 * max(rx, ry)}

    ELLIPSE_STEPS = 360

    def _trim_curve(self, index, pt, best, cutters):
        """Trim an arc, a bent line or arrow, or a circle / ellipse markup: the part between
        the nearest crossings on either side of the click goes. The parts left are the same
        curve: arcs of the arc or circle (a circle cut once or not at all goes completely,
        as in AutoCAD), bent lines of the bent line; an arrow keeps its head on the part at
        its tip. One undo step."""
        from . import curves, trim
        _d, _w, xref, _k, poly, closed, m, g = best
        parts = trim.spans(poly, closed, pt, cutters)
        if parts is None:
            self.statusMessage.emit(tr("Trim: that's where lines cross. Click on the part of "
                                       "the line to cut away, a little to one side."))
            return False
        steps = len(poly) - 1
        base = {"text": m.get("text", ""), "author": m.get("author", ""),
                "created": m.get("created", ""), "locked": m.get("locked", False),
                "hidden": m.get("hidden", False)}

        def props_for(kind):
            props = dict(annotations.DEFAULTS[kind])
            props.update({k: v for k, v in m["props"].items() if k in props})
            props["rotation"] = 0
            return props
        models = []
        for s0, s1 in parts:
            u0 = trim.index_at(poly, s0, closed)
            u1 = trim.index_at(poly, s1, closed)
            if m["kind"] == "ellipse":
                t0, t1 = 2 * math.pi * u0 / steps, 2 * math.pi * u1 / steps
                if g["circle"]:
                    n = dict(base, kind="arc", props=props_for("arc"),
                             points=[g["at"](t0), g["at"]((t0 + t1) / 2), g["at"](t1)])
                else:
                    k = max(2, int(math.ceil((t1 - t0) / (2 * math.pi / 180))))
                    n = dict(base, kind="polyline", props=props_for("polyline"),
                             points=[g["at"](t0 + (t1 - t0) * j / k) for j in range(k + 1)])
            elif m["kind"] == "arc":
                got = curves.arc_sweep(*m["points"][:3])
                n = annotations.copy(m)
                if got is None:                     # (its three points on one line)
                    n["points"] = [pymupdf.Point(q) for q in trim.along(poly, False, s0, s1)]
                    n["points"] = [n["points"][0], (n["points"][0] + n["points"][-1]) / 2,
                                   n["points"][-1]]
                else:
                    center, r, a0, sweep = got

                    def on(u):
                        a = a0 + sweep * u / steps
                        return pymupdf.Point(center.x + r * math.cos(a),
                                             center.y + r * math.sin(a))
                    n["points"] = [on(u0), on((u0 + u1) / 2), on(u1)]
            else:                                   # a bent line or arrow
                a, b = (pymupdf.Point(q) for q in m["points"][:2])
                ctl = curves.bend_control(a, b, m["bend"])

                def on(t):
                    v = 1 - t
                    return a * (v * v) + ctl * (2 * v * t) + b * (t * t)
                t0, t1 = u0 / steps, u1 / steps
                n = annotations.copy(m)
                n["points"] = [on(t0), on(t1)]
                n["bend"] = on((t0 + t1) / 2)
                if m["kind"] == "arrow" and t1 < 1 - 1e-9:
                    n = self._as_line(n)
            models.append(n)

        self._trim_replace(index, xref, models)
        self.statusMessage.emit(tr("Trimmed (Ctrl+Z undoes it)"))
        return True

    def _trim_replace(self, index, xref, models):
        """Trim's one step: markup xref replaced by the pieces left (models), or deleted when
        none is (one undo step)."""
        def do():
            pg = self.doc[index]
            if models:
                # (replies, its place in the stacking order and its dates go to the first)
                annotations.replace_many(pg, [(xref, models[0])])
            else:
                pg.delete_annot(pg.load_annot(xref))
            for mod in models[1:]:
                annotations.write(pg, mod)
        self.clear_selection()
        self.modify(do, [index], permission=pymupdf.PDF_PERM_ANNOTATE)

    def _trim_object_exact(self, index, pt, best, cutters, objs):
        """Trim one of the drawing's own curves (its parts keep their curves: cut exactly,
        page_objects.piece_ops), or a line drawn as a thin filled bar (its parts are bars of
        the same width)."""
        from . import page_objects, trim
        _d, _w, item, k, poly, closed, state, parts, paint, mat, bar, curve = best
        spans = trim.spans(poly, closed, pt, cutters)
        if spans is None:
            self.statusMessage.emit(tr("Trim: that's where lines cross. Click on the part of "
                                       "the line to cut away, a little to one side."))
            return False
        inv = ~mat
        pieces, shown = [], []
        for s0, s1 in spans:
            line = [pymupdf.Point(q) for q in trim.along(poly, closed, s0, s1)]
            if bar is not None:
                a, b = line[0], line[-1]
                d = b - a
                if abs(d) <= 1e-9:
                    continue
                nrm = pymupdf.Point(-d.y, d.x) * (bar["half"] / abs(d))
                box = [a + nrm, b + nrm, b - nrm, a - nrm, a + nrm]
                pieces.append([q * inv for q in box])
                shown.append(box)
            else:
                segs, starts = curve
                pieces.append(page_objects.piece_ops(
                    segs, starts, trim.index_at(poly, s0, closed),
                    trim.index_at(poly, s1, closed), closed))
                shown.append(line)
        new = [p_[0] if j != k else pieces for j, p_ in enumerate(parts)]
        fresh = {}

        def do():
            fresh["objs"] = page_objects.rewrite_path(self.doc[index], item["n"], state, new,
                                                      paint, objs)
        self.clear_object_selection()
        self.modify(do, [index])
        got = fresh.get("objs")
        if isinstance(got, page_objects.Objects):
            got_item = next((it for it in got.items if it["n"] == item["n"]), None)
            if got_item is not None and pieces:
                lines = objs.lines(item)
                got_item["lines"] = lines[:k] + shown + lines[k + 1:]
            self._obj_cache[index] = got
            _set_aside(got)
        self.statusMessage.emit(tr("Trimmed (Ctrl+Z undoes it)"))
        return True

    def _trim_shape(self, index, pt, best, cutters):
        """Trim a rectangle, polygon or cloud markup (see _trim_outline): the part between
        the nearest cuts on either side of the click goes, a cut being where another line
        crosses it (or a chosen cutting edge) or one of its own corners. What's left of a
        closed shape is one open markup from the gap round to the gap: a polyline, or an
        open cloud whose arcs are drawn as they were (clouds.py). One undo step."""
        from . import clouds, trim
        _d, _w, xref, _k, poly, closed, m, shape = best
        parts = trim.spans(poly, closed, pt, cutters, corners=shape["corners"])
        if parts is None:
            self.statusMessage.emit(tr("Trim: that's a corner of the shape or where lines "
                                       "cross. Click on the side to cut away, a little away "
                                       "from the corner."))
            return False
        page = self.doc[index]
        models = []
        for s0, s1 in parts:
            if shape["cloud"] is not None:
                n = clouds.part_model(page, m, shape["cloud"], s0, s1, shape["corners"])
            else:
                pts = [pymupdf.Point(q) for q in trim.along(poly, closed, s0, s1)]
                if len(pts) < 2:
                    continue
                if m["kind"] == "polyline":
                    n = annotations.copy(m)
                else:
                    props = dict(annotations.DEFAULTS["polyline"])
                    props.update({k: v for k, v in m["props"].items() if k in props})
                    props["rotation"] = 0
                    n = {"kind": "polyline", "props": props, "text": m.get("text", ""),
                         "author": m.get("author", ""), "created": m.get("created", ""),
                         "locked": m.get("locked", False), "hidden": m.get("hidden", False),
                         "sides": shape["corners"]}
                n["points"] = pts
            if n is not None:
                models.append(n)
        del page

        self._trim_replace(index, xref, models)
        self.statusMessage.emit(tr("Trimmed (Ctrl+Z undoes it)"))
        return True

    def object_lines(self, index, item):
        if item["kind"] == "text":
            q = item["quad"]
            return [[q.ul, q.ur, q.lr, q.ll, q.ul]]
        objs = self.content_objects(index)
        return objs.lines(item) if objs is not None else []

    def selected_objects(self):
        return self.obj_sel[1] if self.obj_sel else []

    def selected_objects_rect(self):
        """The box around the selected objects (worked out once per selection: a repaint
        asks several times, and a big selection has tens of thousands)."""
        from .page_objects import bounding
        sel = self.obj_sel
        got = getattr(self, "_sel_rect", None)
        if got is None or got[0] is not sel:
            got = self._sel_rect = (sel, bounding(it["rect"] for it in self.selected_objects()))
        return pymupdf.Rect(got[1])

    _obj_sel_value = None

    @property
    def obj_sel(self):
        """(page index, [objects]) selected with Edit objects (CAD mode too), or None."""
        return self._obj_sel_value

    @obj_sel.setter
    def obj_sel(self, sel):
        # (set in many places: each says so here, for the Properties panel's Rotation)
        self._obj_sel_value = sel
        try:
            self.objectSelectionChanged.emit()
        except RuntimeError:
            pass                        # (the view is being taken down: nobody to tell)

    def describe_objects(self, items):
        """"1 picture", "2 shapes, 1 group"...: what of the page's own is selected; one group
        alone, "Group (31 objects)": what it holds, counting the groups inside it."""
        if len(items) == 1 and items[0]["kind"] == "group" and items[0].get("xref"):
            from .page_objects import group_size
            key = (getattr(self, "_gen", 0), id(self.doc), items[0]["xref"])
            got = getattr(self, "_group_count", None)
            if got is None or got[0] != key:
                try:
                    n = group_size(self.doc, items[0]["xref"])
                except Exception:
                    n = None            # (unreadable: said as any group is)
                got = self._group_count = (key, n)
            if got[1] is not None:
                return (tr("Group (1 object)") if got[1] == 1 else
                        tr("Group ({n} objects)").format(n=got[1]))
        pics = sum(1 for it in items if it["kind"] == "picture")
        groups = sum(1 for it in items if it["kind"] == "group")
        texts = sum(1 for it in items if it["kind"] == "text")
        shapes = len(items) - pics - groups - texts
        return ", ".join(x for x in (
            (tr("{n} text") if texts == 1 else tr("{n} texts")).format(n=texts)
            if texts else "",
            (tr("{n} picture") if pics == 1 else tr("{n} pictures")).format(n=pics)
            if pics else "",
            (tr("{n} shape") if shapes == 1 else tr("{n} shapes")).format(n=shapes)
            if shapes else "",
            (tr("{n} group") if groups == 1 else tr("{n} groups")).format(n=groups)
            if groups else "") if x)

    def objects_angle(self):
        """The angle of the one picture or group selected, counterclockwise as the page is
        shown (-180 to 180; its top edge's direction), or None: several, or lines and shapes,
        which keep no angle of their own."""
        sel = self.obj_sel
        if sel is None or len(sel[1]) != 1 or sel[1][0]["kind"] not in ("picture", "group"):
            return None
        quad = sel[1][0].get("quad")
        if quad is None:
            return None
        q = pymupdf.Quad(quad) * self.doc[sel[0]].rotation_matrix
        ang = -math.degrees(math.atan2(q.ur.y - q.ul.y, q.ur.x - q.ul.x))
        ang = round(ang, 2) + 0.0
        return ang - 360 if ang > 180 else ang

    def select_objects(self, index, items, add=False):
        """Select pictures / shapes on page index; add=True toggles them in the selection."""
        old = self.obj_sel
        if add and old and old[0] == index:
            have = {it["n"]: it for it in old[1]}
            for it in items:
                if it["n"] in have:
                    del have[it["n"]]
                else:
                    have[it["n"]] = it
            items = sorted(have.values(), key=lambda it: it["n"])
        self.obj_sel = (index, list(items)) if items else None
        self._turned = None             # (selected again: Rotate by starts at 0)
        self._note_picks()
        for i in {old[0] if old else None, index}:
            if i is not None and 0 <= i < len(self.pages):
                self.pages[i].update()
        def count(sel):
            return min(len(sel[1]), 3) if sel else 0
        if count(old) != count(self.obj_sel):
            # menus: Arrange works on objects too (Align needs two, Distribute three)
            self.selectionChanged.emit()
        if items:
            texts = sum(1 for it in items if it["kind"] == "text")
            what = self.describe_objects(items)
            how = (tr("drag to move, Delete deletes, right-click for more (Edit text changes "
                      "the words)") if texts else
                   tr("drag to move, drag a handle to resize, Delete deletes, right-click for "
                      "more"))
            self.statusMessage.emit(tr("Selected {what}: {how}").format(what=what, how=how))

    def clear_object_selection(self):
        self.drop_held()
        if self.obj_sel is not None:
            self.select_objects(self.obj_sel[0], [])

    # ---- a selection across pages ------------------------------------------------------------
    # The selection lives on one page (obj_sel, selection: everything works on it); what was
    # picked on other pages with an additive pick (Ctrl+click, a CAD click or box) stays
    # selected there, held (the owner, 3 Dec 2026: "if I select across different pages, the
    # old selections get unselected"). Delete deletes it with the rest, as one undo step; a
    # pick on a page with something held takes it up again. A plain click elsewhere, Escape,
    # an undo, or an edit of a page with something held lets it go.

    @property
    def held(self):
        """{page index: {"objs": [objects], "marks": [xrefs], "boxes": [rects]}}."""
        return self.__dict__.setdefault("_held", {})

    def drop_held(self, pages=None):
        """Let go of what's held (on these pages; all by default)."""
        held = self.__dict__.get("_held")
        if not held:
            return
        for i in (list(held) if pages is None else pages):
            if held.pop(i, None) is not None and 0 <= i < len(self.pages):
                self.pages[i].update()

    def held_count(self):
        """(objects, markups) held on other pages."""
        return (sum(len(h["objs"]) for h in self.held.values()),
                sum(len(h["marks"]) for h in self.held.values()))

    def hold_others(self, index):
        """Before an additive pick on page index: what's selected on another page is held
        there, and what's held on page index is selected again (to add to)."""
        held = self.held
        if self.obj_sel is not None and self.obj_sel[0] != index:
            i, items = self.obj_sel
            h = held.setdefault(i, {"objs": [], "marks": [], "boxes": []})
            h["objs"] = list(items)
            h["boxes"] += [pymupdf.Rect(it["rect"]) for it in items]
            self.select_objects(i, [])
        if self.selection is not None and self.selection[0] != index:
            i = self.selection[0]
            h = held.setdefault(i, {"objs": [], "marks": [], "boxes": []})
            h["marks"] = self.selected_xrefs()
            for _x, m in self.selected_models():
                try:
                    h["boxes"].append(pymupdf.Rect(annotations.bounds(m)))
                except Exception:
                    continue    # (one that can't say its box: not outlined, still held)
            self._drop_markups()
        got = held.pop(index, None)
        if got:
            if got["objs"]:
                have = self.obj_sel[1] if self.obj_sel is not None else []
                known = {it["n"] for it in have}
                self.select_objects(index, have + [it for it in got["objs"]
                                                   if it["n"] not in known])
            if got["marks"]:
                have = self.selected_xrefs()
                self._set_selection(index, have + [x for x in got["marks"] if x not in have])
        for i in held:
            if 0 <= i < len(self.pages):
                self.pages[i].update()

    def _objects_edit(self, label, fn, keep=True, text_fn=None, links_fn=None,
                      links_first=False, takes_text=True):
        """Run fn(page, ns) on the selected pictures and shapes, then text_fn(page, texts) on
        the selected text, as one undo step; keep them selected. fn may return the page's
        new page_objects.Objects (saves reading the page again). text_fn returns where each
        text paragraph is now (to select it again), or None. takes_text: text_fn takes text
        out (refused on a page with redaction marks not applied yet)."""
        from . import page_objects
        if self.obj_sel is None:
            return
        index, items = self.obj_sel
        ns = [it["n"] for it in items if it["kind"] != "text"]
        texts = [it for it in items if it["kind"] == "text"]

        fresh = {}
        note = self._sheet_note_kept(index, items)

        def do():
            page = self.doc[index]
            if texts and text_fn is not None and takes_text:
                # (refused before anything changes: the shapes' change would already have
                # dropped every step to redo, and taking the edit back doesn't bring them
                # back. Random battery, seed 5)
                text_edit.refuse_with_marks(page, deleting=not keep)
            if ns:
                fresh["objs"] = fn(page, ns)
            # the links made for these objects go along (links_fn); before the text when
            # the text's removal would take them, after it when they follow a move
            if links_fn is not None and links_first and links_fn(page):
                fresh["objs"] = None
            if texts and text_fn is not None:
                # (the shapes first: text removal rewrites the page's drawing instructions)
                fresh["text_rects"] = text_fn(page, texts)
                fresh["objs"] = None
            if links_fn is not None and not links_first and links_fn(page):
                fresh["objs"] = None
            self._keep_sheet_note(index, note)
        before = self._obj_cache.get(index)
        if not self.modify(do, [index]):
            # refused or failed (redaction marks on the page, a font that can't write the
            # text): nothing moved, so what was selected stays selected (it was looked for
            # where it would have gone and the selection dropped: random battery, seed 5,
            # the owner's "unselected mid-move", 11 Nov)
            self._reselect_objects(index, items)
            return
        self._obj_cache.pop(index, None)
        if isinstance(fresh.get("objs"), page_objects.Objects) and before is not None:
            # a move / rotate worked out the page's objects without reading it again
            self._obj_cache[index] = fresh["objs"]
            _set_aside(fresh["objs"])
        self.obj_sel = None
        if keep:
            objs = self.content_objects(index)
            wanted = set(ns)
            again = [it for it in (objs.items if objs else []) if it["n"] in wanted]
            texts_now = self.text_objects(index) if fresh.get("text_rects") else []
            for k, (it, r) in enumerate(zip(texts, fresh.get("text_rects") or [])):
                r, at = r if isinstance(r, tuple) else (r, None)
                found = self._text_again(index, it, r, texts_now, k, at)
                if found is not None and all(found is not x for x in again):
                    again.append(found)
            again = _spans_once(again)
            self.obj_sel = (index, again) if again else None
        self.pages[index].update()
        self.selectionChanged.emit()    # menus (Arrange) follow the reselected objects
        self.statusMessage.emit(tr("{what} (Ctrl+Z undoes it)").format(what=label))

    def move_objects(self, new_rect):
        from . import page_objects
        old = self.selected_objects_rect()
        if self.obj_sel is None:
            return
        page = self.doc[self.obj_sel[0]]
        shown = page.rect * page.derotation_matrix
        del page
        texts = [it for it in self.obj_sel[1] if it["kind"] == "text"]
        moved = pymupdf.Rect(new_rect)
        if texts:
            d = (moved.x0 - old.x0, moved.y0 - old.y0)
            moved = pymupdf.Rect()
            for it in texts:
                moved |= pymupdf.Rect(it["rect"]) + (d[0], d[1], d[0], d[1])
        # (closed sides: a straight line's box has no height or no width, and PyMuPDF's
        # Rect.intersects says an empty box meets nothing, so a level line could not move)
        off_page = not (moved.x0 <= shown.x1 and moved.x1 >= shown.x0
                        and moved.y0 <= shown.y1 and moved.y1 >= shown.y0)
        if not (shown + (-0.5, -0.5, 0.5, 0.5)).contains(moved) if texts else off_page:
            # (the page's own content off the page isn't shown nor read: text partly past
            # the edge lost the letters out there at the next move, and off it altogether it
            # vanished, unselected. Random battery, seed 31: text moved up with the arrow keys
            # past the top of the page. Shapes and pictures may hang over the edge.)
            self.statusMessage.emit(tr("The page's own text can't go past the edge of the "
                                       "page, nor its pictures and shapes off it altogether "
                                       "(markups can)."))
            return False
        objs = self._obj_cache.get(self.obj_sel[0])
        new_rect = pymupdf.Rect(new_rect)
        offset = (new_rect.x0 - old.x0, new_rect.y0 - old.y0)
        if any(it["kind"] == "text" for it in self.obj_sel[1]):
            # text only moves (the box keeps its size: Edit text changes the words)
            new_rect = old + (offset[0], offset[1], offset[0], offset[1])

        def move_text(page, texts):
            self._move_text_lines(page, [ln for it in texts for _r, ln in it["lines"]],
                                  offset, self._blocks_of(texts), self._scan_lines_alone(texts))
            d = pymupdf.Point(offset)
            return [it["rect"] + (d.x, d.y, d.x, d.y) for it in texts]
        from . import links
        parts = [(pymupdf.Rect(it["rect"]), self._obj_on(it)) for it in self.obj_sel[1]]
        self._objects_edit(tr("Moved"), lambda pg, ns: page_objects.move_to(pg, ns, old, new_rect, objs),
                           text_fn=move_text,
                           links_fn=lambda pg: links.follow(pg, old, new_rect, parts=parts))
        return True

    def _scan_lines_alone(self, texts):
        """The ids of the lines of these Edit objects text items that are a scan's recognized
        text (text_objects' "scan") taken without the picture they lie on. Those are moved or
        deleted as Edit text moves or deletes a scanned line, so what you see moves or goes:
        the words in the picture covered with the paper's color and, moved, written again
        to match the scan (scan_text). Taken with their picture, they go with it as they
        are."""
        sel = self.obj_sel[1] if self.obj_sel is not None else []
        pics = [it["quad"] for it in sel if it["kind"] == "picture"]
        out = set()
        for it in texts:
            if not it.get("scan"):
                continue
            r = it["rect"]
            if any(pymupdf.Point((r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2) in q for q in pics):
                continue
            out.update(id(ln) for _r, ln in it["lines"])
        return out

    def _rewrite_scan_lines(self, page, lines, offset):
        """Lines of a scan's recognized text moved by offset (points), or deleted (offset
        None), each as Edit text does it (text_edit.replace_line on the scan)."""
        from . import text_styles
        if offset is not None:
            # the last line in the direction of the move first: a line written where
            # another one is still to be taken out would go with it
            lines = sorted(lines, key=lambda ln: -(
                (ln["bbox"][0] + ln["bbox"][2]) * offset[0] +
                (ln["bbox"][1] + ln["bbox"][3]) * offset[1]))
        for line in lines:
            text = text_edit.line_text(line)
            if offset is None:
                text_edit.replace_line(page, line, "", (0, 0), None, None, None, "auto", {})
                continue
            styled = text_styles.read_line(page, line)
            used = text_edit.replace_line(page, line, text, offset, None, None, None, "auto",
                                          {}, runs=text_styles.runs_of(styled.text,
                                                                       styled.keys),
                                          decor=styled.decor)
            if (used or "").startswith("KZ"):
                self._fonts_added = True

    def _scan_text_selected(self):
        """True (and the status bar says why) when the Edit objects selection holds a scan's
        recognized text: its color, font and size aren't changed here (it's invisible; the
        words you see are the scan's)."""
        if self.obj_sel is None or not any(it.get("scan") for it in self.obj_sel[1]):
            return False
        self.statusMessage.emit(tr("Text recognized on a scan keeps its look here: change its "
                                   "words with Edit text (double-click them)."))
        return True

    @staticmethod
    def _blocks_of(texts):
        """The marked blocks (added_text) of Edit objects text items."""
        return [it["added"] for it in texts if it.get("added") is not None]

    def _move_text_lines(self, page, lines, offset, blocks=(), scan=()):
        """Move lines of the page's text by offset (points), with the highlights and other
        markups on them. The last line in the direction of the move goes first, so a moved
        line never lands on one that is still to be taken out. blocks: the marked blocks
        (added_text) among them, each kept one block where it now is. scan: the ids of the
        lines that are a scan's recognized text moved without its picture
        (_scan_lines_alone), each moved as Edit text moves a scanned line."""
        dx, dy = offset
        if not (dx or dy):
            return
        d = pymupdf.Point(offset)
        on = self._markups_on_lines(page, lines)
        # (a CAD selection holding these markups too mustn't move them a second time)
        self._carried = getattr(self, "_carried", set()) | set(on)
        found = annotations.load_annots(page, on)
        moving = []
        for x in on:
            m = annotations.read(found[x]) if x in found else None
            if m is not None:
                moving.append((x, m))
        del found
        if scan:
            self._rewrite_scan_lines(page, [ln for ln in lines if id(ln) in scan], offset)
            lines = [ln for ln in lines if id(ln) not in scan]
        # the lines shifted where they're written, in their own fonts (a book's math, in
        # fonts of its own, came out garbled written again: MrWorldAr, #217); else all of
        # them written again at once (one redaction: one by one, a sheet's labels took a
        # minute)
        from . import text_shift
        if lines and not blocks and text_shift.shift_lines(page, lines, offset):
            used = []
        else:
            used = text_edit.move_lines(page, lines, offset, blocks) if lines else []
        if any(u.startswith("KZ") for u in used):
            self._fonts_added = True
        changes = []
        for x, m in moving:
            if "quads" in m:
                m = annotations.copy(m)
                m["quads"] = [pymupdf.Quad(q.ul + d, q.ur + d, q.ll + d, q.lr + d)
                              for q in m["quads"]]
            else:
                m = annotations.moved(m, d)
            changes.append((x, m))
        if changes:
            annotations.replace_many(page, changes)

    def rotate_objects(self, degrees):
        from . import page_objects
        if self.obj_sel is None:
            return
        if any(it["kind"] == "text" for it in self.obj_sel[1]):
            self.statusMessage.emit(tr("Text can be moved or deleted here, not turned: select "
                                       "only pictures and shapes to rotate them"))
            return
        rect = self.selected_objects_rect()
        objs = self._obj_cache.get(self.obj_sel[0])
        from . import links
        c = (rect.tl + rect.br) / 2
        turn = pymupdf.Matrix(1, 0, 0, 1, -c.x, -c.y) * pymupdf.Matrix(degrees) * \
            pymupdf.Matrix(1, 0, 0, 1, c.x, c.y)

        boxes = [pymupdf.Rect(it["rect"]) for it in self.obj_sel[1]]

        def turn_links(pg):
            mine = list({ln["xref"]: ln for r in boxes
                         for ln in links.attached(pg, r, "object")}.values())
            if mine:
                links.transform(pg, mine, turn)
            return bool(mine)
        before, key = self.revision, self._turn_key()
        self._objects_edit(tr("Rotated"), lambda pg, ns: page_objects.rotate(pg, ns, rect, degrees, objs),
                           links_fn=turn_links)
        if self.obj_sel is not None and self.revision != before:
            # how far they've turned since they were selected (Properties > Rotate by shows
            # it; counterclockwise as shown, -180 to 180)
            total = (self._turned[1] if self._turned and self._turned[0] == key else 0.0)
            total = (total - degrees + 180.0) % 360.0 - 180.0
            self._turned = (self._turn_key(), round(total, 6) + 0.0)

    _turned = None                      # (_turn_key(), degrees) for objects_turned

    def _turn_key(self):
        if self.obj_sel is None:
            return None
        return (self.obj_sel[0], tuple(sorted(it["n"] for it in self.obj_sel[1])))

    def objects_turned(self):
        """How far the selected pictures and shapes have been turned since they were selected
        (degrees counterclockwise as shown, -180 to 180): Properties > Rotate by shows it."""
        if self._turned is None or self._turned[0] != self._turn_key():
            return 0.0
        return self._turned[1]

    _turn_typed = 15.0                  # the angle Rotate by an angle... offers (the last one)

    def rotate_objects_by(self):
        """Rotate by an angle... (Edit objects' right-click menu): the selected pictures and
        shapes turned about their middle by a typed angle, in degrees counterclockwise as the
        page is shown (as a markup's Rotation and CAD mode's Rotate; -90 turns clockwise).
        Their round handle turns them by dragging."""
        if self.obj_sel is None:
            return
        deg, ok = QInputDialog.getDouble(
            self, tr("Rotate by an angle"),
            tr("Angle in degrees (counterclockwise; -90 turns clockwise):"),
            DocumentView._turn_typed, -360.0, 360.0, 2)
        if not ok or abs(deg) < 1e-9:
            return
        DocumentView._turn_typed = deg
        self.rotate_objects(-deg)       # (rotate_objects: clockwise as shown)

    def arrange_objects(self, how):
        """Stacking order of the page's own pictures and shapes (Edit objects): bring them
        in front of what covers them (text too), or send them behind."""
        from . import page_objects
        if self.obj_sel is None:
            return
        if any(it["kind"] == "text" for it in self.obj_sel[1]):
            self.statusMessage.emit(tr("Stacking order is for pictures and shapes: select "
                                       "only those to bring them forward or send them back"))
            return
        index, items = self.obj_sel
        ns = [it["n"] for it in items]
        moved = {"ok": False}

        def do():
            moved["ok"] = page_objects.reorder(self.doc[index], ns, how)
        if how in ("forward", "backward"):
            # nothing overlapping in that direction: say so instead of an empty undo step
            if not page_objects.reorder(self.doc[index], ns, how, dry_run=True):
                self.statusMessage.emit(tr("Nothing overlaps it in that direction"))
                return
        self.modify(do, [index])
        self._obj_cache.pop(index, None)
        # the moved objects get new positions in the drawing order: select them again by place
        rects = [pymupdf.Rect(it["rect"]) for it in items]
        objs = self.content_objects(index)
        again = [it for it in (objs.items if objs else [])
                 if any(abs(it["rect"].x0 - r.x0) < 0.05 and abs(it["rect"].y0 - r.y0) < 0.05
                        and abs(it["rect"].x1 - r.x1) < 0.05 and abs(it["rect"].y1 - r.y1) < 0.05
                        for r in rects)]
        self.obj_sel = (index, again) if again else None
        self.pages[index].update()
        # the edit cleared the selection (and the Arrange buttons with it): tell the menus
        self.selectionChanged.emit()
        label = {"front": tr("Brought to front"), "back": tr("Sent to back"),
                 "forward": tr("Brought forward"), "backward": tr("Sent backward")}[how]
        self.statusMessage.emit(tr("{what} (Ctrl+Z undoes it)").format(what=label))

    def delete_everything_selected(self):
        """Delete what is selected: the drawing's objects and the markups (CAD mode selects
        both at once), and what's held selected on other pages, as one undo step."""
        held = dict(self.held)
        self.held.clear()
        rev = self.revision
        objs_here = self.obj_sel is not None and bool(self.obj_sel[1])
        self._delete_selected_here()
        if self.revision == rev and objs_here:
            self.held.update(held)      # (asked about removing text, and canceled: all stays)
            return
        for i in sorted(held):
            if not 0 <= i < self.doc.page_count:
                continue
            h = held[i]

            def one(i=i, h=h):
                self.cad_fields = ()            # (the fields went with the first page's)
                self.select_objects(i, h["objs"])
                self._drop_markups()
                if h["marks"]:
                    self._set_selection(i, h["marks"])
                self._delete_selected_here()
            before = self.revision
            self.then_in_same_step(rev, one)
            if self.revision == before and h["objs"]:
                break                   # (asked about removing text, and canceled)
        for i in held:
            if 0 <= i < len(self.pages):
                self.pages[i].update()

    def _delete_selected_here(self):
        rev = self.revision
        fields = list(self.cad_fields)      # (form fields a selection box took)
        if self.obj_sel is not None:
            if self.selection is not None and self._both_refused():
                return
            self.delete_objects()
            if self.revision == rev:
                return                  # (asked about removing text, and canceled)
        if self.selection is not None:
            fields = [f for f in fields if f != self.selection]
            self.then_in_same_step(rev, self.delete_selected)
        for index, xref in fields:
            self.then_in_same_step(rev, lambda i=index, x=xref: self.delete_field(i, x))

    def delete_objects(self):
        from . import page_objects
        if self.obj_sel is None:
            return
        index, items = self.obj_sel
        texts = [it for it in items if it["kind"] == "text"]
        if texts and not self._confirm_text_removal(index, texts):
            return

        def delete_text(page, texts):
            scan = self._scan_lines_alone(texts)
            lines = [ln for it in texts for _r, ln in it["lines"]]
            if scan:
                self._rewrite_scan_lines(page, [ln for ln in lines if id(ln) in scan], None)
                lines = [ln for ln in lines if id(ln) not in scan]
            if lines:
                text_edit.delete_lines(page, lines)
        from . import links
        boxes = [(pymupdf.Rect(it["rect"]), self._obj_on(it)) for it in items]

        def drop_links(pg):
            mine = {ln["xref"]: ln for r, on in boxes for ln in links.attached(pg, r, on)}
            if mine:
                links.remove(pg, list(mine.values()), keep_text=True)
            return bool(mine)
        objs = self._obj_cache.get(self.obj_sel[0])
        self._objects_edit(tr("Deleted"), lambda pg, ns: page_objects.delete(pg, ns, objs),
                           keep=False, text_fn=delete_text,
                           links_fn=drop_links, links_first=True)

    def _confirm_text_removal(self, index, texts):
        """Taking text out removes every letter the cut touches. When that would take
        letters of other text overlapping it too, ask first."""
        bands = [b for it in texts for _r, ln in it["lines"] for b in text_edit.removal_bands(ln)]
        others = 0
        for w in self._words(index):                 # one entry per letter
            r = pymupdf.Rect(w[:4])
            c = pymupdf.Point((r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2)
            # this text's own letters are centered on its cut; others only touch it
            if w[4].strip() and any(r.intersects(b) for b in bands) and \
                    not any(c in (b + (-0.5, -0.5, 0.5, 0.5)) for b in bands):
                others += 1
        if not others:
            return True
        return QMessageBox.question(
            self, tr("Delete text"),
            tr("{n} letter(s) of other text overlap this text and would be deleted with "
               "it.\n\nDelete anyway? (Ctrl+Z undoes it.)").format(n=others)) == QMessageBox.Yes

    def delete_text_at(self, index, pt):
        """Edit text tool, right-click > Delete text: take out the paragraph under pt."""
        self.commit_pending()
        hit = [it for it in self.text_objects(index) if (it["rect"] + (-2, -2, 2, 2)).contains(pt)]
        if not hit:
            self.statusMessage.emit(tr("No text there"))
            return
        item = min(hit, key=lambda it: it["rect"].get_area())
        self.obj_sel = (index, [item])
        self.delete_objects()
        self.obj_sel = None

    def recolor_objects(self, stroke=None, fill=None, text=None):
        """Edit objects > Line color / Fill color / Text color: the selected shapes' line or
        fill color, or the selected text's color, each (r, g, b) from 0 to 1 (None: as it
        is), in one undo step; they stay selected."""
        from . import page_objects
        if self.obj_sel is None or (stroke is None and fill is None and text is None):
            return
        if text is not None and self._scan_text_selected():
            return
        index = self.obj_sel[0]
        cache = self._obj_cache.get(index)

        def shapes(page, ns):
            if stroke is None and fill is None:
                return cache
            return page_objects.recolor(page, ns, stroke, fill, cache)

        def texts(page, its):
            if text is not None:
                lines = [ln for it in its for _r, ln in it["lines"]]
                used = text_edit.recolor_lines(page, lines, text, self._blocks_of(its))
                if any(u.startswith("KZ") for u in used):
                    self._fonts_added = True
            return [it["rect"] for it in its]
        self._objects_edit(tr("Text color changed") if text is not None else
                           tr("Color changed"), shapes, text_fn=texts,
                           takes_text=text is not None)

    _TEXT_STYLE_SAMPLE = 40             # lines read for object_text_style (a big selection)

    def object_text_style(self):
        """For Properties: the style of the page's text selected in Edit objects, as
        {"bold", "italic", "underline", "strike"} (True when all of it has it), "fontsize"
        (points), "text_color" ("#rrggbb") and "text_back" (its Text background: "#rrggbb",
        "-" for none), each "" when it differs, and "font" ("": as it is). None when no text
        is selected. A big selection is judged by its first lines."""
        from . import text_styles
        if self.obj_sel is None:
            return None
        index, items = self.obj_sel
        lines = [ln for it in items if it["kind"] == "text" for _r, ln in it["lines"]]
        if not lines:
            return None
        page = self.doc[index]
        flags = {"bold": True, "italic": True, "underline": True, "strike": True}
        sizes, colors, backs = set(), set(), set()
        # (the page read once for them all: one read a line walked a big drawing each time)
        for st in text_styles.read_lines(page, lines[:self._TEXT_STYLE_SAMPLE]):
            for c, k in zip(st.text, st.keys):
                if c.isspace():
                    continue
                for key in flags:
                    flags[key] = flags[key] and bool(getattr(k, key))
                sizes.add(round(k.size, 1))
                colors.add(k.color & 0xFFFFFF)
                backs.add(k.back)
        out = dict(flags, font="")
        out["fontsize"] = sizes.pop() if len(sizes) == 1 else ""
        out["text_color"] = ("#%06x" % colors.pop()) if len(colors) == 1 else ""
        back = backs.pop() if len(backs) == 1 else None
        out["text_back"] = "" if back is None else "-" if back < 0 else "#%06x" % back
        return out

    def style_text_objects(self, changes):
        """Properties with the page's text selected in Edit objects: changes ({"bold",
        "italic", "underline", "strike"}: on or off; "fontsize": points; "text_color":
        "#rrggbb"; "text_back": "#rrggbb" or "-" for none; "font": an installed family)
        given to all of it, each word keeping the
        rest of its style, the text written again where it is (text_edit.restyle_lines), in
        one undo step; it stays selected. Text color alone goes the quicker way
        (recolor_objects)."""
        from PySide6.QtGui import QColor
        if self.obj_sel is None or not changes:
            return
        if self._scan_text_selected():
            return
        if set(changes) == {"text_color"}:
            c = QColor(changes["text_color"])
            if c.isValid():
                self.recolor_objects(text=(c.redF(), c.greenF(), c.blueF()))
            return
        swap = {k: bool(changes[k]) for k in ("bold", "italic", "underline", "strike")
                if k in changes}
        if "text_color" in changes and QColor(changes["text_color"]).isValid():
            c = QColor(changes["text_color"])
            swap["color"] = (c.red() << 16) | (c.green() << 8) | c.blue()
        if "text_back" in changes:
            c = QColor(changes["text_back"]) if changes["text_back"] != "-" else None
            swap["back"] = (c.red() << 16) | (c.green() << 8) | c.blue() \
                if c is not None and c.isValid() else -1
        size = changes.get("fontsize")
        family = changes.get("font") or None

        def change(k):
            return k._replace(**swap) if swap else k

        def texts(page, its):
            # a new size or font changes the words' widths: a paragraph of several level
            # lines is wrapped again to its own width, as Edit text does (written again line
            # by line, its first line ran off the page: random battery, seed 13); the rest
            # (labels, sideways text, Add text's blocks) is written again where it is
            from . import text_styles
            rewrap = [it for it in its if (size or family) and len(it["lines"]) > 1 and
                      it.get("added") is None and
                      all(abs(ln["dir"][0] - 1) < 1e-3 for _r, ln in it["lines"])]
            here = [it for it in its if all(it is not x for x in rewrap)]
            boxes = {}
            used = []
            if here:
                paras = [[ln for _r, ln in it["lines"]] for it in here]
                ratio = {}
                for it in here:
                    lines = [ln for _r, ln in it["lines"]]
                    st = text_styles.read_lines(page, lines[:1])[0]
                    main = text_styles.main_style(st.text, st.keys, st.main).size
                    ratio[id(it)] = float(size) / main if size and main > 0 else 1.0
                # (the lines as they are: of the lines with its words where one of its lines
                # is now, the restyled one is one that wasn't there before, else the last,
                # as what's written again goes after the page's other text. A legend lying
                # on a copy of itself was selected again as the copy, not underlined:
                # nightly battery, issue #135, seed 2026112603)
                before = {_line_key(ln) for _r, ln in text_edit.text_lines(page)}
                used += text_edit.restyle_lines(page, paras, change, family=family,
                                                size=float(size) if size else None,
                                                blocks=self._blocks_of(here))
                # where each one's lines are now (to select it again): its first line where
                # it was, the others as far from it as the size grew
                now = text_edit.text_lines(page)
                for it in here:
                    lines = [ln for _r, ln in it["lines"]]
                    first = pymupdf.Point(lines[0]["spans"][0]["origin"])
                    box = pymupdf.Rect()
                    at = []
                    for ln in lines:
                        o = pymupdf.Point(ln["spans"][0]["origin"])
                        want = first + (o - first) * ratio[id(it)]
                        words = text_edit.line_text(ln).strip()
                        near = [(r, h) for r, h in now
                                if abs(pymupdf.Point(h["spans"][0]["origin"]) - want) < 0.75]
                        hits = [(r, h) for r, h in near
                                if text_edit.line_text(h).strip() == words]
                        # (or the start of it: grown onto other text on its baseline, the page
                        # reads the rest of it in that text's line)
                        hits = hits or [(r, h) for r, h in near if text_edit.line_text(h).strip()
                                        and words.startswith(text_edit.line_text(h).strip())]
                        # (of its new size: the same words lying there in another size were
                        # on the page before too, as was the restyled line when only its
                        # underline changed. A leader of dots on a smaller one was selected
                        # again as that: nightly battery, issue #135, seed 2026112801)
                        grown = text_edit.main_span(ln)["size"] * ratio[id(it)]
                        hits = [x for x in hits if abs(text_edit.main_span(x[1])["size"] - grown)
                                < max(0.3, 0.05 * grown)] or hits
                        got = next((x for x in hits if _line_key(x[1]) not in before),
                                   hits[-1] if hits else None)
                        if got is not None:
                            box |= got[0]
                            at.append((pymupdf.Rect(got[0]), text_edit.line_text(got[1])))
                    # (its lines where they are now too: the page's paragraphs, read again,
                    # can take a line of other text lying there in; see _text_again)
                    boxes[id(it)] = (box, at) if len(at) == len(lines) else \
                        box if not box.is_empty else it["rect"]
            for it in rewrap:
                lines = [ln for _r, ln in it["lines"]]
                st = text_styles.read_paragraph(page, lines)
                keys = [change(k)._replace(size=round(float(size), 2)) if size else change(k)
                        for k in st.keys]
                name, box, _bases = text_edit.replace_paragraph(
                    page, lines, st.text, font=(family, False, False) if family else None,
                    runs=text_styles.runs_of(st.text, keys), decor=st.decor)
                used.append(name)
                boxes[id(it)] = pymupdf.Rect(box)
            if any(u and u.startswith("KZ") for u in used):
                self._fonts_added = True
            return [boxes.get(id(it), it["rect"]) for it in its]
        names = {"bold": tr("Bold"), "italic": tr("Italic"), "underline": tr("Underline"),
                 "strike": tr("Strikethrough"), "fontsize": tr("Font size"),
                 "font": tr("Font"), "text_color": tr("Text color"),
                 "text_back": tr("Text background")}
        label = tr("{what} changed").format(what=names[next(iter(changes))]) \
            if len(changes) == 1 else tr("Text style changed")
        self._objects_edit(label, lambda page, ns: self._obj_cache.get(self.obj_sel[0]),
                           text_fn=texts)

    def object_line_width(self):
        """The line width (points on the page) of the selected shapes with an outline: one
        number when they all have the same, "" when they differ, None when none has one."""
        from . import page_objects
        if self.obj_sel is None:
            return None
        index, items = self.obj_sel
        objs = self._obj_cache.get(index)
        found = objs.found if objs is not None else None
        widths = set()
        for it in items:
            if it["kind"] == "shape" and it.get("stroke"):
                d = found[it["n"]] if found and it["n"] < len(found) else it
                widths.add(round(page_objects.page_width(d), 3))
        if not widths:
            return None
        return widths.pop() if len(widths) == 1 else ""

    def object_style(self):
        """For Properties: what the selected shapes are drawn with ({"stroke", "fill",
        "dash"}: the outlined ones' color and Line style, the filled ones' fill color) and the
        arrowheads of the open lines among them ({"start", "end", "mid"} and their Arrowhead
        size "head_size", 1 the size the line width gives); each value "" when they differ,
        and a key left out when none of them has it."""
        from . import page_objects as P
        if self.obj_sel is None:
            return {}
        index, items = self.obj_sel
        objs = self._obj_cache.get(index)
        if objs is None or not objs.found:
            return {}
        vals = {k: set() for k in ("stroke", "fill", "dash", "start", "end", "mid",
                                   "head_size")}
        for it in items:
            if it["kind"] != "shape" or it["n"] >= len(objs.found):
                continue
            d = objs.found[it["n"]]
            st = P.style_of(d)
            if st["stroke"]:
                vals["stroke"].add(st["stroke"])
                vals["dash"].add(st["dash"])
            if st["fill"]:
                vals["fill"].add(st["fill"])
            h = P.heads_of(objs.data, d)
            body = P._split(objs.data[d["start"]:d["end"]])[1]
            if st["stroke"] and P.can_have_heads(body, h[3] if h else 0):
                h = h or ("none", "none", "none", 0, 1.0)
                for k, v in zip(("start", "end", "mid"), h):
                    vals[k].add(v)
                vals["head_size"].add(round(h[4], 4))
        return {k: (v.pop() if len(v) == 1 else "") for k, v in vals.items() if v}

    def style_objects(self, stroke=None, fill=None, dash=None, heads=None):
        """Properties on the page's own shapes: Line color / Fill color (#rrggbb), Line style
        (a key of page_objects.DASHES) and arrowheads ({"start", "end", "mid"} -> none, open
        or closed, and "size" -> their Arrowhead size, on open lines), in one undo step; they
        stay selected."""
        from . import page_objects
        if self.obj_sel is None or (stroke is None and fill is None and dash is None and
                                    not heads):
            return

        def rgb(h):
            from PySide6.QtGui import QColor
            c = QColor(h)
            return (c.redF(), c.greenF(), c.blueF())
        cache = self._obj_cache.get(self.obj_sel[0])
        self._objects_edit(
            tr("Arrowheads changed") if heads else tr("Line style changed") if dash else
            tr("Color changed"),
            lambda page, ns: page_objects.recolor(
                page, ns, stroke=rgb(stroke) if stroke else None,
                fill=rgb(fill) if fill else None, objs=cache, dash=dash, heads=heads),
            takes_text=False)

    def set_object_width(self, width):
        """Properties > Line width on the page's own objects: the selected shapes' lines drawn
        width points wide on the page, in one undo step; they stay selected."""
        from . import page_objects
        if self.obj_sel is None or width is None:
            return
        cache = self._obj_cache.get(self.obj_sel[0])
        self._objects_edit(tr("Line width changed"),
                           lambda page, ns: page_objects.recolor(page, ns, objs=cache,
                                                                 width=float(width)),
                           takes_text=False)

    def object_colors(self):
        """What the selected objects can have changed: {"stroke", "fill", "text"} (Line
        color: shapes with an outline; Fill color: filled ones; Text color: text)."""
        if self.obj_sel is None:
            return set()
        out = set()
        for it in self.obj_sel[1]:
            if it["kind"] == "shape":
                if it.get("stroke"):
                    out.add("stroke")
                if it.get("fill"):
                    out.add("fill")
            elif it["kind"] == "text":
                out.add("text")
        return out

    def pick_object_color(self, what):
        """Ask for the color (what: "stroke", "fill" or "text") and give it to the selected
        objects. The color picked last for each is offered first."""
        from PySide6.QtGui import QColor
        from . import color_picker
        titles = {"stroke": tr("Line color"), "fill": tr("Fill color"),
                  "text": tr("Text color")}
        last = getattr(self, "_object_colors", {})
        start = QColor(last.get(what, "#000000" if what != "fill" else "#ffffff"))
        got = color_picker.get_color(start, self, titles[what], doc=self.doc)
        if not got.isValid():
            return
        last[what] = got.name()
        self._object_colors = last
        self.recolor_objects(**{what: (got.redF(), got.greenF(), got.blueF())})

    def ungroup_objects(self):
        """Take the selected groups apart: their shapes, pictures and text become separate
        objects of the page (Edit objects, Edit text)."""
        from . import page_objects
        if self.obj_sel is None or not any(it["kind"] == "group" for it in self.obj_sel[1]):
            return
        index = self.obj_sel[0]
        groups = sorted((it for it in self.obj_sel[1] if it["kind"] == "group"),
                        key=lambda it: it["n"])
        # each group's pieces take its place in the drawing order: selected afterwards, as
        # Ungroup leaves a group of markups selected
        sizes = []
        for g in groups:
            try:
                sizes.append(len(page_objects.scan(self.doc.xref_stream(g["xref"]) or b"")))
            except Exception:
                sizes.append(None)
        before = self.content_objects(index)
        before = len(before.items) if before is not None and before.items is not None else None
        self.obj_sel = (index, groups)
        self._objects_edit(tr("Ungrouped"), page_objects.ungroup, keep=False)
        objs = self.content_objects(index)
        now = list(objs.items) if objs is not None and objs.items is not None else []
        if None in sizes or before is None or len(now) != before + sum(sizes) - len(groups):
            return                      # (not as expected: nothing selected)
        wanted, shift = set(), 0
        for g, k in zip(groups, sizes):
            wanted.update(range(g["n"] + shift, g["n"] + shift + k))
            shift += k - 1
        self.select_objects(index, [it for it in now if it["n"] in wanted])

    def copy_picture(self):
        """Copy the one selected picture (Ctrl+V pastes it as an image markup)."""
        if not self.require_permission(pymupdf.PDF_PERM_COPY,
                                       tr("Copying pictures or page content")):
            return
        from . import clip
        from PySide6.QtGui import QImage
        items = self.selected_objects()
        if len(items) != 1 or items[0]["kind"] != "picture":
            return
        index, info = self.obj_sel[0], items[0]
        if not info["xref"]:            # inline picture: copy how that area looks
            page = self.doc[index]
            self.capture_area(index, info["rect"] & page.rect)
            return
        pix = pymupdf.Pixmap(self.doc, info["xref"])
        if pix.n - pix.alpha not in (1, 3):
            pix = pymupdf.Pixmap(pymupdf.csRGB, pix)
        png = pix.tobytes("png")
        r = info["rect"]
        clip.put("capture", {"png": png, "w": r.width, "h": r.height},
                 image=QImage.fromData(png, "PNG"))
        self.statusMessage.emit(tr("Picture copied: Ctrl+V pastes it into the page"))

    def save_picture(self):
        if not self.require_permission(pymupdf.PDF_PERM_COPY,
                                       tr("Copying pictures or page content")):
            return
        from PySide6.QtWidgets import QFileDialog
        items = self.selected_objects()
        if len(items) != 1 or not items[0]["xref"]:
            return
        data, ext = annotations.image_bytes(self.doc, items[0]["xref"])
        folder = os.path.dirname(self.path) if self.path else ""
        out, _ = QFileDialog.getSaveFileName(self, tr("Save picture as"),
                                             os.path.join(folder, tr("picture") + "." + ext),
                                             tr("{kind} image").format(kind=ext.upper())
                                             + f" (*.{ext})")
        if out:
            with open(out, "wb") as f:
                f.write(data)
            self.statusMessage.emit(tr("Saved {name}").format(name=os.path.basename(out)))

    REDACT_TAG = "Redaction: "         # Search & redact marks remember their term in /Contents

    @staticmethod
    def _widget_texts(w):
        """Every piece of text a form field carries: value, option list, tooltip, name."""
        out = [w.field_value, w.field_label, w.field_name]
        out += [o if isinstance(o, str) else " ".join(map(str, o)) for o in (w.choice_values or [])]
        return [str(t) for t in out if t]

    @staticmethod
    def _link_texts(ln):
        return [str(ln.get(k)) for k in ("uri", "file") if ln.get(k)]

    def hidden_matches(self, text):
        """Where `text` occurs outside the page drawing (which page redaction can't reach):
        {"fields", "markups", "links", "bookmarks", "metadata", "other"} -> count. "other":
        every other place Apply redactions takes it out of (layer names, bookmarks' and
        buttons' web addresses, fields on no page, an XFA form's data, alternate text, page
        labels...): without it, "No matches" was said of a file still holding the text."""
        t = text.lower()
        n = {"fields": 0, "markups": 0, "links": 0, "bookmarks": 0, "metadata": 0, "other": 0}
        for i in range(self.doc.page_count):
            pg = self.doc[i]
            for w in pg.widgets():
                if any(t in x.lower() for x in self._widget_texts(w)):
                    n["fields"] += 1
            n["links"] += sum(1 for ln in pg.get_links()
                              if any(t in x.lower() for x in self._link_texts(ln)))
            for a in pg.annots():
                if a.type[0] == pymupdf.PDF_ANNOT_REDACT:
                    continue
                if any(t in (a.info.get(k) or "").lower() for k in ("content", "subject", "title")):
                    n["markups"] += 1
        n["bookmarks"] = sum(1 for _l, title, _p in self.doc.get_toc() if t in title.lower())
        n["metadata"] = sum(1 for v in (self.doc.metadata or {}).values()
                            if isinstance(v, str) and t in v.lower())
        pat, _clean = self._term_pattern({text})
        if pat is not None:
            n["other"] = scrub_strings(self.doc, pat, None, count=True) + \
                xfa_matches(self.doc, pat)
        return n

    @staticmethod
    def redaction_places(hidden):
        """hidden_matches' counts as the places they are, in words ("2 form field(s)", "1
        other place(s) in the file (...)"), for Search & redact here and in Batch
        processing; the places with none left out."""
        return [what.format(n=c) for what, c in (
            (tr("{n} form field(s)"), hidden.get("fields", 0)),
            (tr("{n} markup note(s)"), hidden.get("markups", 0)),
            (tr("{n} link(s)"), hidden.get("links", 0)),
            (tr("{n} bookmark(s)"), hidden.get("bookmarks", 0)),
            (tr("{n} document propert(ies)"), hidden.get("metadata", 0)),
            (tr("{n} other place(s) in the file (layer names, web addresses, form data, "
                "alternate text...)"), hidden.get("other", 0))) if c]

    def _redaction_terms(self):
        terms = set()
        for i in range(self.doc.page_count):
            for a in self.doc[i].annots():
                c = a.info.get("content") or ""
                if a.type[0] == pymupdf.PDF_ANNOT_REDACT and c.startswith(self.REDACT_TAG):
                    terms.add(c[len(self.REDACT_TAG):])
        return {t for t in terms if t.strip()}

    def _marks(self, pg, only=None):
        """The redaction marks of page pg (those whose xrefs are in only, when given):
        (all their boxes, the boxes of those drawn by hand). Search & redact's marks are of
        a word, also where a markup shows it (PyMuPDF reads markups' text with the page's):
        a legend under one of those is drawn again without it (_redraw_legends), not deleted
        as under a box drawn by hand."""
        marks, hand = [], []
        for a in pg.annots():
            if a.type[0] != pymupdf.PDF_ANNOT_REDACT or (only is not None and a.xref not in only):
                continue
            r = pymupdf.Rect(a.rect)
            marks.append(r)
            if not (a.info.get("content") or "").startswith(self.REDACT_TAG):
                hand.append(r)
        return marks, hand

    @staticmethod
    def _clear_under_marks(pg, rects, legend_rects=None):
        """Delete form fields and markups that a redaction mark overlaps: page redaction only
        cleans the page drawing, and a field or note keeps its own copy of the text. A legend
        goes only under one of legend_rects (None: any mark); the others are drawn again from
        the markups left (_redraw_legends)."""
        from . import legend

        def hit(r, rects=rects):
            r = pymupdf.Rect(r)
            return any(r.intersects(m) for m in rects)
        for w in list(pg.widgets()):
            if hit(w.rect):
                pg.delete_widget(w)
        legends = set(legend.legends_on(pg)) if legend_rects is not None else set()
        doomed = [a.xref for a in pg.annots()
                  if a.type[0] not in (pymupdf.PDF_ANNOT_REDACT, pymupdf.PDF_ANNOT_POPUP)
                  and (hit(a.rect, legend_rects) if a.xref in legends else hit(a.rect))]
        from . import pdf_speed
        pdf_speed.delete_many(pg, doomed)       # (with their replies: one walk)

    # text a person typed or sees, in KanzonasPDF's private markup data (stamp labels, names
    # and dates, notes): the rest is structure (kind, colors, geometry, picture data), where a
    # search term like "rect" or "fill" must not match
    PRIVATE_TEXT_KEYS = {"text", "detail", "label", "author", "subject", "title", "content"}

    def _private_text(self, xref):
        typ, val = self.doc.xref_get_key(xref, annotations.KZ_KEY)
        if typ == "null" or not val:
            return []
        try:
            data = json.loads(val)
        except (ValueError, RecursionError):
            # unreadable (or nested deeper than Python reads: a file made so that Search &
            # redact stopped with an error): treat it all as text, to be safe
            return [val]
        out = []
        todo = [(data, None)]           # (walked without recursion, for the same reason)
        while todo:
            node, key = todo.pop()
            if isinstance(node, dict):
                todo.extend((v, k) for k, v in node.items())
            elif isinstance(node, list):
                todo.extend((v, key) for v in node)
            elif isinstance(node, str) and key in self.PRIVATE_TEXT_KEYS:
                out.append(node)
        out.reverse()
        return out

    REDACT_DROP = ("stamp", "image", "attach")      # Search & redact deletes these whole

    def _annot_has(self, pg, xref, pat):
        """The markup's note, subject, author, private text or the text its appearance shows
        (a stamp or text box made by another program can show words kept nowhere else)
        matches the redaction terms."""
        a = pg.load_annot(xref)
        info = [a.info.get(k) or "" for k in ("content", "subject", "title")]
        # (its rich text too: another program may have left a different text there)
        typ, rc = self.doc.xref_get_key(xref, "RC")
        if typ == "string":
            info.append(rc)
        if any(pat.search(v) for v in info + self._private_text(xref)):
            return True
        try:
            return bool(pat.search(a.get_text() or ""))
        except Exception:
            return False

    @staticmethod
    def _term_pattern(terms):
        """(a pattern finding any of the redaction terms, a function replacing them by
        [redacted] in a text), or (None, None) with no terms."""
        import re
        if not terms:
            return None, None
        pat = re.compile("|".join(re.escape(t) for t in sorted(terms, key=len, reverse=True)),
                         re.IGNORECASE)

        def clean(v):
            return pat.sub("[redacted]", v) if isinstance(v, str) else v
        return pat, clean

    def _scrub_terms(self, terms):
        """Remove Search & redact terms from places outside the page drawing: form field
        values, option lists, tooltips and names and links (deleted), markup text (replaced
        by [redacted] in notes and comments; stamps, pictures and attachments are deleted),
        bookmark titles and document properties (replaced)."""
        pat, clean = self._term_pattern(terms)
        if pat is None:
            return
        from . import legend, pdf_speed
        for i in range(self.doc.page_count):
            pg = self.doc[i]
            for w in list(pg.widgets()):
                # value, option list, tooltip or name: its stored appearance and dictionary
                # hold the text, so the whole field goes
                if any(pat.search(x) for x in self._widget_texts(w)):
                    pg.delete_widget(w)
            for ln in pg.get_links():
                if any(pat.search(x) for x in self._link_texts(ln)):
                    pg.delete_link(ln)          # e.g. a mailto: or web address with the term
            # (a legend shows the other markups' labels: drawn again from them once they
            # are cleaned, below, rather than deleted)
            legends = set(legend.legends_on(pg))
            replies = review.Threads(pg).links
            for x in [a.xref for a in pg.annots() if a.type[0] != pymupdf.PDF_ANNOT_REDACT
                      and a.xref not in legends]:
                try:
                    if not self._annot_has(pg, x, pat):
                        continue
                except Exception:
                    continue            # (gone with the markup it answered)
                if x in replies:
                    # a reply or status: its text and name cleaned where it is (written
                    # anew it would lose its thread)
                    ln = replies[x]
                    review.edit_reply(self.doc, x, clean(ln.text or ""))
                    self.doc.xref_set_key(x, "T", pymupdf.get_pdf_str(clean(ln.author or "")))
                    self.doc.xref_set_key(x, "Subj", "null")
                    if not self._annot_has(pg, x, pat):
                        continue
                    # (still showing it, in a drawing of its own: it goes, with the
                    # replies to it)
                    pdf_speed.delete_many(pg, [x])
                    continue
                model = annotations.read(pg.load_annot(x))
                if model is not None and model["kind"] not in self.REDACT_DROP and \
                        annotations.text_editable(model):
                    # a note or comment stays, with the term replaced: it's written anew,
                    # so no old copy of the text stays in its appearance or private data
                    model["text"] = clean(model.get("text") or "")
                    model["author"] = clean(model.get("author") or "")
                    if pat.search(model.get("subject") or ""):
                        model.pop("subject")        # (a subject holding it goes)
                    x = annotations.replace(pg, x, model)
                    if not self._annot_has(pg, x, pat):
                        continue
                # anything else goes whole: its appearance (a stamp's picture, say) or
                # private data can hold the text too (with its thread, in one walk)
                pdf_speed.delete_many(pg, [x])
        toc = self.doc.get_toc(simple=False)
        from .bookmarks_auto import clean_title, writable_toc
        if any(pat.search(e[1]) for e in toc):
            # (written back as they were: one to a named destination keeps going to its
            # place, set_toc can't write the name and left it going nowhere)
            self.doc.set_toc(writable_toc(self.doc, [[e[0], clean(e[1])] + e[2:] for e in toc]))
        clean_title(self.doc, pat, clean)       # (a table of contents' own title)
        meta = self.doc.metadata or {}
        if any(pat.search(v) for v in meta.values() if isinstance(v, str)):
            self.doc.set_metadata({k: clean(v) for k, v in meta.items() if v is not None})
        try:
            if pat.search(self.doc.get_xml_metadata() or ""):
                self.doc.del_xml_metadata()     # XMP copy of the properties
        except Exception:
            pass
        # an XFA form holds the values typed into the form again, as XML
        remove_xfa(self.doc, _xfa_has(pat))
        # and anywhere else a string holds it: alternate text, ActualText, link notes,
        # page labels, named destinations (the links naming them follow)
        scrub_strings(self.doc, pat, clean)
        self._redraw_legends(pat, clean)

    def _redraw_legends(self, pat=None, clean=None):
        """Draw every legend again from the markups as they are now (redaction took some
        away or cleaned their text), inside the redaction's own step and before Apply
        redactions writes the document anew: a legend never goes on showing a label of a
        markup redacted. With the redaction terms (pat, and clean to take them out of a
        text): a legend's title loses them, and a legend that would still show one (it
        can't: its rows come from markups already cleaned) is deleted."""
        from . import legend
        legend.refresh(self.doc, None, True, {}, {}, {})
        if pat is None:
            return
        for i in range(self.doc.page_count):
            page = self.doc[i]
            for x in legend.legends_on(page):
                st = legend.stored(self.doc, x)
                props = dict(annotations.DEFAULTS[legend.KIND], **(st.get("props") or {}))
                title = props.get("title") or ""
                if pat.search(title):
                    props["title"] = clean(title)
                    rect = pymupdf.Rect((st.get("geom") or {}).get("box") or
                                        page.load_annot(x).rect)
                    legend.draw(page, x, {"kind": legend.KIND, "props": props, "rect": rect})
                if self._annot_has(page, x, pat):
                    page.delete_annot(page.load_annot(x))

    def remove_term(self, term):
        """Search & redact for text that's only in fields, notes, bookmarks or properties."""
        self.clear_selection()

        def do():
            fields = smart_forms.read_form(self.doc)
            self._scrub_terms({term})
            self._forget_removed_fields(fields)
        self.modify(do, structural=True)

    def pending_redactions(self, pages=None):
        """How many redaction marks (on these pages; None: all) aren't applied yet."""
        n = 0
        for i in range(self.doc.page_count) if pages is None else pages:
            pg = self.doc[i]
            n += sum(1 for _x, t, *_ in pg.annot_xrefs() if t == pymupdf.PDF_ANNOT_REDACT)
        return n

    def apply_redactions(self, scrub=True):
        """Permanently remove everything under the redaction marks (text, images, drawings).

        Unless scrub is False, also remove metadata, attachments, hidden text, scripts and
        XML metadata, then rewrite the file so unlinked copies of that data are gone.
        """
        from . import added_text, tag_upkeep

        def do():
            fields = smart_forms.read_form(self.doc)      # (the form before: see below)
            terms = self._redaction_terms()
            self._scrub_terms(terms)
            redacted = []
            for i in range(self.doc.page_count):
                pg = self.doc[i]
                marks, hand = self._marks(pg)
                if marks:
                    self._clear_under_marks(pg, marks, hand)
                    # (a block of added text a mark touches is ordinary text from now on:
                    # nothing of it is left but what's left of its letters)
                    added_text.forget_under(pg, marks)
                    # Secure redaction removes crossing paths completely. Keeping them
                    # behind an opaque fill would leave confidential geometry recoverable.
                    # (a tagged document's tags of what a mark touches lose their
                    # descriptions: they would still say what is redacted)
                    tag_upkeep.forget_under(pg, marks)
                    redact_page(pg)
                    # (the clean-up below cleans every page's drawing anyway)
                    forget_redacted(pg, clean=not scrub)
                    redacted.append(i)
            # (the fields taken away leave nothing behind, and the calculated fields that
            # read them are worked out again without them: before the clean-up takes the
            # calculations out with the other scripts)
            self._forget_removed_fields(fields)
            # (the tags of what is gone leave the tree now, before the clean-up; a field
            # taken away above takes its Form element along)
            tag_upkeep.refresh(self.doc, redacted)
            # (the markups under the marks are gone: the legends listing them are drawn
            # again now, before the clean-up writes the document anew)
            self._redraw_legends(*self._term_pattern(terms))
            if scrub:
                # (PyMuPDF's scrub, without its slow hidden-text search on pages with no
                # text at all, where it can't find anything: see pdf_speed.py)
                from . import pdf_speed
                pdf_speed.scrub(self.doc, attached_files=True, clean_pages=True,
                                embedded_files=True, hidden_text=True, javascript=True,
                                metadata=True, redactions=False, remove_links=False,
                                reset_fields=False, reset_responses=True, thumbnails=True,
                                xml_metadata=True)
                remove_scripts(self.doc)
                remove_private_data(self.doc)
                # comments kept in the working space around a page: only KanzonasPDF shows
                # them, so nobody else would know they're in the file
                annotations.remove_outside(self.doc)
                # scrub unlinks the old objects; a plain tobytes() would still carry them.
                enc = self._orig_enc is not None and (self.doc.metadata or {}).get("encryption")
                keep = {"encryption": pymupdf.PDF_ENCRYPT_KEEP} if enc else {}
                # (written out as it is first: garbage=4 renumbers the objects of the
                # document it writes, and undo keeps this one as it was, see modify)
                clean = self._open_snapshot(self.doc.tobytes(garbage=1, **keep))
                # (garbage=4 merges equal objects: two markups alike without /P, the page
                # they are on, became one markup on two pages)
                undo_journal.own_pages(clean, range(clean.page_count))
                data = clean.tobytes(garbage=4, deflate=True, **keep)
                clean.close()
                self.doc = pymupdf.open(stream=data, filetype="pdf")
                if self.doc.needs_pass and self._orig_enc is not None:
                    for pw in (self._orig_enc.get("owner_pw"), self._orig_enc.get("user_pw")):
                        if pw and self.doc.authenticate(pw):
                            break
        self.clear_selection()
        self.modify(do, structural=True)

    # ---- layers (optional content) -------------------------------------------------------
    def layer_configs(self):
        try:
            return self.doc.layer_ui_configs()
        except Exception:
            return []

    def set_layer(self, number, visible):
        """Show/hide a layer. This is a viewing choice, not an edit (no undo, not 'unsaved')."""
        # (PyMuPDF: 0 shows, 1 switches, 2 hides. 1 for "show" hid a layer already shown:
        # Show all hid the shown ones. Random battery, seed 9, 1.12.1)
        self.doc.set_layer_ui_config(number, 0 if visible else 2)
        self._layers_shown_changed()
        self._redraw_all()

    def _layers_shown_changed(self):
        """Markups on a layer just hidden can't be picked (nor stay selected)."""
        for key in [k for k in self._card_cache
                    if isinstance(k, tuple) and k and k[0] in ("annotx", "annothit", "spaces")]:
            self._card_cache.pop(key, None)
        self._annot_memo = None
        if self.selection is not None:
            off = markup_layers.hidden(self.doc)
            if off and any(markup_layers.layer_of(self.doc, x) in off
                           for x in self.selected_xrefs()):
                self.clear_selection()

    def set_all_layers(self, visible):
        for c in self.layer_configs():
            if not c.get("locked"):
                self.doc.set_layer_ui_config(c["number"], 0 if visible else 2)
        self._layers_shown_changed()
        self._redraw_all()

    def _redraw_all(self):
        self._dlists = {}
        self._tiles = OrderedDict()
        # (a layer shown or hidden: the snap points are read again where they changed; the
        # layers are part of their key)
        self._snap_recheck = set(getattr(self, "_snap_content", {}))
        for w in self.pages:
            w.invalidate()
        self.thumbs_changed = None
        self.layersChanged.emit()

    # ---- bookmarks & page tools -----------------------------------------------------------
    def get_toc(self, simple=True):
        return self.doc.get_toc(simple=simple)

    def view_destination(self):
        """(page index, point on it (unrotated), suggested title) for a bookmark to what the
        window shows: the selected text's place and words when text is selected, else the
        top-left corner of the window on the current page. None with no pages."""
        if not getattr(self, "pages", None):
            return None
        if self.text_sel:
            index, units = self.text_sel[0]
            if units and 0 <= index < self.doc.page_count:
                page = self.doc[index]
                shown = pymupdf.Rect(units[0][:4]) * page.rotation_matrix
                for u in units[1:]:
                    shown |= pymupdf.Rect(u[:4]) * page.rotation_matrix
                to = pymupdf.Point(0, max(0.0, shown.y0 - 4)) * page.derotation_matrix
                return index, to, " ".join(self.selected_text().split())[:200]
        i = self.current_page()
        w = self.pages[i]
        x = max(0, self.horizontalScrollBar().value() - w.x())
        y = max(0, self.verticalScrollBar().value() - w.y())
        to = w.to_pdf(QPointF(x, y))
        return i, pymupdf.Point(max(0.0, to.x), max(0.0, to.y)), ""

    def go_to_destination(self, page, to=None):
        """Show page (index) from point to (unrotated) on it, as a bookmark or link does."""
        self._go_to(page, to)

    def set_toc(self, toc):
        """The bookmarks become toc: [level, title, page] or [level, title, page, destination]
        entries (get_toc(simple=False)), written back as they were (bookmarks_auto.writable)."""
        from .bookmarks_auto import writable_toc

        def do():
            self.doc.set_toc(writable_toc(self.doc, toc))
        self.modify(do, [])
        self.documentChanged.emit()

    def add_header_footer(self, spec):
        from . import page_tools
        self.modify(lambda: page_tools.add_header_footer(self.doc, spec, os.path.basename(self.path)),
                    spec["pages"])

    def add_watermark(self, spec):
        from . import page_tools
        self.modify(lambda: page_tools.add_watermark(self.doc, spec), spec["pages"])

    def remove_watermarks(self, pages):
        from . import page_tools
        if not pages:
            self.statusMessage.emit(tr("Those pages have no watermark to remove"))
            return
        count = {"n": 0}

        def do():
            count["n"] = page_tools.remove_watermarks(self.doc, pages)
        self.modify(do, pages)
        self._obj_cache = {}
        self.statusMessage.emit(tr("Removed {n} watermark(s) from {pages} page(s) "
                                   "(Ctrl+Z undoes it)").format(n=count["n"], pages=len(pages)))

    def add_background(self, spec, pages):
        from . import background
        self.modify(lambda: background.apply(self.doc, pages, spec), pages)
        self._obj_cache = {}
        self.statusMessage.emit(tr("Background added to {pages} page(s) (Ctrl+Z undoes it)")
                                .format(pages=len(pages)))

    def remove_background(self, pages):
        from . import background
        if not pages:
            self.statusMessage.emit(tr("Those pages have no background to remove"))
            return
        self.modify(lambda: background.remove_pages(self.doc, pages), pages)
        self.statusMessage.emit(tr("Background removed from {pages} page(s)").format(pages=len(pages)))

    # ---- digitally signed documents --------------------------------------------------------
    def check_digital_signatures(self):
        """Validate certificate signatures; signed files open read-only with a banner."""
        self.sig_results = []
        try:
            if self.doc.get_sigflags() < 1 and not self._has_filled_signature():
                return              # (some programs sign without setting /SigFlags)
            from . import digisign
            with open(self.path, "rb") as f:
                self.sig_results = digisign.validate(f.read())
        except Exception as ex:
            # A form with only empty signature fields has nothing to keep valid.
            if not self._has_filled_signature():
                return
            self.sig_results = [{"summary": tr("Couldn't check the signature: {error}").format(
                                     error=ex), "ok": False,
                                 "intact": False}]
        if not self.sig_results:
            return
        self.read_only = True
        good = all(r.get("ok") for r in self.sig_results)
        text = "  ".join(r["summary"] for r in self.sig_results)
        color = "#e7f6e7" if good else "#fde8e8"
        self.show_banner(("✔ " if good else "⚠ ") + text +
                         "  " + tr("This file is read-only so the signature stays valid."),
                         color, tr("Edit anyway"), self._edit_signed)

    def _has_filled_signature(self):
        """True if any signature field holds a signature (/V), false for empty ones only.
        Read from the form's list of fields (/AcroForm /Fields and their /Kids), the same
        test PyMuPDF's Widget.is_signed makes, instead of loading every field of every page
        (0.4 s on a 1,000-field form, and it runs twice when a file opens)."""
        try:
            m = pymupdf.mupdf
            pdf = pymupdf._as_pdf_document(self.doc)
            fields = m.pdf_dict_getp(m.pdf_trailer(pdf), "Root/AcroForm/Fields")
            if not m.pdf_is_array(fields) or not m.pdf_array_len(fields):
                # (no list of fields: a signature may still sit on a page) every page's
                # signature fields, as before
                for page in self.doc:
                    for w in page.widgets(types=[pymupdf.PDF_WIDGET_TYPE_SIGNATURE]):
                        if w.is_signed:
                            return True
                return False
            todo = [fields]
            seen = set()
            while todo:
                arr = todo.pop()
                for k in range(m.pdf_array_len(arr)):
                    field = m.pdf_array_get(arr, k)
                    num = m.pdf_to_num(field)
                    if num:
                        if num in seen:
                            continue            # (a loop in a damaged file)
                        seen.add(num)
                    if m.pdf_signature_is_signed(pdf, field):
                        return True
                    kids = m.pdf_dict_gets(field, "Kids")
                    if m.pdf_is_array(kids):
                        todo.append(kids)
        except Exception:
            return True
        return False

    def _edit_signed(self):
        r = QMessageBox.question(
            self, tr("Edit a signed document?"),
            tr("Changing a digitally signed document makes its signature show as changed or "
               "invalid in Acrobat and other readers.\n\nTip: use Save As to keep the signed "
               "original untouched.\n\nEdit anyway?"))
        if r == QMessageBox.Yes:
            self.read_only = False
            self.show_banner(tr("Editing a signed document: when saved, its digital signature "
                                "will no longer validate."), "#fff4d6")

    def show_banner(self, text, color="#fff4d6", button=None, callback=None, closable=False):
        if getattr(self, "_banner", None) is None:
            self._banner = QWidget(self)
            lay = QHBoxLayout(self._banner)
            lay.setContentsMargins(8, 4, 8, 4)
            self._banner_label = QLabel()
            self._banner_label.setWordWrap(True)
            self._banner_btn = QPushButton()
            self._banner_btn.clicked.connect(lambda: self._banner_cb and self._banner_cb())
            self._banner_close = QPushButton("\u2715")
            self._banner_close.setFlat(True)
            self._banner_close.setFixedWidth(28)
            self._banner_close.setToolTip(tr("Close"))
            self._banner_close.clicked.connect(self.hide_banner)
            lay.addWidget(self._banner_label, 1)
            lay.addWidget(self._banner_btn)
            lay.addWidget(self._banner_close)
        self._banner.setStyleSheet(f"background:{color}; color:#222; border-bottom:1px solid #bbb;")
        self._banner_label.setText(text)
        self._banner_cb = callback
        self._banner_kind = None
        self._banner_btn.setVisible(button is not None)
        self._banner_close.setVisible(closable)
        if button:
            self._banner_btn.setText(button)
        self._banner.show()
        self._place_banner()

    def _place_banner(self):
        b = getattr(self, "_banner", None)
        if b is None or b.isHidden():        # (isVisible() is False until the window shows)
            return
        b.setFixedWidth(self.width())
        h = b.sizeHint().height()
        b.setGeometry(0, 0, self.width(), h)
        self._apply_margins()
        b.raise_()

    # ---- View > Rulers, and the pointer's place on the page ---------------------------------
    def _apply_margins(self):
        """Room at the top for the banner and the top ruler, at the left for the left ruler."""
        from .rulers import THICKNESS
        b = getattr(self, "_banner", None)
        banner = b.height() if b is not None and not b.isHidden() else 0
        ruler = THICKNESS if self._rulers is not None else 0
        self.setViewportMargins(ruler, banner + ruler, 0, 0)
        self._place_rulers()

    def _place_rulers(self):
        if self._rulers is None:
            return
        from .rulers import THICKNESS
        top, left, corner = self._rulers
        vp = self.viewport().geometry()
        y = vp.y() - THICKNESS
        top.setGeometry(vp.x(), y, vp.width(), THICKNESS)
        left.setGeometry(0, vp.y(), THICKNESS, vp.height())
        corner.setGeometry(0, y, THICKNESS, THICKNESS)
        for w in self._rulers:
            w.raise_()

    def set_rulers(self, on):
        """Show or hide the rulers (rulers.py)."""
        if bool(on) == (self._rulers is not None):
            return
        if on:
            from .rulers import Corner, Ruler
            self._rulers = (Ruler(self, True), Ruler(self, False), Corner(self))
            for w in self._rulers:
                w.show()
        else:
            for w in self._rulers:
                w.deleteLater()
            self._rulers = None
        self._apply_margins()

    def rulers_shown(self):
        return self._rulers is not None

    def _rulers_update(self, *_):
        if self._rulers is not None:
            for w in self._rulers[:2]:
                w.update()

    def units_changed(self):
        """The rulers' units were changed (right-click on a ruler): every view follows."""
        import shiboken6
        for v in list(DocumentView._views or ()):
            if not shiboken6.isValid(v):
                continue                    # (a closed tab's view, not collected yet)
            if v._rulers is not None:
                for w in v._rulers:
                    w.update()
            v.pointerMoved.emit()

    def ruler_page(self):
        """The page the rulers measure: the one under the pointer, else the one in view."""
        if self._pointer is not None:
            return self._pointer[0]
        return self.current_page() if self.pages else None

    def pointer_pos(self):
        """(page index, x, y): where the pointer is on a page, in points as the page is shown
        (turned), from its top-left corner (negative or past its size in the gray around
        it); None when it isn't over the document."""
        return self._pointer

    def pointer_at(self, index, pos):
        """A page widget's pointer moved to pos (widget pixels). Cheap: a few divisions, a
        signal and two thin repaints."""
        pw = self.pages[index] if 0 <= index < len(self.pages) else None
        if pw is None:
            return
        o = pw.offset()
        z = self.zoom or 1.0
        self._pointer = (index, (pos.x() - o.x()) / z, (pos.y() - o.y()) / z)
        self._rulers_update()
        self.pointerMoved.emit()

    def pointer_left(self):
        if self._pointer is not None:
            self._pointer = None
            self._rulers_update()
            self.pointerMoved.emit()

    def resizeEvent(self, e):
        super().resizeEvent(e)
        self._place_banner()
        self._place_rulers()
        if self.free_pan:
            self.apply_canvas()
        # Fit to width / page / content keep fitting when the window or the side panels change size
        # (the window often grows to its final size just after a file opens)
        if self.fit_mode and e.size().width() != e.oldSize().width() or \
                self.fit_mode == "page" and e.size().height() != e.oldSize().height():
            if not getattr(self, "_refit_queued", False):
                self._refit_queued = True
                QTimer.singleShot(0, self._refit)

    def _refit(self):
        import shiboken6
        self._refit_queued = False
        if not shiboken6.isValid(self):
            return                      # queued with a timer: the view was closed meanwhile
        if self.fit_mode == "width":
            self.fit_width()
        elif self.fit_mode == "page":
            self.fit_page()
        elif self.fit_mode == "markups":
            self.fit_markups()
        elif self.fit_mode == "content":
            self.fit_content()

    # ---- signatures & initials -------------------------------------------------------
    SIG_WIDTH = {"signature": 144.0, "initials": 54.0}     # default size in points

    def sig_pixmap(self, kind):
        return self.sig_images.get(kind, (None, None))[1]

    def set_sig_image(self, kind, png):
        pm = QPixmap()
        pm.loadFromData(png, "PNG")
        self.sig_images[kind] = (png, pm)

    def sig_display_rect(self, index, kind, pt, box=None):
        """Displayed (rotated) rect the image will occupy when dropped at unrotated pt."""
        pm = self.sig_pixmap(kind)
        aspect = pm.height() / pm.width() if pm and pm.width() else 0.35
        page = self.doc[index]
        p = pymupdf.Point(pt) * page.rotation_matrix
        if box is not None:
            return box
        w = self.SIG_WIDTH[kind] * self.PREVIEW_SCALE[kind]
        return pymupdf.Rect(p.x - w / 2, p.y - w * aspect / 2, p.x + w / 2, p.y + w * aspect / 2)

    SIGNED_MARK = "KZSigned"    # on a signature field's widget: the picture it was signed with

    def field_signature(self, index, xref):
        """The page's own pictures signing signature field xref (their objects' numbers), []
        when it isn't signed: the picture this app signed it with (the widget's KZSigned), or,
        for one signed before that was kept, any picture lying in the field."""
        page = self.doc[index]
        try:
            box = pymupdf.Rect(page.load_widget(xref).rect) + (-1, -1, 1, 1)
        except Exception:
            return []           # (not a field on this page any more)
        kind, val = self.doc.xref_get_key(xref, self.SIGNED_MARK)
        img = int(val.split()[0]) if kind == "xref" else None
        objs = self.content_objects(index)
        if objs is None:
            return []
        return [it["n"] for it in objs.items if it["kind"] == "picture" and
                box.contains(pymupdf.Rect(it["rect"])) and (img is None or it["xref"] == img)]

    def place_signature(self, index, kind, pt=None, field_rect=None, box=None, field=None,
                        replace=()):
        """Write the saved signature/initials (and today's date) into the page content.
        field: the signature field's xref (it's marked signed); replace: the page objects
        (field_signature) taken out first, in the same undo step."""
        if kind not in self.sig_images:
            return
        png, pm = self.sig_images[kind]
        page = self.doc[index]
        if field_rect is not None:      # fill a signature form field
            disp = pymupdf.Rect(field_rect) * page.rotation_matrix
        elif box is not None:           # dragged to size (displayed coordinates)
            disp = pymupdf.Rect(box)
        else:
            disp = self.sig_display_rect(index, kind, pt)
        when = ""                       # the date is its own tool now (Date, Ctrl+;)
        if not hasattr(self, "_last_sig_spot"):
            self._last_sig_spot = {}
        self._last_sig_spot[kind] = pymupdf.Rect(disp)

        objs = self.content_objects(index) if replace else None

        def do():
            from . import page_objects
            pg = self.doc[index]
            if replace and objs is not None:
                page_objects.delete(pg, list(replace), objs)
            img = self._draw_signature(pg, kind, disp, when)
            if field is not None and img:
                self.doc.xref_set_key(field, self.SIGNED_MARK, "%d 0 R" % img)
        # signing a signature field is filling in the form ("Filling in form fields and
        # signing" allows it); placing it anywhere else changes the page
        self.modify(do, [index], permission=pymupdf.PDF_PERM_FORM if field_rect is not None
                    else pymupdf.PDF_PERM_MODIFY)
        self.signed = True
        self.signedDocument.emit()
        self.oneShotPlaced.emit()

    DATE_FONT, DATE_SIZE, DATE_COLOR = "helv", 10, (0.1, 0.1, 0.1)
    # (the date preview's page: the font's whole line, its baseline this far below the top)
    _DATE_ABOVE, _DATE_BELOW = 11, 3.5

    def date_preview(self, index, pt):
        """Date tool: (a picture of today's date as the tool writes it, the displayed rect it
        takes with its baseline at unrotated pt), shown see-through under the pointer before
        the click, as a signature is. Drawn by MuPDF with the same font, size and color as
        place_date, so the preview is the date the click writes."""
        text = signatures.date_text()
        cached = getattr(self, "_date_preview", None)
        if cached is None or cached[0] != text:
            width = pymupdf.get_text_length(text, fontname=self.DATE_FONT,
                                            fontsize=self.DATE_SIZE) + 1
            d = pymupdf.open()
            try:
                pg = d.new_page(width=width, height=self._DATE_ABOVE + self._DATE_BELOW)
                pg.insert_text((0, self._DATE_ABOVE), text, fontsize=self.DATE_SIZE,
                               fontname=self.DATE_FONT, color=self.DATE_COLOR)
                pix = pg.get_pixmap(matrix=pymupdf.Matrix(4, 4), alpha=True)
                img = QImage(pix.samples, pix.width, pix.height, pix.stride,
                             QImage.Format_RGBA8888_Premultiplied).copy()
            finally:
                d.close()
            cached = self._date_preview = (text, QPixmap.fromImage(img), width)
        p = pymupdf.Point(pt) * self.doc[index].rotation_matrix
        return cached[1], pymupdf.Rect(p.x, p.y - self._DATE_ABOVE, p.x + cached[2],
                                       p.y + self._DATE_BELOW)

    def place_date(self, index, pt):
        """Date tool: today's date (format from Preferences > You) written into the page with
        its baseline at pt, reading upright as displayed."""
        text = signatures.date_text()

        def do():
            pg = self.doc[index]
            pg.insert_text(pymupdf.Point(pt), text, fontsize=self.DATE_SIZE,
                           fontname=self.DATE_FONT, color=self.DATE_COLOR, rotate=pg.rotation)
        # dating a form field is filling in the form; anywhere else it changes the page
        on_field = self.widget_at(index, pymupdf.Point(pt)) is not None
        self.modify(do, [index], permission=pymupdf.PDF_PERM_FORM if on_field
                    else pymupdf.PDF_PERM_MODIFY)
        self.statusMessage.emit(tr("Dated {date} (Ctrl+Z undoes it)").format(date=text))
        self.oneShotPlaced.emit()

    # ---- protection (read-only PDFs) ----------------------------------------------------
    def allowed(self, permission):
        """Honor PDF permission flags independently; signed documents remain protected."""
        if getattr(self, "sig_results", None) and self.read_only and permission not in (
                pymupdf.PDF_PERM_COPY, pymupdf.PDF_PERM_PRINT, pymupdf.PDF_PERM_PRINT_HQ):
            return False
        if getattr(self, "_owner_authorized", False):
            return True
        permissions = self._orig_enc["perms"] if self._orig_enc is not None else self.doc.permissions
        return bool(permissions & permission)

    def require_permission(self, permission, operation):
        if self.allowed(permission):
            return True
        QMessageBox.information(self, tr("Protected document"),
                                tr("{operation} is not allowed by this PDF's permissions.")
                                .format(operation=operation))
        return False

    def _check_permissions(self):
        # (permissions is a signed 32-bit value: restricted files report negative numbers too)
        perm = self.doc.permissions
        self.read_only = not (getattr(self, "_owner_authorized", False) or
                              perm & (pymupdf.PDF_PERM_MODIFY | pymupdf.PDF_PERM_ANNOTATE | pymupdf.PDF_PERM_FORM))

    def unlock(self, password):
        """Unlock editing with the permissions (owner) password."""
        rc = self.doc.authenticate(password)
        if rc & 4:                     # 4 = owner password accepted
            self._owner_authorized = True
            if self._orig_enc is not None:
                self._orig_enc["owner_pw"] = password
            self._check_permissions()
            return not self.read_only
        return False

    def security_state(self):
        """What protection the file has now: {'encrypted', 'open_pw', 'perms'}."""
        meta = self.doc.metadata or {}
        enc = meta.get("encryption")
        return {"encrypted": bool(enc), "method": enc or "", "perms": self.doc.permissions,
                "is_owner": bool(self.doc.permissions & pymupdf.PDF_PERM_MODIFY)}

    def owner_authorized(self):
        """True when the security of this document may be changed: it has no permissions
        password, or that password was given (Unlock with password). A file whose
        permissions allow editing still needs it to change or remove its protection."""
        return bool(getattr(self, "_owner_authorized", False))

    def set_security(self, open_pw="", owner_pw="", perms=-1):
        """Security to apply on the next save ('' / '' removes all protection). When form
        filling isn't allowed, the form's fields are made read-only right away (undoable):
        every PDF reader honors that, even those that ignore permissions (web browsers);
        allowing it again, or removing the security, unlocks the fields locked this way."""
        if not getattr(self, "_owner_authorized", False):
            raise PermissionError(tr("Unlock the document with its permissions password first."))
        lock = bool(owner_pw) and perms != -1 and not perms & pymupdf.PDF_PERM_FORM
        if self.lock_fields(lock, dry_run=True):
            self.modify(lambda: self.lock_fields(lock), list(range(self.doc.page_count)))
        self.security = {"open_pw": open_pw, "owner_pw": owner_pw, "perms": perms}
        from .autosave import _remove
        backup = getattr(self, "_backup_path", None)
        if backup and (open_pw or owner_pw):
            _remove(backup)
            self._backup_path = None
        self.dirty = True
        self.documentChanged.emit()

    LOCK_MARK = "KZLocked"      # on fields KanzonasPDF made read-only when protecting

    def _field_dict(self, w):
        """xref of the dictionary holding a widget's field entries (name, flags): the widget
        itself, or its parent when the widget is only one appearance of a field."""
        typ, _v = self.doc.xref_get_key(w.xref, "T")
        if typ == "null":
            parent = self._parent_xref(w.xref)
            if parent is not None:
                return parent
        return w.xref

    def lock_fields(self, lock, dry_run=False):
        """Make every form field read-only (lock), marked as locked by KanzonasPDF, or undo
        that for the fields so marked. Returns how many fields change (dry_run: count only)."""
        n, seen = 0, set()
        for page in self.doc:
            for w in page.widgets():
                fx = self._field_dict(w)
                if fx in seen:
                    continue
                seen.add(fx)
                typ, val = self.doc.xref_get_key(fx, "Ff")
                ff = int(float(val)) if typ == "int" or (typ and val.lstrip("-").isdigit()) else 0
                marked = self.doc.xref_get_key(fx, self.LOCK_MARK)[0] != "null"
                if lock and not ff & 1:
                    n += 1
                    if not dry_run:
                        self.doc.xref_set_key(fx, "Ff", str(ff | 1))
                        self.doc.xref_set_key(fx, self.LOCK_MARK, "true")
                elif not lock and marked:
                    n += 1
                    if not dry_run:
                        self.doc.xref_set_key(fx, "Ff", str(ff & ~1))
                        self.doc.xref_set_key(fx, self.LOCK_MARK, "null")
        if n and not dry_run:
            self._card_cache.clear()
        return n

    def form_filled(self):
        """True when any form field has an answer (text typed, a box ticked, a choice made)."""
        for page in self.doc:
            for w in page.widgets():
                v = w.field_value
                if v in (None, "", "Off", False) or \
                        w.field_type == pymupdf.PDF_WIDGET_TYPE_BUTTON:
                    continue
                if w.field_type in (pymupdf.PDF_WIDGET_TYPE_COMBOBOX,
                                    pymupdf.PDF_WIDGET_TYPE_LISTBOX) and \
                        self._preselected(w, v):
                    continue                # (a dropdown shows its first choice untouched)
                return True
        return False

    def _preselected(self, w, value):
        """value is what a choice field shows before anyone picks: its default (/DV; a
        dropdown made here gets its first choice as default)."""
        kind, dv = self.doc.xref_get_key(self._field_dict(w), "DV")
        return kind == "string" and dv == value

    # ---- sanitize ---------------------------------------------------------------------------
    SANITIZE_OPTIONS = [  # (key, label, default)
        ("metadata", tr("Document information (author, title, dates, producer)"), True),
        ("javascript", tr("JavaScript and automatic actions"), True),
        ("embedded_files", tr("Attached and embedded files"), True),
        ("hidden_text", tr("Hidden text (e.g. invisible OCR text)"), False),
        ("links", tr("Links"), False),
        ("markups", tr("Comments and markups"), False),
        ("outside", tr("Comments and markups outside the page (only KanzonasPDF shows them)"),
         True),
        ("form_data", tr("Data typed into form fields"), False),
        ("thumbnails", tr("Page thumbnails and leftover redaction data"), True),
    ]

    def sanitize(self, opts):
        """Remove hidden or sensitive content (Protect > Sanitize document)."""
        def do():
            from . import pdf_speed
            if opts.get("hidden_text"):
                # (a tagged document's tags of hidden text: their ActualText and alternate
                # text would still say what it said)
                from . import tag_upkeep
                tag_upkeep.forget_hidden(self.doc)
            pdf_speed.scrub(self.doc, attached_files=opts.get("embedded_files", False),
                            embedded_files=opts.get("embedded_files", False),
                            clean_pages=True, hidden_text=opts.get("hidden_text", False),
                            javascript=opts.get("javascript", False),
                            metadata=opts.get("metadata", False),
                            xml_metadata=opts.get("metadata", False),
                            redactions=False, redact_images=0,
                            remove_links=opts.get("links", False),
                            reset_fields=opts.get("form_data", False),
                            reset_responses=opts.get("markups", False),
                            thumbnails=opts.get("thumbnails", False))
            if opts.get("javascript"):
                remove_scripts(self.doc)
            if opts.get("metadata"):
                remove_private_data(self.doc)
            if opts.get("hidden_text"):
                from . import added_text, tag_upkeep
                added_text.prune_doc(self.doc)  # (an added block whose letters all went)
                # (and a tagged document's tags of the text that went, with their
                # ActualText and alternate text)
                tag_upkeep.refresh(self.doc, list(range(self.doc.page_count)))
            if opts.get("thumbnails"):
                for i in range(self.doc.page_count):   # (scrub left /Thumb in place)
                    if self.doc.xref_get_key(self.doc.page_xref(i), "Thumb")[0] != "null":
                        self.doc.xref_set_key(self.doc.page_xref(i), "Thumb", "null")
            if opts.get("form_data"):
                clear_form_data(self.doc)
            if opts.get("outside") and not opts.get("markups"):
                annotations.remove_outside(self.doc)
            if opts.get("markups"):
                from . import pdf_speed
                for i in range(self.doc.page_count):
                    pg = self.doc[i]
                    pdf_speed.delete_many(pg, [x for x, *_ in pg.annot_xrefs()])
        self.clear_selection()
        self.modify(do, structural=True)

    # ---- apply only some redactions -------------------------------------------------------------
    def apply_selected_redactions(self):
        """Apply the selected redaction marks only; other marks stay pending."""
        if self.selection is None:
            return 0
        index = self.selection[0]
        chosen = [x for x, m in self.selected_models() if m["kind"] == "redact"]
        if not chosen:
            return 0

        def do():
            fields = smart_forms.read_form(self.doc)
            pg = self.doc[index]
            terms = {a.info.get("content", "")[len(self.REDACT_TAG):]
                     for a in pg.annots() if a.xref in chosen
                     and a.info.get("content", "").startswith(self.REDACT_TAG)}
            self._scrub_terms(terms)
            other = [x for x, k, *_ in pg.annot_xrefs()
                     if k == pymupdf.PDF_ANNOT_REDACT and x not in chosen]

            def read(x):
                an = pg.load_annot(x)
                model = annotations.read(an)
                del an
                return model
            others, groups = self._take_off_marks(pg, other, read)
            marks, hand = self._marks(pg)
            self._clear_under_marks(pg, marks, hand)
            from . import added_text, tag_upkeep
            added_text.forget_under(pg, marks)
            tag_upkeep.forget_under(pg, marks)
            redact_page(pg)
            forget_redacted(pg)
            # put the other marks back, in their groups
            new = {x: annotations.write(pg, others[x]).xref for x in other}
            self._back_in_groups(pg, groups, new)
            self._forget_removed_fields(fields)
            self._redraw_legends(*self._term_pattern(terms))
        self.clear_selection()
        # (a calculated field on another page may be worked out again: see
        # _forget_removed_fields)
        self.modify(do, None if smart_forms.has_calculations(self.doc) else [index])
        return len(chosen)

    def signing_bytes(self):
        """The bytes Digital signature signs (as the signed copy's start)."""
        if getattr(self, "sig_results", None):
            # added to the file as it is (an incremental update), so earlier signatures stay
            # valid; a rewrite of the whole file (tobytes) changed what they had signed
            data = self._orig_data
            if data is None:
                with open(self.path, "rb") as f:
                    data = f.read()
            return data
        # garbage=1: without what nothing uses any more (object numbers stay as they are):
        # a markup or a picture Apply redactions took away, without its clean-up, stayed in
        # the signed copy, unused but there to read
        return self.doc.tobytes(garbage=1)

    # ---- digital signatures: clear, timestamp ---------------------------------------------------
    def clear_signatures(self):
        """Remove every digital signature value (fields stay, unsigned). Returns how many."""
        n = {"n": 0}

        def do():
            for i in range(self.doc.page_count):
                pg = self.doc[i]
                for w in list(pg.widgets()):
                    if w.field_type == pymupdf.PDF_WIDGET_TYPE_SIGNATURE:
                        typ, _val = self.doc.xref_get_key(w.xref, "V")
                        if typ != "null":
                            self.doc.xref_set_key(w.xref, "V", "null")
                            self.doc.xref_set_key(w.xref, "AP", "null")
                            n["n"] += 1
            cat = self.doc.pdf_catalog()
            self.doc.xref_set_key(cat, "Perms", "null")     # certification lock
            if n["n"] and self.doc.xref_get_key(cat, "AcroForm/SigFlags")[0] != "null":
                self.doc.xref_set_key(cat, "AcroForm/SigFlags", "0")
        was = self.read_only
        self.read_only = False
        self.modify(do, list(range(self.doc.page_count)))
        if not n["n"]:
            self.read_only = was
        else:
            self.sig_results = []
            self.show_banner(tr("Digital signatures removed. Save to keep the unsigned "
                                "version."), "#fff4d6")
        return n["n"]

    def timestamp(self, url, out_path):
        """Add a trusted timestamp (RFC 3161) from a time server; writes out_path."""
        from . import digisign
        if self.dirty or self.untitled:
            raise RuntimeError(tr("Save your changes first."))
        with open(self.path, "rb") as f:
            data = f.read()
        return digisign.timestamp(data, out_path, url)

    # ---- multi-place signature & placeholders -------------------------------------------------
    def _draw_signature(self, pg, kind, disp, when=""):
        """Returns the picture's xref."""
        png, _pm = self.sig_images[kind]
        img_rect = disp * pg.derotation_matrix
        img = pg.insert_image(img_rect, stream=png, keep_proportion=True, rotate=pg.rotation,
                              overlay=True)
        if when:
            size = 9 if kind == "signature" else 7
            base = pymupdf.Point(disp.x0, disp.y1 + size + 1) * pg.derotation_matrix
            pg.insert_text(base, when, fontsize=size, fontname="helv",
                           color=(0.1, 0.1, 0.1), rotate=pg.rotation)
        return img

    SIG_SPOTS = ["bottom right", "bottom left", "bottom center", "top right", "top left"]

    def _spot_rect(self, index, kind, spot, margin=36):
        page = self.doc[index]
        pr = page.rect                                     # displayed page
        r = self.sig_display_rect(index, kind, page.rect.tl * page.derotation_matrix)
        w, h = r.width, r.height
        x = {"right": pr.x1 - margin - w, "left": pr.x0 + margin,
             "center": (pr.x0 + pr.x1 - w) / 2}[spot.split()[1]]
        y = (pr.y1 - margin - h - 12) if spot.startswith("bottom") else pr.y0 + margin
        return pymupdf.Rect(x, y, x + w, y + h)

    def place_signature_on_pages(self, kind, pages, spot):
        """Multi-place: the saved signature / initials on several pages at once. spot is a
        corner name, or 'same' = where it was last placed (same spot on every page)."""
        if kind not in self.sig_images or not pages:
            return 0
        when = ""
        last = getattr(self, "_last_sig_spot", {}).get(kind)

        def do():
            for i in pages:
                pg = self.doc[i]
                disp = pymupdf.Rect(last) if spot == "same" and last is not None                     else self._spot_rect(i, kind, spot if spot != "same" else "bottom right")
                self._draw_signature(pg, kind, disp, when)
        self.modify(do, list(pages))
        self.signed = True
        self.signedDocument.emit()
        return len(pages)

    def placeholders(self):
        """[(page, xref, 'signature'|'initials', rect)] for every placeholder in the file."""
        out = []
        for i in range(self.doc.page_count):
            pg = self.doc[i]
            for an in annotations.each_annot(pg):
                m = annotations.read(an) if an.type[0] == pymupdf.PDF_ANNOT_FREE_TEXT else None
                if m and m["kind"] == "placeholder":
                    out.append((i, an.xref, m["props"].get("for", "initials"), m["rect"]))
        return out

    def apply_placeholders(self, kinds=("signature", "initials")):
        """Fill every placeholder with your saved signature / initials (and the date)."""
        todo = [t for t in self.placeholders() if t[2] in kinds and t[2] in self.sig_images]
        if not todo:
            return 0
        when = signatures.date_text()

        def do():
            for i, xref, kind, rect in todo:
                pg = self.doc[i]
                pg.delete_annot(pg.load_annot(xref))
                self._draw_signature(pg, kind, rect * pg.rotation_matrix, when)
        self.clear_selection()
        self.modify(do, sorted({t[0] for t in todo}))
        self.signed = True
        self.signedDocument.emit()
        return len(todo)

    # ---- form filling ----------------------------------------------------------------
    def _widget_at(self, page, pt):
        for w in page.widgets():
            if w.rect.contains(pt):
                return w
        return None

    def widget_at(self, index, pt):
        boxes = self._field_boxes(index)
        px, py = pt.x, pt.y
        return next((x for (x0, y0, x1, y1), x in boxes
                     if x0 <= px <= x1 and y0 <= py <= y1), None)

    def _field_boxes(self, index):
        """[((x0, y0, x1, y1), xref)] of the page's fields, cached: this runs on every mouse
        move (widget_at, a form tool's outline), and a big form has hundreds of fields."""
        key = ("fieldx", index)
        boxes = self._card_cache.get(key)
        if boxes is None:
            boxes = [(tuple(w.rect), w.xref) for w in self.doc[index].widgets()]
            self._card_cache[key] = boxes
        return boxes

    def is_signature_field(self, index, xref):
        """Whether the field is a signature (or initials) field."""
        w = self.doc[index].load_widget(xref)
        return w is not None and w.field_type == pymupdf.PDF_WIDGET_TYPE_SIGNATURE

    def fill_field(self, index, xref):
        self._set_field_focus(index, xref)
        page = self.doc[index]
        w = page.load_widget(xref)
        if w.field_flags & 1:
            self.statusMessage.emit(
                tr("This field is read-only. Allow filling in form fields in Security "
                   "properties to unlock it.") if self.doc.xref_get_key(
                    self._field_dict(w), self.LOCK_MARK)[0] != "null"
                else tr("This field is read-only."))
            return
        t = w.field_type
        if t == pymupdf.PDF_WIDGET_TYPE_CHECKBOX:
            on = w.on_state()
            value = "Off" if w.field_value == on else on
            self._set_field(index, xref, value)
        elif t == pymupdf.PDF_WIDGET_TYPE_RADIOBUTTON:
            self._choose_option(index, xref)
        elif t in (pymupdf.PDF_WIDGET_TYPE_COMBOBOX, pymupdf.PDF_WIDGET_TYPE_LISTBOX):
            menu = QMenu(self)
            for c in w.choice_values or []:
                # a choice can have a value saved in the file apart from the text shown
                # ([NY, New York]): the saved one is what the form's data needs
                value, label = (c[0], c[1]) if isinstance(c, (list, tuple)) else (c, c)
                act = menu.addAction(label)
                act.setData(value)
                act.setCheckable(True)
                act.setChecked(w.field_value in (value, label))
            typed = None
            if w.field_type == pymupdf.PDF_WIDGET_TYPE_COMBOBOX and \
                    w.field_flags & pymupdf.PDF_CH_FIELD_IS_EDIT:
                menu.addSeparator()
                typed = menu.addAction(tr("Type a value..."))
            pw = self.pages[index]
            r = pw.to_screen(w.rect)
            chosen = menu.exec(pw.mapToGlobal(r.bottomLeft().toPoint()))
            if chosen is not None and chosen is typed:
                text, ok = QInputDialog.getText(self, w.field_name or tr("Dropdown"),
                                                tr("Value:"), text=w.field_value or "")
                if ok:
                    self._set_field(index, xref, text)
            elif chosen is not None:
                self._set_field(index, xref, chosen.data())
        elif t == pymupdf.PDF_WIDGET_TYPE_SIGNATURE:
            self.requestSignature.emit(index, xref)
        elif t == pymupdf.PDF_WIDGET_TYPE_TEXT:
            calc = smart_forms.field_scripts(self.doc, self._field_dict(w), xref)[0]
            if calc and "custom" not in calc:
                self.statusMessage.emit(tr(
                    "{name} is calculated from other fields: it changes when they do (Forms > "
                    "Field properties... shows how).").format(name=w.field_name))
                return
            self._edit_text_field(index, xref)

    def enter_field_value(self, index, xref, text):
        """What someone typed into a text field: checked against the field's format and
        range (a number field takes a number, a date field a date that exists, ...) and
        filled in as the plain value the format shows. A value that doesn't fit is refused
        with a message saying why (False)."""
        pg = self.doc[index]
        w = pg.load_widget(xref)
        _calc, fmt, rng = smart_forms.field_scripts(self.doc, self._field_dict(w), xref)
        ok, value, why = smart_forms.check_input(text, fmt, rng)
        if not ok:
            self.field_refused(w.field_name, why)
            return False
        if value != (w.field_value or ""):
            self._set_field(index, xref, value)
        return True

    def field_refused(self, name, why):
        msg = tr("{name}: {reason} The field keeps its value.").format(name=name, reason=why)
        self.statusMessage.emit(msg)
        with _not_busy():
            QMessageBox.warning(self, tr("Form field"), msg)

    def _set_field(self, index, xref, value):
        """Fill in a field (value as stored: a text field with a number format takes 1234.5
        and shows $1,234.50) and work out the calculated fields that depend on it, in one
        undo step."""
        name, form, more = self._recalc_plan(index, xref, value)
        fmt = None
        if form is not None and name is not None and form.fields[name].ft == "Tx":
            fmt = form.fields[name].fmt
        elif form is None and self._is_text_widget(index, xref):
            fx = self._field_dict(self.doc[index].load_widget(xref))
            fmt = smart_forms.field_scripts(self.doc, fx, xref)[1]

        def do():
            if fmt and "custom" not in fmt:
                self._write_value(index, xref, value, fmt)
            else:
                self._write_plain(index, xref, value)
            for n, v in more.items():
                self._write_field(form, n, v)
        pages = set(self._field_pages(index, xref))
        if more:
            pages |= self._form_pages(form, more)
        self._value_change(lambda: self.modify(do, sorted(pages),
                                               permission=pymupdf.PDF_PERM_FORM))
        self._recheck_required()

    def _is_text_widget(self, index, xref):
        return self.doc.xref_get_key(xref, "FT")[1] == "/Tx" or (
            self.doc.xref_get_key(xref, "FT")[0] == "null" and
            self.doc[index].load_widget(xref).field_type == pymupdf.PDF_WIDGET_TYPE_TEXT)

    def _write_plain(self, index, xref, value):
        pg = self.doc[index]          # keep the page alive while using its widget
        w = pg.load_widget(xref)
        w.field_value = value
        w.update()
        if value == "":
            blank_appearance(self.doc, xref)   # (else the old text still shows)
            fx = self._field_dict(w)           # (and the parent kept the old value)
            if self.doc.xref_get_key(fx, "V")[0] != "null":
                self.doc.xref_set_key(fx, "V", "null")

    def _write_value(self, index, xref, raw, fmt):
        """A text field with a format: the value stored as it is (/V 1234.5), the field
        drawn showing it formatted ($1,234.50), as Acrobat does after running the format
        script."""
        shown = smart_forms.format_value(fmt, raw)
        self._write_plain(index, xref, shown)
        if raw != "" and shown != raw:
            pg = self.doc[index]
            fx = self._field_dict(pg.load_widget(xref))
            self.doc.xref_set_key(fx, "V", pymupdf.get_pdf_str(raw))

    def _write_field(self, form, name, raw):
        """Write a (calculated) field's value into every widget of it."""
        f = form.fields[name]
        for wx in f.widgets:
            i = form.widget_page.get(wx)
            if i is None:
                continue
            if f.fmt and "custom" not in f.fmt:
                self._write_value(i, wx, raw, f.fmt)
            else:
                self._write_plain(i, wx, raw)
        # (a new entry of the undo step every few fields: the widget's redraw isn't one of
        # the steps undo_journal counts, and one entry holding hundreds slowed down steeply,
        # 1,500 chained fields worked out in 46 s, now 16)
        self._fields_written = getattr(self, "_fields_written", 0) + 1
        if self._fields_written % 10 == 0:
            from . import undo_journal
            undo_journal.split(self.doc)

    @staticmethod
    def _form_pages(form, names):
        return {form.widget_page[w] for n in names for w in form.fields[n].widgets
                if w in form.widget_page}

    _smart = None       # (_field_order_key() when read, smart_forms.Form), see smart_form

    def smart_form(self):
        """The form's fields with their calculations, formats and checks (smart_forms.Form),
        kept until the document changes other than by filling in values."""
        key = self._field_order_key()
        if self._smart is not None and self._same_key(self._smart[0], key):
            return self._smart[1]
        form = smart_forms.read_form(self.doc)
        self._smart = (key, form)
        return form

    def _recalc_plan(self, index, xref, value):
        """(field name, Form, {calculated field: new value}) for value filled into widget
        xref; (None, None, {}) when the document has no calculated fields (the form isn't
        read at all then)."""
        if not smart_forms.has_calculations(self.doc):
            return None, None, {}
        form = self.smart_form()
        name = form.by_widget.get(xref)
        if name is None:
            return None, form, {}
        return name, form, smart_forms.recalculate(self.doc, form, {name: value})

    def _field_pages(self, index, xref):
        """The pages showing the field of widget xref (on page index): a field can have a
        widget on several pages (a name repeated at the top of each), and each shows its
        value. (Read from the field's widgets' /P; page index alone when they don't say.)"""
        pages = {index}
        try:
            fx = xref if self.doc.xref_get_key(xref, "T")[0] != "null" else \
                (self._parent_xref(xref) or xref)
            kind, kids = self.doc.xref_get_key(fx, "Kids")
            refs = [int(n) for n in re.findall(r"(\d+) \d+ R", kids)] if kind == "array" else []
            owners = set()
            for k in refs:
                kind, val = self.doc.xref_get_key(k, "P")
                if kind == "xref":
                    owners.add(int(val.split()[0]))
            if owners - {self.doc.page_xref(index)}:
                for i in range(self.doc.page_count):
                    if self.doc.page_xref(i) in owners:
                        pages.add(i)
        except Exception:
            pass  # (a field MuPDF can't read: only its own page)
        return sorted(pages)

    def _choose_option(self, index, xref):
        """Option (radio) button: turn this one on and every other button of its group off.
        A group is the buttons sharing a field name (KanzonasPDF makes each button its own
        field with the group's name) or the kids of one parent field (other PDF makers)."""
        name = self.doc[index].load_widget(xref).field_name
        others = [(i, w.xref) for i in range(self.doc.page_count)
                  for w in self.doc[i].widgets(types=[pymupdf.PDF_WIDGET_TYPE_RADIOBUTTON])
                  if w.field_name == name and (i, w.xref) != (index, xref)]

        form, more = None, {}
        if smart_forms.has_calculations(self.doc):
            pg = self.doc[index]          # (kept alive while its widget is read)
            _n, form, more = self._recalc_plan(index, xref, pg.load_widget(xref).on_state())

        def do():
            for _i, x in others:
                self.doc.xref_set_key(x, "AS", "/Off")
                if self.doc.xref_get_key(x, "V")[0] != "null":
                    self.doc.xref_set_key(x, "V", "/Off")
            pg = self.doc[index]
            w = pg.load_widget(xref)
            w.field_value = True
            w.update()
            for n, v in more.items():
                self._write_field(form, n, v)
        pages = {index} | {i for i, _x in others}
        if more:
            pages |= self._form_pages(form, more)
        self._value_change(lambda: self.modify(do, sorted(pages),
                                               permission=pymupdf.PDF_PERM_FORM))
        self._recheck_required()

    def _edit_text_field(self, index, xref, retry=None):
        page = self.doc[index]
        w = page.load_widget(xref)
        pw = self.pages[index]
        r = pw.to_screen(w.rect)
        multiline = bool(w.field_flags & pymupdf.PDF_TX_FIELD_IS_MULTILINE)
        _calc, fmt, _rng = smart_forms.field_scripts(self.doc, self._field_dict(w), xref)
        start = w.field_value or ""
        if fmt and fmt.get("kind") == "percent" and start:
            # (a percent field reads what's typed as a percent: 0.25 is typed again as 25%)
            start = smart_forms.percent_text(start) or start
            if 0 < (w.text_maxlen or 0) < len(start) and start.endswith("%"):
                start = start[:-1]          # (a bare number is a percent too)
        ed = dialogs.plain_text_box(start, pw) if multiline else QLineEdit(pw)
        if multiline:
            from . import spelling
            spelling.install(ed)
        else:
            ed.setText(start)
            ed.selectAll()
        maxlen = w.text_maxlen or 0         # the field's limit (a ZIP code, comb boxes)
        if maxlen > 0 and not multiline:
            ed.setMaxLength(maxlen)
        allowed = smart_forms.keystroke_pattern(fmt)
        if allowed and not multiline:
            # (a number, percent, phone, ZIP or SSN field: letters can't be typed, as with
            # Acrobat's keystroke scripts)
            from PySide6.QtCore import QRegularExpression
            from PySide6.QtGui import QRegularExpressionValidator
            ed.setValidator(QRegularExpressionValidator(QRegularExpression(allowed), ed))
        if retry is not None:
            if multiline:
                ed.setPlainText(retry)
            else:
                ed.setText(retry)
        f = ed.font()
        size = w.text_fontsize or min(12.0, w.rect.height * 0.65)
        f.setPixelSize(max(8, int(size * self.zoom)))
        ed.setFont(f)
        ed.setGeometry(r.toRect().adjusted(-1, -1, 1, 1))
        ed.setStyleSheet("background:#fffbe6; color:#000; border:2px solid #0078d7;")
        done = {"x": False}

        def finish(save=True, next_field=None, explicit=False):
            if done["x"]:
                return
            done["x"] = True
            if self._field_finish is finish:
                self._field_finish = None
            text = ed.toPlainText() if multiline else ed.text()
            if maxlen > 0:
                text = text[:maxlen]
            ed.hide()
            if multiline:
                from . import spelling
                spelling.uninstall(ed)
            ed.deleteLater()
            if save and text != start:
                if not self.enter_field_value(index, xref, text):
                    if next_field is not None or explicit:
                        # (refused: typed again, with what was typed, to correct it)
                        QTimer.singleShot(0, lambda: self._edit_text_field(index, xref, text))
                    return
            if next_field is not None:
                self.next_field(back=next_field == "back", current=(index, xref))

        class Keys(QObject):
            def eventFilter(_s, obj, e):
                if e.type() == QEvent.KeyPress:
                    if e.key() == Qt.Key_Escape:
                        finish(save=False)
                        return True
                    if e.key() in (Qt.Key_Tab, Qt.Key_Backtab):
                        finish(next_field="back" if e.key() == Qt.Key_Backtab or
                               e.modifiers() & Qt.ShiftModifier else "next")
                        return True
                    if e.key() in (Qt.Key_Return, Qt.Key_Enter) and (
                            not multiline or e.modifiers() & Qt.ControlModifier):
                        finish(explicit=True)
                        return True
                elif e.type() == QEvent.FocusOut:
                    finish()
                return False
        self._field_keys = Keys(ed)
        ed.installEventFilter(self._field_keys)
        # (an edit made meanwhile, a page moved, turned or deleted, saves the typed value
        # first, on the page it was typed on: the editor's own save came during the change,
        # with the page number from before it, and the value was lost)
        self._field_finish = finish
        ed.show()
        ed.setFocus()

    field_focus = None      # (page, xref) of the form field Tab moved to / last filled
    # (_field_finish, a property above: saves the form field being typed in, see commit_pending)

    _field_order = None     # (_field_order_key() when read, [(page, xref)]), see field_order

    def _field_order_key(self):
        # any change (an edit, undo, redo, pages added or moved) bumps revision or _gen; the
        # split view follows its main view's document
        src = getattr(self, "_source", None) or self
        return (self.doc, src.revision, getattr(src, "_gen", 0))

    def _same_key(self, a, b):
        return a is not None and b is not None and a[0] is b[0] and a[1:] == b[1:]

    def field_order(self):
        """Fillable fields in reading order: page by page, top to bottom, left to right.
        Kept until the document changes: reading every field of a 1,000-field form takes
        0.3 to 0.5 s, too slow for every Tab."""
        key = self._field_order_key()
        if self._field_order is not None and self._same_key(self._field_order[0], key):
            return list(self._field_order[1])
        order = self._read_field_order()
        self._field_order = (key, order)
        return list(order)

    def _value_change(self, fn):
        """Run fn, an edit that only fills in field values: the field order read before it
        still holds afterwards (typing in a field and pressing Tab doesn't read them all)."""
        cached = self._field_order
        valid = cached is not None and self._same_key(cached[0], self._field_order_key())
        smart = self._smart
        smart_valid = smart is not None and self._same_key(smart[0], self._field_order_key())
        done = fn()
        if valid and done and self._field_order is cached:
            self._field_order = (self._field_order_key(), cached[1])
        if smart_valid and done and self._smart is smart:
            self._smart = (self._field_order_key(), smart[1])
        return done

    def _read_field_order(self):
        order = []
        for i in range(self.doc.page_count):
            page = self.doc[i]
            shown = page.rotation_matrix                # reading order as the page is shown
            ws = [((w.rect * shown).normalize(), w.xref) for w in page.widgets()
                  if w.field_type != pymupdf.PDF_WIDGET_TYPE_BUTTON
                  and not w.field_flags & 1                          # 1 = read-only
                  and not self._annot_flag(w.xref) & 2]              # 2 = hidden
            tabs = self.doc.xref_get_key(page.xref, "Tabs")[1] if ws else None
            if tabs in ("/A", "/W"):
                # the order set by hand (Forms > Set tab order...): the fields' order in the
                # page's /Annots
                rank = {x: k for k, x in enumerate(annotations.annot_order(page))}
                order += [(i, x) for _r, x in sorted(ws, key=lambda t: rank.get(t[1], 1e9))]
                continue
            if tabs == "/C":
                # columns: left to right, each top to bottom
                cols = []
                for r, x in sorted(ws, key=lambda t: t[0].x0):
                    if cols and r.x0 - cols[-1][0] <= max(3.0, 0.5 * min(r.width, cols[-1][1])):
                        cols[-1][2].append((r, x))
                    else:
                        cols.append([r.x0, r.width, [(r, x)]])
                for _x, _w, col in cols:
                    order += [(i, x) for _r, x in sorted(col, key=lambda t: t[0].y0)]
                continue
            ws.sort(key=lambda t: t[0].y0)
            # a row is the fields side by side, even when their tops differ by a point or
            # two (rounding each top put a field right of its neighbor first)
            rows = []
            for r, x in ws:
                if rows and r.y0 - rows[-1][0] <= max(3.0, 0.5 * min(r.height, rows[-1][1])):
                    rows[-1][2].append((r, x))
                else:
                    rows.append([r.y0, r.height, [(r, x)]])
            for _y, _h, row in rows:
                order += [(i, x) for _r, x in sorted(row, key=lambda t: t[0].x0)]
        return order

    def _annot_flag(self, xref):
        kind, val = self.doc.xref_get_key(xref, "F")
        try:
            return int(float(val)) if kind in ("int", "float") else 0
        except ValueError:
            return 0

    def next_field(self, back=False, current=None):
        """Tab / Shift+Tab: go to the next (previous) form field. Text fields open for typing;
        Space or Enter fills the others (check, choose, sign). False if there are no fields."""
        order = self.field_order()
        if not order:
            return False
        cur = current or self.field_focus
        if cur in order:
            k = (order.index(cur) + (-1 if back else 1)) % len(order)
        else:                                   # start on the page being viewed
            page = self.current_page()
            here = [k for k, (i, _x) in enumerate(order) if i >= page]
            k = (here[0] if here else 0) if not back else \
                ([k for k, (i, _x) in enumerate(order) if i <= page] or [len(order) - 1])[-1]
        index, xref = order[k]
        self._set_field_focus(index, xref)
        pg = self.doc[index]
        w = pg.load_widget(xref)
        self._show_index(index)
        top = self.pages[index].y() + self.pages[index].offset().y() + \
            (w.rect * pg.rotation_matrix).y0 * self.zoom
        vbar = self.verticalScrollBar()
        if not vbar.value() + 20 <= top <= vbar.value() + self.viewport().height() - 40:
            vbar.setValue(int(top - self.viewport().height() / 3))
        if w.field_type == pymupdf.PDF_WIDGET_TYPE_TEXT and not self.read_only:
            QTimer.singleShot(0, lambda: self._edit_text_field(index, xref))
        return True

    def _set_field_focus(self, index, xref):
        old = self.field_focus
        self.field_focus = (index, xref)
        for i in {index, old[0] if old else index}:
            if 0 <= i < len(self.pages):
                self.pages[i].update()

    def field_focus_rect(self, index):
        """Rect of the focused field if it's on this page (drawn with a focus outline)."""
        if self.field_focus is None or self.field_focus[0] != index:
            return None
        try:
            return pymupdf.Rect(self.doc[index].load_widget(self.field_focus[1]).rect)
        except Exception:
            return None

    def event(self, e):
        # Tab / Shift+Tab move between form fields (Hand and Select tools) instead of
        # moving the keyboard focus to the next control of the window
        if e.type() == QEvent.KeyPress and e.key() in (Qt.Key_Tab, Qt.Key_Backtab) and \
                self.tool in ("hand", "select") and \
                self.next_field(back=e.key() == Qt.Key_Backtab or
                                bool(e.modifiers() & Qt.ShiftModifier)):
            return True
        return super().event(e)

    # ---- form design ---------------------------------------------------------------
    FIELD_TYPES = {"f_text": pymupdf.PDF_WIDGET_TYPE_TEXT,
                   "f_check": pymupdf.PDF_WIDGET_TYPE_CHECKBOX,
                   "f_radio": pymupdf.PDF_WIDGET_TYPE_RADIOBUTTON,
                   "f_combo": pymupdf.PDF_WIDGET_TYPE_COMBOBOX,
                   "f_sign": pymupdf.PDF_WIDGET_TYPE_SIGNATURE,
                   "f_initials": pymupdf.PDF_WIDGET_TYPE_SIGNATURE}
    FIELD_PREFIX = {"f_text": "Text", "f_check": "Check", "f_radio": "Option",
                    "f_combo": "Dropdown", "f_sign": "Signature",
                    "f_initials": "Initials"}

    # a form field's settings Copy keeps and Paste writes again (pymupdf.Widget attributes)
    _FIELD_KEEP = ("field_type", "field_flags", "field_label", "border_color", "border_width",
                   "border_dashes", "border_style", "fill_color", "text_color", "text_font",
                   "text_fontsize", "text_maxlen", "text_format", "choice_values",
                   "button_caption", "field_display", "script", "script_format",
                   "script_change", "script_calc", "script_stroke")

    def _fields_payload(self, fields):
        """The selected form fields, for Copy: each one's settings and its box, its box from
        the top left of all of them (as the page is shown) so Paste places them alike."""
        out = []
        for index, x in fields:
            page = self.doc[index]
            w = page.load_widget(x)
            d = {k: getattr(w, k, None) for k in self._FIELD_KEEP}
            d["name"] = w.field_name
            d["rect"] = tuple(pymupdf.Rect(w.rect) * page.rotation_matrix)
            d["value"] = w.field_value if w.field_type in (
                pymupdf.PDF_WIDGET_TYPE_TEXT, pymupdf.PDF_WIDGET_TYPE_COMBOBOX,
                pymupdf.PDF_WIDGET_TYPE_LISTBOX) else None
            out.append(d)
        x0 = min(d["rect"][0] for d in out)
        y0 = min(d["rect"][1] for d in out)
        for d in out:
            r = d["rect"]
            d["rect"] = (r[0] - x0, r[1] - y0, r[2] - x0, r[3] - y0)
        return out

    def paste_fields(self, index, pt, payload):
        """Paste form fields copied with Copy: new fields of the same kinds and settings, their
        top left where the mouse is, each with a name of its own (an option button keeps its
        group: it's one more option in it), selected; one undo step."""
        page = self.doc[index]
        at = pymupdf.Point(pt) * page.rotation_matrix          # (as the page is shown)
        to_pdf = page.derotation_matrix
        rot = page.rotation
        del page
        made = []

        def do():
            pg = self.doc[index]
            for d in payload:
                w = pymupdf.Widget()
                for k in self._FIELD_KEEP:
                    if d.get(k) is not None:
                        try:
                            setattr(w, k, d[k])
                        except Exception:
                            pass    # (a setting this PyMuPDF doesn't take: left as made)
                r = pymupdf.Rect(d["rect"]) + (at.x, at.y, at.x, at.y)
                w.rect = (r * to_pdf).normalize()
                if w.field_type == pymupdf.PDF_WIDGET_TYPE_RADIOBUTTON:
                    w.field_name = self._writable(d["name"])
                    w.field_value = False
                else:
                    w.field_name = self._unique_name(self._field_prefix(d))
                    if d.get("value") and w.field_type != pymupdf.PDF_WIDGET_TYPE_CHECKBOX:
                        w.field_value = d["value"]
                before = {x for x, *_ in pg.annot_xrefs()}
                pg.add_widget(w)
                new = [x for x, *_ in pg.annot_xrefs() if x not in before]
                if rot:
                    for x in new:
                        self.doc.xref_set_key(x, "MK/R", str(rot))
                        pg.load_widget(x).update()
                made.extend(new)
        rev = self.revision
        self.modify(do, [index])
        if self.revision == rev or not made:
            return False
        r = self.doc[index].load_widget(made[0]).rect
        self.select_field_at(index, (r.tl + r.br) / 2)
        self.cad_fields = tuple((index, x) for x in made)
        self.statusMessage.emit(tr("{n} form field(s) pasted (Ctrl+Z undoes it).").format(
            n=len(made)))
        return True

    def _field_prefix(self, d):
        """The name a pasted field takes (Text1, Check2...), from its kind."""
        t = d.get("field_type")
        if t == pymupdf.PDF_WIDGET_TYPE_SIGNATURE:
            return "Initials" if str(d.get("name", "")).startswith("Initials") else "Signature"
        return {pymupdf.PDF_WIDGET_TYPE_TEXT: "Text", pymupdf.PDF_WIDGET_TYPE_CHECKBOX: "Check",
                pymupdf.PDF_WIDGET_TYPE_COMBOBOX: "Dropdown",
                pymupdf.PDF_WIDGET_TYPE_LISTBOX: "List"}.get(t, "Field")

    @staticmethod
    def _writable(name):
        """A field name PyMuPDF can add: it refuses one with a bracket that isn't closed
        ("code=8: invalid key in dict": the owner's page 5, 3 Dec 2026, a label cut at
        "(like a") and writes a backslash as another character. Those go; the rest stays."""
        from .form_detect import _balanced
        return _balanced(name.replace("\\", " ")).strip() or "Field"

    def _unique_name(self, prefix):
        names = {w.field_name for pg in self.doc for w in pg.widgets()}
        n = 1
        while f"{prefix}{n}" in names:
            n += 1
        return f"{prefix}{n}"

    FIT_KIND = {"f_check": "check", "f_radio": "check", "f_text": "text", "f_combo": "text",
                "f_sign": "signature", "f_initials": "initials"}

    def fit_field(self, index, pt, tool):
        """The box a field placed with a click at pt (page coordinates) fills: the printed box
        character or square under it (checkbox, option button), or the blank line, box or
        table cell it's on (the others); None where nothing is printed for it. The page's
        lines and boxes are read once per change of the document."""
        kind = self.FIT_KIND.get(tool)
        if kind is None or self.read_only:
            return None
        from . import form_detect
        cache = self.__dict__.setdefault("_fit_shapes", {})
        # (an undo back to the saved state doesn't count as a change: the history does)
        stamp = (self.revision, len(self._undo), len(self._redo), self.doc.page_count)
        got = cache.get(index)
        if got is None or got[0] != stamp:
            try:
                got = (stamp, form_detect.Shapes(self.doc[index]))
            except Exception:
                got = (stamp, None)     # (a page MuPDF can't read: nothing to fit)
            if len(cache) > 8:
                cache.clear()
            cache[index] = got
        if got[1] is None:
            return None
        have = [pymupdf.Rect(b) for b, _x in self._field_boxes(index)]
        r = form_detect.fit(got[1], pt, kind, have)
        if r is None or any(abs(r & h) > 0.5 * min(abs(r), abs(h)) for h in have
                            if not (r & h).is_empty):
            return None                 # (a field already there)
        return r

    def create_field(self, index, tool, a, b, is_click):
        rect = pymupdf.Rect(a, b).normalize()
        fitted = self.fit_field(index, a, tool) if is_click else None
        if fitted is not None:
            # (a click on a printed box or line: the field takes its size; the owner, 3 Dec
            # 2026: "automatically size to an existing checkbox ... and line")
            rect = fitted
        elif tool in ("f_check", "f_radio"):
            rect = pymupdf.Rect(a.x - 7, a.y - 7, a.x + 7, a.y + 7) if is_click or rect.width < 6 \
                else rect
        elif is_click or rect.width < 10 or rect.height < 8:
            w0, h0 = {"f_sign": (180, 45), "f_initials": (60, 30)}.get(tool, (160, 20))
            rect = pymupdf.Rect(a.x, a.y, a.x + w0, a.y + h0)
        name = self._unique_name(self.FIELD_PREFIX[tool])
        choices = []
        if tool == "f_radio":
            groups = sorted({w.field_name for pg in self.doc for w in pg.widgets()
                             if w.field_type == pymupdf.PDF_WIDGET_TYPE_RADIOBUTTON})
            label = tr("Group name (options in the same group are mutually exclusive):")
            name, ok = QInputDialog.getItem(self, tr("Option button"), label,
                                            groups + [self._unique_name("Group")],
                                            0 if groups else len(groups), True)
            if not ok or not name.strip():
                return
            name = self._writable(name.strip())
        elif tool == "f_combo":
            text, ok = dialogs.get_text(self, tr("Dropdown"), tr("Choices, one per line:"))
            if not ok:
                return
            choices = [c.strip() for c in text.splitlines() if c.strip()]
            if not choices:
                return

        def do():
            w = pymupdf.Widget()
            w.field_type = self.FIELD_TYPES[tool]
            w.rect = rect
            w.field_name = name.strip()
            w.border_color = (0.2, 0.35, 0.7)
            w.border_width = 1
            w.fill_color = (0.92, 0.95, 1.0)
            if tool == "f_text":
                w.text_fontsize = 0          # auto size
            if tool == "f_combo":
                w.choice_values = choices
                w.field_value = choices[0]  # (also its default: see form_filled)
            if tool == "f_radio":
                w.field_value = False
            pg = self.doc[index]
            before = {x for x, *_ in pg.annot_xrefs()}
            pg.add_widget(w)
            made = [x for x, *_ in pg.annot_xrefs() if x not in before]
            if tool == "f_combo":
                for x in made:
                    fx = self._field_dict(pg.load_widget(x))
                    self.doc.xref_set_key(fx, "DV", pymupdf.get_pdf_str(choices[0]))
            if pg.rotation:
                # on a turned page the field's text turns with it (upright on screen and on
                # paper), as Acrobat's fields do: the widget's /MK /R
                for x in made:
                    self.doc.xref_set_key(x, "MK/R", str(pg.rotation))
                    pg.load_widget(x).update()
            if tool == "f_radio":
                # (w.xref is not filled in by every PyMuPDF version: find the new widget)
                made = [x for x, *_ in pg.annot_xrefs() if x not in before]
                n = sum(1 for q in self.doc for x in q.widgets(types=[pymupdf.PDF_WIDGET_TYPE_RADIOBUTTON])
                        if x.field_name == name.strip())
                for x in made:
                    self.distinct_on_state(self.doc, x, n)
        rev = self.revision
        self.modify(do, [index])
        if self.revision != rev:
            # the new field selected, as a markup just drawn is: Delete takes it away again
            # (the owner, 1 Dec 2026: a signature field just placed didn't go with Delete)
            self.select_field_at(index, pymupdf.Point((rect.x0 + rect.x1) / 2,
                                                      (rect.y0 + rect.y1) / 2))

    @staticmethod
    def distinct_on_state(doc, xref, n):
        """Give an option button PyMuPDF just made its own 'on' appearance state name
        (Choice<n>) and start it off. PyMuPDF names the state the same for every button of a
        group ('Yes'; 2.0 even uses the value given, 'False'), and in 2.0 the buttons are kids
        of one parent field, so turning one on would show the whole group on: PDF readers
        light every kid whose state name matches the group's value."""
        typ, ap = doc.xref_get_key(xref, "AP/N")
        if typ != "dict":
            return
        entries = re.findall(r"/([^\s/\[\]<>()]+)\s+(\d+)\s+0\s+R", ap)
        if not entries:
            return
        new = []
        for key, ref in entries:
            new.append(("Off" if key == "Off" else f"Choice{n}", ref))
        doc.xref_set_key(xref, "AP/N", "<<" + "".join(f"/{k} {r} 0 R" for k, r in new) + ">>")
        doc.xref_set_key(xref, "AS", "/Off")
        if doc.xref_get_key(xref, "V")[0] != "null":
            doc.xref_set_key(xref, "V", "/Off")
        typ, parent = doc.xref_get_key(xref, "Parent")
        if typ == "xref":
            doc.xref_set_key(int(parent.split()[0]), "V", "/Off")

    def select_field_at(self, index, pt, add=False):
        """Select the form field at pt (add: with the fields selected already on the page,
        Ctrl+click; a field selected already goes out). False when there's none there."""
        page = self.doc[index]
        w = self._widget_at(page, pt)
        if w is None:
            return False
        fields = []
        if add:
            fields = [f for f in self.selected_fields() if f[0] == index]
            if (index, w.xref) in fields:
                fields.remove((index, w.xref))
                if not fields:
                    self.clear_selection()
                    return True
                w = page.load_widget(fields.pop()[1])     # (the last one left: shown selected)
        old = self.selection
        self.selection = (index, w.xref)
        self.selected_model = {"kind": "field", "rect": pymupdf.Rect(w.rect), "props": {},
                               "text": w.field_name}
        self.cad_fields = tuple(fields + [(index, w.xref)]) if add else ()
        for i in {index, old[0] if old else index}:
            self.pages[i].update()
        self.selectionChanged.emit()
        return True

    def _move_fields(self, index, fields):
        """Move form fields' boxes: [(xref, offset in PDF points)], one step."""
        def do():
            pg = self.doc[index]
            for x, d in fields:
                w = pg.load_widget(x)
                w.rect = pymupdf.Rect(w.rect) + (d.x, d.y, d.x, d.y)
                w.update()
        self.modify(do, [index])
        if self.selected_model is not None and self.selected_model.get("kind") == "field":
            w = self.doc[index].load_widget(self.selection[1])
            self.selected_model = dict(self.selected_model, rect=pymupdf.Rect(w.rect))

    def selected_fields(self):
        """[(page, xref)] of the form fields selected: the one shown selected and the others a
        selection box or Ctrl+click took."""
        out = list(self.cad_fields)
        sel = self.selected_field() if self.selected_model is not None and \
            self.selected_model.get("kind") == "field" else None
        if sel is not None and sel not in out:
            out.append(sel)
        return out

    def _commit_field(self, index, xref, model):
        def do():
            pg = self.doc[index]
            w = pg.load_widget(xref)
            w.rect = model["rect"]
            w.update()
        self.modify(do, [index])
        self.selection = (index, xref)
        self.selected_model = dict(model)
        self.pages[index].update()
        self.selectionChanged.emit()

    def delete_field(self, index, xref):
        self.clear_selection()

        def do():
            fields = smart_forms.read_form(self.doc)
            pg = self.doc[index]
            pg.delete_widget(pg.load_widget(xref))
            self._forget_removed_fields(fields)
        self.modify(do, None if smart_forms.has_calculations(self.doc) else [index])

    def _forget_removed_fields(self, before):
        """After fields were taken away (Apply redactions, Search & redact, a field
        deleted), with before the Form read before: what's left of them in the file is
        emptied and the calculation order loses them (smart_forms.forget_removed), and every
        calculated field that read one is worked out again without it (an empty field
        counts as 0, as when filling in). A total kept from a redacted price would give it
        away (the price is the total over the quantity), and the next value filled in would
        work it out again anyway."""
        if not before.fields:
            return
        gone = smart_forms.forget_removed(self.doc, before)
        self._smart = None
        if not gone:
            return
        form = smart_forms.read_form(self.doc)
        gone -= set(form.fields)
        deps = smart_forms.dependents(form, gone)
        if not deps:
            return
        more = smart_forms.recalculate(self.doc, form)
        for n in deps:
            if n in more:
                self._write_field(form, n, more[n])

    # ---- smart forms: properties, calculations, tab order, required fields --------------
    def field_props(self, index, xref):
        """A field's properties as the Field properties dialog shows them."""
        form = self.smart_form()
        pg = self.doc[index]
        w = pg.load_widget(xref)
        name = form.by_widget.get(xref) or w.field_name
        f = form.fields.get(name)
        order = [x for i, x in self.field_order() if i == index]
        choices = None
        if w.field_type in (pymupdf.PDF_WIDGET_TYPE_COMBOBOX, pymupdf.PDF_WIDGET_TYPE_LISTBOX):
            choices = [c[1] if isinstance(c, (list, tuple)) else c for c in (w.choice_values or [])]
        return {"name": name, "type": w.field_type, "type_name": w.field_type_string,
                "tooltip": f.tu if f else "", "required": bool(w.field_flags & 2),
                "readonly": bool(w.field_flags & 1),
                "calc": f.calc if f else None, "format": f.fmt if f else None,
                "range": f.rng if f else None, "choices": choices,
                "tab": order.index(xref) + 1 if xref in order else 0, "tabs": len(order),
                "fields": [n for n in form.names() if n != name]}

    def set_field_props(self, index, xref, props):
        """Change a field's properties (name, tooltip, required, read-only, choices,
        calculation, format, range check, place in the tab order) in one undo step. The
        calculation, format and check are written as the standard Acrobat actions and the
        form's calculation order (/CO); the calculated fields are worked out again."""
        old = self.field_props(index, xref)
        name = (props.get("name") or old["name"]).strip()
        pg = self.doc[index]
        w = pg.load_widget(xref)
        mine = self._field_dict(w)
        if name != old["name"] and w.field_type != pymupdf.PDF_WIDGET_TYPE_RADIOBUTTON:
            taken = {x.field_name for q in self.doc for x in q.widgets()
                     if self._field_dict(x) != mine}
            if name in taken:
                # (two fields with one name are one field: typing in one would fill both)
                with _not_busy():
                    QMessageBox.information(self, tr("Field properties"), tr(
                        "Another field is already called {name}: choose another name.").format(
                            name=name))
                return False
        if props.get("calc") and "formula" in props["calc"]:
            smart_forms.parse_formula(props["calc"]["formula"])     # (raises if it's wrong)
        form = self.smart_form()
        f = form.fields.get(old["name"])
        widgets = list(f.widgets) if f else [xref]
        is_text = w.field_type == pymupdf.PDF_WIDGET_TYPE_TEXT
        is_choice = w.field_type in (pymupdf.PDF_WIDGET_TYPE_COMBOBOX,
                                     pymupdf.PDF_WIDGET_TYPE_LISTBOX)
        calc = props.get("calc", old["calc"]) if (is_text or is_choice) else old["calc"]
        fmt = props.get("format", old["format"]) if is_text else old["format"]
        rng = props.get("range", old["range"]) if (is_text or is_choice) else old["range"]
        pages = {index} | {form.widget_page[x] for x in widgets if x in form.widget_page}
        pages |= self._form_pages(form, [n for n, q in form.fields.items() if q.calc])
        tab = props.get("tab")
        choices = props.get("choices")
        del w

        def do():
            p = self.doc[index]
            ww = p.load_widget(xref)
            fx = self._field_dict(ww)
            if name != old["name"]:
                if fx != xref:
                    # the name lives on the field above the widget (KanzonasPDF's own
                    # fields, many Acrobat forms): naming the widget changed nothing
                    head, dot, _tail = old["name"].rpartition(".")
                    part = name[len(head) + 1:] if dot and name.startswith(head + ".") else name
                    self.doc.xref_set_key(fx, "T", pymupdf.get_pdf_str(part))
                else:
                    # (written as a PDF string: PyMuPDF's own naming refuses a bracket
                    # that isn't closed)
                    self.doc.xref_set_key(fx, "T", pymupdf.get_pdf_str(name))
            if choices and is_choice and choices != old["choices"]:
                ww = p.load_widget(xref)
                ww.choice_values = choices
                if ww.field_value not in choices:
                    ww.field_value = choices[0]
                ww.update()
            smart_forms.set_flags(self.doc, fx, widgets, required=props.get("required"),
                                  readonly=props.get("readonly"))
            if "tooltip" in props and (props["tooltip"] or "") != (old["tooltip"] or ""):
                smart_forms.set_tooltip(self.doc, fx, props["tooltip"] or "")
            if (calc, fmt, rng) != (old["calc"], old["format"], old["range"]):
                smart_forms.write_actions(self.doc, fx, widgets, calc, fmt, rng)
            fresh = smart_forms.read_form(self.doc)
            smart_forms.write_co(self.doc, [fresh.fields[n].fx
                                            for n in smart_forms.co_order(fresh)])
            fresh.co = smart_forms.co_order(fresh)
            if fmt != old["format"] and is_text:
                # the value shown again with the new format, in every widget of the field
                raw = smart_forms.field_value(self.doc, fx)
                n = fresh.by_widget.get(xref)
                if raw and n is not None:
                    self._write_field(fresh, n, raw)
            for n, v in smart_forms.recalculate(self.doc, fresh).items():
                self._write_field(fresh, n, v)
            if tab and tab != old["tab"]:
                self._move_in_tab_order(index, xref, tab)
        done = self.modify(do, sorted(pages))
        self._recheck_required()
        return done

    def edit_field_properties(self, index, xref):
        """Forms > Field properties... (or a double-click on a field with a form tool)."""
        from . import form_ui
        props = self.field_props(index, xref)
        new = form_ui.edit_field(self, props)
        if new is None:
            return False
        try:
            return self.set_field_props(index, xref, new)
        except smart_forms.FormulaError as ex:
            with _not_busy():
                QMessageBox.warning(self, tr("Field properties"),
                                    tr("The formula can't be read: {error}").format(error=ex))
            return False

    def selected_field(self):
        """(page, widget xref) of the field selected with a form tool, or the one Tab is on."""
        if self.selection is not None and self.selected_model is not None and \
                self.selected_model.get("kind") == "field":
            return self.selection
        return self.field_focus

    # tab order: a page's /Tabs (R rows, C columns, A the order of its /Annots, which the
    # manual order writes), read by _read_field_order
    TAB_ORDERS = {"rows": "/R", "columns": "/C", "manual": "/A"}

    def tab_order_of(self, index):
        val = self.doc.xref_get_key(self.doc.page_xref(index), "Tabs")[1]
        return {"/C": "columns", "/A": "manual", "/W": "manual"}.get(val, "rows")

    def set_tab_order(self, pages, how, manual=None):
        """Set Tab's order through the fields of these pages: "rows", "columns" or "manual"
        (manual: {page: [widget xrefs in order]}). One undo step."""
        def do():
            for i in pages:
                self.doc.xref_set_key(self.doc.page_xref(i), "Tabs", self.TAB_ORDERS[how])
                if how == "manual" and manual and manual.get(i):
                    self._annots_in_order(i, manual[i])
        return self.modify(do, list(pages))

    def _annots_in_order(self, index, xrefs):
        """Put the page's fields in /Annots in this order (its other markups keep their
        places)."""
        page = self.doc[index]
        order = annotations.annot_order(page)
        want = [x for x in xrefs if x in order]
        slots = [k for k, x in enumerate(order) if x in set(want)]
        if [order[k] for k in slots] == want:
            return
        for k, x in zip(slots, want):
            order[k] = x
        annotations.set_annot_order(page, order)

    def _move_in_tab_order(self, index, xref, pos):
        """Give a field place pos (1-based) in its page's tab order (the page's order
        becomes manual)."""
        order = [x for i, x in self._read_field_order() if i == index]
        if xref not in order:
            return
        order.remove(xref)
        order.insert(max(0, min(len(order), pos - 1)), xref)
        self.doc.xref_set_key(self.doc.page_xref(index), "Tabs", "/A")
        self._annots_in_order(index, order)

    def page_fields(self, index):
        """[(widget xref, name, rect)] of a page's fillable fields in its tab order."""
        pg = self.doc[index]
        out = []
        for i, x in self.field_order():
            if i == index:
                w = pg.load_widget(x)
                out.append((x, w.field_name, pymupdf.Rect(w.rect)))
        return out

    # required fields: flagged (red) on Save and Print when they're empty, with a notice
    _required_flags = None      # (_field_order_key(), {page: [rects]})

    def empty_required(self):
        """[(page, widget xref, name)] of required fields that are empty."""
        if not self.doc.is_form_pdf:
            return []
        form = self.smart_form()
        out = []
        for name, f in form.fields.items():
            if not f.ff & 2:
                continue
            if f.ft == "Sig":
                filled = self.doc.xref_get_key(f.fx, "V")[0] != "null"
            elif f.ft == "Btn":
                # a checkbox or an option group: filled when any of its buttons is on
                filled = any(self.doc.xref_get_key(w, "AS")[1] not in ("/Off", "null", "")
                             for w in f.widgets)
            else:
                v = smart_forms.field_value(self.doc, f.fx)
                filled = v not in ("", "Off")
            if filled:
                continue
            for wx in f.widgets:
                if wx in form.widget_page:
                    out.append((form.widget_page[wx], wx, name))
        out.sort()
        return out

    def check_required_fields(self):
        """On Save and Print: required fields that are empty are flagged in red and named in
        a notice at the top (nothing is blocked). Returns their names."""
        empty = self.empty_required()
        self._flag_required(empty)
        names = []
        for _i, _x, n in empty:
            if n not in names:
                names.append(n)
        if names:
            shown = ", ".join(names[:8]) + (tr(" and {n} more").format(n=len(names) - 8)
                                             if len(names) > 8 else "")
            self.show_banner("\u26a0 " + tr("These required fields are empty: {names}.").format(
                names=shown), "#ffe0e0", tr("Go to the first"),
                lambda: self._goto_field(*empty[0][:2]), closable=True)
            self._banner_kind = "required"
        elif getattr(self, "_banner_kind", None) == "required":
            self.hide_banner()
        return names

    def _flag_required(self, empty):
        flags = {}
        for i, x, _n in empty:
            try:
                flags.setdefault(i, []).append(pymupdf.Rect(self.doc[i].load_widget(x).rect))
            except Exception:
                pass  # (a field that can't be loaded: no flag on it)
        old = self._required_flags[1] if self._required_flags else {}
        self._required_flags = (self._field_order_key(), flags) if flags else None
        for i in set(old) | set(flags):
            if 0 <= i < len(self.pages):
                self.pages[i].update()

    def _recheck_required(self):
        """After a value is filled in: a flagged field that's no longer empty loses its flag
        (and the notice goes once none is left)."""
        if self._required_flags is None:
            return
        self.check_required_fields()

    def required_flag_rects(self, index):
        flags = self._required_flags
        if flags is None:
            return []
        if not self._same_key(flags[0], self._field_order_key()):
            return []           # (the document changed since: Save or Print flags again)
        return flags[1].get(index, [])

    def _goto_field(self, index, xref):
        try:
            pg = self.doc[index]
            r = pg.load_widget(xref).rect * pg.rotation_matrix
        except Exception:
            return
        self.goto_page(index, max(0, r.y0 * self.zoom - self.viewport().height() / 3))
        self._set_field_focus(index, xref)

    # detected fields (Forms > Detect form fields...)
    def detect_fields(self, pages=None):
        """What Detect form fields finds on these pages (all by default), nothing changed:
        [{"page", "kind", "rect", "name", ...}]; names made unique against the form's own."""
        from . import form_detect
        pages = range(self.doc.page_count) if pages is None else pages
        out = []
        for i in pages:
            pg = self.doc[i]
            have = [pymupdf.Rect(w.rect) for w in pg.widgets()]
            found = form_detect.detect(pg, have)
            for f in found:
                f["page"] = i
                out.append(f)
        taken = {w.field_name for pg in self.doc for w in pg.widgets()}
        for f in out:
            base, n, name = f["name"], 2, f["name"]
            while name in taken:
                name = "%s %d" % (base, n)
                n += 1
            taken.add(name)
            f["name"] = name
        return out

    detect_preview = None       # (found, current row) while Detect form fields shows them

    def set_detect_preview(self, found, current=None):
        old = self.detect_preview
        self.detect_preview = (found, current) if found else None
        pages = {f["page"] for f in (found or [])} | {f["page"] for f in (old[0] if old else [])}
        if found and current is not None and 0 <= current < len(found):
            f = found[current]
            pg = self.doc[f["page"]]
            r = pymupdf.Rect(f["rect"]) * pg.rotation_matrix
            self.goto_page(f["page"], max(0, r.y0 * self.zoom - self.viewport().height() / 3))
        for i in pages:
            if 0 <= i < len(self.pages):
                self.pages[i].update()

    def detect_preview_rects(self, index):
        """[(rect, current)] of the fields Detect form fields found on a page."""
        if self.detect_preview is None:
            return []
        found, cur = self.detect_preview
        return [(f["rect"], k == cur) for k, f in enumerate(found) if f["page"] == index]

    DETECTED_TOOL = {"text": "f_text", "date": "f_text", "check": "f_check",
                     "signature": "f_sign", "initials": "f_initials", "multiline": "f_text"}

    def create_detected_fields(self, found):
        """Create the fields Detect form fields found (and the person kept): one undo step.
        found: [{"page", "kind", "rect", "name"}]. Returns how many were made."""
        if not found:
            return 0
        taken = {w.field_name for pg in self.doc for w in pg.widgets()}
        items = []
        for it in found:
            name = self._writable((it.get("name") or "").strip() or self.FIELD_PREFIX[
                self.DETECTED_TOOL.get(it["kind"], "f_text")])
            base, n = name, 2
            while name in taken:
                name = "%s %d" % (base, n)
                n += 1
            taken.add(name)
            items.append(dict(it, name=name))

        def do():
            for i in sorted({it["page"] for it in items}):
                pg = self.doc[i]
                for it in [t for t in items if t["page"] == i]:
                    kind = it["kind"]
                    w = pymupdf.Widget()
                    w.field_type = self.FIELD_TYPES[self.DETECTED_TOOL.get(kind, "f_text")]
                    w.rect = pymupdf.Rect(it["rect"])
                    w.field_name = it["name"]
                    w.border_color = (0.2, 0.35, 0.7)
                    w.border_width = 1 if kind in ("check", "signature", "initials",
                                                   "multiline") else 0
                    w.fill_color = (0.92, 0.95, 1.0)
                    if kind in ("text", "date", "multiline"):
                        w.text_fontsize = 0
                    if kind == "multiline":
                        w.field_flags = pymupdf.PDF_TX_FIELD_IS_MULTILINE
                    before = {x for x, *_ in pg.annot_xrefs()}
                    pg.add_widget(w)
                    made = [x for x, *_ in pg.annot_xrefs() if x not in before]
                    if pg.rotation:
                        for x in made:
                            self.doc.xref_set_key(x, "MK/R", str(pg.rotation))
                            pg.load_widget(x).update()
                    if kind == "date":
                        for x in made:
                            fx = self._field_dict(pg.load_widget(x))
                            smart_forms.write_actions(
                                self.doc, fx, [x], None,
                                {"kind": "date", "pattern": it.get("pattern", "mm/dd/yyyy")},
                                None)
        self.modify(do, sorted({it["page"] for it in items}))
        return len(items)

    # ---- OCR ----------------------------------------------------------------
    def page_has_text(self, index):
        return bool(self.doc[index].get_text("text").strip())

    def run_ocr(self, pages, accuracy="normal"):
        """Recognize text on the given pages and add an invisible, searchable text layer.
        accuracy: auto | fast | normal | high (see ocr.ACCURACY_DPI)."""
        from . import ocr
        dlg = QProgressDialog(tr("Loading OCR engine..."), tr("Cancel"), 0, len(pages), self)
        dlg.setWindowTitle(tr("Recognize text (OCR)"))
        dlg.setWindowModality(Qt.WindowModal)
        dlg.setMinimumDuration(0)
        dlg.setValue(0)
        results = {}
        pool = ThreadPoolExecutor(max_workers=1)

        def wait(fut):
            while not fut.done():       # keep the window responsive while OCR runs
                QApplication.processEvents()
                time.sleep(0.03)
                if dlg.wasCanceled():
                    return None
            return fut.result()

        try:
            for n, i in enumerate(pages):
                dlg.setLabelText(tr("Recognizing text on page {page} ({n} of {total})...").format(
                    page=i + 1, n=n + 1, total=len(pages)))
                # (the page read as Batch processing reads it: ocr.read_page; the tiles are
                # drawn here, PyMuPDF on this thread, and read in the worker)
                got = ocr.drive(ocr.read_page(self.doc, i, accuracy, dlg.wasCanceled, pool),
                                 wait, dlg.setLabelText)
                if got is None:
                    break
                results[i] = got
                dlg.setValue(n + 1)
        except Exception as ex:
            QMessageBox.critical(self, tr("OCR failed"), str(ex))
            return
        finally:
            pool.shutdown(wait=False, cancel_futures=True)
            dlg.close()
            ocr.job_done()
        if not results:
            return
        counts = {}
        embedded = []

        def do():
            for i, (res, rendering) in results.items():
                counts[i] = ocr.add_text_layer(self.doc[i], res, rendering, embedded)
        self.modify(do, list(results))
        if embedded:
            self._fonts_added = True    # (Save keeps only the glyphs used)
        self.statusMessage.emit(tr("OCR added {lines} lines of text on {pages} page(s)").format(
            lines=sum(counts.values()), pages=len(results)))

    # ---- page operations --------------------------------------------------
    def rotate_page(self, index, delta):
        """Turn one page. Not a structural change: no page moves, so only this page's
        caches, size and thumbnail are redone, not every page's."""
        page = self.doc[index]
        if self.modify(lambda: page.set_rotation((page.rotation + delta) % 360), [index]):
            self._page_turned(index)

    def _page_turned(self, index):
        """Page index has a new size as shown: resize its widget (the pages after it move
        along), keep the spot in view, and drop what was placed in page-as-shown terms."""
        anchor = self._view_anchor()
        self.search_hits.clear()            # (as after a structural change)
        self._search_list = []
        self._search_cur = None
        if self.selection is not None and self.selection[0] == index:
            self.clear_selection()
        if self.field_focus is not None and self.field_focus[0] == index:
            self.field_focus = None
        w = self.pages[index]
        for child in w.findChildren(QWidget, options=Qt.FindDirectChildrenOnly):
            child.deleteLater()             # an on-page editor placed before the turn
        self.page_rects[index] = self.doc[index].rect
        if self.zoom > self._zoom_cap():
            self.zoom = self._zoom_cap()
            self.zoomChanged.emit(self.zoom)
            self._relayout()
        else:
            w.update_size()
            self.widget().adjustSize()
        self._apply_view_anchor(anchor)
        self.pageResized.emit(index)
        self.selectionChanged.emit()

    def _ask_pages_scope(self, title, question):
        """"this", "all" or None (canceled)."""
        box = QMessageBox(QMessageBox.Question, title, question, parent=self)
        this = box.addButton(tr("This page"), QMessageBox.AcceptRole)
        every = box.addButton(tr("All pages"), QMessageBox.AcceptRole)
        box.addButton(QMessageBox.Cancel)
        box.exec()
        return {this: "this", every: "all"}.get(box.clickedButton())

    # ---- print production (print_production.py) -----------------------------------------
    show_boxes = False             # trim, bleed and art boxes outlined (View > Show page boxes)

    def set_page_boxes(self, pages, choices):
        """choices: {"trimbox" / "bleedbox" / "artbox": margins in points in from the crop box
        as shown (left, top, right, bottom), or None to remove it}, on pages; one undo step.
        Raises ValueError (a sentence to show) before changing anything when a box wouldn't
        fit on one of the pages."""
        from . import page_space, print_production as pp
        plan = []
        for i in pages:
            page = self.doc[i]
            boxes = {}
            for which, margins in choices.items():
                boxes[which] = None if margins is None else pp.margins_box(page, margins)
            trim = boxes.get("trimbox", pp.page_box(page, "trimbox"))
            bleed = boxes.get("bleedbox", pp.page_box(page, "bleedbox"))
            media = page_space.media_as_crop(page) + (-0.01, -0.01, 0.01, 0.01)
            for which, r in boxes.items():
                if r is not None and (r.width < 1 or r.height < 1):
                    raise ValueError(tr("Page {n}: the {box} would have no size.").format(
                        n=i + 1, box=pp.box_label(which)))
                if r is not None and not media.contains(r):
                    raise ValueError(tr("Page {n}: the {box} would reach past the page's "
                                        "media box (its whole sheet): use smaller margins.")
                                     .format(n=i + 1, box=pp.box_label(which)))
            if trim is not None and bleed is not None and \
                    not (bleed + (-0.01, -0.01, 0.01, 0.01)).contains(trim):
                raise ValueError(tr("Page {n}: the bleed box has to hold the trim box (it "
                                    "reaches past it).").format(n=i + 1))
            plan.append((i, boxes))

        def do():
            for i, boxes in plan:
                page = self.doc[i]
                for which, r in boxes.items():
                    pp.set_box(page, which, r)
        self.modify(do, [i for i, _b in plan])
        self.statusMessage.emit(tr("Page boxes set on {n} page(s) (Ctrl+Z undoes it)").format(
            n=len(plan)))

    def fix_hairlines(self, pages, below, width):
        """Lines thinner than below (points) drawn at width, on pages (and in the drawing
        groups they place), as one undo step. How many were widened; None when the file
        doesn't allow changes (it says so)."""
        from . import print_production as pp
        if not self.allowed(pymupdf.PDF_PERM_MODIFY):
            self.modify(lambda: None, list(pages)[:1])      # (says why)
            return None
        with _busy():
            todo = [i for i in pages if pp.find_hairlines(self.doc[i], below)["count"]]
        if not todo:
            return 0
        done = {"n": 0}

        def do():
            for i in todo:
                done["n"] += pp.fix_hairlines(self.doc[i], below, width)
        with _busy():
            # (a drawing group other pages place changes there too: every page drawn again)
            self.modify(do)
        return done["n"]

    def page_boxes_shown(self, index):
        """[(box name, rect in unrotated page coordinates)] of the boxes this page has set,
        for View > Show page boxes (kept until the next change)."""
        from . import print_production as pp
        cache = self.__dict__.setdefault("_boxes_cache", {})
        key = (index, self.revision)
        if key not in cache:
            if len(cache) > 64:
                cache.clear()
            page = self.doc[index]
            cache[key] = [(w, r) for w in pp.BOXES
                          for r in [pp.page_box(page, w)] if r is not None]
        return cache[key]

    def crop_pages(self, index, rect, all_pages=False):
        """Crop page index (or every page) to rect, given in page index's unrotated page
        coordinates. Only the visible area changes (the crop box): Remove crop brings the
        rest back. On other pages the same box is used, measured from their own top left."""
        from . import page_space
        rect = pymupdf.Rect(rect).normalize()
        targets = range(self.doc.page_count) if all_pages else [index]

        def do():
            for i in targets:
                page = self.doc[i]
                cb = page.cropbox
                box = (rect + (cb.x0, cb.y0, cb.x0, cb.y0)) & page_space.media_as_crop(page)
                if box.width >= 2 and box.height >= 2:
                    before = annotations.page_origin(page)
                    page_space.set_crop(page, box)
                    page = self.doc[i]
                    annotations.sync_page(page)
                    annotations.rebase_page(page, annotations.page_origin(page) - before)
        self.modify(do, structural=True, changed=list(targets))
        self.statusMessage.emit(tr("Cropped (Ctrl+Z undoes it; Pages > Remove crop shows the "
                                   "whole page again)"))

    def add_page_space(self, pages, margins):
        """Pages > Add space around page: pages made bigger by margins (left, top, right,
        bottom, points, as shown), with everything on them staying where it is (page_space.py);
        one undo step. Raises ValueError (a sentence to show) before changing anything when a
        page can't take it."""
        from . import page_space
        for i in pages:
            why = page_space.check(self.doc[i], margins)
            if why:
                raise ValueError(why)

        def do():
            for i in pages:
                page_space.add_space(self.doc[i], margins)
        self.modify(do, structural=True, changed=list(pages))
        self.statusMessage.emit(tr("Space added (Ctrl+Z undoes it; Crop pages takes it off "
                                   "again)"))

    def resize_pages(self, pages, size, anchor):
        """Pages > Page size: pages given size (width, height, points, as shown), nothing on
        them scaled, the drawing kept at anchor (page_space.resize); one undo step. Raises
        ValueError (a sentence to show) before changing anything when a page can't take it."""
        from . import page_space
        for i in pages:
            why = page_space.check_size(self.doc[i], size)
            if why:
                raise ValueError(why)

        def do():
            for i in pages:
                page_space.resize(self.doc[i], size, anchor)
        self.modify(do, structural=True, changed=list(pages))
        self.statusMessage.emit(tr("Page size changed (Ctrl+Z undoes it)"))

    def remove_crop(self, index, all_pages=False):
        from . import page_space
        targets = range(self.doc.page_count) if all_pages else [index]
        if not any(page_space.cropped(self.doc[i]) for i in targets):
            self.statusMessage.emit(tr("Not cropped"))
            return

        def do():
            for i in targets:
                page = self.doc[i]
                if not page_space.cropped(page):
                    continue
                before = annotations.page_origin(page)
                page_space.set_crop(page, None)
                page = self.doc[i]
                annotations.sync_page(page)
                annotations.rebase_page(page, annotations.page_origin(page) - before)
        self.modify(do, structural=True, changed=list(targets))
        self.statusMessage.emit(tr("Crop removed"))

    def delete_page(self, index):
        if self.doc.page_count <= 1:
            QMessageBox.information(self, tr("Delete page"), tr("A PDF must keep at least one page."))
            return

        def do():
            toc = self.doc.get_toc(False)
            fields = self._drop_page_fields([index])
            self.doc.delete_page(index)
            self._retarget_bookmarks(toc, {index}, self.doc.page_count + 1)
            self._forget_removed_fields(fields)
        self.modify(do, structural=True, changed=[])

    def _drop_page_fields(self, indices):
        """Before pages are deleted: their form fields are taken out of the form (MuPDF
        deletes a page but leaves its fields in the form's list, where they kept their
        values in the file and were still worked out as calculated fields). The Form as it
        was before, for _forget_removed_fields."""
        fields = smart_forms.read_form(self.doc)
        if fields.fields:
            for i in indices:
                pg = self.doc[i]
                for w in list(pg.widgets()):
                    pg.delete_widget(w)
        return fields

    def move_page(self, index, delta):
        target = index + delta
        if not 0 <= target < self.doc.page_count:
            return
        # move_page(pno, to) inserts *before* `to`; -1 means append at the end.
        to = target if delta < 0 else (target + 1 if target + 1 < self.doc.page_count else -1)
        self.modify(lambda: self.doc.move_page(index, to), structural=True, changed=[])
        self.goto_page(target)

    def _parent_xref(self, xref):
        typ, val = self.doc.xref_get_key(xref, "Parent")
        return int(val.split()[0]) if typ == "xref" else None

    def _mend_form_fields(self, old_fields):
        """After pages were swapped for copies: drop the originals' fields from the form's
        field list (they no longer sit on any page) and give each copy its original name
        back (copying renames a field that already exists, e.g. "f0" to "f0 [27]").
        A field is either the widget itself or, since PyMuPDF 2.0 for every field and in
        any version for radio groups, a parent dictionary holding the name and the widgets
        as its /Kids: the name lives wherever it is, and a parent leaves the field list only
        when all its kids are gone."""
        cat = self.doc.pdf_catalog()
        typ, arr = self.doc.xref_get_key(cat, "AcroForm/Fields")
        if typ != "array":
            return
        gone = {x for lst in old_fields.values() for x, _n in lst}
        gone_parents = {p for lst in old_fields.values() for x, _n in lst
                        if (p := self._parent_xref(x)) is not None}
        refs = []
        for r in (int(r) for r in re.findall(r"(\d+) 0 R", arr)):
            if r in gone:
                continue
            if r in gone_parents:
                typ, kids = self.doc.xref_get_key(r, "Kids")
                kids = [int(k) for k in re.findall(r"(\d+) 0 R", kids)] if typ == "array" else []
                if all(k in gone for k in kids):
                    continue
            refs.append(r)
        self.doc.xref_set_key(cat, "AcroForm/Fields", "[" + " ".join(f"{r} 0 R" for r in refs) + "]")
        renamed = set()
        for i, lst in old_fields.items():
            names = [n for _x, n in lst]
            for w, name in zip(self.doc[i].widgets(), names):
                if not name or w.field_name == name:
                    continue
                parent = self._parent_xref(w.xref)
                target = w.xref if parent is None else parent
                if target in renamed:
                    continue                    # a group: its name was put back already
                if parent is not None and self.doc.xref_get_key(parent, "T")[0] == "null":
                    continue                    # the name is not on the parent: leave it
                self.doc.xref_set_key(target, "T", pymupdf.get_pdf_str(name))
                renamed.add(target)

    def flatten(self, pages=None, widgets=True, annots=True):
        """Burn annotations (and form fields unless widgets=False) into the page content
        (pages=None: all pages). Redaction marks not applied yet stay marks: burned in, they
        would look like a redaction with the text still under them. annots=False burns in
        the form fields only, and the markups stay markups. Undo works until the file is
        closed."""
        if not annots:
            if widgets:
                self.clear_selection()
                self.modify(lambda: self._flatten_fields(pages), structural=True)
            return
        def do():
            # a page PyMuPDF still holds in a reference cycle (an Annot and its Page) stays
            # loaded through the bake and keeps its old list of markups: free those first
            _collect_all()
            held = self._hold_redactions(range(self.doc.page_count) if pages is None
                                         else pages)
            try:
                burn()
                if pages is None:
                    smart_forms.forget_removed(self.doc, fields)
            finally:
                self._put_back_redactions(held)

        fields = smart_forms.read_form(self.doc) if widgets else smart_forms.Form()

        def burn():
            if pages is None:
                annotations.text_for_flatten(self.doc)
                self.doc.bake(annots=True, widgets=widgets)
                return
            # Swapping a page in drops bookmarks and links that point to it: remember them
            toc = self.doc.get_toc(simple=False)
            labels = self.doc.get_page_labels()
            scales = {i: self.doc.xref_get_key(self.doc[i].xref, "KZScale") for i in pages}
            outgoing = {i: self.doc[i].get_links() for i in pages}
            for lst in outgoing.values():
                for ln in lst:
                    ln["keys"] = self._link_keys(ln.get("xref"))
            links = {}
            for pg in self.doc:
                for ln in pg.get_links():
                    if ln.get("kind") == pymupdf.LINK_GOTO and ln.get("page") in pages:
                        links.setdefault(pg.number, []).append(ln)
            # the swapped-in page brings fresh copies of its form fields: remember the old
            # ones so they can leave the form's field list and the copies keep their names
            old_fields = {i: [(w.xref, w.field_name) for w in self.doc[i].widgets()]
                          for i in pages}
            for i in sorted(pages, reverse=True):
                # PyMuPDF flattens whole documents: flatten a one-page copy and swap it in
                tmp = pymupdf.open()
                tmp.insert_pdf(self.doc, from_page=i, to_page=i)
                annotations.text_for_flatten(tmp)
                tmp.bake(annots=True, widgets=widgets)
                self.doc.delete_page(i)
                self.doc.insert_pdf(tmp, start_at=i)
                tmp.close()
            self.doc.set_page_labels(labels)
            self._mend_form_fields(old_fields)
            # (the calculation order loses the fields burned in)
            smart_forms.forget_removed(self.doc, fields)
            for i, (typ, value) in scales.items():
                if typ == "string":
                    self.doc.xref_set_key(self.doc[i].xref, "KZScale", pymupdf.get_pdf_str(value))
            for i, lst in outgoing.items():
                pg = self.doc[i]
                for ln in pg.get_links():
                    pg.delete_link(ln)
                for ln in lst:
                    # get_links gives the rectangle as displayed; insert_link wants it
                    # unrotated (they differ on rotated pages)
                    keys = ln["keys"]
                    ln = {k: v for k, v in ln.items() if k not in ("xref", "id", "keys")}
                    ln["from"] = pymupdf.Rect(ln["from"]) * pg.derotation_matrix
                    before = {x for x, _k, *_ in pg.annot_xrefs()}
                    pg.insert_link(ln)
                    # what ties a KanzonasPDF link to its underline and words, and its look
                    for x, k, *_ in pg.annot_xrefs():
                        if x not in before and k == pymupdf.PDF_ANNOT_LINK:
                            for key, value in keys:
                                self.doc.xref_set_key(x, key, value)
            if toc:
                self.doc.set_toc(toc)
            for pno, lst in links.items():
                pg = self.doc[pno]
                have = [pymupdf.Rect(ln["from"]) for ln in pg.get_links()]
                for ln in lst:
                    if pymupdf.Rect(ln["from"]) not in have:
                        pg.insert_link({"kind": pymupdf.LINK_GOTO,
                                        "from": pymupdf.Rect(ln["from"]) * pg.derotation_matrix,
                                        "page": ln["page"], "to": ln.get("to", pymupdf.Point(0, 0))})
        self.clear_selection()
        self.modify(do, structural=True)

    def _flatten_fields(self, pages=None):
        """Burn the form fields of these pages (None: all) into the page content; markups,
        and the fields of the other pages, stay as they are. MuPDF's bake works on the
        whole document and drops the form (/AcroForm) along with the fields: the other
        pages' fields are kept out of its sight (off their page's /Annots for the moment),
        and the form is put back with the fields left."""
        doc = self.doc
        fields = smart_forms.read_form(doc)
        chosen = set(range(doc.page_count) if pages is None else pages)
        hidden = {}                 # page xref: its /Annots as it was
        burned = set()              # widget xrefs burned in
        for i in range(doc.page_count):
            page = doc[i]
            items = page.annot_xrefs()
            xref = page.xref
            del page
            ws = [x for x, k, *_ in items if k == pymupdf.PDF_ANNOT_WIDGET]
            if not ws:
                continue
            if i in chosen:
                burned.update(ws)
                continue
            hidden[xref] = doc.xref_get_key(xref, "Annots")
            keep = " ".join(f"{x} 0 R" for x, k, *_ in items if k != pymupdf.PDF_ANNOT_WIDGET)
            doc.xref_set_key(xref, "Annots", f"[{keep}]")
        if not burned:
            for xref, (typ, val) in hidden.items():
                doc.xref_set_key(xref, "Annots", val)
            return
        cat = doc.pdf_catalog()
        typ, form = doc.xref_get_key(cat, "AcroForm")
        _collect_all()
        try:
            doc.bake(annots=False, widgets=True)
        finally:
            for xref, (t, val) in hidden.items():
                doc.xref_set_key(xref, "Annots", val)
        if hidden and typ in ("dict", "xref"):
            doc.xref_set_key(cat, "AcroForm", form)
            self._drop_fields(burned)
        smart_forms.forget_removed(doc, fields)

    def _drop_fields(self, gone):
        """Take these widgets out of the form: out of /AcroForm /Fields, and out of their
        parent's /Kids (a parent with no kids left goes too, from its own parent's /Kids
        or from /Fields)."""
        doc = self.doc
        gone = set(gone)

        def refs(text):
            return [int(r) for r in re.findall(r"(\d+) 0 R", text)]

        parents = {p for x in gone if (p := self._parent_xref(x)) is not None}
        while parents:
            above = set()
            for p in parents:
                typ, kids = doc.xref_get_key(p, "Kids")
                if typ != "array":
                    continue
                left = [k for k in refs(kids) if k not in gone]
                doc.xref_set_key(p, "Kids", "[" + " ".join(f"{k} 0 R" for k in left) + "]")
                if not left:
                    gone.add(p)
                    if (q := self._parent_xref(p)) is not None:
                        above.add(q)
            parents = above
        cat = doc.pdf_catalog()
        typ, arr = doc.xref_get_key(cat, "AcroForm/Fields")
        if typ == "array":
            left = [r for r in refs(arr) if r not in gone]
            doc.xref_set_key(cat, "AcroForm/Fields",
                             "[" + " ".join(f"{r} 0 R" for r in left) + "]")

    LINK_KEYS = ("KZGroup", "KZLook", "KZUnder", "KZText", "KZOn", "BS", "C", "Border")

    def _link_keys(self, xref):
        """[(key, PDF source)] of a link's look and KanzonasPDF ties (see links.py)."""
        return [kv for kv in self._obj_keys(xref) if kv[0] in self.LINK_KEYS] if xref else []

    def _obj_keys(self, xref, skip=()):
        """[(key, PDF source)] of an object's dictionary, to copy onto another one."""
        out = []
        for key in self.doc.xref_get_keys(xref):
            if key in skip:
                continue
            typ, val = self.doc.xref_get_key(xref, key)
            if typ == "string":
                out.append((key, pymupdf.get_pdf_str(val)))
            elif typ not in ("null", ""):
                out.append((key, val))
        return out

    def _hold_redactions(self, pages):
        """Take the redaction marks off these pages for a moment, remembering each one's box
        and dictionary, and the groups they were in. {page index: ([(xref, rect, [(key, PDF
        source)])], {xref: its group's first markup})}."""
        held = {}
        for i in pages:
            page = self.doc[i]
            xrefs = [x for x, k, *_ in page.annot_xrefs() if k == pymupdf.PDF_ANNOT_REDACT]
            if not xrefs:
                continue
            rects = {}
            for x in xrefs:
                # (load_annot, not each_annot: that leaves the page in a reference cycle, kept
                # loaded through the bake, so its list of markups would go stale)
                a = page.load_annot(x)
                rects[x] = pymupdf.Rect(a.rect)
                del a
            keys, groups = self._take_off_marks(
                page, xrefs, read=lambda x: self._obj_keys(x, self.MARK_SKIP))
            held[i] = ([(x, rects[x], keys[x]) for x in xrefs], groups)
        return held

    def _put_back_redactions(self, held):
        """The marks _hold_redactions took, as they were, in their groups again (after
        Flatten current page: on the page's new copy)."""
        for i, (marks, left) in held.items():
            page = self.doc[i]
            new = {}
            for x, rect, keys in marks:
                a = page.add_redact_annot(rect)
                new[x] = a.xref
                for key, value in keys:
                    self.doc.xref_set_key(a.xref, key, value)
                del a
            self._back_in_groups(page, left, new)

    def _take_off_marks(self, page, xrefs, read):
        """Delete these redaction marks from page, and only them. A group (Arrange > Group)
        hangs from its first markup by /IRT, which PyMuPDF's delete takes for a reply and
        deletes along with it (a second mark of the group then fails, "Annot is not bound to
        a page": the nightly battery, seed 2026120604): a mark's group comes apart first.
        read(xref) is called for each mark once out of its group (so what it gives holds
        none of the group's keys). Returns {mark xref: read(xref)}, and {xref: its group's
        first markup} for each markup taken out of a group, for _back_in_groups."""
        doc = self.doc
        gone = set(xrefs)
        groups = {}
        for x, *_ in page.annot_xrefs():
            g = annotations.group_link(doc, x)
            if g is not None and (x in gone or g in gone):
                groups[x] = g
                annotations.set_group_link(doc, x, None)
        out = {x: read(x) for x in xrefs}
        from . import pdf_speed
        pdf_speed.delete_many(page, xrefs)
        return out, groups

    def _back_in_groups(self, page, groups, new):
        """Put the markups _take_off_marks took out of their groups back in ({xref: group's
        first markup}; new: {old mark xref: its xref now}). Whoever is no longer on the page
        (burned in by Flatten, applied) leaves the group."""
        on = {x for x, *_ in page.annot_xrefs()}
        for x, g in groups.items():
            x, g = new.get(x, x), new.get(g, g)
            if x in on and g in on and x != g:
                annotations.set_group_link(self.doc, x, g)

    MARK_SKIP = ("Type", "Subtype", "P", "Parent", "Popup", "IRT", "RT")

    def reorder_pages(self, order, show=None):
        """Put the pages in this order (old page indices) as one undo step, then show old
        page `show` where it landed. False when nothing changed (or the edit was refused)."""
        n = self.doc.page_count
        order = list(order)
        if order == list(range(n)) or sorted(order) != list(range(n)):
            return False

        def do():
            now = list(range(n))
            for k, src in enumerate(order):
                i = now.index(src)
                if i != k:
                    self.doc.move_page(i, k)        # (inserts before page k)
                    now.insert(k, now.pop(i))
        if not self.modify(do, structural=True, changed=[]):
            return False
        if show is not None:
            self.goto_page(order.index(show))
        return True

    def insert_pdf(self, path, at):
        self.insert_files([path], at)

    def insert_files(self, paths, at, owner=None):
        """Insert PDFs and pictures, in order, before page `at` (-1: at the end), as one undo
        step. Each picture becomes a page the size of the page it follows (the first page
        when inserted at the start), turned to suit the picture. owner: permissions passwords
        of PDFs that don't allow copying (combine.owner_passwords)."""
        from .combine import insert_files
        n = self.doc.page_count
        ref = self.page_rects[min(max(at - 1, 0), n - 1) if at != -1 else n - 1]
        made = []

        def do():
            made.extend(insert_files(self.doc, paths, n if at == -1 else at,
                                     (ref.width, ref.height), owner))
        self.modify(do, structural=True, changed=[])
        return made         # (the pages made from pictures)

    def replace_pages(self, src, pairs, scale=True):
        """Pages > Replace pages: the pages' drawings become those of src's pages (pairs:
        [(page index here, page index in src)]), keeping the pages, their markups, links,
        form fields and everything pointing at them (replace_pages.replace). src is only
        read. One undo step. Returns replace_pages.replace's report, None when refused."""
        from . import replace_pages
        pairs = [(int(i), int(j)) for i, j in pairs]
        if not pairs:
            return None
        report = {}

        def do():
            report.update(replace_pages.replace(self.doc, src, pairs, scale))
            from . import tag_upkeep
            if tag_upkeep.is_tagged(self.doc):
                # (the new drawing's own MCIDs are another file's: tagged anew here)
                for i in sorted({i for i, _j in pairs}):
                    tag_upkeep.unmark(self.doc[i])
        # (structural: the pages may change size, so the page list and layout are made again)
        if not self.modify(do, structural=True, changed=sorted({i for i, _j in pairs})):
            return None
        return report

    def insert_blank(self, at):
        """A blank page before page index at, the size of the page it follows (as shown;
        the first page's when it goes first)."""
        r = self.page_rects[max(0, min(at - 1, len(self.page_rects) - 1))]
        self.modify(lambda: self.doc.new_page(at, width=r.width, height=r.height),
                    structural=True, changed=[])

    def extract_pages(self, first, last, path):
        if not self.allowed(pymupdf.PDF_PERM_COPY):
            raise PermissionError(tr("Extracting pages is not allowed."))
        from . import measure
        out = pymupdf.open()
        out.insert_pdf(self.doc, from_page=first, to_page=last)
        measure.copy_scales(self.doc, out, [(i, i - first) for i in range(first, last + 1)])
        out.save(path, garbage=3, deflate=True)
        out.close()

    # ---- search -----------------------------------------------------------
    SEARCH_SLICE = 0.03         # seconds of searching per turn of the event loop

    def find(self, text, backwards=False):
        """Find text: go to the next (previous) match. A new search starts at the current
        page and runs in short slices, so the window stays responsive on long documents: it
        jumps to the first match as soon as it's found and keeps counting the rest. Returns
        the number of matches found so far, or -1 while still searching with none yet."""
        if not text:
            self.clear_search()
            return 0
        if text != self._search_text:
            self._start_search(text, backwards)
            self._search_step()                     # small documents finish right here
            if self._search_cur is None:
                return -1 if self._search_todo else 0
            return self._search_count()
        if not self.search_hits:
            return -1 if self._search_todo else 0
        self._show_hit(self._step_hit(self._search_cur, backwards))
        return self._search_count()

    def _start_search(self, text, backwards):
        from collections import deque
        self._search_text = text
        self.search_hits = {}
        self._search_groups = {}       # page index -> the matches among its hit rects
        self._search_list = []
        self._search_cur = None
        self._search_back = backwards
        n, cur = self.doc.page_count, self.current_page()
        pages = list(range(cur, n)) + list(range(0, cur)) if not backwards else \
            list(range(cur, -1, -1)) + list(range(n - 1, cur, -1))
        self._search_todo = deque(pages)
        self._search_gen = getattr(self, "_search_gen", 0) + 1
        for w in self.pages:
            w.update()

    def _search_step(self, gen=None):
        """Search pages for SEARCH_SLICE seconds, then let the window breathe."""
        if gen is not None and gen != self._search_gen:
            return                                  # a newer search (or an edit) took over
        text = self._search_text
        if text is None or not self._search_todo:
            return
        start = time.monotonic()
        first = True
        while self._search_todo:                    # at least one page per slice
            if not first and time.monotonic() - start >= self.SEARCH_SLICE:
                break
            first = False
            i = self._search_todo.popleft()
            if i >= self.doc.page_count:
                continue
            page = self.doc[i]
            hits, tp = find_text.search(page, text)
            if hits:
                self.search_hits[i] = hits
                self._search_groups[i] = self._match_groups(tp, hits)
                self.pages[i].update()
                if self._search_cur is None:        # first match in the search direction
                    self._show_hit((i, len(self._matches(i)) - 1 if self._search_back else 0))
        if self._search_todo:
            done = self.doc.page_count - len(self._search_todo)
            self.statusMessage.emit(self._search_status() + " " +
                                    tr("(searching, {done} of {total} pages)").format(
                                        done=done, total=self.doc.page_count))
            gen = self._search_gen
            QTimer.singleShot(0, lambda: self._search_step(gen))
        elif self._search_cur is None:
            self.statusMessage.emit(tr("No matches"))
        else:
            self.statusMessage.emit(self._search_status())
        self.searchChanged.emit(*self.search_position())

    @staticmethod
    def _match_groups(textpage, rects):
        """The matches among search_for's rects: [[rect indices], ...]. Find joins a word
        split by a hyphen at a line's end, and finds it in two rects: the one ending where
        a line's last word ends in a hyphen and the next one, on a later line, are one match."""
        groups = [[k] for k in range(len(rects))]
        if len(rects) < 2:
            return groups

        def touches(a, b):
            """b goes on from a along the same (level) line: one match whose letters change
            size there (MuPDF gives each size its own rect: a word half made larger with
            Edit text's Larger text counted as two matches). Matches apart have at least a
            letter between them."""
            h = min(a.height, b.height)
            return min(a.y1, b.y1) - max(a.y0, b.y0) >= 0.5 * h and \
                abs(b.x0 - a.x1) <= 0.1 * h
        joined = []
        for k, r in enumerate(rects):
            if joined and touches(rects[k - 1], r):
                joined[-1].append(k)
            else:
                joined.append([k])
        words = textpage.extractWORDS()
        ends = {}                       # where such words end, by line
        for n, w in enumerate(words):
            if w[4].endswith(("-", "\u00ad", "\u2010")) and \
                    (n + 1 == len(words) or words[n + 1][5:7] != w[5:7]):   # last on its line
                ends.setdefault(round(w[1]), []).append(w)
        if not ends:
            return joined

        def hyphen_end(r):
            return any(abs(r.x1 - w[2]) < 0.5 and abs(r.y0 - w[1]) < 0.5 and
                       abs(r.y1 - w[3]) < 0.5
                       for y in (round(r.y0) - 1, round(r.y0), round(r.y0) + 1)
                       for w in ends.get(y, ()))
        def one_line(g):
            first = rects[g[0]]
            return all(abs(rects[k].y0 - first.y0) <= 0.5 * first.height for k in g)
        out = []
        for group in joined:
            prev = rects[out[-1][-1]] if out else None
            r = rects[group[0]]
            # (a match already joined across a line's end takes no more)
            if prev is not None and one_line(out[-1]) and \
                    r.y0 > prev.y0 + 0.5 * prev.height and hyphen_end(prev):
                out[-1] += group
            else:
                out.append(list(group))
        return out

    def _matches(self, index):
        """[[rect indices of one match], ...] of page index's search hits."""
        rects = self.search_hits.get(index) or []
        groups = self._search_groups.get(index)
        if groups is None or sum(len(g) for g in groups) != len(rects):
            return [[k] for k in range(len(rects))]
        return groups

    def hit_rects(self, hit):
        """The rects of search match hit = (page index, match number)."""
        i, k = hit
        groups = self._matches(i)
        return [self.search_hits[i][n] for n in groups[k]] if 0 <= k < len(groups) else []

    def _search_count(self):
        return sum(len(self._matches(i)) for i in self.search_hits)

    def _step_hit(self, hit, backwards=False):
        """The match after (before) hit, in page order, wrapping around."""
        import bisect
        pages = sorted(self.search_hits)
        if hit is None or hit[0] not in self.search_hits:
            i = pages[-1] if backwards else pages[0]
            return (i, len(self._matches(i)) - 1 if backwards else 0)
        i, k = hit
        if not backwards and k + 1 < len(self._matches(i)):
            return (i, k + 1)
        if backwards and k > 0:
            return (i, k - 1)
        n = bisect.bisect_left(pages, i)
        i = pages[(n + (-1 if backwards else 1)) % len(pages)]
        return (i, len(self._matches(i)) - 1 if backwards else 0)

    def search_position(self):
        """(number of the match shown, 1-based, or 0; matches found so far; whether the
        search is still running) for the Find box's count."""
        if self._search_text is None:
            return 0, 0, False
        if self._search_cur is None:
            return 0, 0, bool(self._search_todo)
        i, k = self._search_cur
        n = sum(len(self._matches(p)) for p in self.search_hits if p < i) + k + 1
        return n, self._search_count(), bool(self._search_todo)

    def _search_status(self):
        n, total, searching = self.search_position()
        if not n:
            return tr("Searching...")
        return tr("Match {n} of {total}").format(n=n, total=total) + ("+" if searching else "")

    def _show_hit(self, hit):
        old = self._search_cur
        if old is None and self.pages and hit[0] != self.current_page():
            # (the first match of a search, on another page: Back comes back here; the next
            # matches don't each add a step)
            here = self.location()
            if here is not None:
                self.jumpFrom.emit(here)
        self._search_cur = hit
        i, k = hit
        self._show_index(i)
        w = self.pages[i]
        if self.fit_mode == "page":
            # whole-page view: bring the match's page in front, centered, not just the match
            self.show_whole_page(i)
        else:
            r = w.to_screen(self.hit_rects(hit)[0])
            top = w.y() + r.y()
            vbar = self.verticalScrollBar()
            if not (vbar.value() + 40 < top < vbar.value() + self.viewport().height() - 40):
                vbar.setValue(int(top - self.viewport().height() / 3))
            hbar = self.horizontalScrollBar()
            left = w.x() + r.x()
            if not (hbar.value() < left < hbar.value() + self.viewport().width() - 40):
                hbar.setValue(int(left - 40))
        for p in {i, old[0] if old else i}:
            if 0 <= p < len(self.pages):
                self.pages[p].update()
        self.statusMessage.emit(self._search_status())
        self.searchChanged.emit(*self.search_position())

    def current_hit(self):
        return self._search_cur

    def search_text(self):
        """The text being searched for, or None when there's no search."""
        return self._search_text

    def clear_search(self):
        self.search_hits = {}
        self._search_groups = {}       # page index -> the matches among its hit rects
        self._search_list = []
        self._search_text = None
        self._search_cur = None
        self._search_todo = None
        self._search_gen = getattr(self, "_search_gen", 0) + 1     # stops a running search
        self._search_pos = -1
        for w in self.pages:
            w.update()
        self.searchChanged.emit(0, 0, False)

    # ---- saving -----------------------------------------------------------
    def _ask_original_passwords(self):
        """The original permissions (owner) and open passwords, asked for when unknown.
        Raises PermissionError (and nothing is written) if they can't be given."""
        if not self._orig_enc.get("owner_pw"):
            pw, ok = QInputDialog.getText(self, tr("Permissions password required"),
                                          tr("Enter the owner password to preserve this file's "
                                             "protection:"),
                                          QLineEdit.Password)
            original = pymupdf.open(stream=self._orig_data, filetype="pdf")
            try:
                if not ok or not original.authenticate(pw) & 4:
                    raise PermissionError(tr("Saving changes requires the original owner password. "
                                                         "The file was not overwritten."))
            finally:
                original.close()
            self._orig_enc["owner_pw"] = pw
        if self._orig_enc.get("needs_pass") and not self._orig_enc.get("user_pw"):
            pw, ok = QInputDialog.getText(self, tr("Open password required"),
                                          tr("Enter the original open password, or explicitly "
                                             "choose new security settings:"),
                                          QLineEdit.Password)
            original = pymupdf.open(stream=self._orig_data, filetype="pdf")
            try:
                if not ok or not original.authenticate(pw) & 2:
                    raise PermissionError(tr("The original open password is required to preserve "
                                                         "encryption. The file was not overwritten."))
            finally:
                original.close()
            self._orig_enc["user_pw"] = pw

    def copy_protection(self):
        """For a copy of this document made from it (Compress): (its bytes, the password
        that opens them, the save options protecting the copy as Save protects the file).
        None as options: keep the bytes' own encryption."""
        sec = self.security
        if sec is not None:
            if not sec.get("open_pw") and not sec.get("owner_pw"):
                return self.doc.tobytes(), None, {}         # (security being removed)
            owner = sec.get("owner_pw") or sec.get("open_pw")
            return self.doc.tobytes(), None, {
                "encryption": pymupdf.PDF_ENCRYPT_AES_256, "owner_pw": owner,
                "user_pw": sec.get("open_pw") or "",
                "permissions": sec.get("perms", -1) if sec.get("owner_pw") else -1}
        if self._orig_enc is None:
            return self.doc.tobytes(), None, {}
        enc = self._orig_enc
        if (self.doc.metadata or {}).get("encryption"):
            return (self.doc.tobytes(encryption=pymupdf.PDF_ENCRYPT_KEEP),
                    enc.get("owner_pw") or enc.get("user_pw"), None)
        self._ask_original_passwords()          # (as save: never invented)
        owner = enc["owner_pw"]
        return self.doc.tobytes(), None, {
            "encryption": pymupdf.PDF_ENCRYPT_AES_256, "owner_pw": owner,
            "user_pw": enc.get("user_pw") or (owner if enc.get("needs_pass") else ""),
            "permissions": enc.get("perms", -1)}

    def save(self, path=None):
        if path is None and self.untitled:
            raise RuntimeError(tr("This PDF hasn't been saved yet: use Save As to choose where."))
        self.commit_pending()
        path = os.path.abspath(path or self.path)
        # a link to the file: write the file it points to (replacing the link would cut it)
        target = os.path.realpath(path) if os.path.islink(path) else path
        tmp = target + ".kanzonas-tmp"
        # with steps to redo in the journal, the save must not change the document: any
        # change (fonts cut down, drawings packed, the attachments list opened) would drop
        # them, even one taken back. It then works on a copy (one more write, only then)
        journal = self._journal if self._journal is not None and self._journal.alive and \
            self._journal.doc is self.doc else None
        # Fonts cut down (subset_fonts) go on a copy too: cut down in the document, between
        # edits, the change joined the journal's latest entry, which isn't the latest edit's
        # when that edit has none of its own (it changed nothing the journal keeps: nothing,
        # or only the document's info): undoing that edit left the fonts cut down, and the
        # one before took them back to whole (random battery, seed 41). The document keeps
        # its whole fonts; each save cuts them down in what it writes.
        keep_redo = journal is not None and (
            any(isinstance(s, _JStep) for s in self._redo) or self._fonts_added)
        real = self.doc
        if keep_redo:
            self.doc = self._open_snapshot(self._snapshot())
        else:
            # (PyMuPDF's own step before a save, which a document with a journal leaves here)
            undo_journal.embedded_clean(self.doc)
        subset = self._fonts_added
        try:
            if self._fonts_added:
                # Text edits may embed whole system fonts; keep only the glyphs actually used.
                try:
                    self.doc.subset_fonts()
                    # text added later must not get the cut-down fonts (text_edit._insert_font)
                    self.doc.font_salt = getattr(self.doc, "font_salt", 0) + 1
                except Exception:
                    pass  # (fonts MuPDF can't subset are kept whole)
                self._fonts_added = False
            sec = self.security
            try:
                self._write_file(tmp, sec)
                if os.path.exists(target):
                    try:
                        shutil.copymode(target, tmp)    # (the file keeps its permissions)
                    except OSError:
                        pass
                os.replace(tmp, target)
                self.disk_stamp = disk_stamp(path)
            except BaseException:
                # e.g. the file is locked by another program: don't leave the copy next to it
                try:
                    os.remove(tmp)
                except OSError:
                    pass  # (in use or already gone: the error raised below is what matters)
                raise
        finally:
            if keep_redo:
                copy, self.doc = self.doc, real
                copy.close()
                self._fonts_added = subset      # (the document still has the whole fonts)
        self.path = path
        self.untitled = False
        if self.dirty or sec is not None:
            self._orig_data = None          # the file on disk is our rewrite now
        self.dirty = False
        self._set_clean_mark()
        self.documentChanged.emit()

    def _write_file(self, tmp, sec):
        """Write the document to tmp the way save needs it (see save)."""
        from . import page_objects
        with page_objects.packed_for_saving(self.doc):  # (as tight as before 1.6.1)
            self._write_packed(tmp, sec)

    def _write_packed(self, tmp, sec):
        """_write_file's writing, the drawings packed."""
        if not self.dirty and sec is None and self._orig_data is not None:
            # nothing changed: write the original bytes, so digital signatures stay valid
            # and protection stays exactly as it was
            with open(tmp, "wb") as f:
                f.write(self._orig_data)
        elif sec is None and self._orig_enc is not None and \
                (self.doc.metadata or {}).get("encryption"):
            # edited a protected file: keep its own encryption, open and permissions passwords
            # and permissions exactly as they were (no password needed, nothing replaced)
            self.doc.save(tmp, garbage=1, deflate=True, encryption=pymupdf.PDF_ENCRYPT_KEEP)
        elif sec is None and self._orig_enc is not None:
            # the in-memory copy lost its encryption: protect it again with the original
            # passwords, which must then be known (never invented: that would lock the owner
            # out)
            self._ask_original_passwords()
            enc = self._orig_enc
            owner = enc["owner_pw"]
            user = enc.get("user_pw") or (owner if enc.get("needs_pass") else "")
            self.doc.save(tmp, garbage=1, deflate=True, encryption=pymupdf.PDF_ENCRYPT_AES_256,
                          owner_pw=owner, user_pw=user, permissions=enc.get("perms", -1))
        elif sec is None:
            self.doc.save(tmp, garbage=1, deflate=True)
        elif not sec.get("open_pw") and not sec.get("owner_pw"):
            self.doc.save(tmp, garbage=1, deflate=True, encryption=pymupdf.PDF_ENCRYPT_NONE)
        else:
            # AES-256. Without an open password anyone can open it; the permissions password
            # (the owner password) is what's needed to change the restrictions.
            owner = sec.get("owner_pw") or sec.get("open_pw")
            self.doc.save(tmp, garbage=1, deflate=True, encryption=pymupdf.PDF_ENCRYPT_AES_256,
                          owner_pw=owner, user_pw=sec.get("open_pw") or "",
                          permissions=sec.get("perms", -1) if sec.get("owner_pw") else -1)

    def close_doc(self):
        self._undo, self._redo = [], []         # free the history (and the shared budget)
        self._journal, self._journal_bytes = None, 0
        # (its page list's thumbnails too: a closed document still waiting to be freed
        # counted in the cap for all documents, and open ones' thumbnails were let go and
        # drawn again; the Mac build's test_speed_161_pages)
        getattr(self, "thumb_icons", {}).clear()
        self._rc.clear()                        # (and the pages' content renders)
        gc.unfreeze()                           # (its drawings may be set aside: _set_aside)
        self._inline = None
        self._search_gen += 1                   # a Find still running stops here
        self._search_todo = None
        self.doc.close()
