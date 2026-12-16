"""Undo and redo through MuPDF's own journal of changes, instead of a copy of the whole
document per edit.

MuPDF can record, for each operation, the objects it changed (their earlier versions), and
step back and forth through those records: about 2 ms and a few kilobytes per edit, and an
undo of a few milliseconds, where a copy of a big plan set took a second and a hundred
megabytes. The journal has gaps, filled here:

- MuPDF throws on any change made outside an operation. Every document with a journal
  keeps an "ambient" implicit operation open between edits (Journal); MuPDF folds what is
  changed in it into the latest edit, as it does with its own implicit operations, so a
  change made outside DocumentView.modify still works (and is undone with that edit).
- pdf_update_object and pdf_delete_object aren't recorded: an object replaced or deleted
  that way came back wrong after an undo and redo. They first make the journal keep the
  object as it is, and a deleted object is made an empty dictionary instead (the journal
  can't bring back a deleted one; nothing refers to it, so a Save leaves it out).
- Saving (and tobytes) marks the document as just saved, after which the journal's undo
  of anything changed before did nothing: the mark is put back as it was (also on a
  document whose journal hasn't started yet: see journaled_save). PyMuPDF's own
  step before a save that sets /PageMode for attachments is left out (it would have
  dropped the redo steps): DocumentView.save does it itself (embedded_clean), inside the
  edit it takes back when there are steps to redo.
- MuPDF keeps fonts and images it added in tables, to give back the same object when the
  same one is added again: after an undo that object is gone, and a text box added again
  showed no text. Those tables are emptied after each undo and redo (reset_resources).
- PyMuPDF checks for an open operation by asking for the undo state, which MuPDF refuses
  during an operation: get_new_xref, update_object, insert_pdf, show_pdf_page and
  insert_font always failed. That check is answered properly, and the two steps PyMuPDF
  does in its compiled helper (new_page, insert_pdf) are run the plain Python way.
- The document's trailer (where /Info is) isn't journaled: DocumentView keeps it per step
  (trailer(), set_trailer()).
- A big edit kept as one entry slowed down steeply (see SPLIT_EVERY): it is cut into
  several entries, undone together.

Where the journal can't serve (see DocumentView.modify and the steps it keeps): an edit
that replaces the document object keeps the one before for undo; a damaged file MuPDF
repairs while it's edited, or a save that renumbers the document's objects, ends the
journal (the steps kept in it are dropped); without the resource tables found
(usable() False: another MuPDF), each edit keeps a copy of the document, as up to 1.6.
"""

import ctypes
import weakref

import pymupdf

m = pymupdf.mupdf
_installed = []
_probe = []                 # [True/False]: the resource tables could be found and reset


def _pdf(doc):
    """The pdf_document of a PyMuPDF Document with a journal, or None."""
    try:
        pdf = pymupdf._as_pdf_document(doc, required=0)
    except Exception:
        return None
    if pdf is None or pdf.m_internal is None or not pdf.m_internal.journal:
        return None
    return pdf


# ---- MuPDF's tables of added fonts and images -----------------------------------------
class _Tail(ctypes.Structure):
    # the end of MuPDF's pdf_document (mupdf/pdf/document.h, 1.28): the resource tables
    # sit between fields the bindings can read, which is how they are found and checked
    _fields_ = [("num_type3_fonts", ctypes.c_int), ("max_type3_fonts", ctypes.c_int),
                ("type3_fonts", ctypes.c_void_p),
                ("fonts", ctypes.c_void_p), ("colorspaces", ctypes.c_void_p),
                ("images", ctypes.c_void_p),
                ("orphans_max", ctypes.c_int), ("orphans_count", ctypes.c_int),
                ("orphans", ctypes.c_void_p), ("xfa", ctypes.c_void_p),
                ("journal", ctypes.c_void_p), ("throw_on_repair", ctypes.c_int)]


_TAIL_AT = []
_SCAN = 1 << 18             # (the struct holds a 64 KB buffer before these fields)


def _address(swig):
    return int(swig.this) if hasattr(swig, "this") else int(swig)


def _ptr(swig):
    try:
        return _address(swig) if swig is not None else 0
    except Exception:
        return None


def _tail(pdf):
    raw = pdf.m_internal
    base = _address(raw)
    if not _TAIL_AT:
        journal = _address(raw.journal)
        step = ctypes.sizeof(ctypes.c_void_p)
        jo = _Tail.journal.offset
        # (the first place holding the journal's address is its field: everything read up
        # to it is inside the struct. Past it is memory the struct doesn't own, so the scan
        # stops there whether or not the fields around it check out)
        for off in range(jo, _SCAN, step):
            if ctypes.c_void_p.from_address(base + off).value == journal:
                break
        else:
            raise RuntimeError("MuPDF's document layout isn't the one expected")
        t = _Tail.from_address(base + off - jo)
        if (t.num_type3_fonts, t.max_type3_fonts, t.orphans_max, t.orphans_count,
                t.throw_on_repair) != (raw.num_type3_fonts, raw.max_type3_fonts,
                                       raw.orphans_max, raw.orphans_count,
                                       raw.throw_on_repair) or \
                (t.type3_fonts or 0) != (_ptr(raw.type3_fonts) or 0) or \
                (t.xfa or 0) != (_ptr(raw.xfa) or 0):
            raise RuntimeError("MuPDF's document layout isn't the one expected")
        _TAIL_AT.append(off - jo)
    t = _Tail.from_address(base + _TAIL_AT[0])
    if t.journal != _address(raw.journal):
        raise RuntimeError("MuPDF's document layout isn't the one expected")
    return t


class detached:
    """with detached(doc): changes made in it aren't kept in the journal. Only for a change
    taken back before the end, such as PyMuPDF's turning a rotated page upright to read its
    text or drawings: MuPDF drops every entry to redo at the first change, so reading a
    rotated page between an undo and a redo lost the steps to redo."""

    def __init__(self, doc):
        self.doc = doc
        self.tail = None

    def __enter__(self):
        pdf = _pdf(self.doc)
        if pdf is not None:
            try:
                t = _tail(pdf)
            except Exception:
                return self                 # (another MuPDF: kept in the journal, as before)
            self.pdf, self.tail, self.journal = pdf, t, t.journal
            t.journal = None
        return self

    def __exit__(self, *exc):
        if self.tail is not None:
            self.tail.journal = self.journal
            self.tail = None
        return False


# ---- MuPDF's list of layers --------------------------------------------------------------
# MuPDF reads the document's layers (/OCProperties) once and keeps them, with which are shown,
# apart from the document: layers added by an edit (Replace pages brings the new drawings'
# layers) showed even when off, and stayed listed after an undo. follow_layers reads them
# again when /OCProperties changed (only then: it also forgets layers shown or hidden in the
# Layers tab, which aren't kept in the document).
def _layers_state(doc):
    try:
        typ, val = doc.xref_get_key(doc.pdf_catalog(), "OCProperties")
        if typ == "xref":
            val = doc.xref_object(int(val.split()[0]), compressed=True)
        return val
    except Exception:
        return None


def reload_layers(doc):
    """MuPDF reads the document's layers again."""
    try:
        raw = pymupdf._as_pdf_document(doc).m_internal
        old = raw.ocg
        raw.ocg = old           # (fails here, before anything is freed, if it can't be set)
        if old is not None:
            m.ll_pdf_drop_ocg(raw)
            raw.ocg = None
        m.ll_pdf_read_ocg(raw)
    except Exception:
        pass  # (MuPDF's layer state can't be reset: the layers keep their state)
    doc._kz_layers = _layers_state(doc)


def follow_layers(doc):
    """Read the layers again when /OCProperties changed since the last call for doc."""
    now = _layers_state(doc)
    seen = getattr(doc, "_kz_layers", None)
    if seen is not None and seen != now:
        reload_layers(doc)
    doc._kz_layers = now


FIELDS_LIMIT = 100000       # form fields looked at after an undo, at most


def settle_fields(pdf):
    """Clear MuPDF's in-memory 'dirty' mark on the form's fields after an undo or redo.
    MuPDF marks a form field whose value it set as needing a new appearance, and draws one
    the next time its page is loaded. An undo brings objects back with the mark they had
    when the journal kept them, so loading the page after the undo drew the field again: a
    change, which MuPDF folds into the latest step, dropping every step to redo (issue #185,
    the nightly run's seed 2026120902). What an undo brings back is the document as it was,
    appearance included. The mark lives only in memory: clearing it changes nothing in the
    document. Only form fields get the mark, so the form's field tree is walked (/Fields and
    their /Kids), not every markup: 80 ms per undo on 1,000 pages of markups otherwise."""
    root = m.pdf_dict_get(m.pdf_trailer(pdf), m.pdf_new_name("Root"))
    form = m.pdf_dict_get(root, m.pdf_new_name("AcroForm"))
    kids_key = m.pdf_new_name("Kids")
    todo = [m.pdf_dict_get(form, m.pdf_new_name("Fields"))]
    seen, n = set(), 0
    while todo and n < FIELDS_LIMIT:
        arr = todo.pop()
        for k in range(m.pdf_array_len(arr)):
            f = m.pdf_array_get(arr, k)
            num = m.pdf_to_num(f)
            if num:
                if num in seen:
                    continue            # (a field listed twice, or a loop in the tree)
                seen.add(num)
            n += 1
            if m.pdf_obj_is_dirty(f):
                m.pdf_clean_obj(f)
            kids = m.pdf_dict_get(f, kids_key)
            if m.pdf_array_len(kids):
                todo.append(kids)


def reset_resources(doc_or_pdf):
    """Empty MuPDF's tables of the fonts, images and color spaces added to the document
    (they are made again as needed): after an undo, an entry may name an object that is
    gone."""
    pdf = doc_or_pdf if isinstance(doc_or_pdf, m.PdfDocument) else _pdf(doc_or_pdf)
    if pdf is None:
        return
    t = _tail(pdf)
    m.ll_pdf_drop_resource_tables(pdf.m_internal)
    t.fonts = None
    t.colorspaces = None
    t.images = None


def _probe_resources():
    """Check once, on a small document, that the tables are found and that emptying them
    works (an image added, its table seen, emptied, the image added again)."""
    if _probe:
        return _probe[0]
    ok = False
    try:
        d = pymupdf.open()
        d.new_page()
        d = pymupdf.open("pdf", d.tobytes())
        pdf = pymupdf._as_pdf_document(d)
        m.pdf_enable_journal(pdf)
        pm = pymupdf.Pixmap(pymupdf.csRGB, pymupdf.IRect(0, 0, 4, 4), False)
        png = pm.tobytes("png")
        m.pdf_begin_operation(pdf, "probe")
        d[0].insert_image((0, 0, 10, 10), stream=png)
        m.pdf_end_operation(pdf)
        had = _tail(pdf).images
        m.pdf_undo(pdf)
        d.InsertedImages = {}
        reset_resources(pdf)
        emptied = not _tail(pdf).images
        m.pdf_begin_operation(pdf, "probe 2")
        d[0].insert_image((0, 0, 10, 10), stream=png)
        m.pdf_end_operation(pdf)
        x = d[0].get_images()[0][0]
        ok = bool(had) and emptied and len(d.xref_stream_raw(x) or b"") > 0
        d.close()
    except Exception:
        ok = False
    _probe.append(ok)
    return ok


# ---- PyMuPDF steps made to work with a journal --------------------------------------------
def _have_operation(pdf):
    """PyMuPDF's JM_have_operation, answered properly: MuPDF refuses to give the undo state
    during an operation, and that is the sign of one."""
    if not pdf.m_internal.journal:
        return 1
    try:
        m.pdf_undoredo_state(pdf)
    except Exception:
        return 1
    return 0


def _touch(pdf, num):
    """Make the journal keep object num as it is now."""
    if num <= 0 or num >= m.pdf_xref_len(pdf):
        return
    try:
        obj = m.pdf_load_object(pdf, num)
    except Exception:
        return                          # (not there: nothing to keep)
    if m.pdf_is_dict(obj):
        key = m.pdf_new_name("KZJournal")
        m.pdf_dict_put(obj, key, m.pdf_new_int(1))
        m.pdf_dict_del(obj, key)
    elif m.pdf_is_array(obj):
        m.pdf_array_push(obj, m.pdf_new_int(0))
        m.pdf_array_delete(obj, m.pdf_array_len(obj) - 1)


# An edit kept as one entry slows down steeply as it grows: each MuPDF step that opens an
# operation of its own (adding a markup, setting its color...) merges into the edit's entry
# by comparing every object recorded so far with every other (1,000 markups added in one
# edit: 15 s instead of 0.6). So an edit in progress (Journal.begin) is cut into entries
# of SPLIT_EVERY such steps; one undo step undoes them all.
SPLIT_EVERY = 25
_ACTIVE = {}                # pdf_document address -> Journal with an edit in progress
_JOURNALS = weakref.WeakValueDictionary()   # pdf_document address -> its Journal


def _tick(pdf):
    """One more step of the edit in progress on pdf (a pdf_document)."""
    if not _ACTIVE or pdf is None or pdf.m_internal is None:
        return
    j = _ACTIVE.get(_address(pdf.m_internal))
    if j is not None:
        j._calls += 1
        if j._calls >= SPLIT_EVERY:
            j._split()


def split(doc):
    """Start a new entry of the edit in progress on doc, if there is one (for a step that does
    much at once inside MuPDF, where _tick can't count: xfdf._redraw)."""
    pdf = _pdf(doc)
    if not _ACTIVE or pdf is None:
        return
    j = _ACTIVE.get(_address(pdf.m_internal))
    if j is not None:
        j._split()


def _annot_pdf(annot):
    try:
        return pymupdf._pdf_annot_page(annot).doc()
    except Exception:
        return None


def install():
    """Patch PyMuPDF (once) as the module's docstring says."""
    if _installed:
        return
    _installed.append(True)
    pymupdf.JM_have_operation = _have_operation
    update, delete = m.pdf_update_object, m.pdf_delete_object

    def update_object(pdf, num, obj):
        if pdf.m_internal is None or not pdf.m_internal.journal:
            return update(pdf, num, obj)
        _touch(pdf, num)
        update(pdf, num, obj)
        _tick(pdf)

    def delete_object(pdf, num):
        if pdf.m_internal is None or not pdf.m_internal.journal:
            return delete(pdf, num)
        _touch(pdf, num)
        update(pdf, num, m.pdf_new_dict(pdf, 0))
        _tick(pdf)
    m.pdf_update_object = update_object
    m.pdf_delete_object = delete_object

    # (the steps an edit of many markups repeats: see SPLIT_EVERY)
    # (pdf_speed replaces JM_add_annot_id, and its test checks that: hooked after it instead)
    postprocess = pymupdf.annot_postprocess

    def annot_added(page, annot):
        postprocess(page, annot)
        if _ACTIVE:
            _tick(_pdf(page.parent))
    pymupdf.annot_postprocess = annot_added
    annot_update = pymupdf.Annot.update

    def update_annot(self, *a, **k):
        out = annot_update(self, *a, **k)
        if _ACTIVE:
            _tick(_annot_pdf(self.this))
        return out
    update_annot.__doc__ = annot_update.__doc__
    pymupdf.Annot.update = update_annot

    save = pymupdf.Document.save

    def journaled_save(self, *a, **k):
        pdf = _pdf(self)
        if pdf is None:
            # (no journal yet: a document an edit put in place of the open one, whose journal
            # starts at its next edit. Its changes since it was made, a legend drawn again
            # among them, stay marked unsaved all the same: marked saved, a stream made here
            # was in an older part of MuPDF's table of objects once the journal started, and
            # MuPDF's undo of the first change to it gave it back empty. Random battery,
            # seed 2026121003: a legend lost its drawing at the undo of Replace pages)
            incremental = k.get("incremental") or (len(a) > 6 and a[6])
            try:
                raw = pymupdf._as_pdf_document(self, required=0).m_internal
            except Exception:
                raw = None
            sections = raw.num_incremental_sections if raw is not None else None
            try:
                return save(self, *a, **k)
            finally:
                if raw is not None and not incremental:
                    raw.num_incremental_sections = sections
        raw = pdf.m_internal
        sections = raw.num_incremental_sections
        clean = pymupdf.JM_embedded_clean
        pymupdf.JM_embedded_clean = lambda pdf: None    # (see embedded_clean)
        incremental = k.get("incremental") or (len(a) > 6 and a[6])
        garbage = k.get("garbage", a[1] if len(a) > 1 else 0) or 0
        try:
            return save(self, *a, **k)
        finally:
            pymupdf.JM_embedded_clean = clean
            if not incremental:
                raw.num_incremental_sections = sections
            if garbage >= 2:
                # objects were renumbered in the document itself: the journal no longer
                # matches it
                self._kz_journal_broken = True
    pymupdf.Document.save = journaled_save

    # an object an undo took back that the edit had made: MuPDF leaves its number with no
    # entry at all (not a free one), and reading it threw, so a walk through every object
    # (PyMuPDF's scrub: Sanitize, Apply redactions) failed after any undo. It reads as an
    # object deleted would
    for name, gone in (("xref_object", "null"), ("xref_get_key", ("null", "null")),
                       ("xref_get_keys", [])):
        setattr(pymupdf.Document, name, _as_deleted(getattr(pymupdf.Document, name), gone))

    def plain(fn):
        def call(self, *a, **k):
            if _pdf(self) is None or not pymupdf.g_use_extra:
                return fn(self, *a, **k)
            pymupdf.g_use_extra = False
            try:
                return fn(self, *a, **k)
            finally:
                pymupdf.g_use_extra = True
        call.__name__ = fn.__name__
        call.__doc__ = fn.__doc__
        return call
    for name in ("_newPage", "insert_pdf"):
        setattr(pymupdf.Document, name, plain(getattr(pymupdf.Document, name)))

    # Pages copied out of a document (Copy pages, Duplicate pages, Extract pages, the
    # Capture tool) changed it: PyMuPDF takes /P and /Popup out of the markups it copies,
    # and /P out of the form fields, in the document copied from. The open document then
    # lost its notes' links to their pop-ups, folded into the latest edit (an undo of the
    # next edit didn't give the document as it was before it: found by
    # tests/battery_random.py), and MuPDF dropped every entry to redo (Redo did nothing).
    # The markups of the pages copied are kept as they were and put back after, out of the
    # journal (see detached): the document copied from is left exactly as it was
    insert = pymupdf.Document.insert_pdf

    #
    # The copies, for their part, come without /P (the page a markup is on), and two copies
    # of one markup were then the same object to a write that merges equal objects (Copy
    # pages and Extract pages write so, and Apply redactions cleans the file so): one markup
    # on two pages, moved or deleted on both at once. Each copy gets its new page as /P
    def insert_pdf(self, docsrc, *a, **k):
        try:
            src = pymupdf._as_pdf_document(docsrc, required=0)
        except Exception:
            src = None
        if src is None or src.m_internal is None or \
                not (k.get("annots", 1) or k.get("widgets", 1)):
            return insert(self, docsrc, *a, **k)
        j = _JOURNALS.get(_ptr(src.m_internal) or 0)
        kept = _keep_annots(src, docsrc, k.get("from_page", -1), k.get("to_page", -1))
        before = self.page_count
        with detached(docsrc) if j is not None and not j.busy else _nothing():
            try:
                out = insert(self, docsrc, *a, **k)
            finally:
                _put_back(kept)
        at = k.get("start_at", -1)
        at = before if at is None or at < 0 or at > before else at
        own_pages(self, range(at, at + self.page_count - before))
        return out
    insert_pdf.__doc__ = insert.__doc__
    pymupdf.Document.insert_pdf = insert_pdf

    # PyMuPDF reads a rotated page's text and drawings with the page turned upright for a
    # moment (its /Rotate set to 0 and back): see detached
    def upright(fn):
        def call(self, *a, **k):
            if not _JOURNALS or not self.rotation:
                return fn(self, *a, **k)
            with detached(self.parent):
                return fn(self, *a, **k)
        call.__name__ = fn.__name__
        call.__doc__ = fn.__doc__
        return call
    for name in ("get_textpage", "get_texttrace", "get_bboxlog", "get_cdrawings"):
        setattr(pymupdf.Page, name, upright(getattr(pymupdf.Page, name)))


class _nothing:
    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return False


def _keep_annots(pdf, doc, first, last):
    """[(markup dictionary, a copy of it)] of the pages from first to last (PyMuPDF's
    insert_pdf range: -1 for the first or the last page; either way round)."""
    n = doc.page_count
    first = 0 if first is None or first < 0 or first >= n else first
    last = n - 1 if last is None or last < 0 or last >= n else last
    kept = []
    for pno in range(min(first, last), max(first, last) + 1):
        annots = m.pdf_dict_get(m.pdf_lookup_page_obj(pdf, pno), m.pdf_new_name("Annots"))
        for i in range(m.pdf_array_len(annots)):
            o = m.pdf_array_get(annots, i)
            if m.pdf_is_dict(o):
                kept.append((o, m.pdf_copy_dict(o)))
    return kept


def own_pages(doc, pages):
    """Give each markup and form field of these pages (indices) that has no /P its page as
    /P (see install: insert_pdf)."""
    pdf = pymupdf._as_pdf_document(doc, required=0)
    if pdf is None or pdf.m_internal is None:
        return
    P, ANNOTS = m.pdf_new_name("P"), m.pdf_new_name("Annots")
    for pno in pages:
        page = m.pdf_lookup_page_obj(pdf, pno)
        annots = m.pdf_dict_get(page, ANNOTS)
        ref = None
        for i in range(m.pdf_array_len(annots)):
            o = m.pdf_array_get(annots, i)
            if m.pdf_is_dict(o) and not m.pdf_dict_get(o, P).m_internal:
                if ref is None:
                    ref = m.pdf_new_indirect(pdf, m.pdf_to_num(page), 0)
                m.pdf_dict_put(o, P, ref)


def _put_back(kept):
    """Give each dictionary of _keep_annots its keys back, in their order."""
    for o, was in kept:
        n = m.pdf_dict_len(was)
        if m.pdf_dict_len(o) == n and all(
                m.pdf_objcmp(m.pdf_dict_get_key(o, i), m.pdf_dict_get_key(was, i)) == 0 and
                m.pdf_objcmp(m.pdf_dict_get_val(o, i), m.pdf_dict_get_val(was, i)) == 0
                for i in range(n)):
            continue
        for i in range(m.pdf_dict_len(o) - 1, -1, -1):
            m.pdf_dict_del(o, m.pdf_dict_get_key(o, i))
        for i in range(n):
            m.pdf_dict_put(o, m.pdf_dict_get_key(was, i), m.pdf_dict_get_val(was, i))


def _as_deleted(fn, gone):
    """fn (a Document method taking an object number first), giving gone instead of an
    error for an object an undo took back (see install)."""
    def call(self, xref, *a, **k):
        try:
            return fn(self, xref, *a, **k)
        except Exception:
            pdf = _pdf(self)
            if pdf is None or not 0 < xref < m.pdf_xref_len(pdf) or \
                    m.pdf_object_exists(pdf, xref):
                raise
            return list(gone) if isinstance(gone, list) else gone
    call.__name__ = fn.__name__
    call.__doc__ = fn.__doc__
    return call


def embedded_clean(doc):
    """PyMuPDF's step before a save that the patched save leaves out for a document with a
    journal (an attached file makes the reader open its list of attachments): the caller
    does it where it can't drop the steps to redo."""
    pdf = _pdf(doc)
    if pdf is not None and _installed:
        _CLEAN[0](pdf)


_CLEAN = [pymupdf.JM_embedded_clean]


def state(doc):
    """What tells a document's objects apart from what they were when it was last asked,
    as far as the journal goes: (journal, epoch, turns) changes after every undo, redo,
    edit taken back or journal forgotten; None without a journal."""
    try:
        pdf = pymupdf._as_pdf_document(doc, required=0)
        j = _JOURNALS.get(_address(pdf.m_internal)) if pdf.m_internal is not None else None
    except Exception:
        return None
    return (id(j), j.epoch, j.turns) if j is not None else None


def usable():
    """True when undo can go through the journal in this PyMuPDF / MuPDF."""
    install()
    return _probe_resources()


# ---- one document's journal -------------------------------------------------------------
def _load_all(pdf):
    """Read every object of a document not repaired yet, before its first edit. MuPDF
    repairs a damaged file (a wrong offset in its table of objects) only when it first reads
    the broken object, and that repair rebuilds the table from the file: every change made
    so far is lost, also from the next save. A copy per edit (up to 1.6) read every object
    at the first edit, so the repair came before any change; so it does here (14,000
    objects: 0.06 s, once per document)."""
    if pdf.m_internal.repair_attempted:
        return                          # (MuPDF repairs a document only once)
    for num in range(1, m.pdf_xref_len(pdf)):
        try:
            m.pdf_load_object(pdf, num)
        except Exception:
            pass                        # (a free or broken entry)
        if pdf.m_internal.repair_attempted:
            return


class Journal:
    """MuPDF's journal of one document. Between edits an implicit operation stays open (see
    the module's docstring); an edit is begin() ... end() (or abandon()), each a journal
    entry with a name of its own, so an undo can check that the entries it is about to undo
    are the ones it recorded."""

    def __init__(self, doc):
        install()
        self.doc = doc
        self.pdf = pymupdf._as_pdf_document(doc)
        self.raw = self.pdf.m_internal
        _load_all(self.pdf)
        m.pdf_enable_journal(self.pdf)
        self.repaired = self.raw.repair_attempted
        self.epoch = 0              # one more each time the entries are all forgotten
        self.turns = 0              # one more after each undo, redo or edit taken back
        self.bytes = 0              # what measure() found
        self._n = 0
        self._parts = None          # the entries of the edit in progress
        self._ambient = False
        self._open()
        _JOURNALS[_address(self.raw)] = self

    # (the implicit operation between edits)
    def _open(self):
        if not self._ambient:
            m.pdf_begin_implicit_operation(self.pdf)
            self._ambient = True

    def _close(self):
        if self._ambient:
            self._ambient = False
            m.pdf_end_operation(self.pdf)

    @property
    def alive(self):
        """False once the journal can't be trusted: the document was closed, repaired
        (MuPDF rebuilt its table of objects) or saved with objects renumbered."""
        doc = self.doc
        return not getattr(doc, "is_closed", True) and doc.this is not None and \
            not getattr(doc, "_kz_journal_broken", False) and \
            self.raw.repair_attempted == self.repaired and bool(self.raw.journal)

    @property
    def busy(self):
        """An edit is in progress (between begin and end or abandon)."""
        return self._parts is not None

    def begin(self):
        """Start an edit (kept in one or more entries: see SPLIT_EVERY)."""
        self._close()
        self._parts = []
        self._next_part()
        _ACTIVE[_address(self.raw)] = self

    def _next_part(self):
        self._n += 1
        self._name = "kz %d %d" % (id(self), self._n)
        self._calls = 0
        m.pdf_begin_operation(self.pdf, self._name)

    def _end_part(self):
        m.pdf_end_operation(self.pdf)
        pos, _steps = m.pdf_undoredo_state(self.pdf)
        if pos > 0 and m.pdf_undoredo_step(self.pdf, pos - 1) == self._name:
            self._parts.append(self._name)      # (nothing changed: no entry)

    def _split(self):
        self._end_part()
        self._next_part()

    def end(self):
        """End the edit: the names of its entries, oldest first ([]: nothing changed)."""
        _ACTIVE.pop(_address(self.raw), None)
        try:
            self._end_part()
        finally:
            parts, self._parts = self._parts, None
            self._open()
        return parts

    def abandon(self):
        """Take back the edit in progress (it failed)."""
        _ACTIVE.pop(_address(self.raw), None)
        try:
            m.pdf_abandon_operation(self.pdf)
            for name in reversed(self._parts or []):
                pos, _steps = m.pdf_undoredo_state(self.pdf)
                if pos > 0 and m.pdf_undoredo_step(self.pdf, pos - 1) == name:
                    m.pdf_undo(self.pdf)        # (left as steps to redo that none uses)
            # (unlike an undo, MuPDF's abandon leaves its caches of the objects as they were)
            m.pdf_empty_store(self.pdf)
            self._refresh()
        finally:
            self._parts = None
            self._open()

    def _names(self, lo, hi):
        return [m.pdf_undoredo_step(self.pdf, i) for i in range(lo, hi)]

    def undo(self, names):
        """Undo the entries names (oldest first) when they are the latest ones in force:
        True if done."""
        return self._step(names, -1)

    def redo(self, names):
        return self._step(names, 1)

    def _step(self, names, way):
        if not names:
            return True
        if not self.alive:
            return False
        self._close()
        try:
            pos, steps = m.pdf_undoredo_state(self.pdf)
            k = len(names)
            if way < 0:
                if pos < k or self._names(pos - k, pos) != list(names):
                    return False
                for _ in names:
                    m.pdf_undo(self.pdf)
            else:
                if pos + k > steps or self._names(pos, pos + k) != list(names):
                    return False
                for _ in names:
                    m.pdf_redo(self.pdf)
            self._refresh()
            return True
        finally:
            self._open()

    def _refresh(self):
        """What PyMuPDF and MuPDF keep about the document that the undo made old."""
        self.turns += 1             # (what was read of it is old too: tag_upkeep's cache)
        doc = self.doc
        try:
            m.ll_pdf_drop_page_tree_internal(self.raw)
        except Exception:
            pass  # (MuPDF can't refresh this now: what it has loaded stays as it is)
        try:
            settle_fields(self.pdf)
        except Exception:
            pass  # (a page MuPDF can't read: its fields may be drawn again when it loads)
        try:
            m.pdf_sync_open_pages(self.pdf)
        except Exception:
            pass  # (MuPDF can't refresh this now: what it has loaded stays as it is)
        reset_resources(self.pdf)
        doc.InsertedImages = {}
        doc.FontInfos = []
        doc.Graftmaps = {}
        if self._info_missing():
            # (the trailer isn't journaled: it still names the /Info of the step just undone,
            # which the undo took away, until DocumentView gives the trailer its keys back;
            # set_trailer reads the metadata then. Read now, MuPDF reports the missing object
            # and PyMuPDF keeps empty metadata: a title set in a PDF without one, undone and
            # redone, read as empty. Issue #162's nightly run, seed 2026120504.)
            return
        self._read_doc()

    def _read_doc(self):
        try:
            self.doc.init_doc()     # (its outline and metadata, read once by PyMuPDF)
        except Exception:
            pass  # (an outline or metadata MuPDF can't read: PyMuPDF keeps what it had)

    def _info_missing(self):
        """True when the trailer's /Info names an object the document doesn't have."""
        try:
            info = m.pdf_dict_get(m.pdf_trailer(self.pdf), m.pdf_new_name("Info"))
            return bool(m.pdf_is_indirect(info)) and \
                not m.pdf_object_exists(self.pdf, m.pdf_to_num(info))
        except Exception:
            return False            # (read as before: init_doc copes or keeps what it had)

    def measure(self):
        """Bytes the journal holds (its entries as MuPDF writes them out)."""
        self._close()
        try:
            buf = m.fz_new_buffer(1 << 16)
            out = m.FzOutput(buf)
            m.pdf_write_journal(self.pdf, out)
            out.fz_close_output()
            self.bytes = buf.m_internal.len
        except Exception:
            self.bytes = 0
        finally:
            self._open()
        return self.bytes

    def entries(self):
        """How many entries the journal holds (in force or undone)."""
        self._close()
        try:
            return m.pdf_undoredo_state(self.pdf)[1]
        finally:
            self._open()

    def ahead(self):
        """The names of the entries that can be redone, next first."""
        self._close()
        try:
            pos, steps = m.pdf_undoredo_state(self.pdf)
            return self._names(pos, steps)
        finally:
            self._open()

    def discard(self):
        """Forget every entry (the steps that used them can't be undone any more)."""
        self._close()
        try:
            m.ll_pdf_discard_journal(self.raw.journal)
        finally:
            self.epoch += 1
            self.bytes = 0
            self._open()

    def restart(self):
        """Start afresh on the same document after the journal stopped matching it (a
        repair, a save that renumbered its objects)."""
        self.discard()
        self.repaired = self.raw.repair_attempted
        self.doc._kz_journal_broken = False

    def trailer(self):
        """The trailer's keys (/ID left out: every save makes it anew)."""
        doc = self.doc
        return {k: doc.xref_get_key(-1, k)[1] for k in doc.xref_get_keys(-1) if k != "ID"}

    @staticmethod
    def trailer_change(before, after):
        """(old, new): the keys an edit changed, with their values before and after (None:
        not there)."""
        keys = [k for k in set(before) | set(after) if before.get(k) != after.get(k)]
        return {k: before.get(k) for k in keys}, {k: after.get(k) for k in keys}

    def set_trailer(self, keys, whole=False):
        """Give the trailer's keys these values (None: remove it); whole: and remove the
        keys not given."""
        doc = self.doc
        now = self.trailer()
        changed = False
        for k in set(keys) | (set(now) if whole else set()):
            if now.get(k) != keys.get(k):
                doc.xref_set_key(-1, k, keys.get(k) or "null")
                changed = True
        if changed:
            self._read_doc()        # (its /Info, and so its metadata, may be another now)
