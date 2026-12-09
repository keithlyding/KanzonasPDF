"""Measurement: page scales, unit formatting, and measurement labels drawn into the PDF.

A page's scale is stored in the page dictionary (/KZScale "meters-per-point|unit|label"),
so it travels with the file. Values are recomputed whenever a measurement is redrawn, so
moving a vertex or changing the scale updates the number.
"""

import math
import re
from fractions import Fraction

import pymupdf

from . import pdfcoords
from .i18n import tr

PT_M = 0.0254 / 72                        # meters per PDF point (paper size)
UNITS = {"ft-in": 0.3048, "ft": 0.3048, "in": 0.0254, "yd": 0.9144, "mi": 1609.344,
         "m": 1.0, "cm": 0.01, "mm": 0.001, "km": 1000.0}
UNIT_LABELS = {"ft-in": tr("Feet and inches (12'-6\")"), "ft": tr("Feet (decimal)"),
               "in": tr("Inches"), "yd": tr("Yards"), "mi": tr("Miles"), "m": tr("Meters"),
               "cm": tr("Centimeters"), "mm": tr("Millimeters"), "km": tr("Kilometers")}
# (label, real length per paper length, display unit); the label is shown and kept in the
# page's scale (/KZScale) as its description only
PRESETS = [
    (tr("1:1 (actual paper size)"), 1, "in"),
    ('1/16" = 1\'-0"', 192, "ft-in"), ('3/32" = 1\'-0"', 128, "ft-in"),
    ('1/8" = 1\'-0"', 96, "ft-in"), ('3/16" = 1\'-0"', 64, "ft-in"),
    ('1/4" = 1\'-0"', 48, "ft-in"), ('3/8" = 1\'-0"', 32, "ft-in"),
    ('1/2" = 1\'-0"', 24, "ft-in"), ('3/4" = 1\'-0"', 16, "ft-in"),
    ('1" = 1\'-0"', 12, "ft-in"), ('1-1/2" = 1\'-0"', 8, "ft-in"), ('3" = 1\'-0"', 4, "ft-in"),
    ('1" = 10\'', 120, "ft"), ('1" = 20\'', 240, "ft"), ('1" = 30\'', 360, "ft"),
    ('1" = 40\'', 480, "ft"), ('1" = 50\'', 600, "ft"), ('1" = 60\'', 720, "ft"),
    ('1" = 100\'', 1200, "ft"), ('1" = 200\'', 2400, "ft"),
    ("1:5", 5, "mm"), ("1:10", 10, "mm"), ("1:20", 20, "mm"), ("1:50", 50, "mm"),
    ("1:100", 100, "m"), ("1:200", 200, "m"), ("1:500", 500, "m"), ("1:1000", 1000, "m"),
    ("1:2500", 2500, "m"),
]
KEY = "KZScale"
# Preferences > Measuring (set by configure())
FRACTION = 16             # feet-and-inches values round to the nearest 1/FRACTION inch
DECIMALS = None           # decimal places for decimal units; None = 2 (0 for mm)
DEFAULT_UNIT = "ft-in"    # display unit offered for a page that has no scale yet
FRACTIONS = [2, 4, 8, 16, 32, 64]


def configure(settings):
    global FRACTION, DECIMALS, DEFAULT_UNIT
    from . import paths
    f = paths.stored_int(settings, "measure_fraction", 16)
    FRACTION = f if f in FRACTIONS else 16
    d = paths.stored_int(settings, "measure_decimals", -1, 0, 6)     # (or "auto")
    DECIMALS = None if d < 0 else d
    DEFAULT_UNIT = paths.stored_str(settings, "measure_unit", "ft-in", UNITS)


# ---- page scale ------------------------------------------------------------------
def get_scale(page):
    """(meters per PDF point, unit, label, calibrated?)"""
    try:
        typ, val = page.parent.xref_get_key(page.xref, KEY)
        if typ == "string":
            f, unit, label = (val.split("|", 2) + ["", ""])[:3]
            f = float(f)
            # (a scale that can't be one, as a file from elsewhere may hold: not set; a NaN
            # one stopped the page drawing its scale bar, and every measurement on it)
            if math.isfinite(f) and f > 0 and unit in UNITS:
                return f, unit, label, True
    except Exception:
        pass  # (an unreadable scale: the page has none)
    return PT_M, "in", tr("not set (paper size)"), False


def set_scale(page, m_per_pt, unit, label):
    page.parent.xref_set_key(page.xref, KEY, pymupdf.get_pdf_str(f"{m_per_pt!r}|{unit}|{label}"))


def copy_scales(src, dst, pairs):
    """Give pages copied with insert_pdf their originals' scale (insert_pdf leaves out a
    page's own keys). pairs: [(page index in src, index of its copy in dst)]."""
    for i, k in pairs:
        typ, val = src.xref_get_key(src.page_xref(i), KEY)
        if typ == "string":
            dst.xref_set_key(dst.page_xref(k), KEY, pymupdf.get_pdf_str(val))


def scale_from_preset(ratio):
    return PT_M * ratio


def preset_label(m_per_pt):
    """The name of the preset scale (PRESETS) of m_per_pt meters per point, '' for none."""
    for label, ratio, _unit in PRESETS:
        if abs(PT_M * ratio - m_per_pt) <= 1e-9 * m_per_pt:
            return label
    return ""


def describe(page):
    _f, unit, label, ok = get_scale(page)
    return tr("Scale: {label}").format(label=label) + (f"  ({unit})" if ok else "")


# ---- graphic scale bar (View > Show scale bar; drawn on screen only) ----------------
def _bar_steps(unit):
    """Round segment lengths for a scale bar, shortest first: [(meters, value, kind)], value
    in the drawing's unit ("in" or "ft" for feet and inches, kind saying which)."""
    if unit == "ft-in":
        out = [(i * 0.0254, i, "in") for i in (1, 2, 3, 6)]
        feet = [1, 2, 4, 5] + [m * 10 ** k for k in range(1, 6) for m in (1, 2, 2.5, 5)]
        return out + [(f * 0.3048, f, "ft") for f in feet]
    size = UNITS.get(unit, 0.0254)
    return [(m * 10 ** k * size, m * 10 ** k, unit)
            for k in range(-3, 7) for m in (1, 2, 2.5, 5)]


def _bar_number(v):
    v = round(v, 6)
    return f"{int(v):,}" if v == int(v) else f"{v:,.6g}"


def _bar_label(v, kind, unit, last):
    """A scale bar's number: feet and inches marked 5' and 6" (1'-6" past a foot), other
    units plain with the unit named after the last one."""
    if v == 0:
        return "0"
    if unit == "ft-in":
        if kind == "in":
            v = int(round(v))
            if v < 12:
                return f'{v}"'
            return f"{v // 12}'" if v % 12 == 0 else f"{v // 12}'-{v % 12}\""
        return _bar_number(v) + "'"
    return _bar_number(v) + (" " + unit if last else "")


def scale_bar(m_per_pt, unit, px_per_pt, max_px, segments=4):
    """A graphic scale bar for a page with this scale drawn at px_per_pt screen pixels per PDF
    point: (segment length in pixels, [the label at 0 and at the end of each segment]), with
    the longest round segment that keeps the bar within max_px pixels; fewer segments when
    even the shortest is too long for four. None when nothing fits."""
    if m_per_pt <= 0 or px_per_pt <= 0 or max_px <= 0:
        return None
    px_per_m = px_per_pt / m_per_pt
    steps = _bar_steps(unit)
    pick = None
    for step in steps:
        if step[0] * px_per_m * segments <= max_px:
            pick = step
        else:
            break
    n = segments
    if pick is None:
        pick = steps[0]
        n = int(max_px // (pick[0] * px_per_m))
        if n < 1:
            return None
    meters, value, kind = pick
    # long runs of millimeters read better in meters (1:50: 0 1 2 3 4 m, not 4,000 mm)
    bigger = {"mm": ("m", 1.0), "cm": ("m", 1.0), "m": ("km", 1000.0)}.get(unit)
    if bigger and meters >= bigger[1] - 1e-9:
        unit = bigger[0]
        value = kind = None
    if value is None:
        value = meters / UNITS[unit]
        kind = unit
    labels = [_bar_label(value * i, kind, unit, i == n) for i in range(n + 1)]
    return meters * px_per_m, labels


# ---- geometry -----------------------------------------------------------------------
def length(points):
    return sum(abs(b - a) for a, b in zip(points, points[1:]))


def area(points):
    """The area the polygon covers, in square points: the shoelace formula; for an outline
    that crosses itself (a corner dragged over another side) the area it fills, each lobe
    counted, as cut_area counts it (the shoelace formula takes one lobe from the other: a
    cut-out in the bigger lobe could come out larger than the whole area)."""
    s = 0.0
    for a, b in zip(points, points[1:] + points[:1]):
        s += a.x * b.y - b.x * a.y
    if len(points) > 3 and _crosses(points):
        return _path_area(_qpath(points).simplified())
    return abs(s) / 2


def _crosses(points):
    """Whether the closed outline through points crosses itself (two sides that don't meet
    at a corner cross or touch). An outline of hundreds of corners is taken as crossing (the
    filled area is then worked out the long way, which is right either way)."""
    n = len(points)
    if n > 300:
        return True
    pts = [(p[0], p[1]) for p in points]
    sides = [(pts[i], pts[(i + 1) % n]) for i in range(n)]

    def turn(a, b, c):
        v = (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
        return 0 if abs(v) < 1e-9 else (1 if v > 0 else -1)

    for i in range(n):
        a, b = sides[i]
        for j in range(i + 2, n):
            if i == 0 and j == n - 1:
                continue                # (the last side meets the first at a corner)
            c, d = sides[j]
            if max(a[0], b[0]) < min(c[0], d[0]) or max(c[0], d[0]) < min(a[0], b[0]) or \
                    max(a[1], b[1]) < min(c[1], d[1]) or max(c[1], d[1]) < min(a[1], b[1]):
                continue
            t1, t2, t3, t4 = turn(a, b, c), turn(a, b, d), turn(c, d, a), turn(c, d, b)
            if t1 != t2 and t3 != t4:
                return True
            if 0 in (t1, t2, t3, t4):
                return True             # (touching or along one another: the long way)
    return False


def angle(points):
    """Angle in degrees (0..180) at the middle of three points."""
    a, v, b = points[:3]
    u, w = a - v, b - v
    if not abs(u) or not abs(w):
        return 0.0
    c = (u.x * w.x + u.y * w.y) / (abs(u) * abs(w))
    return math.degrees(math.acos(max(-1.0, min(1.0, c))))


# ---- formatting ---------------------------------------------------------------------
def fmt_length(meters, unit):
    if unit == "ft-in":
        total_in = meters / 0.0254
        sign = "-" if total_in < 0 else ""
        total_in = abs(total_in)
        ft = int(total_in // 12)
        inch = total_in - ft * 12
        frac = Fraction(round(inch * FRACTION), FRACTION)      # nearest 1/FRACTION"
        whole = int(frac)
        rest = frac - whole
        if whole == 12:
            ft, whole = ft + 1, 0
        inch_s = str(whole) + (f" {rest.numerator}/{rest.denominator}" if rest else "")
        return f"{sign}{ft}'-{inch_s}\""
    value = meters / UNITS[unit]
    digits = DECIMALS if DECIMALS is not None else (0 if unit == "mm" else 2)
    return f"{value:,.{digits}f} {unit}"


def fmt_area(sq_meters, unit):
    base = "ft" if unit == "ft-in" else unit
    value = sq_meters / UNITS[base] ** 2
    digits = DECIMALS if DECIMALS is not None else 2
    return f"{value:,.{digits}f} sq {base}"


def fmt_volume(cu_meters, unit):
    base = "ft" if unit == "ft-in" else unit
    value = cu_meters / UNITS[base] ** 3
    digits = DECIMALS if DECIMALS is not None else 2
    return f"{value:,.{digits}f} cu {base}"


def depth_m(props, unit):
    """A volume measurement's depth (typed in the page's unit; feet for feet and inches)
    in meters."""
    base = "ft" if unit == "ft-in" else unit
    try:
        return max(0.0, float((props or {}).get("depth", 1.0))) * UNITS[base]
    except (TypeError, ValueError):
        return UNITS[base]


_SLOPE_RATIO = re.compile(r"\s*(\d+(?:\.\d+)?)\s*(?::|/|in)\s*(\d+(?:\.\d+)?)\s*")
_SLOPE_DEG = re.compile(r"\s*(\d+(?:\.\d+)?)\s*(?:\u00b0|deg(?:rees?)?)\s*", re.I)


def slope_factor(text):
    """How much bigger a roof's sloped area is than its plan area, for a pitch typed as
    "6:12" (or 6/12, 6 in 12: rise to run) or "30\u00b0" (or 30 deg): 1 / cos(its angle), and
    its angle in degrees. (1.0, 0.0) for none or anything else; at most 80 degrees."""
    t = (text or "").strip().replace(",", ".")
    if not t:
        return 1.0, 0.0
    m = _SLOPE_RATIO.fullmatch(t)
    if m:
        rise, run = float(m.group(1)), float(m.group(2))
        if run <= 0:
            return 1.0, 0.0
        ang = math.degrees(math.atan2(rise, run))
    else:
        m = _SLOPE_DEG.fullmatch(t)
        if not m:
            return 1.0, 0.0
        ang = float(m.group(1))
    if not 0 < ang <= 80:
        return 1.0, 0.0
    return 1.0 / math.cos(math.radians(ang)), ang


def drops_m(props, n=None):
    """A Polylength's drops and rises, [(point number, meters)] (the vertical runs at its
    points that the plan doesn't show: conduit, wire, pipe), sorted; those past its n points
    (when n is given) and any that aren't numbers left out."""
    out = []
    for d in (props or {}).get("drops") or ():
        try:
            k, metres = int(d[0]), float(d[1])
        except (TypeError, ValueError, IndexError):
            continue
        if metres > 0 and math.isfinite(metres) and k >= 0 and (n is None or k < n):
            out.append((k, metres))
    return sorted(out)


def height_m(props, unit):
    """A Length's or Polylength's height (typed in the page's unit; feet for feet and
    inches) in meters; 0 when it has none."""
    base = "ft" if unit == "ft-in" else unit
    try:
        return max(0.0, float((props or {}).get("height") or 0.0)) * UNITS[base]
    except (TypeError, ValueError):
        return 0.0


def wall_area(kind, points, page, props):
    """(the wall area of a Length or Polylength with a height, its unit), in display units
    (square feet for feet and inches), or None when it has no height."""
    if kind not in ("m_length", "m_poly"):
        return None
    f, unit, _l, _ok = get_scale(page)
    h = height_m(props, unit)
    if h <= 0:
        return None
    base = "ft" if unit == "ft-in" else unit
    return length(points) * f * h / UNITS[base] ** 2, "sq " + base


def _qpath(points):
    from PySide6.QtCore import QPointF
    from PySide6.QtGui import QPainterPath, QPolygonF
    path = QPainterPath()
    path.addPolygon(QPolygonF([QPointF(q[0], q[1]) for q in points]))
    path.closeSubpath()
    return path


def cut_area(points, holes):
    """The area (PDF points squared) the cut-outs holes ([[Point]]) take out of the polygon
    points: their union, clipped to it, so an opening drawn over another one or past the
    area's edge isn't taken out twice or from outside."""
    holes = [h for h in (holes or ()) if len(h) >= 3]
    if not holes or len(points) < 3:
        return 0.0
    cut = _qpath(holes[0])
    for h in holes[1:]:
        cut = cut.united(_qpath(h))
    # (simplified: an outline crossing itself as the pieces it fills, as area() counts it)
    return _path_area(cut.intersected(_qpath(points).simplified()))


def _path_area(path):
    """The area of a path made by QPainterPath's simplified() or a boolean operation (its
    pieces don't cross)."""
    total = 0.0
    for poly in path.toFillPolygons():
        pts = [poly[i] for i in range(poly.size())]
        total += abs(sum(pts[i].x() * pts[i - 1].y() - pts[i - 1].x() * pts[i].y()
                         for i in range(len(pts)))) / 2
    return total


def net_area(points, holes=None):
    """An Area's or Volume's area less its cut-outs (PDF points squared)."""
    return max(0.0, area(points) - cut_area(points, holes))


def measure_text(kind, points, page, group="", props=None, holes=None):
    """The label of a measurement. holes: an Area's or Volume's cut-outs ([[Point]]): its
    value is the net one, and a line under it says what was taken out."""
    f, unit, _label, _ok = get_scale(page)
    if kind in ("m_length", "m_poly"):
        text = fmt_length(length(points) * f, unit)
        drops = drops_m(props, len(points)) if kind == "m_poly" else []
        if drops:
            # (its total with the vertical runs, and what they add)
            down = sum(m for _k, m in drops)
            text = fmt_length(length(points) * f + down, unit) + "\n" + (
                tr("including 1 drop of {length}") if len(drops) == 1 else
                tr("including {n} drops, {length}")).format(n=len(drops),
                                                            length=fmt_length(down, unit))
        h = height_m(props, unit)
        if h > 0:
            # (a wall's: for drywall, paint, insulation, masonry)
            text += "\n" + tr("Wall area {area}").format(
                area=fmt_area(length(points) * f * h, unit))
        return text
    if kind == "m_dim":                 # (between its two measured points)
        return fmt_length(length(points[:2]) * f, unit)
    holes = [h for h in (holes or ()) if len(h) >= 3]
    if kind == "m_area":
        plan = net_area(points, holes) * f * f
        k, _ang = slope_factor((props or {}).get("slope"))
        a = fmt_area(plan * k, unit)
        if k != 1.0:
            # (a roof's: its sloped area, and the plan area it's worked out from)
            a = tr("Sloped {area}").format(area=a) + "\n" + tr("Plan {area} at {slope}").format(
                area=fmt_area(plan, unit), slope=(props or {}).get("slope", "").strip())
        per = fmt_length(length(points + points[:1]) * f, unit)
        return a + "\n" + tr("Perimeter {length}").format(length=per) + _cut_line(
            points, holes, f, unit)
    if kind == "m_perimeter":
        return fmt_length(length(points + points[:1]) * f, unit)
    if kind == "m_volume":
        if len(points) < 3:
            return ""
        d = depth_m(props, unit)
        a = net_area(points, holes) * f * f
        return (fmt_volume(a * d, unit) + "\n" + fmt_area(a, unit) + " \u00d7 " +
                fmt_length(d, unit) + _cut_line(points, holes, f, unit))
    if kind == "m_angle":
        return f"{angle(points):.1f}\u00b0" if len(points) >= 3 else ""
    if kind == "m_radius":
        if len(points) < 2:
            return ""
        r = abs(points[1] - points[0]) * f
        return f"R {fmt_length(r, unit)}\n\u00d8 {fmt_length(2 * r, unit)}"
    if kind == "m_count":
        return group
    return ""


def _cut_line(points, holes, f, unit):
    """The label's line for cut-outs: how many, and the gross area they were taken from."""
    if not holes:
        return ""
    return "\n" + tr("{n} cut-outs from {area}").format(
        n=len(holes), area=fmt_area(area(points) * f * f, unit)) if len(holes) > 1 else \
        "\n" + tr("1 cut-out from {area}").format(area=fmt_area(area(points) * f * f, unit))


def raw_values(kind, points, page, props=None, holes=None):
    """Numbers for totals: (value, unit) in display units (an Area's or Volume's net of its
    cut-outs, holes)."""
    f, unit, _l, _ok = get_scale(page)
    base = "ft" if unit == "ft-in" else unit
    if kind in ("m_length", "m_poly"):
        down = sum(m for _k, m in drops_m(props, len(points))) if kind == "m_poly" else 0.0
        return (length(points) * f + down) / UNITS[base], base
    if kind == "m_dim":
        return length(points[:2]) * f / UNITS[base], base
    if kind == "m_area":
        k, _ang = slope_factor((props or {}).get("slope"))     # (a roof's: its sloped area)
        return net_area(points, holes) * f * f * k / UNITS[base] ** 2, "sq " + base
    if kind == "m_perimeter":
        return length(points + points[:1]) * f / UNITS[base], base
    if kind == "m_volume":
        return (net_area(points, holes) * f * f * depth_m(props, unit) / UNITS[base] ** 3,
                "cu " + base)
    if kind == "m_angle":
        return angle(points), "degrees"
    if kind == "m_radius":
        return abs(points[1] - points[0]) * f / UNITS[base], base + " (radius)"
    return 1, "count"


# ---- labels drawn into the annotation's appearance ---------------------------------
def _font_xref(doc):
    """A shared Helvetica font object for measurement labels (its xref is remembered in
    the document catalog so big files aren't scanned)."""
    cat = doc.pdf_catalog()
    typ, val = doc.xref_get_key(cat, "KZLabelFont")
    if typ == "xref":
        return int(val.split()[0])
    xref = doc.get_new_xref()
    doc.update_object(xref, "<</Type/Font/Subtype/Type1/BaseFont/Helvetica"
                            "/Encoding/WinAnsiEncoding>>")
    doc.xref_set_key(cat, "KZLabelFont", f"{xref} 0 R")
    return xref


def _esc(s):
    return s.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")


def add_label(page, annot, text, anchor, size=9.0, color=(0, 0, 0), angle=0.0):
    """Append text (with a white backing) to the annotation's appearance and grow its box.
    anchor: PyMuPDF (top-left origin, unrotated) point at the label's center."""
    if not text:
        return
    doc = page.parent
    typ, val = doc.xref_get_key(annot.xref, "AP/N")
    if typ != "xref":
        return
    ap = int(val.split()[0])
    to_pdf = pdfcoords.to_pdf(page)
    lines = text.split("\n")
    lead = size * 1.2
    width = max(pymupdf.get_text_length(t, fontname="helv", fontsize=size) for t in lines)
    height = lead * len(lines)
    c = pymupdf.Point(anchor) * to_pdf                  # PDF coordinates (y up)
    # draw in a frame rotated by `angle` around the anchor so labels follow the line
    rad = math.radians(angle)
    ca, sa = math.cos(rad), math.sin(rad)
    ops = [f"q {ca:.5f} {sa:.5f} {-sa:.5f} {ca:.5f} {c.x:.3f} {c.y:.3f} cm",
           "1 1 1 rg", f"{-width / 2 - 2:.3f} {-height / 2 - 1:.3f} {width + 4:.3f} {height + 2:.3f} re f",
           "BT", f"/KZHelv {size:g} Tf", " ".join(f"{v:g}" for v in color) + " rg"]
    y = height / 2 - size
    for t in lines:
        w = pymupdf.get_text_length(t, fontname="helv", fontsize=size)
        ops.append(f"1 0 0 1 {-w / 2:.3f} {y:.3f} Tm ({_esc(t)}) Tj")
        y -= lead
    ops += ["ET", "Q"]
    stream = doc.xref_stream(ap) + ("\n" + "\n".join(ops) + "\n").encode("latin-1", "replace")
    doc.update_stream(ap, stream)
    font = _font_xref(doc)
    # add the label font to the appearance's resources, keeping what's there (the
    # transparency of a markup with opacity below 100% lives in its ExtGState)
    typ, val = doc.xref_get_key(ap, "Resources")
    if typ in ("null", ""):
        doc.xref_set_key(ap, "Resources", f"<</Font<</KZHelv {font} 0 R>>>>")
    else:
        target = int(val.split()[0]) if typ == "xref" else ap
        key = "Font/KZHelv" if typ == "xref" else "Resources/Font/KZHelv"
        doc.xref_set_key(target, key, f"{font} 0 R")
    # grow BBox and the annotation Rect to include the (possibly rotated) label
    half = max(width, height) / 2 + 4
    lab = pymupdf.Rect(c.x - half, c.y - half, c.x + half, c.y + half)
    bb = doc.xref_get_key(ap, "BBox")[1].strip("[]").split()
    box = pymupdf.Rect(*map(float, bb)) | lab
    arr = f"[{box.x0:.3f} {box.y0:.3f} {box.x1:.3f} {box.y1:.3f}]"
    doc.xref_set_key(ap, "BBox", arr)
    doc.xref_set_key(annot.xref, "Rect", arr)


def add_circle(page, annot, center, edge, color=(0, 0, 0), width=1.0):
    """Append a dashed circle through edge around center (unrotated page points) to the
    annotation's appearance and grow its box (Radius measurements)."""
    doc = page.parent
    typ, val = doc.xref_get_key(annot.xref, "AP/N")
    if typ != "xref":
        return
    ap = int(val.split()[0])
    to_pdf = pdfcoords.to_pdf(page)
    c = pymupdf.Point(center) * to_pdf
    r = abs(pymupdf.Point(edge) - pymupdf.Point(center))
    k = 0.5523 * r
    x, y = c.x, c.y
    ops = ["q", " ".join(f"{v:g}" for v in color) + " RG", f"{max(0.5, width):g} w",
           f"[{3 * max(1, width):g} {2 * max(1, width):g}] 0 d",
           f"{x + r:.3f} {y:.3f} m",
           f"{x + r:.3f} {y + k:.3f} {x + k:.3f} {y + r:.3f} {x:.3f} {y + r:.3f} c",
           f"{x - k:.3f} {y + r:.3f} {x - r:.3f} {y + k:.3f} {x - r:.3f} {y:.3f} c",
           f"{x - r:.3f} {y - k:.3f} {x - k:.3f} {y - r:.3f} {x:.3f} {y - r:.3f} c",
           f"{x + k:.3f} {y - r:.3f} {x + r:.3f} {y - k:.3f} {x + r:.3f} {y:.3f} c",
           "S", "Q"]
    doc.update_stream(ap, doc.xref_stream(ap) + ("\n" + "\n".join(ops) + "\n").encode())
    pad = width + 1
    ring = pymupdf.Rect(x - r - pad, y - r - pad, x + r + pad, y + r + pad)
    bb = doc.xref_get_key(ap, "BBox")[1].strip("[]").split()
    box = pymupdf.Rect(*map(float, bb)) | ring
    arr = f"[{box.x0:.3f} {box.y0:.3f} {box.x1:.3f} {box.y1:.3f}]"
    doc.xref_set_key(ap, "BBox", arr)
    doc.xref_set_key(annot.xref, "Rect", arr)


def label_anchor(kind, points, page=None):
    """(anchor point, angle in degrees) for a measurement label, computed so the label reads
    upright on screen even on rotated pages (anchor in unrotated page coordinates)."""
    rot = page.rotation if page is not None else 0
    to_disp = page.rotation_matrix if page is not None else pymupdf.Identity
    to_page = page.derotation_matrix if page is not None else pymupdf.Identity
    pts = [pymupdf.Point(q) * to_disp for q in points]          # as seen on screen
    if kind in ("m_length", "m_radius"):
        a, b = pts[0], pts[1]
        ang = math.degrees(math.atan2(-(b.y - a.y), b.x - a.x))
        if ang > 90:
            ang -= 180
        elif ang < -90:
            ang += 180
        mid = (a + b) / 2
        # nudge the label just off the line (perpendicular, towards the top of the screen)
        n = pymupdf.Point(-(b.y - a.y), b.x - a.x)
        n = n / (abs(n) or 1)
        if n.y > 0:
            n = -n
        anchor, angle = mid + n * 8, ang
    elif kind == "m_poly":
        a, b = pts[-2], pts[-1]
        anchor, angle = (a + b) / 2 + (0, -10), 0.0
    elif kind == "m_angle" and len(pts) >= 3:
        # just outside the vertex, opposite the opening of the angle
        a, v, b = pts[:3]
        u = (a - v) / (abs(a - v) or 1) + (b - v) / (abs(b - v) or 1)
        u = u / (abs(u) or 1)
        anchor, angle = v - u * 16, 0.0
    elif kind in ("m_area", "m_perimeter", "m_volume"):
        anchor = pymupdf.Point(sum(q.x for q in pts) / len(pts), sum(q.y for q in pts) / len(pts))
        angle = 0.0
    elif kind == "m_count":
        anchor, angle = pts[0] + (10, -8), 0.0
    else:
        anchor, angle = pts[0], 0.0
    return anchor * to_page, angle + rot
