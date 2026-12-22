"""Erase content (Bluebeam-style): permanently remove the page's own text, images and line
art inside a box. Lines that cross the box edge are cut at the edge, not removed whole (so a
wall running through the box keeps its outside parts), unlike plain redaction.

A filled shape that crosses the edge is painted again clipped to the outside of the box (its
outline stays in the file under the clip; only shapes entirely inside are removed). Fills made
with a pattern (hatches) or a gradient, which Shape can't draw, are put back by
erase_patterns.py from the page's content streams. Redrawn pieces are drawn on top of the
page, in their original color, width, dashes and layer.
"""

import pymupdf

def _at(p0, p1, p2, p3, t):
    u = 1 - t
    return p0 * (u ** 3) + p1 * (3 * u * u * t) + p2 * (3 * u * t * t) + p3 * (t ** 3)


def _part(p0, p1, p2, p3, t0, t1):
    """The piece of a cubic Bezier curve between t0 and t1, as its own four points (the
    same curve exactly: de Casteljau's split, twice)."""
    def split(a, b, c, d, t):           # the part after t
        ab, bc, cd = a + (b - a) * t, b + (c - b) * t, c + (d - c) * t
        abc, bcd = ab + (bc - ab) * t, bc + (cd - bc) * t
        return abc + (bcd - abc) * t, bcd, cd, d
    a, b, c, d = split(p0, p1, p2, p3, t0) if t0 > 0 else (p0, p1, p2, p3)
    if t1 < 1:
        # the part before s of the rest, s being t1 on the rest's own scale: the part
        # after 1 - s of the rest run backwards
        s = (t1 - t0) / (1 - t0)
        d, c, b, a = split(d, c, b, a, 1 - s)
    return a, b, c, d


def _crossings(f, steps=32):
    """The t in (0, 1) where f(t) changes sign: f sampled in `steps` pieces, each change
    narrowed down by halving to well under a millionth of a point."""
    out = []
    t0, f0 = 0.0, f(0.0)
    for i in range(1, steps + 1):
        t1 = i / steps
        f1 = f(t1)
        if (f0 < 0) != (f1 < 0):
            a, b, fa = t0, t1, f0
            for _ in range(40):
                m = (a + b) / 2
                fm = f(m)
                if (fa < 0) == (fm < 0):
                    a, fa = m, fm
                else:
                    b = m
            out.append((a + b) / 2)
        t0, f0 = t1, f1
    return out


def _curve_outside(p0, p1, p2, p3, box):
    """Parts of a cubic Bezier curve outside the box, each a curve of its own (four points):
    cut exactly where it meets the box's edges, not drawn again as straight pieces."""
    xs, ys = (p0.x, p1.x, p2.x, p3.x), (p0.y, p1.y, p2.y, p3.y)
    if min(xs) >= box.x1 or max(xs) <= box.x0 or min(ys) >= box.y1 or max(ys) <= box.y0:
        return [(p0, p1, p2, p3)]        # (the curve lies within its points' box: untouched)
    ts = [0.0, 1.0]
    for edge, axis, near in ((box.x0, "x", xs), (box.x1, "x", xs), (box.y0, "y", ys),
                             (box.y1, "y", ys)):
        if min(near) < edge < max(near):     # (else it can't meet that edge)
            ts += _crossings(lambda t: getattr(_at(p0, p1, p2, p3, t), axis) - edge)
    ts = sorted(set(ts))
    out = []
    for t0, t1 in zip(ts, ts[1:]):
        if t1 - t0 < 1e-9:
            continue
        m = _at(p0, p1, p2, p3, (t0 + t1) / 2)
        if box.x0 < m.x < box.x1 and box.y0 < m.y < box.y1:
            continue                     # (inside: erased)
        if out and out[-1][1] == t0:
            out[-1] = (out[-1][0], t1)   # (joined to the part before it)
        else:
            out.append((t0, t1))
    return [_part(p0, p1, p2, p3, t0, t1) for t0, t1 in out]


def _pieces(path, box):
    """The parts of the path's outline outside the box: straight (a, b) and curved
    (a, b, c, d) pieces."""
    out = []
    for it in path["items"]:
        op = it[0]
        if op == "l":
            out += _outside(it[1], it[2], box)
        elif op == "c":
            out += _curve_outside(it[1], it[2], it[3], it[4], box)
        elif op in ("re", "qu"):
            if op == "re":
                r = it[1]
                q = [r.tl, r.tr, r.br, r.bl]
            else:
                q = [it[1].ul, it[1].ur, it[1].lr, it[1].ll]
            for a, b in zip(q, q[1:] + q[:1]):
                out += _outside(a, b, box)
    return out


def _outside(a, b, box):
    """Parts of segment a-b outside the box: 0, 1 or 2 segments (Liang-Barsky clip)."""
    dx, dy = b.x - a.x, b.y - a.y
    t0, t1 = 0.0, 1.0
    for p, q in ((-dx, a.x - box.x0), (dx, box.x1 - a.x), (-dy, a.y - box.y0), (dy, box.y1 - a.y)):
        if p == 0:
            if q < 0:
                return [(a, b)]          # parallel and outside: the whole segment stays
            continue
        t = q / p
        if p < 0:
            t0 = max(t0, t)
        else:
            t1 = min(t1, t)
    if t0 >= t1:
        return [(a, b)]                  # doesn't enter the box
    out = []
    if t0 > 1e-6:
        out.append((a, a + (b - a) * t0))
    if t1 < 1 - 1e-6:
        out.append((a + (b - a) * t1, b))
    return out


def _bulk_lines(shape, pieces):
    """Append many pieces to a Shape at once (Shape.draw_line is too slow for CAD sheets
    with tens of thousands of lines): (a, b) a line, (a, b, c, d) a Bezier curve."""
    m = shape.ipctm
    out = []
    for piece in pieces:
        p = [x * m for x in piece]
        if len(p) == 2:
            out.append(f"{p[0].x:.3f} {p[0].y:.3f} m {p[1].x:.3f} {p[1].y:.3f} l\n")
        else:
            out.append(f"{p[0].x:.3f} {p[0].y:.3f} m {p[1].x:.3f} {p[1].y:.3f} "
                       f"{p[2].x:.3f} {p[2].y:.3f} {p[3].x:.3f} {p[3].y:.3f} c\n")
    shape.draw_cont += "".join(out)
    shape.updateRect(pieces[0][0])
    shape.lastPoint = pieces[-1][-1]


def _clip_outside(shape, rect, box):
    """Content that clips the following path to everything outside `box` (even-odd clip of a
    rectangle around `rect` and the box), in the Shape's PDF coordinates."""
    o = (pymupdf.Rect(rect) + (-2, -2, 2, 2)) * shape.ipctm
    b = pymupdf.Rect(box) * shape.ipctm
    return (f"{o.x0:.3f} {o.y0:.3f} {o.width:.3f} {o.height:.3f} re "
            f"{b.x0:.3f} {b.y0:.3f} {b.width:.3f} {b.height:.3f} re W* n\n")


def _crosses(path, box):
    """A path (from get_drawings) crosses the edge of box: it isn't untouched, and isn't
    fully inside (the redaction removes those)."""
    r = pymupdf.Rect(path["rect"])
    w = (path.get("width") or 1) / 2 + 0.01     # a level line has a zero-height rect
    r = pymupdf.Rect(r.x0 - w, r.y0 - w, r.x1 + w, r.y1 + w)
    return r.intersects(box) and not box.contains(r)


def _drawings_near(page, box):
    """page.get_drawings(), but only the paths that may cross box (each is a superset of what
    _crosses takes, and comes exactly as get_drawings gives it).

    get_drawings makes a Point, Rect or Quad of every number MuPDF hands over: on a sheet with
    200,000 lines that took seconds, for the few dozen lines an erase box crosses. Here the
    paths are sorted out from MuPDF's plain numbers first (get_cdrawings, which get_drawings
    reads itself), and only those near the box are converted, by get_drawings' own code. The
    test left out is a strict part of Rect.intersects (each box overlaps the other's span):
    a path it rules out, _crosses rules out too."""
    bx0, by0, bx1, by1 = box.x0, box.y0, box.x1, box.y1
    near = []
    for path in page.get_cdrawings():
        rect = path.get("rect")
        if rect is None or len(rect) != 4:
            near.append(path)            # (something unexpected: let get_drawings say)
            continue
        w = (path.get("width") or 1) / 2 + 0.01
        if (rect[0] - w < bx1 and bx0 < rect[2] + w and rect[1] - w < by1 and
                by0 < rect[3] + w):
            near.append(path)
    # get_drawings converts what get_cdrawings gives: given just these
    page.get_cdrawings = lambda *args, **kwargs: near
    try:
        return page.get_drawings()
    finally:
        del page.get_cdrawings


def erase(page, box, lost=None):
    """Remove everything of the page's own content inside `box` (unrotated page
    coordinates). Returns how many crossing shapes were redrawn. Annotations are untouched.
    lost: a list that gets one entry for each patterned area (a hatch) crossing the box that
    couldn't be put back around it, so the caller can say so (the erase itself is done)."""
    box = pymupdf.Rect(box).normalize()
    doc = page.parent
    lost = [] if lost is None else lost
    try:
        from . import erase_patterns
        patterned = erase_patterns.find_crossing(page, box)
    except Exception as e:
        # (an odd content stream: whether a hatch crosses the box can't be told, and one
        # that does may vanish)
        patterned = []
        lost.append(e)
    ocgs = {v.get("name"): x for x, v in (doc.get_ocgs() or {}).items()}
    crossing = [path for path in _drawings_near(page, box) if _crosses(path, box)]
    page.add_redact_annot(box, fill=False)
    page.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_PIXELS,
                          graphics=pymupdf.PDF_REDACT_LINE_ART_REMOVE_IF_TOUCHED,
                          text=pymupdf.PDF_REDACT_TEXT_REMOVE)
    from . import added_text
    added_text.prune(page)               # (an added block erased all of it)
    redrawn = 0
    shape = page.new_shape()             # one shape, committed once: fast with many paths
    for path in crossing:
        filled = path.get("fill") is not None and path.get("type") in ("f", "fs")
        kw = {"width": path.get("width") or 1, "color": path.get("color"),
              "dashes": path.get("dashes") or None,
              "stroke_opacity": path.get("stroke_opacity") or 1,
              "lineCap": max(path.get("lineCap") or (0,)),
              "lineJoin": path.get("lineJoin") or 0, "closePath": False}
        oc = ocgs.get(path.get("layer")) if path.get("layer") else None
        if oc:
            kw["oc"] = oc
        if filled:
            # a fill can't be cut like a line: put the whole shape back, clipped to the
            # outside of the box
            shape.draw_cont = _clip_outside(shape, path["rect"], box)
            for it in path["items"]:
                op = it[0]
                if op == "l":
                    shape.draw_line(it[1], it[2])
                elif op == "c":
                    shape.draw_bezier(it[1], it[2], it[3], it[4])
                elif op == "re":
                    shape.draw_rect(it[1])
                elif op == "qu":
                    shape.draw_quad(it[1])
            if path.get("type") == "f":
                kw["color"] = None          # fill only: no outline
                kw["width"] = 0
            shape.finish(fill=path.get("fill"), fill_opacity=path.get("fill_opacity") or 1,
                         even_odd=path.get("even_odd", False), **kw)
        else:
            if path.get("color") is None:
                continue
            pieces = _pieces(path, box)
            if not pieces:
                continue
            _bulk_lines(shape, pieces)
            shape.finish(**kw)
        redrawn += 1
    if redrawn:
        shape.commit()
    if patterned:
        try:
            done = erase_patterns.repaint(page, patterned, box)
            why = "not repainted"
        except Exception as e:
            done, why = 0, e             # (the erase itself is done; the hatches are lost)
        redrawn += done
        lost.extend([why] * (len(patterned) - done))
    return redrawn
