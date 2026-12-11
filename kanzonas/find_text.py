"""Finding text on a page, as Find and Search & redact do: every match's rects, a word split by
a hyphen at a line's end found too (in two rects: its start with the hyphen, its end on the next
line).

MuPDF joins such words itself when its text is read with TEXT_DEHYPHENATE, but in MuPDF 1.28 the
places it then gives are wrong after the first line on the page that ends in a hyphen: the
matches are counted right, each one's rects belong to letters further on (a user's manual
made by ST4, 11 Dec 2026: "current" highlighted on "ters fo", a split word on its hyphen alone),
and Search & redact marked other words than the ones found. So the page is searched without
it (its places are right), and the words split at a line's end are found here, on the lines
that end in a hyphen only.
"""

import re

import pymupdf

HYPHENS = ("-", "\u00ad", "\u2010")
FLAGS = pymupdf.TEXT_PRESERVE_WHITESPACE | pymupdf.TEXT_PRESERVE_LIGATURES
_LINE_END = re.compile("[%s][ \t]*\n" % "".join(HYPHENS))


def search(page, text, flags=FLAGS | pymupdf.TEXT_MEDIABOX_CLIP, clip=None):
    """(rects, textpage): the rects of text on page, in reading order, a word split at a line's
    end as two rects one after the other; the textpage they were found in (flags, clip: as for
    Page.get_textpage; TEXT_DEHYPHENATE is left out, see the module's docstring)."""
    flags &= ~pymupdf.TEXT_DEHYPHENATE
    tp = page.get_textpage(clip=clip, flags=flags) if clip is not None else \
        page.get_textpage(flags=flags)
    rects = page.search_for(text, textpage=tp)
    want = " ".join(text.split()).casefold()
    if want and _LINE_END.search(tp.extractText()):
        lines = _lines(tp)
        split = _split_matches(lines, want)
        if split:
            rects = _merged(lines, rects, split)
    return rects, tp


def clear_of_other_lines(tp, rects):
    """rects (of text on tp's page: found, or selected) each cut back at its top and bottom
    to where the letters of the lines above and below it start, for redaction marks. A
    letter's box spans its font's full height, so in tightly set text a word's box reaches
    into the next lines, and MuPDF's Apply redactions removes every letter whose box touches
    a mark (and the mark's fill covered them): applied, Search & redact took letters off
    the line above. Cut back, the mark still touches all of its own letters (MuPDF shrinks
    each letter's box by a tenth before looking); where lines overlap so much that little
    would be left, the mark is a band through the middle of its line."""
    if not rects:
        return rects
    lines = _lines(tp)
    out = []
    for rect in rects:
        rect = pymupdf.Rect(rect)
        top, bottom = rect.y0, rect.y1
        for _b, box, chars in lines:
            middle = (box.y0 + box.y1) / 2
            if rect.y0 <= middle <= rect.y1 or not box.intersects(rect):
                continue                    # (its own line, or apart from it)
            for c, r in chars:
                if c.isspace() or r.x1 <= rect.x0 or r.x0 >= rect.x1:
                    continue
                if middle < rect.y0:
                    top = max(top, r.y1)
                else:
                    bottom = min(bottom, r.y0)
        if bottom - top < 0.4 * rect.height:
            mid, half = (rect.y0 + rect.y1) / 2, 0.15 * rect.height
            top, bottom = mid - half, mid + half
        out.append(pymupdf.Rect(rect.x0, top, rect.x1, bottom))
    return out


def _lines(tp):
    """[(block number, line's bbox, [(char, its bbox), ...]), ...]: the textpage's lines in
    reading order."""
    out = []
    for n, b in enumerate(tp.extractRAWDICT()["blocks"]):
        for ln in b.get("lines", ()):
            chars = [(c["c"], pymupdf.Rect(c["bbox"])) for sp in ln["spans"] for c in sp["chars"]]
            out.append((n, pymupdf.Rect(ln["bbox"]), chars))
    return out


def _split_matches(lines, want):
    """[(line number, rect on that line, rect on the next)] of want (casefolded) split by a
    hyphen at a line's end: the line's last letters with the hyphen and the next line's first
    ones, both lines in one block."""
    out = []
    for k in range(len(lines) - 1):
        block, box, chars = lines[k]
        nblock, nbox, nchars = lines[k + 1]
        body = list(chars)
        while body and body[-1][0].isspace():
            body.pop()
        if not body or body[-1][0] not in HYPHENS or nblock != block or not nchars or \
                nbox.y0 <= box.y0 + 0.5 * box.height:
            continue
        hyphen = body.pop()
        left = "".join(c for c, _r in body)
        right = "".join(c for c, _r in nchars)
        joined = (left + right).casefold()
        cut = len(left)
        start = joined.find(want, max(0, cut - len(want) + 1))
        while 0 <= start < cut:
            end = start + len(want)
            if end > cut:
                a = pymupdf.Rect()
                for _c, r in body[start:]:
                    a |= r
                a |= hyphen[1]
                b = pymupdf.Rect()
                for _c, r in nchars[:end - cut]:
                    b |= r
                out.append((k, a, b))
            start = joined.find(want, start + 1)
    return out


def _merged(lines, rects, split):
    """rects (search_for's) with the split matches put in among them in reading order."""

    def line_of(r):
        c = pymupdf.Point((r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2)
        for k, (_b, box, _c) in enumerate(lines):
            if c in box:
                return k
        return len(lines)
    keyed = [((line_of(r), r.x0), [r]) for r in rects]
    keyed += [((k, a.x0), [a, b]) for k, a, b in split]
    keyed.sort(key=lambda item: item[0])
    return [r for _key, group in keyed for r in group]
