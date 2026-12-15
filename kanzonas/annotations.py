"""Annotation model.

Every annotation the app makes is described by a small model:
    {"kind": "rect", "rect": Rect, "points": [...], "strokes": [[...]], "quads": [...],
     "text": "...", "props": {...}}
`write()` creates a PDF annotation from a model and `read()` turns an annotation back into
one, so editing (move, resize, restyle, retype) is "read, change, delete, write" inside
one undo step. Style properties are also stored in the annotation (/KZProps) so they
survive a save and reopen exactly.

Per-tool default styles are kept in QSettings so they persist between sessions.
"""

import functools
import getpass
import json
import math
import re
import weakref

import pymupdf

from . import bookmarks_auto, pdf_speed, pdfcoords, right_to_left, text_guard
from .i18n import tr

pdf_speed.apply()                       # (adding markups doesn't slow down as they add up)
text_guard.apply()                      # (reading text can't crash MuPDF: see text_guard.py)
bookmarks_auto.apply_deep_outlines()    # (bookmarks nested deep can be read: see there)


def each_annot(page, types=None):
    """The page's annotations (no links, form fields or popups), as a list in page order:
    the same as page.annots(), which looks each one up from the start of the list again
    (N squared steps: 5 s for 2,000 markups on a page) where this walks it once (0.06 s).
    types: only these annotation types (PDF_ANNOT_...). Keep the page alive while using them."""
    out = []
    a = page.first_annot
    while a:
        if types is None or a.type[0] in types:
            out.append(a)
        a = a.next
    return out


def load_annots(page, xrefs):
    """{xref: Annot} for these annotations of the page (missing ones left out): one walk of
    the page for many, where page.load_annot looks each one up from the start of the list.
    Keep the page alive while using them."""
    if len(xrefs) < 8:
        out = {}
        for x in xrefs:
            try:
                out[x] = page.load_annot(x)
            except Exception:
                pass  # (a markup PyMuPDF can't load: left out)
        return out
    want = set(xrefs)
    out = {}
    a = page.first_annot
    while a:
        if a.xref in want:
            out[a.xref] = a
        a = a.next
        if a is not None:
            # Annot.next gives each one a Page object of its own, in a reference cycle that
            # keeps the page loaded until Python collects it, with its old stacking order
            # (set_annot_order): tie it to this page instead, as page.load_annot does
            a.parent = weakref.proxy(page)
    return out


KZ_KEY = "KZProps"

DEFAULTS = {
    "highlight": {"stroke": "#ffdc00", "opacity": 1.0},
    "comment": {"markup": "highlight", "stroke": "#ffdc00", "opacity": 1.0},
    "underline": {"stroke": "#00a000", "opacity": 1.0},
    "strikeout": {"stroke": "#e00000", "opacity": 1.0},
    "squiggly": {"stroke": "#e00000", "opacity": 1.0},
    "note": {"stroke": "#ffdc00", "opacity": 1.0},
    # fit: the box's height follows its text at its width (issue #90; read() gives markups
    # made before it, or by other programs, False: they keep the box they have).
    # line_height: the line spacing, 1 = single (as MuPDF lays a plain text box out), 2 =
    # double (MrWorldAr, #179)
    "textbox": {"font": "Helvetica", "text_color": "#000000", "stroke": "#d00000", "fill": None,
                "width": 1.0,
                "fontsize": 11, "opacity": 1.0, "fill_opacity": 1.0, "fit": True,
                "line_height": 1.0},
    "rect": {"stroke": "#d00000", "fill": None, "width": 2.0, "cloud": False, "opacity": 1.0,
             "fill_opacity": 1.0},
    "ellipse": {"stroke": "#d00000", "fill": None, "width": 2.0, "cloud": False, "opacity": 1.0,
                "fill_opacity": 1.0},
    "cloud": {"stroke": "#d00000", "fill": None, "width": 1.5, "cloud": True, "opacity": 1.0,
              "fill_opacity": 1.0},
    "circle": {"stroke": "#d00000", "fill": None, "width": 2.0, "cloud": False, "opacity": 1.0,
               "fill_opacity": 1.0},
    # a rectangle that hides what's under it (AutoCAD's Wipeout): paper white, no outline
    "mask": {"stroke": None, "fill": "#ffffff", "width": 1.0, "cloud": False, "opacity": 1.0},
    # a box highlighted as with a marker (Foxit's and Bluebeam's area highlight): no outline,
    # its color multiplied with what's under it, so black text in it stays black
    "areahighlight": {"stroke": None, "fill": "#ffdc00", "width": 1.0, "cloud": False,
                      "opacity": 1.0, "blend": "multiply"},
    "polygon": {"stroke": "#d00000", "fill": None, "width": 2.0, "cloud": False, "opacity": 1.0,
                "fill_opacity": 1.0,
                "space": False},
    # a named area of a sheet (spaces.py, 1.12): a polygon, see-through, its name its text
    "space": {"stroke": "#1f6fd0", "fill": "#1f6fd0", "width": 1.5, "cloud": False,
              "opacity": 0.2, "fill_opacity": 1.0, "space": True},
    "polyline": {"stroke": "#0050ff", "width": 2.0, "opacity": 1.0, "head_start": "none",
                 "head": "none", "mid": "none", "dash": "solid", "head_size": 1.0},
    "arc": {"stroke": "#0050ff", "width": 2.0, "opacity": 1.0, "head_start": "none",
            "head": "none", "mid": "none", "dash": "solid", "head_size": 1.0},
    # the Curve tool draws a bent line (kind "line" with a "bend" point): its own style
    "curve": {"stroke": "#0050ff", "width": 2.0, "opacity": 1.0, "rotation": 0,
              "head_start": "none", "head": "none", "mid": "none", "dash": "solid",
              "head_size": 1.0},
    # a cloud with part of it trimmed away (clouds.py): drawn along an open polyline
    "opencloud": {"stroke": "#d00000", "width": 1.5, "opacity": 1.0},
    "callout": {"text_color": "#000000", "stroke": "#d00000", "fill": "#ffffd0", "width": 1.0,
                "fontsize": 11, "head": "open", "head_size": 1.0, "opacity": 1.0,
                "fill_opacity": 1.0, "fit": True, "line_height": 1.0},
    # waste: a waste or extra percent the takeoff adds (takeoff.with_waste).
    # height: a wall's (or any vertical face's), in the page's unit; 0 for none (measure.py:
    # the label shows length x height too, the summary and the takeoff a Wall area)
    "m_length": {"stroke": "#d00000", "width": 1.0, "fontsize": 9, "opacity": 1.0,
                 "height": 0.0, "waste": 0.0},
    # a dimension (dimensions.py): its arrowheads are one of dimensions.HEADS
    "m_dim": {"stroke": "#d00000", "width": 1.0, "fontsize": 9, "head": "closed",
              "head_size": 1.0, "opacity": 1.0},
    # drops: vertical lengths (drops, rises) at its points, [[point number, meters]]: in its
    # total (measure.drops_m)
    "m_poly": {"stroke": "#d00000", "width": 1.0, "fontsize": 9, "opacity": 1.0,
               "height": 0.0, "drops": [], "waste": 0.0},
    # slope: a roof's pitch, "6:12" (rise to run) or "30°" ("" for none): its area is
    # the sloped one (measure.slope_factor)
    "m_area": {"stroke": "#d00000", "fill": None, "width": 1.0, "fontsize": 9, "opacity": 1.0,
               "fill_opacity": 1.0,
               "waste": 0.0, "slope": ""},
    "m_angle": {"stroke": "#d00000", "width": 1.0, "fontsize": 9, "opacity": 1.0},
    "m_radius": {"stroke": "#d00000", "width": 1.0, "fontsize": 9, "opacity": 1.0},
    "m_perimeter": {"stroke": "#d00000", "fill": None, "width": 1.0, "fontsize": 9, "opacity": 1.0,
                    "fill_opacity": 1.0,
                    "waste": 0.0},
    "m_volume": {"stroke": "#d00000", "fill": None, "width": 1.0, "fontsize": 9, "depth": 1.0,
                 "opacity": 1.0, "fill_opacity": 1.0, "waste": 0.0},
    "m_count": {"stroke": "#0050ff", "fontsize": 9, "group": "Count 1", "opacity": 1.0,
                "order": True},
    # a dot (dots.py): filled or outlined, its number and/or its text beside it ("side") or
    # its number inside it; its text is the markup's text, its number "n"
    "dot": {"stroke": "#e00000", "filled": True, "size": 6.0, "width": 1.0, "show": "number",
            "side": "right", "inside": False, "fontsize": 9, "text_color": "#000000",
            "n": 1, "opacity": 1.0},
    # the stamp word is printed on the page: in the user's language (a placed stamp keeps its own)
    "stamp": {"label": tr("APPROVED"), "stroke": "#c00000", "name": True, "date": True, "opacity": 1.0},
    "line": {"stroke": "#0050ff", "width": 2.0, "opacity": 1.0, "head_start": "none",
             "head": "none", "mid": "none", "dash": "solid", "head_size": 1.0},
    "arrow": {"stroke": "#d00000", "width": 2.0, "head": "open", "opacity": 1.0,
              "head_start": "none", "mid": "none", "dash": "solid", "head_size": 1.0},
    "ink": {"stroke": "#0050ff", "width": 2.0, "opacity": 1.0},
    "image": {"opacity": 1.0},
    "redact": {},
    "placeholder": {"for": "initials"},
    "attach": {"stroke": "#0050ff", "icon": "Paperclip", "opacity": 1.0},
    # a list of the markups used (legend.py): this page's or the whole document's
    "legend": {"title": tr("Legend"), "scope": "page", "count": True, "totals": True,
               "fontsize": 9, "border": True, "stroke": "#000000", "fill": "#ffffff",
               "text_color": "#000000"},
}
# display names (Markups list, Properties, measurement text in the markup): never read back
LABELS = {"addtext": tr("New text"), "edittext": tr("Edit text"), "highlight": tr("Highlight"),
          "comment": tr("Comment"), "underline": tr("Underline"),
          "strikeout": tr("Strikeout"), "squiggly": tr("Squiggly"), "note": tr("Sticky note"),
          "textbox": tr("Text box"),
          "rect": tr("Rectangle"), "ellipse": tr("Ellipse"), "line": tr("Line"), "arrow": tr("Arrow"),
          "ink": tr("Pen"), "polygon": tr("Polygon"), "polyline": tr("Polyline"),
          "space": tr("Space"),
          "arc": tr("Arc"), "curve": tr("Curve"),
          "callout": tr("Callout"),
          "stamp": tr("Stamp"), "field": tr("Form field"), "cloud": tr("Cloud"),
          "circle": tr("Circle"), "mask": tr("Mask"), "areahighlight": tr("Area highlight"),
          "opencloud": tr("Cloud"),
          "m_length": tr("Length"), "m_dim": tr("Dimension"), "m_poly": tr("Polylength"),
          "m_area": tr("Area"),
          "m_count": tr("Count"), "dot": tr("Numbered dot"),
          "m_angle": tr("Angle"), "m_radius": tr("Radius"), "m_perimeter": tr("Perimeter"),
          "m_volume": tr("Volume"),
          "image": tr("Image"), "attach": tr("Attached file"), "redact": tr("Redaction mark"),
          "placeholder": tr("Signature placeholder"), "legend": tr("Legend")}
# fonts a text box comment can use: the standard ones every PDF viewer has, so it looks the
# same everywhere (FreeText annotations can't carry other fonts reliably)
COMMENT_FONTS = {"Helvetica": "helv", "Times": "TiRo", "Courier": "Cour"}

# a shape's props "blend": how its fill is drawn over the page (the PDF blend mode)
BLENDS = {"multiply": "Multiply"}

# tools that write text into the page itself (not annotations): their settings live here too
PAGE_TEXT_TOOLS = {
    "addtext": {"font": "", "bold": False, "italic": False, "fontsize": 12,
                "text_color": "#000000"},
    "edittext": {"font": "", "bold": False, "italic": False, "fontsize": 0},   # 0: keep the line's
}

# the Drawing tab's tools (drawing.py): shapes written into the page itself, on the layer
# "KanzonasPDF drawing"; black by default, as a drawing's own lines usually are
_DRAW_LINE = {"stroke": "#000000", "width": 1.0, "dash": "solid", "head_start": "none",
              "head": "none", "mid": "none", "head_size": 1.0, "opacity": 1.0}
_DRAW_SHAPE = {"stroke": "#000000", "fill": None, "width": 1.0, "dash": "solid",
               "opacity": 1.0, "fill_opacity": 1.0}
DRAW_TOOLS = {
    "d_line": dict(_DRAW_LINE), "d_arrow": dict(_DRAW_LINE, head="open"),
    "d_polyline": dict(_DRAW_LINE), "d_arc": dict(_DRAW_LINE),
    "d_polygon": dict(_DRAW_SHAPE), "d_rect": dict(_DRAW_SHAPE),
    "d_ellipse": dict(_DRAW_SHAPE), "d_circle": dict(_DRAW_SHAPE),
    # (a cloud's scallops are drawn as the Cloud markup's: no Line style)
    "d_cloud": {"stroke": "#000000", "fill": None, "width": 1.0, "opacity": 1.0,
                "fill_opacity": 1.0},
    "d_ink": {"stroke": "#000000", "width": 1.0, "opacity": 1.0},
}
LABELS.update({"d_line": tr("Line"), "d_arrow": tr("Arrow"), "d_polyline": tr("Polyline"),
               "d_arc": tr("Arc"), "d_polygon": tr("Polygon"), "d_rect": tr("Rectangle"),
               "d_ellipse": tr("Ellipse"), "d_circle": tr("Circle"), "d_cloud": tr("Cloud"),
               "d_ink": tr("Pen")})


def has_tool_props(kind):
    """Whether tool kind has settings of its own (Properties shows them while it's picked)."""
    return kind in DEFAULTS or kind in PAGE_TEXT_TOOLS or kind in DRAW_TOOLS


def _tool_defaults(kind):
    return DEFAULTS.get(kind) or PAGE_TEXT_TOOLS.get(kind) or DRAW_TOOLS.get(kind) or {}


# printed in the sign-here box (made from the placeholder's kind, never read back)
PLACEHOLDER_TEXT = {"signature": tr("SIGN HERE"), "initials": tr("INITIAL HERE")}
HEADS = {"none": pymupdf.PDF_ANNOT_LE_NONE,
         "open": pymupdf.PDF_ANNOT_LE_OPEN_ARROW, "closed": pymupdf.PDF_ANNOT_LE_CLOSED_ARROW,
         "open (reversed)": pymupdf.PDF_ANNOT_LE_R_OPEN_ARROW,
         "closed (reversed)": pymupdf.PDF_ANNOT_LE_R_CLOSED_ARROW,
         "circle": pymupdf.PDF_ANNOT_LE_CIRCLE, "square": pymupdf.PDF_ANNOT_LE_SQUARE,
         "diamond": pymupdf.PDF_ANNOT_LE_DIAMOND, "bar": pymupdf.PDF_ANNOT_LE_BUTT}
# a line's ends and middle (Properties > Start / End arrowhead, Middle arrow, Line style):
# the kinds drawn as an open line, the ends that are filled, the middle arrows, and the
# dash patterns (in line widths: a dash 3 widths long, a gap of 2)
LINE_KINDS = ("line", "arrow", "polyline", "arc", "curve")
FILLED_HEADS = ("closed", "closed (reversed)")
MIDS = ("none", "open", "closed")
DASHES = {"solid": None, "dash": (3, 2), "dot": (1, 1.5), "dashdot": (3, 1.5, 1, 1.5)}
MARKUP = ("highlight", "comment", "underline", "strikeout", "squiggly")
COMMENT_STYLES = ["highlight", "underline", "strikeout", "squiggly"]   # how a comment marks text      # tied to text: not movable
BOXED = ("rect", "ellipse", "textbox", "field", "callout", "stamp", "image", "attach", "redact",
         "placeholder", "legend")
MEASURES = ("m_length", "m_poly", "m_area", "m_count", "m_angle", "m_radius", "m_perimeter",
            "m_volume", "m_dim")
CLOSED_MEASURES = ("m_area", "m_perimeter", "m_volume")      # drawn as a closed outline
CUT_KINDS = ("m_area", "m_volume")         # can have cut-outs (model "holes", measure.cut_area)
POINTED = ("line", "arrow", "polygon", "polyline", "arc", "opencloud", "dot") + MEASURES   # geometry = list of points
VERTEXED = ("polygon", "polyline", "arc", "opencloud", "m_poly", "m_angle", "m_dim") + \
    CLOSED_MEASURES     # one handle per vertex (a dimension's: its two points and its line)
# Shapes with a "rotation" property (degrees, counterclockwise as seen on screen). Boxes keep
# their unrotated box and are drawn turned; point-based shapes have their points turned.
# Text boxes and callouts only turn in 90 degree steps (a PDF text box limitation).
ROTATABLE = ("rect", "ellipse", "cloud", "polygon", "polyline", "arc", "opencloud", "line", "arrow", "ink", "stamp", "image",
             "m_length", "m_poly", "m_area", "m_angle", "m_radius", "m_perimeter", "m_volume",
             "m_dim", "textbox", "callout")
QUARTER_TURNS = ("textbox", "callout")
for _k in ROTATABLE:
    DEFAULTS[_k]["rotation"] = 0
_TYPE_KIND = {pymupdf.PDF_ANNOT_SQUARE: "rect", pymupdf.PDF_ANNOT_CIRCLE: "ellipse",
              pymupdf.PDF_ANNOT_INK: "ink", pymupdf.PDF_ANNOT_FREE_TEXT: "textbox",
              pymupdf.PDF_ANNOT_TEXT: "note", pymupdf.PDF_ANNOT_HIGHLIGHT: "highlight",
              pymupdf.PDF_ANNOT_UNDERLINE: "underline",
              pymupdf.PDF_ANNOT_STRIKE_OUT: "strikeout", pymupdf.PDF_ANNOT_SQUIGGLY: "squiggly",
              pymupdf.PDF_ANNOT_LINE: "line", pymupdf.PDF_ANNOT_POLYGON: "polygon",
              pymupdf.PDF_ANNOT_POLY_LINE: "polyline", pymupdf.PDF_ANNOT_STAMP: "stamp",
              pymupdf.PDF_ANNOT_FILE_ATTACHMENT: "attach",
              pymupdf.PDF_ANNOT_REDACT: "redact"}


# ---- colors ----------------------------------------------------------------
def to_rgb(hex_color):
    if not hex_color:
        return None
    h = hex_color.lstrip("#")
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


def to_hex(rgb):
    """A PDF color (an annotation's /C or /IC: 1 gray, 3 RGB or 4 CMYK numbers) as #rrggbb.
    (Other programs write gray and CMYK colors: read as RGB, a gray came out "#80" and broke
    everything drawn from it, a CMYK cyan came out red.)"""
    if not rgb:
        return None
    rgb = tuple(rgb)
    if len(rgb) == 1:
        rgb = rgb * 3
    elif len(rgb) == 4:
        c, m_, y, k = rgb
        rgb = ((1 - c) * (1 - k), (1 - m_) * (1 - k), (1 - y) * (1 - k))
    elif len(rgb) != 3:
        return None
    return "#" + "".join(f"{max(0, min(255, round(c * 255))):02x}" for c in rgb)


# ---- per-tool defaults (persist across sessions) ------------------------------
def _settings():
    from . import paths
    return paths.settings()


def _all_saved():
    """{tool: {prop: value}} as saved (anything that isn't is left out)."""
    from . import paths
    allp = paths.stored_json(_settings(), "tool_defaults", {})
    return {k: p for k, p in allp.items() if isinstance(p, dict)}


def _fits(default, v):
    """True if a saved value can stand in for the default (a hand-edited or older setting
    can hold anything): the same kind of value, a color may be none."""
    if default is None or isinstance(default, str):
        return v is None or isinstance(v, str)
    if isinstance(default, bool):
        return isinstance(v, bool)
    if isinstance(default, (int, float)):
        return isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v)
    return isinstance(v, type(default))


def _saved(kind, props):
    """The tool's saved values that fit props."""
    return {k: v for k, v in _all_saved().get(kind, {}).items()
            if k in props and _fits(props[k], v)}


# A Tool Chest item in use: (tool, props) that replace the tool's defaults until another
# tool is picked normally.
OVERRIDE = {"tool": None, "props": None}
# Edit text's font and size apply to the line being edited only: never saved, back to "keep
# the line's" after each edit (a size kept from an earlier edit quietly resized later ones)
TRANSIENT_TOOLS = ("edittext",)
_TRANSIENT = {}


def tool_props(kind):
    props = dict(_tool_defaults(kind))
    if kind in TRANSIENT_TOOLS:
        props.update({k: v for k, v in _TRANSIENT.get(kind, {}).items() if k in props})
        return props
    if OVERRIDE["tool"] == kind and OVERRIDE["props"] is not None:
        props.update({k: v for k, v in OVERRIDE["props"].items() if k in props})
    else:
        props.update(_saved(kind, props))
    if "rotation" in props:
        props["rotation"] = 0              # new markups always start upright
    return props


def saved_tool_props(kind):
    """The tool's saved default style (ignores a Tool Chest item in use)."""
    props = dict(DEFAULTS.get(kind, {}))
    props.update(_saved(kind, props))
    return props


def set_tool_props(kind, props):
    if kind in TRANSIENT_TOOLS:
        _TRANSIENT[kind] = dict(props)
        return
    allp = _all_saved()
    allp[kind] = props
    _settings().setValue("tool_defaults", json.dumps(allp))


def reset_tool_props(kind):
    set_tool_props(kind, dict(_tool_defaults(kind)))


def forget_saved_transient():
    """Drop Edit text font / size choices saved by versions before 1.2.1."""
    allp = _all_saved()
    if any(k in allp for k in TRANSIENT_TOOLS):
        for k in TRANSIENT_TOOLS:
            allp.pop(k, None)
        _settings().setValue("tool_defaults", json.dumps(allp))


def author():
    """Name on stamps and recorded on new markups (Edit > Your name on stamps and markups).
    Defaults to the Windows login name."""
    from . import paths
    name = paths.stored_str(_settings(), "author")
    if not name:
        try:
            name = getpass.getuser()
        except Exception:
            name = ""
    return name


def set_author(name):
    _settings().setValue("author", name)


# ---- read / write ----------------------------------------------------------------
def _outside_callout(annot):
    """(text box, [arrow tip]) of a FreeText callout made elsewhere, from its leader (/CL,
    PDF coordinates) and the inset of its text box in its rect (/RD); None for a plain text
    box. The four /RD numbers are read the way that puts the leader's last point on the box's
    edge (the PDF standard says left, top, right, bottom; MuPDF writes left, bottom, right,
    top)."""
    doc = annot.parent.parent
    # (a callout says so, /IT /FreeTextCallout, as Bluebeam and Acrobat write it: PyMuPDF
    # writes a /CL of no meaning on every text box)
    if doc.xref_get_key(annot.xref, "IT")[1] != "/FreeTextCallout":
        return None
    try:
        typ, cl = doc.xref_get_key(annot.xref, "CL")
        if typ != "array":
            return None
        nums = [float(t) for t in cl.strip("[]").split()]
    except (ValueError, RuntimeError):
        return None
    if len(nums) < 4:
        return None
    r = pymupdf.Rect(annot.rect)
    # PDF coordinates to the page's (y down, from the page's top left corner): worked out
    # from the annotation's own /Rect as written and as read
    try:
        raw = [float(t) for t in doc.xref_get_key(annot.xref, "Rect")[1].strip("[]").split()]
    except (ValueError, RuntimeError):
        return None
    if len(raw) != 4:
        return None
    dx, top = r.x0 - min(raw[0], raw[2]), r.y0 + max(raw[1], raw[3])
    pts = [pymupdf.Point(nums[i] + dx, top - nums[i + 1]) for i in range(0, len(nums) - 1, 2)]
    insets = (0.0, 0.0, 0.0, 0.0)
    try:
        typ, rd = doc.xref_get_key(annot.xref, "RD")
        if typ == "array":
            got = [float(t) for t in rd.strip("[]").split()]
            if len(got) == 4:
                insets = got
    except (ValueError, RuntimeError):
        pass                            # (no inset: the text box is the whole rect)
    left, second, right, fourth = insets
    boxes = [pymupdf.Rect(r.x0 + left, r.y0 + second, r.x1 - right, r.y1 - fourth),
             pymupdf.Rect(r.x0 + left, r.y0 + fourth, r.x1 - right, r.y1 - second)]
    end = pts[-1]

    def off_edge(b):
        dx = max(b.x0 - end.x, 0, end.x - b.x1)
        dy = max(b.y0 - end.y, 0, end.y - b.y1)
        inside = min(abs(end.x - b.x0), abs(end.x - b.x1), abs(end.y - b.y0),
                     abs(end.y - b.y1)) if b.contains(end) else 0
        return dx + dy + inside
    box = min((b for b in boxes if not b.is_empty), key=off_edge, default=r)
    return box, [pts[0]]


def read(annot):
    """Annotation -> model, or None for annotation types the app doesn't edit."""
    kind = _TYPE_KIND.get(annot.type[0])
    if kind is None:
        return None
    doc = annot.parent.parent
    stored = {}
    try:
        typ, val = doc.xref_get_key(annot.xref, KZ_KEY)
        if typ == "string":
            stored = json.loads(val)
    except Exception:
        stored = {}
    if kind == "line" and annot.line_ends and annot.line_ends[1] != pymupdf.PDF_ANNOT_LE_NONE:
        kind = "arrow"
    outside_callout = None
    if kind == "textbox" and "kind" not in stored:
        # a callout made in another program (Bluebeam, Acrobat: a FreeText with a leader, /CL):
        # read as one, its arrow where its leader points (read as a text box, the box took
        # in the leader, and a change of its text or box wrote the leader to the page's
        # corner: the owner, 23 Nov, "their arrows moved to some random location")
        outside_callout = _outside_callout(annot)
        if outside_callout is not None:
            kind = "callout"
    kind = stored.get("kind", kind)
    if kind not in DEFAULTS:
        return None

    props = dict(DEFAULTS[kind])
    cols = annot.colors or {}
    if kind != "textbox":                      # FreeText keeps its colors elsewhere
        if cols.get("stroke"):
            props["stroke"] = to_hex(cols["stroke"])
        if "fill" in props:
            props["fill"] = to_hex(cols.get("fill")) or None
    if "width" in props and annot.border and annot.border.get("width", -1) > 0:
        props["width"] = annot.border["width"]
    if annot.opacity is not None and 0 <= annot.opacity < 1:
        props["opacity"] = annot.opacity
    if kind in LINE_KINDS and "head" not in stored.get("props", {}):
        # (a line from another program, or from before 1.15.21: its ends and dash as they are)
        names = {v: k for k, v in HEADS.items()}
        ends = annot.line_ends or ()
        if len(ends) == 2:
            props["head_start"] = names.get(ends[0], "none")
            props["head"] = names.get(ends[1], props.get("head", "none"))
        if annot.border and annot.border.get("dashes"):
            props["dash"] = "dash"
    # (a rectangle's blend: an area highlight's, the Area highlight tool's own setting)
    props.update({k: v for k, v in stored.get("props", {}).items()
                  if k in props or (k == "blend" and kind == "rect")})
    if "fit" in props and "fit" not in stored.get("props", {}):
        props["fit"] = False            # (made before 1.12.2 or elsewhere: keeps its box)

    flags = annot.flags or 0
    model = {"kind": kind, "props": props, "text": annot.info.get("content", ""),
             "locked": bool(flags & pymupdf.PDF_ANNOT_IS_LOCKED),
             "hidden": bool(flags & pymupdf.PDF_ANNOT_IS_HIDDEN),
             "rect": pymupdf.Rect(annot.rect), "author": annot.info.get("title", ""),
             "created": annot.info.get("creationDate", "")}
    subject = annot.info.get("subject", "")
    if subject and kind != "legend":
        # (its label in other programs and in legends, often set by Bluebeam: kept when it's
        # written anew, restyled, measured again or copied)
        model["subject"] = subject
    verts = annot.vertices or []
    geom = stored.get("geom", {})
    if kind in ("line", "arrow") and geom.get("bend") and len(verts) >= 2:
        # bent by its middle grip (curves.py): written as a PolyLine along the curve
        model["points"] = [pymupdf.Point(verts[0]), pymupdf.Point(verts[-1])]
        model["bend"] = pymupdf.Point(geom["bend"][:2])
    elif kind in ("line", "arrow"):
        model["points"] = [pymupdf.Point(v) for v in verts[:2]]
    elif kind == "arc":                 # (the three points it's drawn through)
        g = geom.get("pts") or []
        if len(g) >= 6:
            model["points"] = [pymupdf.Point(g[i], g[i + 1]) for i in (0, 2, 4)]
        elif verts:
            model["points"] = [pymupdf.Point(verts[k])
                               for k in (0, len(verts) // 2, len(verts) - 1)]
        else:
            return None
    elif kind in ("polygon", "polyline", "opencloud", "m_poly", "m_angle") + CLOSED_MEASURES:
        model["points"] = [pymupdf.Point(v) for v in verts]
        holes = geom.get("holes") if isinstance(geom, dict) else None
        if kind in CUT_KINDS and isinstance(holes, list):
            # (its cut-outs: openings taken out of the area, measure.cut_area)
            got = [[pymupdf.Point(h[i], h[i + 1]) for i in range(0, len(h) - 1, 2)]
                   for h in holes if isinstance(h, list) and
                   all(isinstance(c, (int, float)) for c in h)]
            got = [h for h in got if len(h) >= 3]
            if got:
                model["holes"] = got
        if kind in ("polyline", "opencloud") and isinstance(geom, dict):
            # made by trimming a rectangle or polygon: its corners cut as the shape's did
            if geom.get("sides"):
                model["sides"] = True
            if kind == "opencloud":
                model["cloud"] = geom.get("cloud")
    elif kind in ("m_length", "m_radius"):
        model["points"] = [pymupdf.Point(v) for v in verts[:2]]
    elif kind == "m_dim":               # (the measured points and the dimension line's middle)
        g = geom.get("pts") or []
        if len(g) >= 6:
            model["points"] = [pymupdf.Point(g[i], g[i + 1]) for i in (0, 2, 4)]
        elif len(verts) >= 2:
            from . import dimensions
            model["points"] = dimensions.from_leader(verts[0], verts[1],
                                                     dimensions.leader(annot))
        else:
            return None
    elif kind == "m_count":
        model["points"] = [pymupdf.Point(geom.get("at", annot.rect.tl + (5, 5)))]
        model["n"] = geom.get("n", 1)
    elif kind == "dot":
        model["points"] = [pymupdf.Point(geom.get("at", annot.rect.tl + (3, 3)))]
    elif kind == "callout" and outside_callout is not None and not geom:
        model["rect"], model["points"] = outside_callout
    elif kind == "callout":
        model["rect"] = pymupdf.Rect(geom.get("box", annot.rect))
        model["points"] = [pymupdf.Point(geom.get("target", annot.rect.bl))]
        more = geom.get("leaders") or []
        model["points"] += [pymupdf.Point(more[k], more[k + 1]) for k in range(0, len(more) - 1, 2)]
    elif kind == "stamp":
        model["detail"] = geom.get("detail")
        if geom.get("box"):
            model["rect"] = pymupdf.Rect(geom["box"])
    elif kind == "image":
        model["img"] = geom.get("img")
        if geom.get("box"):
            model["rect"] = pymupdf.Rect(geom["box"])
    elif kind == "attach":
        try:
            info = annot.file_info
            model["filename"] = info.get("filename", "")
            model["text"] = info.get("description", "") or model["text"]
        except Exception:
            model["filename"] = ""
        try:
            props["icon"] = doc.xref_get_key(annot.xref, "Name")[1].lstrip("/") or props["icon"]
        except Exception:
            pass  # (no icon name: the default icon stays)
    elif kind in ("rect", "ellipse", "placeholder", "textbox", "legend") and geom.get("box"):
        model["rect"] = pymupdf.Rect(geom["box"])
    elif kind in ("rect", "ellipse", "textbox") and stored:
        # made by an older version: the PDF rect includes half the border on each side
        hw = float(props.get("width", 0) or 0) / 2 if props.get("stroke") else 0
        model["rect"] = pymupdf.Rect(annot.rect) + (hw, hw, -hw, -hw)
    elif kind == "ink":
        model["strokes"] = [[pymupdf.Point(p) for p in s] for s in verts]
    elif kind in MARKUP:
        model["quads"] = [pymupdf.Quad(verts[i:i + 4]) for i in range(0, len(verts) - 3, 4)]
    if kind == "note":
        model["rect"] = pymupdf.Rect(annot.rect)
    return model


def _popup_rect(page, anchor):
    r = pymupdf.Rect(anchor.x1 + 12, anchor.y0, anchor.x1 + 192, anchor.y0 + 90)
    pr = page.rect * page.derotation_matrix
    if r.x1 > pr.x1:
        r = pymupdf.Rect(pr.x1 - 180, anchor.y1 + 6, pr.x1, anchor.y1 + 96)
    return r


def _recolor_textbox_border(doc, annot, stroke_rgb):
    """PDF FreeText draws its border in the text color. Patch our appearance so the
    border uses its own color: the first RG operator in the stream strokes the frame."""
    try:
        typ, val = doc.xref_get_key(annot.xref, "AP/N")
        if typ != "xref":
            return
        xref = int(val.split()[0])
        lines = doc.xref_stream(xref).decode("latin-1").split("\n")
        for i, ln in enumerate(lines):
            if ln.endswith(" RG"):
                lines[i] = " ".join(f"{c:g}" for c in stroke_rgb) + " RG"
                break
        doc.update_stream(xref, "\n".join(lines).encode("latin-1"))
    except Exception:
        pass  # (an appearance we didn't write: its border keeps the text color)


def _ends(kind, p):
    """(start, end) PDF line endings of a line kind's markup, by its head_start and head."""
    default = "open" if kind == "arrow" else "none"
    return (HEADS.get(p.get("head_start") or "none", HEADS["none"]),
            HEADS.get(p.get("head") or default, HEADS[default]))


def _filled_ends(p):
    return p.get("head") in FILLED_HEADS or p.get("head_start") in FILLED_HEADS


def dashes(p, width):
    """The dash pattern (a list of lengths) of Line style p["dash"] for a line width wide,
    or None for a solid line."""
    pattern = DASHES.get(p.get("dash") or "solid")
    if not pattern:
        return None
    w = max(1.0, float(width))
    return [max(1, round(k * w)) for k in pattern]


def _along(points):
    """The point halfway along a path of points, and the direction there (a unit vector)."""
    segs = [(a, b, abs(b - a)) for a, b in zip(points, points[1:]) if abs(b - a) > 1e-9]
    if not segs:
        return None, None
    half = sum(n for _a, _b, n in segs) / 2
    for a, b, n in segs:
        if half <= n or (a, b, n) == segs[-1]:
            t = min(1.0, half / n)
            return a + (b - a) * t, (b - a) / n
        half -= n
    return None, None


def mid_arrow(points, width, style, scale=1.0):
    """A middle arrow's points (page coordinates) for a line through points, pointing the
    way it's drawn: [back left, tip, back right]. Its length grows with the line's width,
    times scale (the markup's Arrowhead size, head_scale)."""
    mid, u = _along([pymupdf.Point(q) for q in points])
    if mid is None:
        return None
    length = max(6.0, 3.0 * float(width) + 3.0) * scale
    n = pymupdf.Point(-u.y, u.x)
    tip, back = mid + u * (length / 2), mid - u * (length / 2)
    return [back + n * (length * 0.45), tip, back - n * (length * 0.45)]


HEAD_SCALES = (0.25, 5.0)          # the Arrowhead size's range (25% to 500%)


def head_scale(p):
    """A markup's Arrowhead size (props "head_size"): its heads' size against the size its
    line width gives (1 = that size), within HEAD_SCALES."""
    try:
        v = float(p.get("head_size", 1) or 1)
    except (TypeError, ValueError):
        return 1.0
    return min(HEAD_SCALES[1], max(HEAD_SCALES[0], v))


_M_LINE = re.compile(rb"^[-+.\d]+\s+[-+.\d]+\s+m$")
_ANY_PAINT = re.compile(rb"^[bBfFsS]\*?$")


def _scale_heads(doc, annot, scale, width):
    """A line's or callout's arrowheads (or other ends) scaled by scale about the end of the
    line each one is at (the owner, 23 Nov: "be able to change arrowhead sizes"). MuPDF
    draws a line markup's ends in its appearance after the line itself, each a path of its
    own, sized by the line's width: those paths are scaled, their lines as wide as before,
    and the markup's box grows to hold them. The PDF's line endings (/LE) stay, so other
    programs know what its ends are; one that draws the markup anew draws them at the size
    its width gives."""
    typ, val = doc.xref_get_key(annot.xref, "AP/N")
    if typ != "xref":
        return
    ap = int(val.split()[0])
    lines = doc.xref_stream(ap).split(b"\n")
    blocks = _path_blocks(lines)
    if len(blocks) < 2:
        return

    def pairs(i0, i1):
        nums = [float(x) for ln in lines[i0:i1] for x in _NUMBER.findall(ln.decode("latin-1"))]
        return [pymupdf.Point(nums[k], nums[k + 1]) for k in range(0, len(nums) - 1, 2)]
    path = pairs(*blocks[0])            # the line itself: its two ends
    if len(path) < 2:
        return
    ends = (path[0], path[-1])
    reach = 30 + 12 * max(1.0, float(width or 1))
    grown = None
    for i0, i1 in blocks[1:]:
        pts = pairs(i0, i1)
        if not pts:
            continue
        mid = pymupdf.Point(sum(q.x for q in pts) / len(pts), sum(q.y for q in pts) / len(pts))
        end = min(ends, key=lambda e: abs(e - mid))
        if abs(end - mid) > reach:      # (not one of its ends)
            continue
        for k in range(i0, i1):
            lines[k] = _scaled_pairs(lines[k], end, scale)
        for q in pts:
            q2 = end + (q - end) * scale
            grown = pymupdf.Rect(q2, q2) if grown is None else grown | q2
    if grown is None:
        return
    doc.update_stream(ap, b"\n".join(lines))
    pad = float(width or 0) / 2 + 1
    grown = grown + (-pad, -pad, pad, pad)
    for x, key in ((ap, "BBox"), (annot.xref, "Rect")):
        k, v = doc.xref_get_key(x, key)
        if k == "array":
            box = pymupdf.Rect([float(t) for t in v.strip("[]").split()]) | grown
            doc.xref_set_key(x, key, "[%g %g %g %g]" % tuple(box))


_NUMBER_B = re.compile(rb"[-+]?(?:\d+\.?\d*|\.\d+)")


def _scaled_pairs(line, about, scale):
    """A content line's numbers, taken as x y pairs, scaled by scale about the point about
    (each path operator's line holds whole pairs)."""
    return _mapped_pairs(line, lambda q: about + (q - about) * scale)


def _mapped_pairs(line, f):
    """A content line's numbers, taken as x y pairs, each pair put through f (a Point to a
    Point; each path operator's line holds whole pairs)."""
    nums = [float(m.group(0)) for m in _NUMBER_B.finditer(line)]
    out = []
    for k in range(0, len(nums) - 1, 2):
        q = f(pymupdf.Point(nums[k], nums[k + 1]))
        out += [q.x, q.y]
    it = iter(out)
    return _NUMBER_B.sub(lambda _m: ("%.3f" % next(it)).encode(), line)


def callout_knee(box, target):
    """Where a callout's leader meets its box: the middle of the box's side nearest target."""
    knees = [pymupdf.Point(box.x0, (box.y0 + box.y1) / 2),
             pymupdf.Point(box.x1, (box.y0 + box.y1) / 2),
             pymupdf.Point((box.x0 + box.x1) / 2, box.y0),
             pymupdf.Point((box.x0 + box.x1) / 2, box.y1)]
    return min(knees, key=lambda k: abs(k - target))


def _path_blocks(lines):
    """The paths of a content stream's lines: (first line, paint line) of each one that
    starts with  x y m  on a line of its own."""
    blocks, start = [], None
    for i, ln in enumerate(lines):
        t = ln.strip()
        if start is None and _M_LINE.match(t):
            start = i
        elif start is not None and _ANY_PAINT.match(t):
            blocks.append((start, i))
            start = None
    return blocks


def _draw_leaders(page, annot, model, width):
    """A callout's leaders after its first (the owner, 23 Nov: "add leaders to callouts", as
    Bluebeam's Add Leader), drawn in its appearance: a PDF callout has one leader (/CL),
    which MuPDF draws with its arrowhead. Each other one runs from its point to the middle of
    the box's side nearest it, with a copy of that arrowhead turned its way, so every head
    style and the Arrowhead size match; the markup's box grows to hold them. KanzonasPDF
    keeps them (KZProps "leaders"); another program that draws the callout anew from its
    settings shows the first leader only."""
    doc = page.parent
    typ, val = doc.xref_get_key(annot.xref, "AP/N")
    if typ != "xref":
        return
    ap = int(val.split()[0])
    lines = doc.xref_stream(ap).split(b"\n")
    blocks = _path_blocks(lines)
    if not blocks:
        return

    def pts(i0, i1):
        nums = [float(x) for ln in lines[i0:i1] for x in _NUMBER.findall(ln.decode("latin-1"))]
        return [pymupdf.Point(nums[k], nums[k + 1]) for k in range(0, len(nums) - 1, 2)]
    lead = pts(*blocks[0])
    if len(lead) < 2:
        return
    tip0, knee0 = lead[0], lead[-1]
    head = None
    if len(blocks) > 1:
        hp = pts(*blocks[1])
        if hp and min(abs(q - tip0) for q in hp) < 1:
            head = blocks[1]
    to_pdf = pdfcoords.to_pdf(page)
    box = pymupdf.Rect(model["rect"])
    a0 = math.atan2(knee0.y - tip0.y, knee0.x - tip0.x)
    added, grown = [], None
    for t in model["points"][1:]:
        tip, knee = pymupdf.Point(t) * to_pdf, callout_knee(box, t) * to_pdf
        added += [b"%.3f %.3f m" % (tip.x, tip.y), b"%.3f %.3f l" % (knee.x, knee.y), b"S"]
        new = [tip, knee]
        if head is not None:
            turn = math.atan2(knee.y - tip.y, knee.x - tip.x) - a0
            co, si = math.cos(turn), math.sin(turn)

            def f(q, tip=tip, co=co, si=si):
                d = q - tip0
                return pymupdf.Point(tip.x + d.x * co - d.y * si, tip.y + d.x * si + d.y * co)
            for k in range(head[0], head[1] + 1):
                added.append(_mapped_pairs(lines[k], f))
            new += [f(q) for q in pts(*head)]
        for q in new:
            grown = pymupdf.Rect(q, q) if grown is None else grown | q
    at = (head or blocks[0])[1] + 1
    lines[at:at] = added
    doc.update_stream(ap, b"\n".join(lines))
    pad = float(width or 0) / 2 + 1
    grown = grown + (-pad, -pad, pad, pad)
    for x, key in ((ap, "BBox"), (annot.xref, "Rect")):
        k, v = doc.xref_get_key(x, key)
        if k == "array":
            r = pymupdf.Rect([float(n) for n in v.strip("[]").split()]) | grown
            doc.xref_set_key(x, key, "[%g %g %g %g]" % tuple(r))


def _solid_ends(doc, annot):
    """A dashed PolyLine's ends drawn solid, as MuPDF draws a dashed Line's: its appearance
    keeps the dash for the arrowheads after the line (they came out dashed and blotchy)."""
    kind, val = doc.xref_get_key(annot.xref, "AP/N")
    if kind != "xref":
        return
    ap = int(val.split()[0])
    data = doc.xref_stream(ap) or b""
    k = data.find(b"\nS\n")
    if k >= 0:
        doc.update_stream(ap, data[:k + 3] + b"[] 0 d\n" + data[k + 3:])


def _draw_mid_arrow(page, annot, p, stroke, width):
    """Properties > Middle arrow: an arrow halfway along the line, drawn into its appearance
    (PDF line endings are at the ends only). Its box and the appearance's box grow alike, so
    the drawing isn't scaled. KanzonasPDF writes it again with each change; another program
    that draws the markup anew from its settings leaves it out."""
    doc = page.parent
    pts = [pymupdf.Point(q) for q in (annot.vertices or [])]
    wing = mid_arrow(pts, width, p.get("mid"), head_scale(p))
    if wing is None:
        return
    kind, val = doc.xref_get_key(annot.xref, "AP/N")
    if kind != "xref":
        return
    ap = int(val.split()[0])
    m = pdfcoords.to_pdf(page)
    q = [w * m for w in wing]
    rgb = stroke or (0, 0, 0)
    fill = p.get("mid") == "closed"
    path = b"[] 0 d %s RG %s%.3f %.3f m %.3f %.3f l %.3f %.3f l %s" % (
        b"%.4g %.4g %.4g" % tuple(rgb),
        (b"%.4g %.4g %.4g rg " % tuple(rgb)) if fill else b"",
        q[0].x, q[0].y, q[1].x, q[1].y, q[2].x, q[2].y, b"b" if fill else b"S")
    data = doc.xref_stream(ap) or b""
    end = data.rstrip().rfind(b"Q")
    data = (data[:end] + path + b"\n" + data[end:]) if end >= 0 else data + b"\n" + path
    doc.update_stream(ap, data)
    # (the box: as much bigger as the arrow and its line width need, in both)
    pad = float(width) / 2 + 1
    grown = pymupdf.Rect(q[0], q[0])
    for w in q[1:]:
        grown |= w
    grown = grown + (-pad, -pad, pad, pad)
    for key in ("BBox",):
        k, v = doc.xref_get_key(ap, key)
        if k == "array":
            box = pymupdf.Rect([float(t) for t in v.strip("[]").split()]) | grown
            doc.xref_set_key(ap, key, "[%g %g %g %g]" % tuple(box))
    k, v = doc.xref_get_key(annot.xref, "Rect")
    if k == "array":
        box = pymupdf.Rect([float(t) for t in v.strip("[]").split()]) | grown
        doc.xref_set_key(annot.xref, "Rect", "[%g %g %g %g]" % tuple(box))


def han_lang(doc, text):
    """The language to tag a text box, callout or signature placeholder with so MuPDF draws
    every Chinese character in it: "zh-CN" when its text has Chinese characters (also used in
    Japanese and Korean) and the document isn't set to Chinese, Japanese or Korean, else None.
    MuPDF picks the font for those characters by the language: with none (or Japanese), it
    takes one without the characters used only in simplified Chinese, which are left out
    (在此签名 came out as 在此名); simplified Chinese's has traditional characters, Japanese
    kanji, kana and hangul too. A document set to one of the three languages keeps its own."""
    if not any("\u3400" <= c <= "\u9fff" or "\uf900" <= c <= "\ufaff" for c in text):
        return None
    lang = doc.xref_get_key(doc.pdf_catalog(), "Lang")
    if lang[0] == "string" and lang[1].lower().startswith(("zh", "ja", "ko")):
        return None
    return "zh-CN"


def _tag_lang(annot, text):
    """Set han_lang on a text box, callout or placeholder before its look is made."""
    doc = annot.parent.parent
    lang = han_lang(doc, text)
    if lang:
        doc.xref_set_key(annot.xref, "Lang", pymupdf.get_pdf_str(lang))


def actual_text_span(text):
    """The start of a marked-content span whose ActualText is text (PDF 32000-1 14.9.4);
    EMC ends it. Copying and Find take the ActualText instead of the letters drawn."""
    return b"/Span <</ActualText <FEFF%s>>> BDC\n" % text.encode("utf-16-be").hex().upper().encode()


def text_for_flatten(doc, pages=None):
    """Before markups are burned into pages (None: all): put the text of each text box,
    callout and placeholder whose text Helvetica can't write around its drawing, as
    ActualText. MuPDF draws Arabic and Persian there as the joined letter shapes (lam as
    U+01C4): burned in, they copied as other characters and Find didn't find them. A
    drawing that already has ActualText is left alone (never one inside another: see
    text_guard)."""
    from .text_edit import _winansi_ok
    for pno in range(doc.page_count) if pages is None else pages:
        for xref, kind, *_ in doc[pno].annot_xrefs():
            if kind != pymupdf.PDF_ANNOT_FREE_TEXT:
                continue
            typ, text = doc.xref_get_key(xref, "Contents")
            ap = doc.xref_get_key(xref, "AP/N")
            if typ != "string" or not text.strip() or _winansi_ok(text) or ap[0] != "xref":
                continue
            x = int(ap[1].split()[0])
            stream = doc.xref_stream(x)
            if stream and b"ActualText" not in stream:
                doc.update_stream(x, actual_text_span(text) + stream + b"\nEMC\n")


def line_height(p):
    """A text box's or callout's line spacing (props "line_height"; 1: single)."""
    try:
        return min(5.0, max(0.5, float(p.get("line_height") or 1.0)))
    except (TypeError, ValueError):
        return 1.0


def laid_out_rich(text, p):
    """Whether a text box's or callout's text is laid out from rich text (_rich_look):
    letters written right to left, or a line spacing other than single."""
    return right_to_left.has_rtl(text) or abs(line_height(p) - 1.0) > 1e-6


def _rich_look(page, annot, text, boxed, p):
    """A text box's or callout's appearance laid out from rich text (right_to_left.rich_text)
    by a twin markup on a scratch page like this one, whose appearance this markup takes:
    for letters written right to left (Arabic, Persian, Hebrew...), as MuPDF's layout of a
    plain text box reads every line left to right (a Persian line's words came out in
    reverse order), each paragraph in its own direction, as it's typed; and for a line
    spacing other than single, which a plain text box has no setting for. Its text
    (/Contents) stays plain, as every other program reads it; one that draws it anew lays
    it out its own way. boxed: (its box, the add_freetext_annot settings it was made with);
    p: its props."""
    doc = page.parent
    scratch = pymupdf.open()
    try:
        sp = scratch.new_page(width=page.mediabox.width, height=page.mediabox.height)
        sp.set_mediabox(page.mediabox)
        sp.set_cropbox(page.cropbox)
        sp.set_rotation(page.rotation)
        kw = boxed[1]
        twin = sp.add_freetext_annot(boxed[0], text, richtext=True, **kw)
        scratch.xref_set_key(twin.xref, "RC", pymupdf.get_pdf_str(right_to_left.rich_text(
            text, kw["fontsize"], kw["text_color"], kw["fontname"], line_height(p))))
        lang = han_lang(doc, text)
        if lang:
            scratch.xref_set_key(twin.xref, "Lang", pymupdf.get_pdf_str(lang))
        if p.get("opacity", 1) < 1:
            twin.set_opacity(float(p["opacity"]))
        twin.update()
        kind, ref = scratch.xref_get_key(twin.xref, "AP/N")
        if kind != "xref":
            return          # (no appearance made: this markup keeps its own)
        mu = pymupdf.mupdf
        src = mu.pdf_document_from_fz_document(scratch)
        dst = mu.pdf_document_from_fz_document(doc)
        got = mu.pdf_graft_object(dst, mu.pdf_new_indirect(src, int(ref.split()[0]), 0))
        look = mu.pdf_to_num(got)
        doc.xref_set_key(annot.xref, "AP/N", "%d 0 R" % look)
        right_to_left.share_fonts(doc, look)    # (each layout embeds its fonts anew)
    finally:
        scratch.close()


def write(page, model):
    """Model -> new annotation on page. Returns the annotation."""
    kind, p = model["kind"], model["props"]
    stroke = to_rgb(p.get("stroke"))
    fill = to_rgb(p.get("fill"))
    width = float(p.get("width", 1))
    if stroke is None and kind in ("textbox", "callout", "rect", "ellipse", "polygon") + CLOSED_MEASURES:
        width = 0.0                          # "No border"
    text = model.get("text", "")

    markup = p.get("markup", "highlight") if kind == "comment" else kind
    if markup == "highlight":
        a = page.add_highlight_annot(model["quads"])
    elif markup == "underline":
        a = page.add_underline_annot(model["quads"])
    elif markup == "strikeout":
        a = page.add_strikeout_annot(model["quads"])
    elif markup == "squiggly":
        a = page.add_squiggly_annot(model["quads"])
    elif kind in ("rect", "ellipse") and turned(model):
        # PDF squares and circles can't be rotated: draw the turned outline as a polygon
        a = page.add_polygon_annot([(q.x, q.y) for q in outline(model)])
    elif kind == "rect":
        a = page.add_rect_annot(model["rect"])
    elif kind == "ellipse":
        a = page.add_circle_annot(model["rect"])
    elif kind == "arc" or (kind in ("line", "arrow") and model.get("bend") is not None):
        from . import curves            # (drawn along the curve: curves.py)
        a = page.add_polyline_annot([(q.x, q.y) for q in curves.path(model)])
    elif kind in ("line", "arrow"):
        a = page.add_line_annot(*model["points"][:2])
        start, end = _ends(kind, p)
        if start or end:
            a.set_line_ends(start, end)
    elif kind == "ink":
        a = page.add_ink_annot([[(q.x, q.y) for q in s] for s in model["strokes"]])
    elif kind in ("polygon",) + CLOSED_MEASURES:
        a = page.add_polygon_annot([(q.x, q.y) for q in model["points"]])
    elif kind == "m_length":
        a = page.add_line_annot(*model["points"][:2])
        a.set_line_ends(pymupdf.PDF_ANNOT_LE_BUTT, pymupdf.PDF_ANNOT_LE_BUTT)
    elif kind == "m_dim":
        # (a Line annotation that other viewers show as a dimension: dimensions.finish)
        a = page.add_line_annot(*model["points"][:2])
    elif kind == "m_radius":
        a = page.add_line_annot(*model["points"][:2])
        a.set_line_ends(pymupdf.PDF_ANNOT_LE_CIRCLE, pymupdf.PDF_ANNOT_LE_OPEN_ARROW)
    elif kind == "m_angle":
        a = page.add_polyline_annot([(q.x, q.y) for q in model["points"]])
    elif kind == "m_poly":
        a = page.add_polyline_annot([(q.x, q.y) for q in model["points"]])
    elif kind == "m_count":
        c = model["points"][0]
        a = page.add_circle_annot(pymupdf.Rect(c.x - 5, c.y - 5, c.x + 5, c.y + 5))
    elif kind == "dot":
        from . import dots
        a = page.add_circle_annot(dots.box(model))
    elif kind in ("polyline", "opencloud"):
        a = page.add_polyline_annot([(q.x, q.y) for q in model["points"]])
    elif kind == "callout":
        box, target = pymupdf.Rect(model["rect"]), model["points"][0]
        knee = callout_knee(box, target)
        boxed = (box, dict(fontsize=float(p.get("fontsize", 11)), fontname="helv",
                           text_color=to_rgb(p.get("text_color")) or (0, 0, 0),
                           fill_color=fill, border_width=width,
                           callout=((target.x, target.y), (knee.x, knee.y)),
                           line_end=HEADS.get(p.get("head"), HEADS["open"]),
                           rotate=(page.rotation + quarter(p)) % 360))
        a = page.add_freetext_annot(boxed[0], text, **boxed[1])
    elif kind == "stamp":
        from . import stamps
        label = p.get("label") or tr("APPROVED")
        if model.get("detail") is None and not label.startswith(stamps.FORM_PREFIX):
            model["detail"] = stamps.detail_line(model.get("author") or author(),
                                                 p.get("name", True), p.get("date", True))
        if label.startswith(stamps.IMAGE_PREFIX):
            png, _aspect = stamps.image_stamp(label[len(stamps.IMAGE_PREFIX):])
        elif label.startswith(stamps.FORM_PREFIX):
            png, _aspect = stamps.render_form(stamps.form_fields(label),
                                              (model.get("detail") or "").split("\n"),
                                              p.get("stroke") or "#c00000")
        else:
            png, _aspect = stamps.render(label, p.get("stroke") or "#c00000", model["detail"])
        if png is None:
            raise ValueError(tr("The stamp image is missing from the stamp library."))
        turn = page.rotation + angle(model)
        if turn % 360:
            # pre-rotate the image: undo the page's display rotation (so it reads upright)
            # and add the stamp's own rotation (Qt turns clockwise, ours is counterclockwise)
            from PySide6.QtCore import Qt as _Qt
            from PySide6.QtGui import QImage, QTransform
            from .signatures import qimage_to_png
            img = QImage.fromData(png).convertToFormat(QImage.Format_ARGB32)
            png = qimage_to_png(img.transformed(QTransform().rotate(-turn), _Qt.SmoothTransformation))
        a = page.add_stamp_annot(bounds(model), stamp=pymupdf.Pixmap(png))
    elif kind == "image":
        if model.get("img"):
            # reuse the image already in the file (moving / resizing never re-encodes it)
            a = page.add_stamp_annot(bounds(model), stamp=_PLACEHOLDER_PNG())
        else:
            a = page.add_stamp_annot(bounds(model), stamp=model["image_bytes"])
    elif kind == "redact":
        a = page.add_redact_annot(model["rect"], fill=(0, 0, 0))
        a.set_colors(stroke=(0.85, 0, 0))
    elif kind == "placeholder":
        who = p.get("for", "initials")
        a = page.add_freetext_annot(model["rect"], PLACEHOLDER_TEXT.get(who, PLACEHOLDER_TEXT["signature"]),
                                    fontsize=min(10.0, max(5.0, model["rect"].height * 0.4)),
                                    fontname="helv", text_color=(0.75, 0, 0),
                                    fill_color=(1, 1, 0.75), border_width=1, align=1,
                                    rotate=page.rotation)
    elif kind == "legend":
        # a stamp whose appearance is the legend's drawing (legend.draw, at the end)
        tl = pymupdf.Rect(model["rect"]).tl         # (its size comes from what it lists)
        a = page.add_stamp_annot(pymupdf.Rect(tl, tl + (20, 20)), stamp=0)
    elif kind == "attach":
        a = page.add_file_annot(model["rect"].tl, model["file_bytes"], model["filename"],
                                desc=text or model["filename"], icon=p.get("icon") or "Paperclip")
    elif kind == "note":
        a = page.add_text_annot(model["rect"].tl, text or " ", icon="Note")
    elif kind == "textbox":
        boxed = (model["rect"], dict(fontsize=float(p.get("fontsize", 11)),
                                     fontname=COMMENT_FONTS.get(p.get("font"), "helv"),
                                     text_color=to_rgb(p.get("text_color")) or (0, 0, 0),
                                     fill_color=fill, border_width=width,
                                     rotate=(page.rotation + quarter(p)) % 360))
        a = page.add_freetext_annot(boxed[0], text, **boxed[1])
    else:
        raise ValueError("unknown annotation kind " + kind)

    if kind not in ("textbox", "callout", "stamp", "image", "redact", "placeholder", "legend"):
        if kind in ("rect", "ellipse", "polygon") + CLOSED_MEASURES:
            # stroke [] = no outline at all (width 0 alone still draws a hairline)
            a.set_colors(stroke=stroke if stroke else [], fill=fill)
        elif kind == "m_count":
            a.set_colors(stroke=stroke, fill=stroke)
        elif kind == "dot":
            a.set_colors(stroke=stroke, fill=stroke if p.get("filled", True) else None)
        elif kind in LINE_KINDS and _filled_ends(p):
            a.set_colors(stroke=stroke, fill=stroke)
        elif kind == "m_dim":
            a.set_colors(stroke=stroke,
                         fill=stroke if p.get("head", "closed") in ("closed", "dot") else None)
        else:
            a.set_colors(stroke=stroke)
        if kind in ("rect", "ellipse", "polygon") and p.get("cloud"):
            a.set_border(width=width, clouds=2)
        elif kind in LINE_KINDS and dashes(p, width):
            a.set_border(width=width, dashes=dashes(p, width))
        elif kind in ("rect", "ellipse", "line", "arrow", "ink", "polygon", "polyline", "arc",
                      "opencloud", "m_length", "m_poly", "m_angle", "m_radius", "m_dim",
                      "dot") + CLOSED_MEASURES:
            a.set_border(width=width)
    if kind in ("textbox", "callout", "placeholder"):
        _tag_lang(a, PLACEHOLDER_TEXT.get(p.get("for", "initials"), PLACEHOLDER_TEXT["signature"])
                  if kind == "placeholder" else text)
    if p.get("opacity", 1) < 1:
        a.set_opacity(float(p["opacity"]))
    if text and kind not in ("textbox", "callout"):
        a.set_info(content=text)
    now = pymupdf.get_pdf_now()
    info = {"title": model.get("author") or author(), "modDate": now,
            "creationDate": model.get("created") or now}
    if model.get("subject"):
        info["subject"] = model["subject"]
    label_text = None
    if kind in MEASURES:
        from . import measure
        if kind == "m_count":
            label_text = str(model.get("n", 1))
            info["content"] = f"{p.get('group') or 'Count'} #{model.get('n', 1)}"
        else:
            label_text = measure.measure_text(kind, model["points"], page, props=p,
                                              holes=model.get("holes"))
            info["content"] = f"{LABELS[kind]}: " + label_text.replace("\n", ", ")
            if kind == "m_dim":
                # its caption (/Cap): other viewers that draw it anew show the length alone
                info["content"] = label_text
    if kind == "image":
        info["content"] = text or model.get("filename") or tr("Image")
    if kind == "redact":
        info["content"] = text or tr("Redaction (not applied yet)")
    if kind == "placeholder":
        info["content"] = PLACEHOLDER_TEXT.get(p.get("for"), PLACEHOLDER_TEXT["signature"]).capitalize()
    if kind == "stamp":
        from . import stamps
        label = p.get("label") or ""
        if label.startswith(stamps.FORM_PREFIX):
            # a fill-in stamp reads "PO # PO-4471, Date ordered 10/26/2026"
            values = (model.get("detail") or "").split("\n")
            info["content"] = ", ".join(
                f"{name} {values[k] if k < len(values) else ''}".strip()
                for k, name in enumerate(stamps.form_fields(label)))
        else:
            info["content"] = label.replace(stamps.IMAGE_PREFIX, "") + \
                (f" ({model['detail']})" if model.get("detail") else "")
    a.set_info(**info)
    if kind == "comment" and model.get("quads"):
        anchor = pymupdf.Rect()
        for q in model["quads"]:
            anchor |= q.rect
        a.set_popup(_popup_rect(page, anchor))
        a.set_open(False)
    a.update(blend_mode=BLENDS.get(p.get("blend")))
    if kind in ("textbox", "callout") and laid_out_rich(text, p):
        _rich_look(page, a, text, boxed, p)
    if kind in LINE_KINDS and (kind in ("polyline", "arc") or model.get("bend") is not None):
        # a bent line's or a polyline's ends: set after update (PyMuPDF's update adds a
        # second, smaller head of its own to a PolyLine) and drawn by MuPDF, as a straight
        # line's are
        start, end = _ends(kind, p)
        if start or end:
            a.set_line_ends(start, end)
            pymupdf.mupdf.pdf_update_annot(a.this)
            if dashes(p, width):
                _solid_ends(page.parent, a)
    if kind in LINE_KINDS + ("callout",) and head_scale(p) != 1:
        _scale_heads(page.parent, a, head_scale(p), width)
    if kind in LINE_KINDS and p.get("mid") in ("open", "closed"):
        _draw_mid_arrow(page, a, p, stroke, width)
    if kind in CUT_KINDS and model.get("holes"):
        _draw_holes(page, a, model["holes"])

    doc = page.parent
    if kind in ("textbox", "callout") and width > 0 and stroke:
        _recolor_textbox_border(doc, a, stroke)
    store = {"kind": kind, "props": p}
    if kind == "callout":
        store["geom"] = {"box": list(model["rect"]), "target": list(model["points"][0])}
        if len(model["points"]) > 1:
            store["geom"]["leaders"] = [c for q in model["points"][1:] for c in (q.x, q.y)]
            _draw_leaders(page, a, model, width)
    elif kind == "stamp":
        store["geom"] = {"detail": model.get("detail") or ""}
        if turned(model):
            store["geom"]["box"] = list(model["rect"])
    elif kind == "image":
        store["geom"] = {"img": _image_appearance(page, a, model), "box": list(model["rect"])}
    elif kind in ("rect", "ellipse", "placeholder", "textbox"):
        # keep the exact box: the PDF rect grows by the border width (would creep on edits)
        store["geom"] = {"box": list(model["rect"])}
    elif kind == "m_count":
        store["geom"] = {"at": list(model["points"][0]), "n": model.get("n", 1)}
    elif kind == "dot":
        store["geom"] = {"at": list(model["points"][0])}
    elif kind == "arc":
        store["geom"] = {"pts": [c for q in model["points"][:3] for c in (q.x, q.y)]}
    elif kind == "m_dim":               # (its third point kept halfway along its line)
        from . import dimensions
        store["geom"] = {"pts": [c for q in dimensions.normalized(model["points"])
                                 for c in (q.x, q.y)]}
    elif kind in ("line", "arrow") and model.get("bend") is not None:
        store["geom"] = {"bend": list(pymupdf.Point(model["bend"]))}
    elif kind == "opencloud":
        from . import clouds
        store["geom"] = {"cloud": clouds.cloud_of(model), "sides": bool(model.get("sides"))}
    elif kind == "polyline" and model.get("sides"):
        store["geom"] = {"sides": True}
    if kind in CUT_KINDS and model.get("holes"):
        store["geom"] = {"holes": [[c for q in h for c in (q.x, q.y)]
                                   for h in model["holes"]]}
    doc.xref_set_key(a.xref, KZ_KEY, pymupdf.get_pdf_str(json.dumps(store)))
    keep = (pymupdf.PDF_ANNOT_IS_LOCKED if model.get("locked") else 0) | \
        (pymupdf.PDF_ANNOT_IS_HIDDEN if model.get("hidden") else 0)
    if keep:
        a.set_flags((a.flags or 0) | keep)
    if kind == "m_radius":
        from . import measure
        measure.add_circle(page, a, model["points"][0], model["points"][1], stroke or (0, 0, 0),
                           width)
    if kind == "m_dim":
        from . import dimensions
        dimensions.finish(page, a, model)
    if label_text:
        from . import measure
        if kind == "m_dim":
            anchor, lab_angle = dimensions.label_place(model["points"], page,
                                                       float(p.get("fontsize", 9)),
                                                       p.get("width", 1))
        else:
            anchor, lab_angle = measure.label_anchor(kind, model["points"], page)
        measure.add_label(page, a, label_text, anchor, float(p.get("fontsize", 9)),
                          stroke or (0, 0, 0), lab_angle)
        if kind == "m_poly":
            # each drop or rise named at its point (measure.drops_m)
            unit = measure.get_scale(page)[1]
            for k, metres in measure.drops_m(p, len(model["points"])):
                q = model["points"][k]
                measure.add_label(page, a, tr("Drop {length}").format(
                    length=measure.fmt_length(metres, unit)), pymupdf.Point(q.x, q.y - 10),
                    float(p.get("fontsize", 9)), stroke or (0, 0, 0), 0.0)
    if kind == "dot":
        from . import dots
        dots.draw(page, a, model)
    if kind == "opencloud":
        from . import clouds
        clouds.appearance(page, a, model)       # (last: a setter after it would undo it)
    if p.get("fill") and _fraction(p.get("fill_opacity", 1)) < 1:
        _fill_opacity(doc, a, _fraction(p.get("opacity", 1)), _fraction(p["fill_opacity"]),
                      box_only=kind in ("textbox", "callout"))
    if kind == "legend":
        from . import legend
        doc.xref_set_key(a.xref, "NM", pymupdf.get_pdf_str(legend.new_name()))
        doc.xref_set_key(a.xref, "Name", "/KZLegend")
        doc.xref_set_key(a.xref, "Rotate", "null")
        doc.xref_set_key(a.xref, "C", "null")       # (a stamp's color: the legend has none)
        legend.draw(page, a.xref, model)        # (last: a setter after it would undo it)
    return a


_PAINT_LINE = re.compile(rb"^(b|B|f|F|s|S)\*?$", re.M)
_FILL_PAINT = re.compile(rb"^[bBfF]\*?$")
_PATH_PART = re.compile(rb"^(?:[-+.\d]+\s+)*(?:m|l|c|v|y|re|h)$")
_COLOR_SET = re.compile(rb"^(?:[-+.\d]+\s+)*(?:rg|RG|g|G|k|K)$")


def _fill_opacity(doc, annot, opacity, fill_opacity, box_only=False):
    """The markup's fill (its box or shape: the first thing its appearance fills) drawn at
    opacity x fill opacity, its outline and text at its opacity (the owner, 23 Nov: "usually
    only the fill changes"). The fill's path and painting are put in a graphics state of
    their own; its outline's opacity (CA) is the markup's, so a shape filled and outlined
    in one step (b) keeps its outline as it was. The markup's own /CA stays the whole
    markup's opacity: a viewer that draws the markup anew from it shows the fill as solid
    as the outline."""
    typ, val = doc.xref_get_key(annot.xref, "AP/N")
    if typ != "xref":
        return
    ap = int(val.split()[0])
    lines = doc.xref_stream(ap).split(b"\n")
    # (box_only, a text box's or callout's: its box, a rectangle; a callout's closed arrowhead,
    # filled before it, is part of its line)
    paint = next((i for i, ln in enumerate(lines) if _FILL_PAINT.match(ln.strip()) and
                  (not box_only or (i and lines[i - 1].strip().endswith(b" re")))), None)
    if paint is None:
        return
    j = paint - 1
    while j >= 0 and _COLOR_SET.match(lines[j].strip()):    # (PyMuPDF sets a polygon's
        j -= 1                                              # fill color between path and paint)
    start = None
    while j >= 0 and _PATH_PART.match(lines[j].strip()):
        start = j
        j -= 1
    if start is None:
        return
    lines[start:paint + 1] = [b"q /KZFill gs"] + lines[start:paint + 1] + [b"Q"]
    doc.xref_set_key(ap, "Resources/ExtGState/KZFill",
                     "<</Type/ExtGState/CA %.4g/ca %.4g>>" % (opacity, opacity * fill_opacity))
    doc.update_stream(ap, b"\n".join(lines))


def _draw_holes(page, annot, holes):
    """An Area's or Volume's cut-outs drawn in its appearance: each one a closed outline in
    the same path as the area's, painted even-odd, so its fill leaves them out and its outline
    goes round them. Other PDF viewers show this drawing (the PDF's own polygon has no
    holes; one that draws the polygon anew shows it without them), and the comment's
    net value."""
    doc = page.parent
    typ, val = doc.xref_get_key(annot.xref, "AP/N")
    if typ != "xref":
        return
    ap = int(val.split()[0])
    data = doc.xref_stream(ap)
    m = _PAINT_LINE.search(data)
    first = data.find(b" m\n")
    close = data.rfind(b"\nh\n", 0, m.start()) if m else -1
    if not m or first < 0 or close < first:
        return
    to_pdf = pdfcoords.to_pdf(page)
    sub = []
    for h in holes:
        pts = [pymupdf.Point(q) * to_pdf for q in h]
        sub.append("%.3f %.3f m\n" % (pts[0].x, pts[0].y) +
                   "".join("%.3f %.3f l\n" % (q.x, q.y) for q in pts[1:]) + "h")
    at = close + len(b"\nh\n")
    paint = m.group(1)
    star = paint if paint in (b"s", b"S") else paint + b"*"
    data = data[:at] + "\n".join(sub).encode() + b"\n" + data[at:m.start()] + star + \
        data[m.end():]
    doc.update_stream(ap, data)


# ---- images ------------------------------------------------------------------------
_PLACEHOLDER = []


def _PLACEHOLDER_PNG():
    if not _PLACEHOLDER:
        pm = pymupdf.Pixmap(pymupdf.csRGB, (0, 0, 1, 1), False)
        _PLACEHOLDER.append(pm.tobytes("png"))
    return _PLACEHOLDER[0]


def _image_appearance(page, a, model):
    """Point the stamp's appearance at the image object (an existing one when the image is
    being moved / resized) and draw it turned by the page and markup rotation without
    resampling. Returns the image object's xref."""
    doc = page.parent
    ap = int(doc.xref_get_key(a.xref, "AP/N")[1].split()[0])
    typ, val = doc.xref_get_key(ap, "Resources/XObject/I")
    img = int(model["img"]) if model.get("img") else int(val.split()[0])
    doc.xref_set_key(ap, "Resources/XObject/I", f"{img} 0 R")
    # the image box as seen on screen, turned by the page's display rotation
    r = pymupdf.Rect(model["rect"])
    w, h = (r.height, r.width) if page.rotation in (90, 270) else (r.width, r.height)
    turn = math.radians(page.rotation + angle(model))
    b = bounds(model)
    W, H = b.width, b.height
    co, si = math.cos(turn), math.sin(turn)
    e = W / 2 - (w / 2 * co - h / 2 * si)
    f = H / 2 - (w / 2 * si + h / 2 * co)
    doc.xref_set_key(ap, "BBox", f"[0 0 {W:.4f} {H:.4f}]")
    # PyMuPDF shrinks a stamp's Rect to the picture's proportions: use the real box
    pr = (b * pdfcoords.to_pdf(page)).normalize()
    doc.xref_set_key(a.xref, "Rect", f"[{pr.x0:.4f} {pr.y0:.4f} {pr.x1:.4f} {pr.y1:.4f}]")
    # its opacity: the appearance is written anew here, so the transparency PyMuPDF put into
    # it is put back (the markup's /CA alone isn't drawn by MuPDF, nor by every viewer)
    try:
        alpha = float(model["props"].get("opacity", 1))
    except (TypeError, ValueError):
        alpha = 1.0
    gs = ""
    if 0 <= alpha < 1:
        doc.xref_set_key(ap, "Resources/ExtGState/KZa",
                         f"<</Type/ExtGState/CA {alpha:.4g}/ca {alpha:.4g}>>")
        gs = "/KZa gs "
    else:
        doc.xref_set_key(ap, "Resources/ExtGState", "null")
    doc.update_stream(ap, (f"q {gs}{w * co:.5f} {w * si:.5f} {-h * si:.5f} {h * co:.5f} "
                           f"{e:.4f} {f:.4f} cm /I Do Q\n").encode())
    # keep a direct reference so the image survives even if the appearance is rebuilt
    doc.xref_set_key(a.xref, "KZImage", f"{img} 0 R")
    return img


def image_bytes(doc, xref):
    """Encoded image (PNG/JPEG...) of an image object, for saving it back out."""
    info = doc.extract_image(xref)
    if not info.get("smask"):
        return info["image"], info.get("ext", "png")
    pm = pymupdf.Pixmap(pymupdf.Pixmap(info["image"]), pymupdf.Pixmap(doc.extract_image(info["smask"])["image"]))
    return pm.tobytes("png"), "png"


def _fraction(v):
    """An opacity (0 to 1) from a markup's props; 1 when it isn't a number."""
    try:
        return min(1.0, max(0.0, float(v)))
    except (TypeError, ValueError):
        return 1.0


# ---- rotation --------------------------------------------------------------------
def angle(model):
    try:
        return float(model["props"].get("rotation") or 0) % 360
    except (TypeError, ValueError):
        return 0.0


FIT_KINDS = ("textbox", "callout")


def fits_text(model):
    """True for a text box or callout whose box follows its text (props "fit")."""
    return model["kind"] in FIT_KINDS and bool(model["props"].get("fit"))


def _laid_out(page, model):
    """(r, rr, tb, along_y, pad) for a text box or callout's text laid out as MuPDF lays it
    out: r its box, rr that box in a scratch page made very long along its lines' stacking
    (so all the text fits), tb the box of its letters there, along_y whether its lines stack
    down the box (level text) or across it, pad its border and margin. None when it has no
    text or isn't as wide as one letter. About 2 ms."""
    r = pymupdf.Rect(model["rect"])
    p = model["props"]
    text = model.get("text") or ""
    if not text.strip():
        return None
    t = (page.rotation + quarter(p)) % 360
    along_y = t in (0, 180)             # (the lines stack down the box, or across it)
    if (r.width if along_y else r.height) < 4:
        return None
    size = float(p.get("fontsize", 11) or 11)
    bw = float(p.get("width", 1) or 0) if to_rgb(p.get("stroke")) is not None else 0.0
    font = COMMENT_FONTS.get(p.get("font"), "helv") if model["kind"] == "textbox" else "helv"
    big, tall = 14000.0, 5000.0
    dx, dy = big / 2 - (r.x0 + r.x1) / 2, big / 2 - (r.y0 + r.y1) / 2
    rr = r + (dx, dy, dx, dy)
    rr = pymupdf.Rect(rr.x0, rr.y0 - tall, rr.x1, rr.y1 + tall) if along_y else \
        pymupdf.Rect(rr.x0 - tall, rr.y0, rr.x1 + tall, rr.y1)
    d = pymupdf.open()
    try:
        pg = d.new_page(width=big, height=big)
        rich = laid_out_rich(text, p)           # (laid out as it's drawn: write)
        a = pg.add_freetext_annot(rr, text, fontsize=size, fontname=font, text_color=(0, 0, 0),
                                  border_width=bw, rotate=t, richtext=rich)
        if rich:
            d.xref_set_key(a.xref, "RC", pymupdf.get_pdf_str(
                right_to_left.rich_text(text, size, (0, 0, 0), font, line_height(p))))
        lang = han_lang(page.parent, text)       # (laid out with the letters it will show)
        if lang:
            d.xref_set_key(a.xref, "Lang", pymupdf.get_pdf_str(lang))
        a.update()
        del a
        d.bake(annots=True)
        tb = pymupdf.Rect()
        for b in d[0].get_text("dict")["blocks"]:
            if b.get("type") == 0:
                for ln in b["lines"]:
                    for sp in ln["spans"]:
                        if sp["text"].strip():
                            tb |= pymupdf.Rect(sp["bbox"])
    finally:
        d.close()
    if tb.is_empty:
        return None
    return r, rr, tb, along_y, bw + 3.0


def fitted_rect(page, model, pad=None, tight=False):
    """The box (model "rect") a text box or callout needs to show all of its text at its
    width, as MuPDF lays it out (issue #90, as Bluebeam's callouts grow with their text):
    the side its text starts from stays, the far one moves (the box's bottom, as shown, for
    level text). With tight, also as narrow as its longest line (Fit box to text): the lines
    break where they did. The box as it is when it has no text or isn't as wide as one
    letter."""
    got = _laid_out(page, model)
    if got is None:
        return pymupdf.Rect(model["rect"])
    r, rr, tb, along_y, own = got
    pad = own if pad is None else pad
    if along_y:
        if tb.y0 - rr.y0 <= rr.y1 - tb.y1:          # (from the top down)
            out = pymupdf.Rect(r.x0, r.y0, r.x1, r.y0 + (tb.y1 - rr.y0) + pad)
        else:
            out = pymupdf.Rect(r.x0, r.y1 - (rr.y1 - tb.y0) - pad, r.x1, r.y1)
        if tight:
            # its lines start from one side (left, or right turned upside down), as far in
            # as the margin it keeps on the other: a point more, so none breaks again
            if tb.x0 - rr.x0 <= rr.x1 - tb.x1:
                out.x1 = min(r.x1, tb.x1 - rr.x0 + (tb.x0 - rr.x0) + 1 + r.x0)
            else:
                out.x0 = max(r.x0, r.x1 - (rr.x1 - tb.x0) - (rr.x1 - tb.x1) - 1)
        return out
    if tb.x0 - rr.x0 <= rr.x1 - tb.x1:
        out = pymupdf.Rect(r.x0, r.y0, r.x0 + (tb.x1 - rr.x0) + pad, r.y1)
    else:
        out = pymupdf.Rect(r.x1 - (rr.x1 - tb.x0) - pad, r.y0, r.x1, r.y1)
    if tight:
        if tb.y0 - rr.y0 <= rr.y1 - tb.y1:
            out.y1 = min(r.y1, tb.y1 - rr.y0 + (tb.y0 - rr.y0) + 1 + r.y0)
        else:
            out.y0 = max(r.y0, r.y1 - (rr.y1 - tb.y0) - (rr.y1 - tb.y1) - 1)
    return out


def text_fitted_to_box(page, model):
    """model with its font size the largest at which all its text shows in its box as it is
    (Fit text to box), to a tenth of a point, between 1 and 400 points; model itself when it
    has no text."""
    if not (model.get("text") or "").strip():
        return model
    r = pymupdf.Rect(model["rect"])

    def fits(size):
        m = copy(model)
        m["props"]["fontsize"] = size
        got = _laid_out(page, m)
        if got is None:
            return True
        _r, rr, tb, along_y, pad = got
        if along_y:
            # every line inside the box across (a word longer than it runs past), and all
            # of them down it
            return tb.width + 2 * (tb.x0 - rr.x0 if tb.x0 - rr.x0 <= rr.x1 - tb.x1
                                   else rr.x1 - tb.x1) <= rr.width + 0.01 and \
                fitted_rect(page, m).height <= r.height + 0.01
        return tb.height + 2 * (tb.y0 - rr.y0 if tb.y0 - rr.y0 <= rr.y1 - tb.y1
                                else rr.y1 - tb.y1) <= rr.height + 0.01 and \
            fitted_rect(page, m).width <= r.width + 0.01
    lo, hi = 1.0, 400.0
    if not fits(lo):
        lo = hi = 1.0
    while hi - lo > 0.1:
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if fits(mid) else (lo, mid)
    m = copy(model)
    m["props"]["fontsize"] = round(int(lo * 10) / 10, 1)
    m["props"]["fit"] = False           # (the box stays: the text follows it)
    return m


def fitted(page, model):
    """model with its box fitted to its text (fitted_rect) when it follows its text, else
    model itself."""
    if not fits_text(model):
        return model
    r = fitted_rect(page, model)
    if r == pymupdf.Rect(model["rect"]):
        return model
    m = copy(model)
    m["rect"] = r
    return m


def quarter(props):
    """Text box rotation, snapped to 0/90/180/270."""
    try:
        return int(round(float(props.get("rotation") or 0) / 90.0)) * 90 % 360
    except (TypeError, ValueError):
        return 0


def turned(model):
    """A box shape drawn rotated (its model keeps the unrotated box)."""
    return model["kind"] in ("rect", "ellipse", "stamp", "image") and abs(angle(model)) > 1e-6 \
        and abs(angle(model) - 360) > 1e-6


def rotate_point(q, c, deg):
    """Turn point q around c by deg, counterclockwise on screen (y grows downward)."""
    r = math.radians(deg)
    co, si = math.cos(r), math.sin(r)
    dx, dy = q.x - c.x, q.y - c.y
    return pymupdf.Point(c.x + dx * co + dy * si, c.y - dx * si + dy * co)


def outline(model, steps=72):
    """Turned outline of a rect / ellipse / stamp box as a list of points."""
    r = pymupdf.Rect(model["rect"])
    c = pymupdf.Point((r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2)
    if model["kind"] == "ellipse":
        rx, ry = r.width / 2, r.height / 2
        pts = [pymupdf.Point(c.x + rx * math.cos(2 * math.pi * k / steps),
                             c.y + ry * math.sin(2 * math.pi * k / steps)) for k in range(steps)]
    else:
        pts = [r.tl, r.tr, r.br, r.bl]
    return [rotate_point(q, c, angle(model)) for q in pts]


def rotated(model, new_angle):
    """Copy of the model turned to new_angle degrees (point shapes turn around their center)."""
    m = copy(model)
    if model["kind"] not in ROTATABLE:
        return m
    new_angle = float(new_angle) % 360
    if model["kind"] in QUARTER_TURNS:
        new_angle = int(round(new_angle / 90.0)) * 90 % 360
    delta = new_angle - angle(model)
    m["props"]["rotation"] = round(new_angle, 2)
    if model["kind"] in POINTED or model["kind"] == "ink":
        c = bounds(model)
        c = pymupdf.Point((c.x0 + c.x1) / 2, (c.y0 + c.y1) / 2)
        if "points" in m:
            m["points"] = [rotate_point(q, c, delta) for q in m["points"]]
        if "strokes" in m:
            m["strokes"] = [[rotate_point(q, c, delta) for q in s] for s in m["strokes"]]
        if m.get("bend") is not None:
            m["bend"] = rotate_point(m["bend"], c, delta)
    return m


# ---- geometry edits on a model -------------------------------------------------
def bounds(model):
    """Rect that the selection handles act on."""
    if turned(model):
        pts = outline(model)
        r = pymupdf.Rect(pts[0], pts[0])
        for q in pts[1:]:
            r |= q
        return r
    if model["kind"] in POINTED:
        # (a curve's box is kept: each paint asks for every selected markup's box, and an
        # arc or a bent line has hundreds of points)
        if model["kind"] == "m_dim":
            from . import dimensions
            return _points_box(dimensions.path(model["points"]))
        if model["kind"] == "dot":
            from . import dots
            return dots.box(model)
        if model["kind"] == "arc" or model.get("bend") is not None:
            bend = model.get("bend")
            return pymupdf.Rect(_curve_box(
                model["kind"], tuple((q[0], q[1]) for q in model["points"]),
                None if bend is None else (bend[0], bend[1])))
        return _points_box(model["points"])
    if model["kind"] == "ink":
        pts = [q for s in model["strokes"] for q in s]
        r = pymupdf.Rect(pts[0], pts[0])
        for q in pts[1:]:
            r |= q
        return r
    if model["kind"] in MARKUP:
        r = pymupdf.Rect()
        for q in model["quads"]:
            r |= q.rect
        return r
    return pymupdf.Rect(model["rect"])


def _points_box(pts):
    xs = [q[0] for q in pts]
    ys = [q[1] for q in pts]
    return pymupdf.Rect(min(xs), min(ys), max(xs), max(ys))


@functools.lru_cache(maxsize=4096)
def _curve_box(kind, points, bend):
    """(x0, y0, x1, y1) of an arc's or a bent line's curve."""
    model = {"kind": kind, "points": [pymupdf.Point(q) for q in points],
             "bend": None if bend is None else pymupdf.Point(bend)}
    return tuple(_points_box(path_points(model)))


def movable(model):
    return model["kind"] not in MARKUP


def text_editable(model):
    """Edit text... can change the markup's text. A measurement's, a stamp's and a sign-here
    placeholder's text is made from what they are (a fill-in stamp's values can change)."""
    kind = model["kind"]
    if kind == "stamp":
        from . import stamps
        return (model["props"].get("label") or "").startswith(stamps.FORM_PREFIX)
    return kind not in MEASURES + ("placeholder", "field", "legend")


def copy(model):
    m = dict(model)
    m["props"] = dict(model["props"])
    if model["kind"] == "callout" and "points" in m:
        m["points"] = [pymupdf.Point(q) for q in m["points"]]
    if "rect" in m:
        m["rect"] = pymupdf.Rect(m["rect"])
    if "points" in m:
        m["points"] = [pymupdf.Point(q) for q in m["points"]]
    if "strokes" in m:
        m["strokes"] = [[pymupdf.Point(q) for q in s] for s in m["strokes"]]
    if "holes" in m:
        m["holes"] = [[pymupdf.Point(q) for q in h] for h in m["holes"]]
    if m.get("bend") is not None:
        m["bend"] = pymupdf.Point(m["bend"])
    if isinstance(m.get("cloud"), dict):
        m["cloud"] = {k: list(v) if isinstance(v, list) else v for k, v in m["cloud"].items()}
    return m


def path_points(model):
    """The line a point-based markup draws (along the curve for an arc or a bent line; a
    dimension's extension lines and dimension line)."""
    if model["kind"] == "m_dim":
        from . import dimensions
        return dimensions.path(model["points"])
    if model["kind"] == "arc" or model.get("bend") is not None:
        from . import curves
        return curves.path(model)
    return model["points"]


def bent(model, grip, straight=0.0):
    """Copy of a line or arrow with its middle grip moved to grip: it bends to pass through
    grip, or is straight again when grip is within `straight` of the straight line."""
    from . import curves
    m = copy(model)
    a, b = m["points"][:2]
    if curves.seg_distance(grip, a, b) <= straight:
        m.pop("bend", None)
    else:
        m["bend"] = pymupdf.Point(grip)
    return m


def moved(model, delta):
    m = copy(model)
    if "rect" in m:
        m["rect"] = m["rect"] + (delta.x, delta.y, delta.x, delta.y)
    if "points" in m:
        m["points"] = [q + delta for q in m["points"]]
    if "strokes" in m:
        m["strokes"] = [[q + delta for q in s] for s in m["strokes"]]
    if "holes" in m:
        m["holes"] = [[q + delta for q in h] for h in m["holes"]]
    if m.get("bend") is not None:
        m["bend"] = m["bend"] + delta
    return m


def transformed(model, mat):
    """Copy of the markup under mat (a Matrix in page coordinates: a CAD tab Move, Rotate,
    Scale, Mirror or Align). Lines, polygons, clouds, ink and measurements follow it exactly;
    a box (rectangle, ellipse, stamp, picture, text box...) goes by its center, its size and
    its turn (a picture or stamp keeps reading the right way round when mirrored; text boxes
    and callouts turn in quarter turns). Highlighted words' quads only move."""
    mat = pymupdf.Matrix(mat)
    m = copy(model)
    if "points" in m:
        m["points"] = [pymupdf.Point(q) * mat for q in m["points"]]
    if m.get("bend") is not None:
        m["bend"] = pymupdf.Point(m["bend"]) * mat
    if "strokes" in m:
        m["strokes"] = [[pymupdf.Point(q) * mat for q in s] for s in m["strokes"]]
    if "holes" in m:
        m["holes"] = [[pymupdf.Point(q) * mat for q in h] for h in m["holes"]]
    if "quads" in m:
        d = pymupdf.Point(mat.e, mat.f)
        m["quads"] = [pymupdf.Quad(q.ul + d, q.ur + d, q.ll + d, q.lr + d) for q in m["quads"]]
    if model["kind"] == "opencloud" and mat.a * mat.d - mat.b * mat.c < 0:
        # mirrored: its bumps go to the other side of the way its points run (so they stay
        # where the mirror puts them, outside)
        from . import clouds
        m["cloud"] = clouds.cloud_of(m)
        m["cloud"]["flip"] = not m["cloud"]["flip"]
    if "rect" in m:
        r = pymupdf.Rect(m["rect"])
        c = pymupdf.Point((r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2) * mat
        sx, sy = math.hypot(mat.a, mat.b), math.hypot(mat.c, mat.d)
        if model["kind"] in POINTED or model["kind"] == "ink":
            sx = sy = 1.0               # (a box kept with the points: they say where it is)
        w, h = r.width * sx, r.height * sy
        turn = math.degrees(math.atan2(mat.b, mat.a))          # clockwise on screen
        mirrored = mat.a * mat.d - mat.b * mat.c < 0
        a = angle(model)
        if mirrored:
            # a mirror image of a box is the same box turned: of the two turns that give it,
            # the one nearer upright, so stamps, pictures and text keep reading the right way
            new = min(((-a - turn) % 360, (-a - turn + 180) % 360),
                      key=lambda x: min(x, 360 - x))
        else:
            new = (a - turn) % 360
        if model["kind"] in ("rect", "ellipse"):
            new %= 180                  # (turned half round, they're the same shape)
        if model["kind"] in QUARTER_TURNS:
            # text boxes and callouts turn in quarter turns; a quarter turn turns their box
            q = int(round((new - a) / 90.0)) % 4
            new = int(round(new / 90.0)) * 90 % 360
            if q % 2:
                w, h = h, w
        if model["kind"] in ROTATABLE + QUARTER_TURNS and \
                model["kind"] not in POINTED + ("ink",) and abs(new - a) > 1e-6:
            m["props"]["rotation"] = round(new, 2) if model["kind"] not in QUARTER_TURNS \
                else new
        m["rect"] = pymupdf.Rect(c.x - w / 2, c.y - h / 2, c.x + w / 2, c.y + h / 2)
        if model["kind"] == "legend" and abs(sx * sy - 1) > 1e-6:
            # (scaled: its text with it, as when its box is resized)
            size = float(m["props"].get("fontsize") or 9)
            m["props"]["fontsize"] = round(max(4.0, min(144.0, size * math.sqrt(sx * sy))), 1)
    return m


def page_turned(model, turn):
    """Copy of the markup for a page turned `turn` degrees (a multiple of 90) less than the
    one it was copied from, so it looks the same on screen there: its points and box turn
    with the page (a box's sides swap on a quarter turn). Its own turn is kept: a markup's
    rotation is counted from the page as shown (see write)."""
    turn = int(round(turn / 90.0)) * 90 % 360
    m = copy(model)
    if not turn:
        return m
    mat = pymupdf.Matrix(turn)
    if "points" in m:
        m["points"] = [pymupdf.Point(q) * mat for q in m["points"]]
    if m.get("bend") is not None:
        m["bend"] = pymupdf.Point(m["bend"]) * mat
    if "strokes" in m:
        m["strokes"] = [[pymupdf.Point(q) * mat for q in s] for s in m["strokes"]]
    if "holes" in m:
        m["holes"] = [[pymupdf.Point(q) * mat for q in h] for h in m["holes"]]
    if "quads" in m:
        m["quads"] = [pymupdf.Quad(q) * mat for q in m["quads"]]
    if "rect" in m:
        r = pymupdf.Rect(m["rect"])
        c = pymupdf.Point((r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2) * mat
        w, h = (r.height, r.width) if turn in (90, 270) else (r.width, r.height)
        m["rect"] = pymupdf.Rect(c.x - w / 2, c.y - h / 2, c.x + w / 2, c.y + h / 2)
    return m


def resized(model, new_rect):
    """Fit the annotation to new_rect (boxes directly, ink and lines by scaling)."""
    m = copy(model)
    old = bounds(model)
    new_rect = pymupdf.Rect(new_rect).normalize()
    if turned(m):
        # fit the turned box so its outline's bounding box becomes new_rect
        r = pymupdf.Rect(m["rect"])
        rad = math.radians(angle(m))
        c, s_ = abs(math.cos(rad)), abs(math.sin(rad))
        W, H = new_rect.width, new_rect.height
        det = c * c - s_ * s_
        if abs(det) > 0.2:
            w, h = (W * c - H * s_) / det, (H * c - W * s_) / det
        else:                              # near 45 degrees: scale evenly
            k = ((W / old.width if old.width else 1) + (H / old.height if old.height else 1)) / 2
            w, h = r.width * k, r.height * k
        w, h = max(w, 2), max(h, 2)
        cx, cy = (new_rect.x0 + new_rect.x1) / 2, (new_rect.y0 + new_rect.y1) / 2
        m["rect"] = pymupdf.Rect(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2)
        return m
    if m["kind"] == "legend":
        # a legend is as big as what it lists: its text grows or shrinks with the box, the
        # corner opposite the one dragged staying where it is
        k = min(new_rect.width / old.width if old.width else 1,
                new_rect.height / old.height if old.height else 1)
        size = float(m["props"].get("fontsize") or 9)
        m["props"]["fontsize"] = round(max(4.0, min(144.0, size * k)), 1)
        k = m["props"]["fontsize"] / size
        w, h = old.width * k, old.height * k
        x0 = new_rect.x1 - w if abs(new_rect.x1 - old.x1) < 1e-6 and \
            abs(new_rect.x0 - old.x0) > 1e-6 else new_rect.x0
        y0 = new_rect.y1 - h if abs(new_rect.y1 - old.y1) < 1e-6 and \
            abs(new_rect.y0 - old.y0) > 1e-6 else new_rect.y0
        m["rect"] = pymupdf.Rect(x0, y0, x0 + w, y0 + h)
        return m
    if m["kind"] in BOXED:
        m["rect"] = new_rect             # (a callout's target point stays where it is)
        return m
    sx = new_rect.width / old.width if old.width else 1
    sy = new_rect.height / old.height if old.height else 1

    def f(q):
        return pymupdf.Point(new_rect.x0 + (q.x - old.x0) * sx, new_rect.y0 + (q.y - old.y0) * sy)
    if "points" in m:
        m["points"] = [f(q) for q in m["points"]]
    if m.get("bend") is not None:
        m["bend"] = f(m["bend"])
    if "strokes" in m:
        m["strokes"] = [[f(q) for q in s] for s in m["strokes"]]
    if "holes" in m:
        m["holes"] = [[f(q) for q in h] for h in m["holes"]]
    return m


def with_endpoint(model, i, pt):
    m = copy(model)
    m["points"][i] = pymupdf.Point(pt)
    if m["kind"] == "m_dim" and len(m["points"]) >= 3:
        # a measured point or the dimension line moved: measured again, the line's grip
        # back in its middle
        from . import dimensions
        m["points"] = dimensions.normalized(m["points"])
    return m


# ---- stacking order (front / back) -----------------------------------------------
def annot_order(page):
    """xrefs in the page's /Annots array, back to front."""
    doc = page.parent
    typ, val = doc.xref_get_key(page.xref, "Annots")
    if typ == "xref":
        val = doc.xref_object(int(val.split()[0]), compressed=True)
    elif typ != "array":
        return []
    nums = val.strip("[]").split()
    return [int(nums[i]) for i in range(0, len(nums) - 2, 3) if nums[i + 2] == "R"]


def set_annot_order(page, xrefs):
    """Rewrite /Annots in this order (back to front)."""
    page.parent.xref_set_key(page.xref, "Annots", "[" + " ".join(f"{x} 0 R" for x in xrefs) + "]")
    # MuPDF keeps its own list of a loaded page's markups, which it draws in that order, and
    # gives the same loaded page to anyone asking for that page while it is held: a markup
    # edited kept its place in the file but was drawn on top of the others until the page
    # was freed or the file saved (found by tests/battery_random.py). The list is read again
    # from /Annots (the markups already loaded are kept, so an Annot in use stays valid)
    pymupdf.mupdf.pdf_sync_annots(pymupdf._as_pdf_page(page))


_NUMBER = re.compile(r"[-+]?(?:\d+\.?\d*|\.\d+)")
# the keys holding page positions, as x y pairs (InkList: lists of them)
_POSITION_KEYS = ("Rect", "Vertices", "L", "QuadPoints", "InkList", "CL")


def _same(a, b, tol=1e-3):
    """Two model values equal (points, rects and quads within tol)."""
    if isinstance(a, (pymupdf.Point, pymupdf.Rect, pymupdf.Quad)) or \
            isinstance(b, (pymupdf.Point, pymupdf.Rect, pymupdf.Quad)):
        try:
            fa = [c for q in (a if isinstance(a, pymupdf.Quad) else [a]) for c in q]
            fb = [c for q in (b if isinstance(b, pymupdf.Quad) else [b]) for c in q]
        except TypeError:
            return False
        return len(fa) == len(fb) and all(abs(x - y) <= tol for x, y in zip(fa, fb))
    if isinstance(a, dict) and isinstance(b, dict):
        return a.keys() == b.keys() and all(_same(a[k], b[k], tol) for k in a)
    if isinstance(a, (list, tuple)) and isinstance(b, (list, tuple)):
        return len(a) == len(b) and all(_same(x, y, tol) for x, y in zip(a, b))
    if isinstance(a, float) or isinstance(b, float):
        try:
            return abs(a - b) <= tol
        except TypeError:
            return False
    return a == b


def translation(old, new):
    """The Point d when model new is model old moved by d and nothing else changed (a Move,
    a nudge, a drag, text moved with its highlights), else None."""
    if not old or not new or old.get("kind") != new.get("kind") or \
            new.get("kind") in ("field", "attach"):
        return None
    if old.get("quads") and new.get("quads"):
        d = new["quads"][0].ul - old["quads"][0].ul
    elif old.get("points") and new.get("points"):
        d = pymupdf.Point(new["points"][0]) - pymupdf.Point(old["points"][0])
    elif old.get("strokes") and new.get("strokes"):
        d = pymupdf.Point(new["strokes"][0][0]) - pymupdf.Point(old["strokes"][0][0])
    elif "rect" in old and "rect" in new:
        d = new["rect"].tl - old["rect"].tl
    else:
        return None
    if abs(d.x) < 1e-9 and abs(d.y) < 1e-9:
        return None
    want = moved(old, d)
    a, b = dict(want), dict(new)
    if "quads" in old:
        a["quads"] = [pymupdf.Quad(q.ul + d, q.ur + d, q.ll + d, q.lr + d) for q in old["quads"]]
        a.pop("rect", None)             # (a text markup's box is worked out from its quads)
        b.pop("rect", None)
    return d if _same(a, b) else None


def rebase_page(page, d):
    """After the page's boxes changed (Crop pages, Remove crop, Add space around page): the
    positions KanzonasPDF keeps in page coordinates for its markups (their KZProps box,
    target, points...) and links (their underline) move by d, the change of the page
    coordinates of a fixed PDF point, so they stay with the markup, which didn't move in the
    PDF. (Before: after Crop pages a box or callout jumped by the crop when next edited.)"""
    if not d.x and not d.y:
        return
    doc = page.parent
    for xref, _kind, _name in page.annot_xrefs():
        kind, val = doc.xref_get_key(xref, KZ_KEY)
        if kind == "string":
            try:
                store = json.loads(val)
            except (ValueError, RecursionError):
                store = None
            geom = store.get("geom") if isinstance(store, dict) else None
            if isinstance(geom, dict):
                for k in ("box", "target", "leaders", "at", "pts", "bend"):
                    g = geom.get(k)
                    if isinstance(g, list) and all(isinstance(c, (int, float)) for c in g):
                        geom[k] = [c + (d.x if i % 2 == 0 else d.y) for i, c in enumerate(g)]
                if isinstance(geom.get("holes"), list):      # (an area's cut-outs)
                    geom["holes"] = [[c + (d.x if i % 2 == 0 else d.y)
                                      for i, c in enumerate(h)]
                                     for h in geom["holes"] if isinstance(h, list)]
                doc.xref_set_key(xref, KZ_KEY, pymupdf.get_pdf_str(json.dumps(store)))
        kind, val = doc.xref_get_key(xref, "KZUnder")
        if kind == "array" and "R" not in val:
            doc.xref_set_key(xref, "KZUnder", _shift_pairs(val, d.x, d.y))


def outside_page(page):
    """The xrefs of the page's markups wholly outside it (in the working space around the
    page: KanzonasPDF shows them, other PDF programs and printing don't), its form fields,
    links and pop-ups left out. Hidden information: Sanitize document and Remove hidden
    information take them out."""
    shown = (page.cropbox - (page.cropbox.x0, page.cropbox.y0, page.cropbox.x0,
                             page.cropbox.y0))      # (unrotated page coordinates)
    out = []
    for xref, kind, _name in page.annot_xrefs():
        if kind in (pymupdf.PDF_ANNOT_WIDGET, pymupdf.PDF_ANNOT_LINK, pymupdf.PDF_ANNOT_POPUP):
            continue
        try:
            r = page.load_annot(xref).rect
        except Exception:
            continue
        if r.is_valid and not r.is_empty and not r.intersects(shown):
            out.append(xref)
    return out


def remove_outside(doc):
    """Remove the markups wholly outside their pages (outside_page), with their replies and
    pop-ups. Returns how many."""
    from . import pdf_speed
    n = 0
    for i in range(doc.page_count):
        pg = doc[i]
        gone = outside_page(pg)
        if gone:
            pdf_speed.delete_many(pg, gone)         # (with their replies and pop-ups)
            n += len(gone)
    return n


def sync_page(page):
    """After the page's boxes changed: MuPDF works out its page transform again and reloads
    its links and markups (a loaded page keeps its links' positions from when it was loaded:
    after Add space around page, a link read before was clicked where it no longer was)."""
    mu = pymupdf.mupdf
    mu.pdf_sync_page(mu.pdf_page_from_fz_page(page.this))


def page_origin(page):
    """Where PDF point (0, 0) is in the page's coordinates: compared before and after a
    change of its boxes, the d for rebase_page."""
    return pymupdf.Point(0, 0) * pdfcoords.to_page(page)


def shift_in_place(page, xref, d, to_pdf=None):
    """Move annotation xref by d (page coordinates) without writing it again: its box and
    the positions it keeps are shifted, and its appearance (drawn into its box) moves with
    them, exactly. One markup this way: about 0.07 ms, against about 2 ms to delete it and
    write it anew (which also redraws it, and a box drawn by another program can grow by its
    border each time). Returns False (nothing changed) when it can't be done this way."""
    doc = page.parent
    to_pdf = to_pdf or pdfcoords.to_pdf(page)
    v = pymupdf.Point(d) * to_pdf - pymupdf.Point(0, 0) * to_pdf
    edits = []
    for key in _POSITION_KEYS:
        kind, val = doc.xref_get_key(xref, key)
        if kind == "null":
            continue
        if kind != "array" or "R" in val:
            # (an indirect array, or one holding references to other objects: shifting its
            # text would change the references, not the positions; write it anew instead)
            return False
        edits.append((xref, key, _shift_pairs(val, v.x, v.y)))
    if not edits or edits[0][1] != "Rect":
        return False
    kind, val = doc.xref_get_key(xref, "Popup")
    if kind == "xref":                  # its note's box goes along
        pop = int(val.split()[0])
        pk, pv = doc.xref_get_key(pop, "Rect")
        if pk == "array" and "R" not in pv:
            edits.append((pop, "Rect", _shift_pairs(pv, v.x, v.y)))
    kind, val = doc.xref_get_key(xref, KZ_KEY)
    if kind == "string":
        try:
            store = json.loads(val)
        except (ValueError, RecursionError):
            store = None
        geom = store.get("geom") if isinstance(store, dict) else None
        if isinstance(geom, dict):
            for k in ("box", "target", "leaders", "at", "pts", "bend"):
                if isinstance(geom.get(k), list):
                    geom[k] = [c + (d.x if i % 2 == 0 else d.y) for i, c in enumerate(geom[k])]
            if isinstance(geom.get("holes"), list):      # (an area's cut-outs)
                geom["holes"] = [[c + (d.x if i % 2 == 0 else d.y) for i, c in enumerate(h)]
                                 for h in geom["holes"] if isinstance(h, list)]
            edits.append((xref, KZ_KEY, pymupdf.get_pdf_str(json.dumps(store))))
    edits.append((xref, "M", pymupdf.get_pdf_str(pymupdf.get_pdf_now())))  # (modified now)
    for x, key, value in edits:
        doc.xref_set_key(x, key, value)
    return True


def _shift_pairs(text, dx, dy):
    """A PDF array of x y pairs (nested or not) with dx, dy added to each pair."""
    k = [0]

    def add(m):
        n = float(m.group(0)) + (dx if k[0] % 2 == 0 else dy)
        k[0] += 1
        return ("%.4f" % n).rstrip("0").rstrip(".") or "0"
    return _NUMBER.sub(add, text)


def replace_many(page, changes, olds=None, again=False):
    """replace() for several annotations at once ([(xref, model)], in that order), as when
    many markups are aligned, restyled or nudged together: each one is found in one walk of
    the page and the stacking order is read and written once, not once for each (N squared
    steps: 18 s for 1,000 markups). Returns [(old xref, its old model or None, new xref)].
    olds: {xref: model} as the caller has just read them (they aren't read again).
    again: every one is written anew, also when its model is the same (measurements after
    the page's scale changed)."""
    known = dict(olds or {})
    by_xref = load_annots(page, [x for x, _m in changes if x not in known])
    order = annot_order(page)
    place = {x: k for k, x in enumerate(order)}
    out = []
    olds = known
    for xref, _model in changes:            # read them all first...
        if xref in olds:
            continue
        a = by_xref.pop(xref, None)
        if a is None:
            a = page.load_annot(xref)       # (raises, like replace(), if it's gone)
        try:
            olds[xref] = read(a)
        except Exception:
            olds[xref] = None
        del a
    by_xref.clear()
    # a markup only moved is moved where it is (exact, and about 30 times quicker); the rest
    # are written anew
    shifted = set()
    to_pdf = pdfcoords.to_pdf(page)
    o = pymupdf.Point(0, 0) * to_pdf
    moves = {}
    for xref, model in changes:
        d = None if again else translation(olds[xref], model)
        if d is not None and shift_in_place(page, xref, d, to_pdf):
            shifted.add(xref)
            v = pymupdf.Point(d) * to_pdf - o
            moves[xref] = (v.x, v.y)
    if moves:
        # their replies and review statuses go along (one walk of the page: review.py)
        from . import review
        review.shift_replies(page, moves)
    # ...the old ones of the rest go in one look through the page (one at a time, each delete
    # looked through all the page's markups for replies: minutes for a few thousand)
    # (a markup not changed at all stays as it is)
    unchanged = set() if again else {x for x, m in changes if x not in shifted and
                                     m["kind"] != "attach" and _same(olds[x], m)}
    rewrite = [x for x, m in changes
               if m["kind"] != "attach" and x not in shifted and x not in unchanged]
    # the replies to a markup written anew answer the new one (deleting it took them along)
    doc = page.parent
    answering = {}
    if rewrite:
        targets = {f"{x} 0 R": x for x in rewrite}
        gone = set(rewrite)
        for x, _kind, *_ in page.annot_xrefs():
            if x in gone:
                continue                # (written anew itself: its link is set below)
            kind, val = doc.xref_get_key(x, "IRT")
            if kind == "xref" and val in targets:
                answering.setdefault(targets[val], []).append(x)
    # (and one in a group stays in it: Arrange > Group's /IRT and /RT /Group; one on a layer
    # stays on it: its /OC)
    grouped = {x: g for x in rewrite for g in [group_link(doc, x)] if g}
    layered = {x: v for x in rewrite for k, v in [doc.xref_get_key(x, "OC")] if k == "xref"}
    pdf_speed.delete_many(page, rewrite, keep_replies=True)
    for xref, model in changes:
        if xref in shifted or xref in unchanged:
            out.append((xref, olds[xref], xref))
            continue
        if model["kind"] == "attach":
            out.append((xref, olds[xref], replace(page, xref, model)))
            continue
        new = write(page, model).xref
        for r in answering.get(xref, ()):
            doc.xref_set_key(r, "IRT", f"{new} 0 R")
        if xref in grouped:
            set_group_link(doc, new, grouped[xref])
        if xref in layered:
            doc.xref_set_key(new, "OC", layered[xref])
        out.append((xref, olds[xref], new))
    # (a group whose primary and members were all written anew points at the new primary)
    renamed = {x: new for x, _old, new in out if new != x}
    for x, _old, new in out:
        g = group_link(doc, new)
        if g in renamed:
            set_group_link(doc, new, renamed[g])
    # each new one takes its old one's place in the stacking order (anything else made on
    # the way, a pop-up note, stays on top as it was added)
    now = annot_order(page)
    new_at = {new: place[x] for x, _old, new in out if x in place and new != x}
    if new_at:
        kept = set(now)
        slots = list(order)
        for new, k in new_at.items():
            slots[k] = new
        final = [x for x in slots if x in kept]
        placed = set(final)
        final += [x for x in now if x not in placed]
        if final != now:
            set_annot_order(page, final)
    return out


def group_link(doc, xref):
    """The xref of the markup xref's group hangs from (Arrange > Group: /IRT with /RT
    /Group), or None."""
    try:
        if doc.xref_get_key(xref, "RT") != ("name", "/Group"):
            return None
        kind, val = doc.xref_get_key(xref, "IRT")
        return int(val.split()[0]) if kind == "xref" else None
    except Exception:
        return None


def set_group_link(doc, xref, primary):
    """Put markup xref in the group hanging from primary (None: out of any group)."""
    if primary:
        doc.xref_set_key(xref, "IRT", f"{primary} 0 R")
        doc.xref_set_key(xref, "RT", "/Group")
    else:
        doc.xref_set_key(xref, "IRT", "null")
        doc.xref_set_key(xref, "RT", "null")


def replace(page, xref, model):
    """Swap annotation xref for a newly written model, keeping its place in the stacking
    order. Returns the new xref."""
    if model["kind"] == "attach":
        # the embedded file stays where it is: only its icon moves / restyles
        a = page.load_annot(xref)
        a.set_rect(pymupdf.Rect(model["rect"].tl, model["rect"].tl + (a.rect.width, a.rect.height)))
        a.set_colors(stroke=to_rgb(model["props"].get("stroke")))
        a.set_opacity(float(model["props"].get("opacity", 1)))
        a.update()
        return xref
    order = annot_order(page)
    pos = order.index(xref) if xref in order else None
    # the replies to it answer the new one (review.py), and its group's markups hang from it
    # (deleting it took them along), and it stays in its own group
    doc = page.parent
    ref = f"{xref} 0 R"
    answering = [x for x, *_ in page.annot_xrefs() if x != xref and
                 doc.xref_get_key(x, "IRT") == ("xref", ref)]
    own = group_link(doc, xref)
    oc_kind, oc = doc.xref_get_key(xref, "OC")
    pdf_speed.delete_many(page, [xref], keep_replies=True)
    new = write(page, model).xref
    for r in answering:
        doc.xref_set_key(r, "IRT", f"{new} 0 R")
    if own:
        set_group_link(doc, new, own)
    if oc_kind == "xref":
        doc.xref_set_key(new, "OC", oc)
    if pos is not None:
        order = annot_order(page)
        if new in order:
            order.remove(new)
            order.insert(min(pos, len(order)), new)
            set_annot_order(page, order)
    return new
