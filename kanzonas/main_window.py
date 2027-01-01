"""Main application window: tabs, toolbars, menus, thumbnails sidebar."""

import json
import math
import os
import re
import sys
import time
from concurrent.futures import ThreadPoolExecutor

import pymupdf
from PySide6.QtCore import Qt, QSize, QTimer, QEvent, Signal, QMimeData, QPoint, QObject, QRect
from PySide6.QtGui import (QAction, QActionGroup, QKeySequence, QIcon, QPixmap,
                           QPainter, QDrag, QMouseEvent, QCursor, QColor, QPalette)
from PySide6.QtWidgets import (QMainWindow, QTabWidget, QTabBar, QToolBar, QFileDialog, QMessageBox,
                               QToolTip,
                               QLineEdit, QSpinBox, QLabel, QComboBox, QListWidget,
                               QListWidgetItem, QAbstractItemView, QToolButton,
                               QVBoxLayout, QHBoxLayout, QMenu, QProgressDialog,
                               QInputDialog, QWidget, QSizePolicy, QApplication, QScrollArea,
                               QDialog, QFormLayout, QRadioButton, QDialogButtonBox, QCheckBox,
                               QPushButton, QSlider, QAbstractSpinBox, QPlainTextEdit,
                               QTextEdit, QStatusBar, QSizeGrip, QStyle, QStyleOption)

from . import __version__, annotations, export, paths, reading, side_panels, signatures, theme
from .document_view import DocumentView, MIN_ZOOM, MAX_ZOOM
from .i18n import tr
from .properties import PropertiesPanel
from .markups_panel import MarkupsPanel
from .tool_chest import ToolChestPanel, tool_for

APP_NAME = "KanzonasPDF"
APP_TITLE = f"KanzonasPDF v{__version__}"


def _title_base():
    """'KanzonasPDF v0.48', plus ' (portable)' when run from the portable folder."""
    from . import paths
    return tr("{title} (portable)").format(title=APP_TITLE) if paths.is_portable() else APP_TITLE


# file filters: the descriptions are translated, the patterns never
PDF_FILTER = tr("PDF files") + " (*.pdf);;" + tr("All files") + " (*)"


_english_of = {}


def english_name(text):
    """The English a menu or action text was translated from (text itself in English, or when
    it has no translation). Saved shortcuts and the palette's recent commands are keyed by the
    English name, so they survive a change of language. A text from tr() knows its English;
    another is looked up in the catalog, where two texts translated alike can't be told
    apart: for an action, action_english(a) is exact."""
    from . import i18n
    if i18n.language() == "en":
        return text
    if getattr(text, "english", ""):
        return text.english
    if not _english_of:
        for en, translated in i18n.load(i18n.language()).items():
            _english_of.setdefault(translated, en.split(i18n.CTX)[-1])
    return _english_of.get(text, text)


def action_english(a):
    """An action's text in English (its kz_en, set when it was made: _action)."""
    return a.property("kz_en") or english_name(a.text())


def _action(*args, **kwargs):
    """A QAction that remembers its text's English (kz_en, action_english): a QAction's text()
    gives back only the translation."""
    a = QAction(*args, **kwargs)
    label = next((x for x in args if isinstance(x, str)), None)
    if label:
        a.setProperty("kz_en", english_name(label))
    return a


def parse_page_list(text, count):
    """'1-3, 7' -> [0, 1, 2, 6] (0-based, in order, no repeats); [] if invalid."""
    out = []
    try:
        for part in text.replace(" ", "").split(","):
            if not part:
                continue
            a, _, b = part.partition("-")
            first, last = int(a), int(b or a)
            if not 1 <= first <= last <= count:
                return []
            out += [i - 1 for i in range(first, last + 1) if i - 1 not in out]
    except ValueError:
        return []
    return out
TOOLS = [  # (id, label, shortcut, tooltip)
    ("select", tr("Select"), "V", tr("Select: drag across text to select it (Ctrl+C copies); click an annotation "
                                     "to move, resize or restyle it (V)")),
    ("hand", tr("Hand"), "H", tr("Pan the page (H)")),
    ("edittext", tr("Edit text"), "Ctrl+E", tr("Edit and add text: click text to select it, double-click to type in it, click an empty spot to add text there (Ctrl+E)")),
    ("highlight", tr("Highlight"), "Ctrl+Shift+H", tr("Highlight text")),
    ("areahighlight", tr("Area highlight"), "", tr("Area highlight: drag a box to highlight "
                                                   "everything in it, as with a marker (text "
                                                   "in it stays black)")),
    ("underline", tr("Underline"), "Ctrl+Shift+U", tr("Underline text")),
    ("strikeout", tr("Strike"), "Ctrl+Shift+X", tr("Strike out text (Ctrl+Shift+X)")),
    ("comment", tr("Comment"), "C", tr("Comment on text: select text, it's highlighted with a note (C)")),
    ("note", tr("Note"), "N", tr("Sticky note: click where it should go (N)")),
    ("textbox", tr("Text box"), "T", tr("Text box: drag a box or click (T)")),
    ("callout", tr("Callout"), "K", tr("Callout: press on the point, drag to where the text goes (K)")),
    ("dot", tr("Numbered dot"), "B", tr("Numbered dot: each click places the next number (1, 2, 3...), to mark "
                                        "points in order; filled or outline, the number "
                                        "inside or beside it, and a text, in Properties. To "
                                        "count items by group with totals, use Count (B)")),
    ("rect", tr("Rectangle"), "R", tr("Rectangle (R)")),
    ("ellipse", tr("Ellipse"), "E", tr("Ellipse (E)")),
    ("cloud", tr("Cloud"), "D", tr("Revision cloud: drag a box (D)")),
    ("circle", tr("Circle"), "O", tr("Circle: from the center to a point on it (O)")),
    ("mask", tr("Mask"), "", tr("Mask: a white box that hides what's under it on screen and in "
                                "print; the content stays in the file (Redact removes it)")),
    ("polygon", tr("Polygon"), "Y", tr("Polygon: click each corner, double-click or Enter to finish (Y)")),
    ("line", tr("Line"), "L", tr("Line (L)")),
    ("arrow", tr("Arrow"), "A", tr("Arrow (A)")),
    ("polyline", tr("Polyline"), "Shift+L", tr("Polyline: click each point, double-click or Enter to finish")),
    ("arc", tr("Arc"), "", tr("Arc: click the start, a point it passes through, then the end")),
    ("curve", tr("Curve"), "", tr("Curve: click the start, the end, then where it bends to (a "
                                  "line or arrow also bends by dragging its middle grip)")),
    ("ink", tr("Pen"), "P", tr("Freehand pen (P)")),
    ("stamp", tr("Stamp"), "M", tr("Stamp (Approved, Draft, ... or your own image): click to place (M)")),
    ("image", tr("Image"), "", tr("Image: drag a box (or click) and pick a picture; it becomes part of "
                                  "the page (move or resize it with Edit objects)")),
    ("attach", tr("Attach file"), "", tr("Attach file: click where its icon goes and pick any file "
                                         "(e.g. a video); it's embedded in the PDF. Double-click to open")),
    ("eraser", tr("Eraser"), "X", tr("Delete the annotation you click (X)")),
    ("signature", tr("Sign"), "G", tr("Place your saved signature: click where it goes, or drag a box "
                                      "to size it (G)")),
    ("initials", tr("Initials"), "I", tr("Place your saved initials: click where they go, or drag a box "
                                         "to size them (I)")),
    ("date", tr("Date"), "Ctrl+;", tr("Place today's date: click where it goes (Ctrl+;)")),
]
FORM_TOOLS = [  # form design tools: drag a box (or click) to add a field
    ("f_text", tr("Text field"), tr("Text field: drag a box")),
    ("f_check", tr("Checkbox"), tr("Checkbox: click or drag")),
    ("f_radio", tr("Option button"), tr("Option (radio) button: click; same group name = pick one")),
    ("f_combo", tr("Dropdown"), tr("Dropdown list: drag a box, then enter the choices")),
    ("f_sign", tr("Signature field"), tr("Signature field: others click it to sign")),
    ("f_initials", tr("Initials field"), tr("Initials field: others click it to put their initials")),
]
MEASURE_TOOLS = [
    ("m_length", tr("Length"), "Shift+M", tr("Measure length: drag from point to point (Shift+M)")),
    ("m_dim", tr("Dimension"), "Shift+D", tr("Dimension: click the two points to measure, then "
                                             "where the dimension line goes (Shift+D)")),
    ("m_poly", tr("Polylength"), "", tr("Measure along a path: click points, double-click or Enter to finish")),
    ("m_area", tr("Area"), "Shift+A", tr("Measure area and perimeter: click corners, double-click or Enter (Shift+A)")),
    ("m_angle", tr("Angle"), "", tr("Measure an angle: click one end, the corner, then the other end")),
    ("m_radius", tr("Radius"), "", tr("Measure a radius and diameter: drag from the center to the edge")),
    ("m_perimeter", tr("Perimeter"), "", tr("Measure a perimeter: click corners, double-click or Enter to finish")),
    ("m_cutout", tr("Cut-out"), "", tr("Cut-out: click the corners of an opening (a stair, a "
                                       "window, a column) inside an Area or Volume, "
                                       "double-click or Enter: its area is taken out of the "
                                       "measurement")),
    ("findsimilar", tr("Find similar"), "", tr("Find similar: drag a box around a symbol; the "
                                               "matching ones on this page or every page are "
                                               "placed as Count markers of a group, for you to "
                                               "check")),
    ("m_volume", tr("Volume"), "", tr("Measure volume: click the corners of the area, double-click or Enter; set the depth in Properties")),
    ("m_count", tr("Count"), "Shift+C", tr("Count: click each item; set the group name in Properties (Shift+C)")),
    ("space", tr("Space"), "", tr("Space: a named area (a room, a zone): click each corner, "
                                  "double-click or Enter to finish, then name it. The Markups "
                                  "list shows the space each markup is in")),
    ("m_calibrate", tr("Calibrate Tape Measure"), "", tr("Calibrate Tape Measure: drag along a known dimension, then type its real length")),
]
EXTRA_TOOLS = [  # tools reached from menus, not the toolbar
    ("erasecontent", tr("Erase &content"), "Shift+E",
     tr("Erase content: drag a box; the page's own text, images and lines inside it are deleted "
        "(lines crossing the edge are cut there). Shift+E")),
    ("addtext", tr("&Add text"), "",
     tr("Add text: click where it goes and type; it's written into the page itself (PDF viewers "
        "can't change it; Edit text does). Font, size and color in Properties. Shift+T")),
    ("editobjects", tr("Edit ob&jects"), "Shift+O",
     tr("Edit objects: click a picture or shape that's part of the page (Ctrl+click or drag a box "
        "for several); drag to move, drag a handle to resize, Delete deletes, right-click to "
        "rotate. Shift+O")),
    ("capture", tr("Ca&pture area"), "Shift+P",
     tr("Capture: drag a box to copy that area; Ctrl+V pastes it here as sharp vector content, "
        "or as a picture into Word or email. Shift+P")),
    ("link", tr("&Links"), "",
     tr("Links: drag a box over what should be clickable, then type a web address or choose a "
        "page; click a link to change or delete it")),
    ("crop", tr("Cr&op pages"), "",
     tr("Crop: drag a box around what to keep, then choose this page or all pages; Pages > "
        "Remove crop shows the whole page again")),
    ("redact", tr("&Redact (mark text or area)"), "Shift+R",
     tr("Redact: drag across text, or drag a box over any area; then Apply redactions")),
    ("legend", tr("Le&gend"), "",
     tr("Legend: click (or drag a box for its width) where a list of the page's markups goes, "
        "each with a sample, how many and measurement totals; it updates by itself")),
    ("placeholder", tr("Add signature &placeholder"), "",
     tr("Placeholder: drag a box where a signature or initials go (choose which in Properties); "
        "then Apply all signature placeholders")),
]
# the Drawing tab's tools (drawing.py, 1.17, the owner, 23 Nov 2026): the same clicks as the
# markup shapes, drawn into the page itself on the layer "KanzonasPDF drawing"
DRAW_TOOLS = [  # (id, label, tooltip)
    ("d_line", tr("Line"), tr("Line drawn into the page: drag, or click both ends (Shift = "
                              "45\u00b0 steps)")),
    ("d_arrow", tr("Arrow"), tr("Arrow drawn into the page: from its tail to its head (Shift = "
                                "45\u00b0 steps)")),
    ("d_polyline", tr("Polyline"), tr("Polyline drawn into the page: click each point, "
                                      "double-click or Enter to finish")),
    ("d_polygon", tr("Polygon"), tr("Polygon drawn into the page: click each corner, "
                                    "double-click or Enter to finish")),
    ("d_rect", tr("Rectangle"), tr("Rectangle drawn into the page: drag a box (Shift = square)")),
    ("d_ellipse", tr("Ellipse"), tr("Ellipse drawn into the page: drag a box (Shift = circle)")),
    ("d_circle", tr("Circle"), tr("Circle drawn into the page: from the center to a point on "
                                  "it")),
    ("d_arc", tr("Arc"), tr("Arc drawn into the page: click the start, a point it passes "
                            "through, then the end")),
    ("d_cloud", tr("Cloud"), tr("Revision cloud drawn into the page: drag a box")),
    ("d_ink", tr("Pen"), tr("Freehand pen, drawn into the page")),
]
# the Tools menu: these tools first, then the others in submenus
TOOLS_MENU_FIRST = ("select", "hand", "edittext", "editobjects")
# tools no menu, ribbon, palette or shortcut offers: Add text, since Edit text adds text too (a
# click on an empty spot; the owner, 8 Dec 2026: "I think we need just one option instead of
# two"); it stays a tool for what Edit text's click starts and for settings saved before
HIDDEN_TOOLS = ("addtext",)
TOOLS_MENU_GROUPS = (
    (tr("&Markup"), ("highlight", "areahighlight", "underline", "strikeout", "comment", "note",
                     "textbox", "callout", "dot", "stamp", "image", "attach", "legend", "eraser")),
    (tr("&Shapes"), ("rect", "ellipse", "circle", "cloud", "mask", "polygon", "line", "arrow",
                     "polyline", "arc", "curve", "ink")),
    (tr("M&easure"), tuple(t[0] for t in MEASURE_TOOLS)),
    (tr("S&ign"), ("signature", "initials", "date", "placeholder")),
    (tr("Fo&rm fields"), tuple(t[0] for t in FORM_TOOLS)),
    (tr("Pa&ge tools"), ("crop", "erasecontent", "capture", "link", "redact")),
)

# what each tool makes, said first in its tooltip: a markup (on top of the page) or a change
# to the page's own content (the owner, 22 Nov 2026: "there needs to be a way of
# differentiating whether what's being edited and added is a markup vs a document change")
PAGE_CONTENT_TOOLS = ("edittext", "image", "erasecontent", "addtext", "editobjects") + \
    tuple(t[0] for t in DRAW_TOOLS)
MARKUP_TOOLS = ("highlight", "areahighlight", "underline", "strikeout", "comment", "note",
                "textbox", "callout", "dot", "rect", "ellipse", "cloud", "circle", "mask", "polygon", "line", "arrow",
                "polyline", "arc", "curve", "ink", "stamp", "attach", "m_length", "m_dim",
                "m_poly", "m_area", "m_angle", "m_radius", "m_perimeter", "m_volume", "m_count",
                "space", "legend", "m_cutout", "findsimilar")


def kind_tip(tid, tip):
    """A tool's tooltip, said first whether it makes a markup or changes the page itself."""
    if tid in PAGE_CONTENT_TOOLS:
        return tr("Page content: {tip}").format(tip=tip)
    if tid in MARKUP_TOOLS:
        return tr("Markup: {tip}").format(tip=tip)
    return tip


EXPORTS = [  # (id, menu label, file filter, extension)
    ("word", tr("Microsoft &Word (.docx)..."), tr("Word document") + " (*.docx)", "docx"),
    ("excel", tr("Microsoft &Excel (.xlsx)..."), tr("Excel workbook") + " (*.xlsx)", "xlsx"),
    ("ppt", tr("Microsoft &PowerPoint (.pptx)..."), tr("PowerPoint presentation") + " (*.pptx)",
     "pptx"),
    ("dxf", tr("&AutoCAD drawing (.dxf)..."), "AutoCAD DXF (*.dxf)", "dxf"),
    ("png", tr("Images (P&NG)..."), tr("PNG image") + " (*.png)", "png"),
    ("jpg", tr("Images (&JPEG)..."), tr("JPEG image") + " (*.jpg)", "jpg"),
    ("txt", tr("Plain &text (.txt)..."), tr("Text file") + " (*.txt)", "txt"),
]
# Toolbar tooltips: what each button does (the shortcut is added automatically)
BUTTON_TIPS = {
    "a_new": tr("Start a new PDF with a blank page"), "a_open": tr("Open a PDF"), "a_save": tr("Save the document"), "a_print": tr("Print"),
    "a_undo": tr("Undo the last change"), "a_redo": tr("Redo what you undid"),
    "a_zoom_in": tr("Zoom in"), "a_zoom_out": tr("Zoom out"),
    "a_fit_width": tr("Zoom so the page fills the window's width"),
    "a_fit_page": tr("Zoom so the whole page fits in the window"),
    "a_ocr": tr("Recognize text (OCR): make scanned pages searchable and selectable"),
    "a_rot_l": tr("Rotate the page counterclockwise"), "a_rot_r": tr("Rotate the page clockwise"),
    "a_grid": tr("Show grid: a grid over the page (spacing in View > Grid settings)"),
    "a_snap_grid": tr("Snap to grid: points jump to the nearest grid intersection (Alt = no snap)"),
    "a_snap_page": tr("Snap to page: points jump to the page's corners, edge middles, center "
                      "and edges (Alt = no snap)"),
    "a_snap_objects": tr("Snap to objects: points jump to markup corners, ends and centers and "
                         "to the drawing's line ends and midpoints (Alt = no snap)"),
    "tool_highlight": tr("Highlight: drag across text"),
    "tool_underline": tr("Underline: drag across text"),
    "tool_strikeout": tr("Strike out: drag across text"),
    "tool_rect": tr("Rectangle: drag a box (Shift = square)"),
    "tool_ellipse": tr("Ellipse: drag a box (Shift = circle)"),
    "tool_cloud": tr("Revision cloud: drag a box (Shift = square)"),
    "tool_line": tr("Line: drag (Shift = 45\u00b0 steps)"),
    "tool_arrow": tr("Arrow: drag from tail to head (Shift = 45\u00b0 steps)"),
    "tool_eraser": tr("Eraser: click a markup to delete it, or drag a box to delete everything inside"),
}
ARRANGE_TIPS = {
    "al_left": tr("Align left edges"), "al_hcenter": tr("Align centers (horizontally)"),
    "al_right": tr("Align right edges"), "al_top": tr("Align top edges"),
    "al_vmiddle": tr("Align middles (vertically)"), "al_bottom": tr("Align bottom edges"),
    "dist_h": tr("Distribute horizontally: equal gaps (3 or more markups)"),
    "dist_v": tr("Distribute vertically: equal gaps (3 or more markups)"),
    "z_front": tr("Bring to front: on top of all other markups"),
    "z_forward": tr("Bring forward one step"), "z_backward": tr("Send backward one step"),
    "z_back": tr("Send to back: behind all other markups"),
}
ZOOM_PRESETS = ["50%", "75%", "100%", "125%", "150%", "200%", "400%", "800%",
                 "1600%", "3200%", "6400%"]
# The slider is logarithmic so 100%–400% still has room, while the top is 6400%.
_SLIDER_STEPS = 1000


def _zoom_to_slider(zoom):
    lo, hi = math.log(MIN_ZOOM * 100), math.log(MAX_ZOOM * 100)
    pct = min(MAX_ZOOM * 100, max(MIN_ZOOM * 100, zoom * 100))
    return int(round((math.log(pct) - lo) / (hi - lo) * _SLIDER_STEPS))


def parse_zoom(text):
    """A zoom typed in the zoom box, in percent, or None: '150', '150 %', '25.5', '25,5' (a
    decimal comma), '1,000' (a comma before exactly three digits separates thousands)."""
    t = text.strip().rstrip("%").replace(" ", "")
    t = t.replace(",", "") if re.fullmatch(r"\d{1,3}(,\d{3})+(\.\d*)?", t) else t.replace(",", ".")
    try:
        z = float(t)
    except ValueError:
        return None
    return z if math.isfinite(z) and z > 0 else None       # (not "nan" or "inf")


def zoom_text(zoom):
    """The zoom box's text: '150%', or '25.5%' when the zoom isn't a whole percent."""
    pct = zoom * 100
    return f"{round(pct)}%" if abs(pct - round(pct)) < 0.05 else f"{pct:.1f}%"


def _slider_to_zoom(val):
    lo, hi = math.log(MIN_ZOOM * 100), math.log(MAX_ZOOM * 100)
    return math.exp(lo + (hi - lo) * (val / _SLIDER_STEPS)) / 100



# every open main window, in the order they were opened, as weak references: the registry
# must not keep a window alive (a window the interpreter frees at exit, after Qt's own
# teardown, corrupts the heap). windows() gives the live ones.
_WINDOW_REFS = []
TAB_MIME = "application/x-kanzonaspdf-tab"
# Panel layout saved with QMainWindow.saveState (which panels are open, their sizes, sides
# and tab order). Bump when a dock or toolbar is renamed or added, so an old layout is ignored
# (or read as MainWindow._restore_layout says). 2 (1.17): Bookmarks, Layers, Objects and Sets
# are panels of their own, no longer tabs inside the Pages panel.
LAYOUT_VERSION = 2


def _doc_name(v, tab=False):
    """A document's name in the title bar, or on its tab (tab=True: without ".pdf", so more
    of the name fits; the owner, 18 Dec 2026. The tab's tooltip shows the whole path)."""
    name = os.path.basename(v.path)
    if tab and len(name) > 4 and name.lower().endswith(".pdf"):
        name = name[:-4]
    if v.untitled and getattr(v, "recovered", False):
        # a backup copy opened after a crash, not saved yet (the file name itself stays)
        name = tr("{name} (recovered)").format(name=name)
    if getattr(v, "view_only_tab", False):
        name = tr("{name} (view only)").format(name=name)
    return name


def _inside(path, folder):
    """path is in folder or one of its subfolders ("Backups 2026" isn't in "Backups")."""
    try:
        f = os.path.normcase(os.path.abspath(folder))
        return os.path.commonpath([os.path.normcase(os.path.abspath(path)), f]) == f
    except ValueError:              # (another drive)
        return False


# the manual's topic (or chapter) for a tool F1 can't find by its name: no topic title has
# the name ("Rectangle": The tools), or a title with it is about something else ("Line":
# Line width, in Edit objects). By id, the same in every language's manual.
TOOL_TOPICS = {
    **dict.fromkeys(("rect", "ellipse", "cloud", "curve", "ink", "line", "arrow"),
                    "shapes-tools"),
    **dict.fromkeys(("d_rect", "d_ellipse", "d_cloud", "d_ink", "d_line", "d_arrow"),
                    "drawing-0"),
    "underline": "markup-highlight",
    "m_area": "measure-4", "m_poly": "measure-4",
    "m_calibrate": "measure-scale",
    "edittext": "edittext", "addtext": "edittext-0",
    "redact": "sign-7",
    "signature": "sign-0", "initials": "sign-0",
    **dict.fromkeys(("f_text", "f_check", "f_radio", "f_combo"), "forms-3"),
    "f_sign": "forms-sign", "f_initials": "forms-sign",
    "link": "navigate-8",
}


def show_tool_topic(manual, tool, name):
    """Open the manual at the topic of tool, whose menu name is name (F1 with a tool picked):
    TOOL_TOPICS gives, else the topic named name (ManualDialog.show_topic). False when there's
    none."""
    tid = TOOL_TOPICS.get(tool)
    for i, ch in enumerate(manual.chapters if tid else ()):
        if ch.id == tid or any(t == tid for t, _title in ch.topics):
            manual.go(i, None if ch.id == tid else tid)
            return True
    return manual.show_topic(name)


# the ribbon's tabs in order, each by an English key: the tab open last is remembered by its
# key ("ribbon_tab_name"), so a tab added later (1.17's Drawing, after Markup) doesn't open the
# one beside it. 1.16 and before kept its place ("ribbon_tab"), read in that order.
RIBBON_TABS = ("home", "markup", "drawing", "measure", "arrange", "review", "protect", "forms",
               "pages", "print", "view", "reading", "cad")
_RIBBON_TABS_1_16 = tuple(k for k in RIBBON_TABS if k != "drawing")


def ribbon_tab_to_open(settings, count):
    """The place of the ribbon tab to open at start-up: the one open last."""
    name = settings.value("ribbon_tab_name")
    if isinstance(name, str) and name in RIBBON_TABS:
        tab = RIBBON_TABS.index(name)
    else:
        old = paths.stored_int(settings, "ribbon_tab", 0)
        tab = RIBBON_TABS.index(_RIBBON_TABS_1_16[old]) if 0 <= old < len(_RIBBON_TABS_1_16) \
            else 0
    return max(0, min(tab, count - 1))


def windows():
    """The open main windows, oldest first."""
    out = []
    for ref in list(_WINDOW_REFS):
        w = ref()
        if w is None:
            _WINDOW_REFS.remove(ref)
        else:
            out.append(w)
    return out


def _forget_window(ref):
    if ref in _WINDOW_REFS:
        _WINDOW_REFS.remove(ref)


class _TabBar(QTabBar):
    """Document tabs that can be dragged out of the window (to a second window, on another
    monitor say) or dropped on another KanzonasPDF window's tabs."""

    PULL = 24          # px the pointer must leave the tab bar by before the tab comes out

    def __init__(self, win):
        super().__init__()
        self.win = win
        self.setAcceptDrops(True)
        self._press = None
        self.currentChanged.connect(lambda _i: self._dim_others())
        # every tab the same width, a long name shortened in the middle (its end, often
        # what tells two files apart, kept); the whole name and folder on hover (MrWorldAr,
        # #218: a long name made its tab several times wider than the others)
        self.setElideMode(Qt.ElideMiddle)
        self.setExpanding(False)

    TAB_CHARS = 24          # a tab's width, in average characters of its font
    MIN_CHARS = 10          # the narrowest it shrinks to before the scroll arrows show

    def _chars_width(self, chars):
        fm = self.fontMetrics()
        return fm.averageCharWidth() * chars + fm.height() * 2      # (+ close button)

    def _room(self):
        """The width the tabs have: the tab area less the open-documents button beside it."""
        tabs = self.parentWidget()
        if not isinstance(tabs, QTabWidget):
            return None
        room = tabs.width()
        corner = tabs.cornerWidget(Qt.TopRightCorner)
        if corner is not None and corner.isVisible():
            room -= corner.sizeHint().width()
        return room

    def _tab_width(self):
        """Every tab one width: the full width while they all fit, then shrinking together to
        share the room (the owner, 18 Dec 2026), the scroll arrows only once they're all at
        the narrowest."""
        full = self._chars_width(self.TAB_CHARS)
        room = self._room()
        if not room or self.count() < 1:
            return full
        return max(self._chars_width(self.MIN_CHARS), min(full, room // self.count()))

    def tabSizeHint(self, index):
        size = super().tabSizeHint(index)
        size.setWidth(self._tab_width())
        return size

    def minimumTabSizeHint(self, index):
        return self.tabSizeHint(index)

    # ---- which document is in front (the owner, 11 Nov: hard to tell in dark mode) ------
    ACCENT_PX = 3

    def _dim_others(self):
        """The front tab's name in the full text color, the others' a little dimmer."""
        pal = self.palette()
        full = pal.color(QPalette.WindowText)
        back = pal.color(QPalette.Window)
        dim = QColor(int(full.red() * 0.62 + back.red() * 0.38),
                     int(full.green() * 0.62 + back.green() * 0.38),
                     int(full.blue() * 0.62 + back.blue() * 0.38))
        cur = self.currentIndex()
        for i in range(self.count()):
            self.setTabTextColor(i, full if i == cur or self.count() < 2 else dim)

    def tabInserted(self, index):
        super().tabInserted(index)
        self._dim_others()

    def tabRemoved(self, index):
        super().tabRemoved(index)
        self._dim_others()

    def changeEvent(self, e):
        super().changeEvent(e)
        if e.type() == QEvent.PaletteChange:        # (the theme changed)
            self._dim_others()

    def paintEvent(self, e):
        super().paintEvent(e)
        i = self.currentIndex()
        if i < 0 or self.count() < 2:
            return
        r = self.tabRect(i)
        accent = self.palette().color(QPalette.Highlight)
        p = QPainter(self)
        tint = QColor(accent)
        tint.setAlpha(40 if self.palette().color(QPalette.Window).lightness() < 128 else 26)
        p.fillRect(r, tint)
        p.fillRect(r.x(), r.y(), r.width(), self.ACCENT_PX, accent)
        p.end()

    def mousePressEvent(self, e):
        if e.button() == Qt.LeftButton:
            self._press = self.tabAt(e.position().toPoint())
        super().mousePressEvent(e)

    def mouseMoveEvent(self, e):
        pos = e.position().toPoint()
        if self._press is not None and self._press >= 0 and e.buttons() & Qt.LeftButton and \
                (pos.y() < -self.PULL or pos.y() > self.height() + self.PULL):
            index, self._press = self._press, None
            # end the tab bar's own reorder drag before the tab leaves it
            release = QMouseEvent(QEvent.MouseButtonRelease, e.position(), e.globalPosition(),
                                  Qt.LeftButton, Qt.NoButton, e.modifiers())
            super().mouseReleaseEvent(release)
            self.win.drag_tab_out(index)
            return
        super().mouseMoveEvent(e)

    def mouseReleaseEvent(self, e):
        self._press = None
        super().mouseReleaseEvent(e)

    def dragEnterEvent(self, e):
        if e.mimeData().hasFormat(TAB_MIME):
            e.acceptProposedAction()

    def dragMoveEvent(self, e):
        if e.mimeData().hasFormat(TAB_MIME):
            e.acceptProposedAction()

    def dropEvent(self, e):
        if not e.mimeData().hasFormat(TAB_MIME):
            return
        src, index = tab_from_mime(e.mimeData())
        if src is None:
            return
        at = self.tabAt(e.position().toPoint())
        self.win.receive_tab(src, index, at)
        e.acceptProposedAction()


def tab_from_mime(mime):
    """(source window, tab index) a dragged tab stands for, or (None, None)."""
    try:
        wid, index = bytes(mime.data(TAB_MIME)).decode("ascii").split(":")
        src = next(w for w in windows() if str(id(w)) == wid)
        return src, int(index)
    except (ValueError, StopIteration):
        return None, None


class _Tabs(QTabWidget):
    def __init__(self, win):
        super().__init__()
        self.setTabBar(_TabBar(win))


class _ThumbList(QListWidget):
    """The Pages panel's thumbnails. A page dragged to a new place scrolls the list when the
    pointer nears its top or bottom, faster the nearer it gets, and keeps scrolling while the
    pointer is above or below the list, so a page can go anywhere in a long document (Qt's
    own scrolls only within 16 pixels of the edge, slowly, and stops once the pointer is out
    of the list)."""
    EDGE = 48           # pixels from the top or bottom where scrolling starts
    TICK_MS = 30
    MAX_STEP = 40       # pixels a tick past the edge (about 1,300 a second)

    def __init__(self):
        super().__init__()
        self.setVerticalScrollMode(QAbstractItemView.ScrollPerPixel)
        self.dragging = False
        self._scroll_timer = QTimer(self)
        self._scroll_timer.setInterval(self.TICK_MS)
        self._scroll_timer.timeout.connect(self.scroll_tick)

    def scroll_step(self, y):
        """Pixels to scroll a tick with the pointer at y in the list (negative: up)."""
        h = self.viewport().height()
        edge = max(8.0, min(self.EDGE, h / 4))
        if y < edge:
            depth = (edge - y) / edge           # 0 where scrolling starts, 1 at the edge
        elif y > h - edge:
            depth = (y - (h - edge)) / edge
        else:
            return 0
        step = max(2, round(self.MAX_STEP * min(depth, 2.0) / 2))
        return -step if y < edge else step

    def pointer_y(self):
        return self.viewport().mapFromGlobal(QCursor.pos()).y()

    def scroll_tick(self):
        if not self.dragging:
            self._scroll_timer.stop()
            return
        step = self.scroll_step(self.pointer_y())
        if step:
            bar = self.verticalScrollBar()
            bar.setValue(bar.value() + step)

    def startDrag(self, actions):
        self.dragging = True
        self.setAutoScroll(False)               # (this one scrolls instead)
        self._scroll_timer.start()
        try:
            super().startDrag(actions)          # (returns when the page is dropped)
        finally:
            self.dragging = False
            self._scroll_timer.stop()
            self.setAutoScroll(True)


class _FindBox(QLineEdit):
    """The Find box: Enter = next match, Shift+Enter = previous (returnPressed can't tell)."""
    previousRequested = Signal()

    def keyPressEvent(self, e):
        if e.key() in (Qt.Key_Return, Qt.Key_Enter) and e.modifiers() & Qt.ShiftModifier:
            self.previousRequested.emit()
            return
        super().keyPressEvent(e)

class _GroupTip(QObject):
    """The tip of a button for a group of tools (Shapes, Measure): the tool its face shows,
    with its shortcut, then what the group holds. (A button takes its face's tip each time
    that tool changes, so the group's text is put together when the tip is shown.)"""

    @staticmethod
    def text(button):
        face = button.defaultAction()
        group = button.property("kz_group_tip") or ""
        return "\n".join(t for t in ((face.toolTip() if face else ""), group) if t)

    def eventFilter(self, obj, e):
        if e.type() == QEvent.ToolTip:
            text = self.text(obj)
            if text:
                QToolTip.showText(e.globalPos(), text, obj)
                return True
        return False


class _StatusBar(QStatusBar):
    """The status bar. A message too long for the room left of the page controls (often in
    Spanish) ends in "..." instead of running under them; hover over it for all of it. (Qt
    draws a message itself, from C++ as well, as with a menu command's status tip, so the
    message is drawn here.)

    On a narrow window (snapped to half of a laptop's screen, MrWorldAr #217) the controls
    in `squeeze` are hidden, the first first, until the others fit, and come back when there
    is room again: the bar asks for no more width than the controls always kept on it."""

    GAP = 6             # px between two controls on the bar (with their frames)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.squeeze = []           # controls hidden when the bar is too narrow, first first
        self._squeezed = set()      # the ones hidden here (shown again when there's room)
        self._fitting = False

    def _kept(self):
        """The controls on the bar that are never hidden for room."""
        return [w for w in self._controls() if w not in self.squeeze]

    def _grip(self):
        g = self.findChild(QSizeGrip)
        return g.sizeHint().width() if g is not None and g.isVisible() else 0

    def minimumSizeHint(self):
        size = super().minimumSizeHint()
        need = sum(max(w.minimumSizeHint().width(), w.minimumWidth()) + self.GAP
                   for w in self._kept()) + self._grip() + 12
        size.setWidth(min(size.width(), need))
        return size

    def unsqueeze(self, w):
        """w was shown or hidden for another reason (the ribbon layout): not the bar's to
        show again."""
        self._squeezed.discard(w)

    def fit(self):
        """Hide the controls in `squeeze` that don't fit, and show again the ones that do."""
        import shiboken6
        if self._fitting or not shiboken6.isValid(self):
            return
        # a closing window's controls can go before its bar (a resize on the way out)
        self.squeeze = [w for w in self.squeeze if shiboken6.isValid(w)]
        self._squeezed = {w for w in self._squeezed if shiboken6.isValid(w)}
        self._fitting = True
        try:
            def on_bar(w):          # wanted on the bar: shown, or hidden here for room
                return w in self._squeezed or not w.isHidden()

            def room(w):            # the width it takes (a group: less what's counted apart)
                inner = w.parentWidget() is not self
                apart = sum(x.sizeHint().width() + 1 for x in self.squeeze
                            if x.parentWidget() is w and not x.isHidden())
                return w.sizeHint().width() - apart + (1 if inner else self.GAP)

            wanted = [w for w in self.squeeze if on_bar(w) and
                      (w.parentWidget() is self or
                       (w.parentWidget() is not None and on_bar(w.parentWidget())))]
            need = sum(w.sizeHint().width() + self.GAP for w in self._kept()) + \
                self._grip() + 12
            shown = list(wanted)
            while shown and need + sum(room(w) for w in shown) > self.width():
                shown.pop(0)
            for w in wanted:
                if w in shown and w.isHidden():
                    self._squeezed.discard(w)
                    w.show()
                elif w not in shown and not w.isHidden():
                    self._squeezed.add(w)
                    w.hide()
        finally:
            self._fitting = False

    def resizeEvent(self, e):
        super().resizeEvent(e)
        self.fit()

    def _controls(self):
        """The widgets shown on the bar (beside a message: only the ones kept on it), not
        its size grip or a tool tip's window."""
        return [w for w in self.findChildren(QWidget, options=Qt.FindDirectChildrenOnly)
                if w.isVisible() and not w.isWindow() and not isinstance(w, QSizeGrip)]

    def message_rect(self):
        """Where the message goes: from the left to the first control kept on the bar."""
        right = self.width() - 12
        for w in self._controls():
            right = min(right, w.x() - 2)
        return QRect(6, 0, max(0, right - 6), self.height())

    def shown_message(self):
        """The message as drawn (ending in "..." when it doesn't fit)."""
        return self.fontMetrics().elidedText(self.currentMessage(), Qt.ElideRight,
                                             self.message_rect().width())

    def paintEvent(self, e):
        msg = self.currentMessage()
        if not msg:
            return super().paintEvent(e)
        # (as QStatusBar paints itself, with the message elided)
        p = QPainter(self)
        opt = QStyleOption()
        opt.initFrom(self)
        self.style().drawPrimitive(QStyle.PE_PanelStatusBar, opt, p, self)
        for w in self._controls():
            item = QStyleOption()
            item.rect = w.geometry().adjusted(-2, -1, 2, 1)
            item.palette = self.palette()
            item.state = QStyle.State_None
            self.style().drawPrimitive(QStyle.PE_FrameStatusBarItem, item, p, w)
        p.setPen(self.palette().windowText().color())
        p.drawText(self.message_rect(), int(Qt.AlignLeading | Qt.AlignVCenter |
                                            Qt.TextSingleLine), self.shown_message())

    def event(self, e):
        if e.type() == QEvent.ToolTip and self.currentMessage() and \
                self.message_rect().contains(e.pos()):
            if self.shown_message() != self.currentMessage():
                QToolTip.showText(e.globalPos(), self.currentMessage(), self)
            else:
                QToolTip.hideText()
            return True
        return super().event(e)


class FlattenDialog(QDialog):
    """Document > Flatten...: what to make part of the page, and on which pages."""

    def __init__(self, parent, has_fields=True):
        super().__init__(parent)
        self.setWindowTitle(tr("Flatten"))
        lay = QVBoxLayout(self)
        intro = QLabel(tr("What you flatten becomes part of the page. It looks the same, but no "
                          "PDF program sees it as a markup or a field any more: it can't be "
                          "edited, moved or filled in as one."))
        intro.setWordWrap(True)
        lay.addWidget(intro)
        form = QFormLayout()
        what = QVBoxLayout()
        self.rb_all_kinds = QRadioButton(tr("Markups and form fields"))
        self.rb_fields = QRadioButton(tr("Form fields only (markups stay markups)"))
        self.rb_fields.setToolTip(tr("What was typed, ticked or picked in the form becomes part "
                                     "of the page; comments and markups stay editable"))
        self.rb_fields.setEnabled(has_fields)
        if not has_fields:
            self.rb_fields.setToolTip(tr("This document has no form fields"))
        self.rb_all_kinds.setChecked(True)
        what.addWidget(self.rb_all_kinds)
        what.addWidget(self.rb_fields)
        form.addRow(tr("Flatten:"), what)
        self.pages = QComboBox()
        self.pages.addItems([tr("All pages"), tr("Current page only")])
        form.addRow(tr("Pages:"), self.pages)
        lay.addLayout(form)
        note = QLabel(tr("Not a security lock: programs that edit page content (Acrobat, "
                         "PDF-XChange) can still change the page. To make changes detectable, "
                         "digitally sign it with the lock against changes (certify). Undo works "
                         "until you close the file."))
        note.setWordWrap(True)
        lay.addWidget(note)
        btns = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        btns.button(QDialogButtonBox.Ok).setText(tr("Flatten"))
        btns.accepted.connect(self.accept)
        btns.rejected.connect(self.reject)
        lay.addWidget(btns)


class MainWindow(QMainWindow):
    def __init__(self, primary=None):
        """primary (the default): the app's main window, which owns the session (closing it
        closes the others). A window a tab was pulled out into is not: closing its last
        tab closes it."""
        super().__init__()
        from . import gc_main
        gc_main.install()           # (Python's collector runs on this thread only)
        from . import wheel_guard
        wheel_guard.install()       # (the wheel scrolls; it doesn't change dropdowns)
        self.setStatusBar(_StatusBar(self))
        from . import paths
        self.settings = paths.settings()
        self.primary = True if primary is None else bool(primary)
        import weakref
        ref = weakref.ref(self)
        _WINDOW_REFS.append(ref)
        self.destroyed.connect(lambda *_: _forget_window(ref))
        if not self.primary:
            self.setAttribute(Qt.WA_DeleteOnClose)
        self.setWindowTitle(_title_base())
        self.resize(1300, 900)
        self.setAcceptDrops(True)
        # start with the mouse mode's tool: the Hand (scroll by dragging, like most viewers),
        # Select (Standard) or Edit objects (CAD)
        from . import mouse_modes
        mouse_modes.apply(self.settings)
        self.tool = mouse_modes.default_tool(mouse_modes.mode(self.settings))
        self._last_basic_tool = self.tool
        self._sig_cache = {}            # (person, kind) -> png, for this run of the app only

        self.tabs = _Tabs(self)
        self.tabs.setTabsClosable(True)
        self.tabs.setMovable(True)
        self.tabs.setDocumentMode(True)
        self.tabs.tabCloseRequested.connect(self.close_tab)
        self.tabs.currentChanged.connect(self._on_tab_changed)
        self.tabs.tabBar().setContextMenuPolicy(Qt.CustomContextMenu)
        self.tabs.tabBar().customContextMenuRequested.connect(self._tab_menu)
        # the open documents in a list, beside the tabs: one click to any of them, however
        # many are open (issue #150, as PDF-XChange's)
        self.tab_list_btn = QToolButton()
        self.tab_list_btn.setArrowType(Qt.DownArrow)
        self.tab_list_btn.setAutoRaise(True)
        self.tab_list_btn.setPopupMode(QToolButton.InstantPopup)
        self.tab_list_btn.setToolTip(tr("Open documents: pick one to show it"))
        tab_list = QMenu(self.tab_list_btn)
        tab_list.aboutToShow.connect(lambda m=tab_list: self._fill_tab_list(m))
        self.tab_list_btn.setMenu(tab_list)
        self.tabs.setCornerWidget(self.tab_list_btn, Qt.TopRightCorner)
        self.setCentralWidget(self.tabs)

        self._build_sidebar()
        self._build_actions()
        self._build_menus()
        self._build_toolbars()
        from .scale_display import ScaleStatusLabel
        self.scale_label = ScaleStatusLabel()
        self.scale_label.clicked.connect(self.set_scale)
        # the page's size and the pointer's place on it, in the rulers' units (rulers.py)
        self.pointer_label = QLabel()
        self.pointer_label.setToolTip(tr("The page's size, and where the pointer is on it "
                                         "from its top-left corner (the units: right-click a "
                                         "ruler, View > Rulers)"))
        self.statusBar().addPermanentWidget(self.pointer_label)
        # Reuse: the tool stays picked after a markup is drawn (on), or goes back to the
        # mouse mode's tool (off), as Bluebeam's Reuse button
        self.reuse_btn = QToolButton()
        self.reuse_btn.setText(tr("Reuse"))
        self.reuse_btn.setCheckable(True)
        self.reuse_btn.setAutoRaise(True)
        self.reuse_btn.setChecked(self.settings.value("reuse_tools", "true") == "true")
        self.reuse_btn.setToolTip(tr("Reuse: after drawing a markup, keep its tool for the "
                                     "next one (on), or go back to the mouse mode's tool "
                                     "(off)"))
        self.reuse_btn.toggled.connect(self._set_reuse)
        DocumentView.reuse_tools = self.reuse_btn.isChecked()
        self.statusBar().addPermanentWidget(self.reuse_btn)
        self.statusBar().addPermanentWidget(self.scale_label)
        # hidden first when the window is narrow (the fit buttons are in the zoom box's list too)
        self.statusBar().squeeze = [self.pointer_label, self.zoom_slider, self.view_group,
                                    self.reuse_btn, self.scale_label]
        self._thumb_queue = []
        self._thumb_timer = QTimer(self, interval=0)
        self._thumb_timer.timeout.connect(self._thumb_step)
        self._build_split()
        self._build_panel_strip()
        self._apply_icons()
        self._apply_saved_shortcuts()
        self._update_ui()
        self._refresh_props()
        QApplication.instance().installEventFilter(self)

        geo = paths.stored_bytes(self.settings, "geometry")
        if geo is not None:
            self.restoreGeometry(geo)
        self._restore_layout()
        self._sync_mouse_actions()          # (after the saved layout: the CAD command line)
        if sys.platform == "darwin":
            # (once every menu command exists: the application menu's three, nothing else)
            from . import macos
            macos.set_menu_roles(self)
            for b in (self.shapes_btn, self.measure_btn):    # (their tips, put together)
                b.setToolTip(_GroupTip.text(b))

    def _restore_layout(self, state=None):
        """Bring back the panels as they were when KanzonasPDF was last closed (or as state
        has them: a window's saveState): which ones were open, their sizes and sides, and
        which was in front where panels share a tab bar. A layout saved by 1.16 or older
        (LAYOUT_VERSION 1) still brings back the panels it knew (Pages, Properties, Tool
        chest, Markups list); the panels that were tabs of Pages then stay closed below it."""
        if state is None:
            state = paths.stored_bytes(self.settings, "window_state")
        if state is None:
            return
        if not self.restoreState(state, LAYOUT_VERSION) and \
                not self.restoreState(state, LAYOUT_VERSION - 1):
            return
        # the toolbars follow the ribbon / classic choice and the panel strip option, not the
        # saved layout (they normally agree; this keeps them right if a setting was changed)
        self._apply_ui_mode()
        self._toggle_panel_strip(self.a_panel_strip.isChecked())
        self.split_dock.hide()          # a second view belongs to a document; start without

    # ---- construction -----------------------------------------------------
    def _build_panel_strip(self):
        """PDF-XChange style icon strip on the left edge: an icon for each panel; click it to
        open that panel (several can be open at once, side_panels.py), click it again to close
        the panel (the strip stays)."""
        from . import theme
        ps = self.panel_strip = QToolBar(tr("Panels"))
        ps.setObjectName("panel_strip")
        ps.setMovable(False)
        ps.setIconSize(QSize(18, 18))
        ps.setOrientation(Qt.Vertical)
        ps.toggleViewAction().setVisible(False)
        self.addToolBar(Qt.LeftToolBarArea, ps)
        self.strip_actions = {}         # panel (dock) -> its icon on the strip
        self._strip_icons = []          # (action, icon name), re-tinted when the theme changes
        for entry in (
                (self.dock, tr("Pages"), "file-multiple-outline",
                 tr("Pages panel (click again to fold it away)")),
                (self.bookmarks_dock, tr("Bookmarks"), "bookmark-outline",
                 tr("Bookmarks panel (click again to fold it away)")),
                (self.layers_dock, tr("Layers"), "layers-outline",
                 tr("Layers panel (click again to fold it away)")),
                (self.objects_dock, tr("Objects"), "shape-outline",
                 tr("Objects panel (click again to fold it away)")),
                (self.sets_dock, tr("Sets"), "folder-multiple-outline",
                 tr("Sets panel (click again to fold it away)")),
                None,
                (self.props_dock, tr("Properties"), "tune-variant",
                 tr("Properties panel (click again to fold it away)")),
                (self.chest_dock, tr("Tool chest"), "toolbox-outline",
                 tr("Tool chest (click again to fold it away)")),
                (self.markups_dock, tr("Markups list"), "comment-text-multiple-outline",
                 tr("Markups list (click again to fold it away)"))):
            if entry is None:
                ps.addSeparator()
                continue
            dock, label, icon, tip = entry
            a = _action(theme.icon_named(icon), label, self, checkable=True)
            self._strip_icons.append((a, icon))
            a.setToolTip(tip)
            a.triggered.connect(lambda _=False, d=dock: self._toggle_panel(d))
            ps.addAction(a)
            self.strip_actions[dock] = a
        if self.a_attachments.icon().isNull():
            self.a_attachments.setIcon(theme.icon_named("paperclip"))
            self._strip_icons.append((self.a_attachments, "paperclip"))
        ps.addAction(self.a_attachments)
        self.a_panel_strip = _action(tr("Show panel &strip (left edge)"), self, checkable=True)
        self.a_panel_strip.setToolTip(tr("Icons on the left edge that open and close the "
                                         "panels, several at once"))
        self.a_panel_strip.setChecked(self.settings.value("panel_strip", "true") != "false")
        self.a_panel_strip.toggled.connect(self._toggle_panel_strip)
        self.view_menu.addAction(self.a_panel_strip)
        self._toggle_panel_strip(self.a_panel_strip.isChecked())

    def _left_panel(self, name, title, panel):
        """A panel that starts closed on the left, below the ones there (Bookmarks, Layers,
        Objects, Sets)."""
        dock = side_panels.PanelDock(name, title, self._narrowable(panel))
        dock.setMinimumWidth(70)
        self.addDockWidget(Qt.LeftDockWidgetArea, dock, Qt.Vertical)
        dock.hide()
        return dock

    def _panels(self):
        """Every panel of the window (side_panels.PanelDock), in the panel strip's order."""
        return [self.dock, self.bookmarks_dock, self.layers_dock, self.objects_dock,
                self.sets_dock, self.props_dock, self.chest_dock, self.markups_dock]

    def _panel_actions(self):
        """(panel, its command in the menus)"""
        return [(self.dock, self.a_sidebar), (self.bookmarks_dock, self.a_bookmarks),
                (self.layers_dock, self.a_layers_panel), (self.objects_dock, self.a_objects_panel),
                (self.sets_dock, self.a_sets_panel), (self.props_dock, self.a_props),
                (self.chest_dock, self.a_chest), (self.markups_dock, self.a_markups)]

    def _toggle_panel(self, dock):
        """A panel's icon, menu command or key: open it, or close it when it's showing."""
        side_panels.toggle(self, dock)
        self._sync_panels()

    def _sync_panels(self):
        """Check marks on the strip and in the menus: the panels on screen."""
        if not hasattr(self, "a_markups") or QApplication.closingDown():
            return          # (still being built, or the app is being torn down)
        strip = getattr(self, "strip_actions", {})
        for dock, a in self._panel_actions():
            on = side_panels.showing(dock)
            a.setChecked(on)
            if dock in strip:
                strip[dock].setChecked(on)

    def _toggle_panel_strip(self, on):
        self.settings.setValue("panel_strip", "true" if on else "false")
        self.panel_strip.setVisible(on)
        self._sync_panels()

    def _group_widget(self, items):
        """A row of actions and widgets that can live in a toolbar or the status bar."""
        w = QWidget()
        h = QHBoxLayout(w)
        h.setContentsMargins(0, 0, 0, 0)
        h.setSpacing(1)
        for it in items:
            if isinstance(it, QAction):
                b = QToolButton()
                b.setDefaultAction(it)
                b.setAutoRaise(True)
                b.setIconSize(QSize(16, 16))
                it = b
            h.addWidget(it)
        w.setSizePolicy(QSizePolicy.Fixed, QSizePolicy.Fixed)
        return w

    @staticmethod
    def _group_cmd_tip():
        return tr("Group the selected markups, or the selected lines, shapes, pictures and text "
                  "of the page: a click on one selects them all, to move, copy or delete them "
                  "together (Ctrl+G)")

    def _act(self, text, slot, shortcut=None, tip=None):
        a = _action(text, self)
        a.triggered.connect(slot)
        if shortcut:
            a.setShortcut(QKeySequence(shortcut))
        if tip:
            a.setToolTip(tip)
            a.setStatusTip(tip)
        return a

    def _build_bookmark_actions(self):
        """Document > Bookmark tools (and the Bookmarks panel's ⋯ menu); Insert table of
        contents."""
        def make(source):
            from . import bookmarks_ui
            return bookmarks_ui.make_bookmarks(self, source)

        def toc():
            from . import bookmarks_ui
            return bookmarks_ui.insert_toc(self)
        bm = lambda: self.bookmarks                     # noqa: E731
        self.a_bm_add_view = self._act(
            tr("Add bookmark at current &view"), self.bookmark_here, "Ctrl+B",
            tr("A bookmark to the place the window shows (to the selected text, named after "
               "it, when text is selected)"))
        self.a_bm_set_dest = self._act(
            tr("Set bookmark &destination to current view"), self.bookmark_destination_here,
            tip=tr("The selected bookmark goes to the place the window shows now"))
        self.a_bm_headings = self._act(
            tr("Make bookmarks from &headings..."),
            lambda: make("headings"),
            tip=tr("Find the headings by their size, weight and numbering and make a bookmark "
                   "tree from them (you check it first)"))
        self.a_bm_tags = self._act(
            tr("Bookmarks from &tagged structure..."),
            lambda: make("tags"),
            tip=tr("Make the bookmarks from a tagged PDF's headings (H1-H6): exact"))
        self.a_bm_sheets = self._act(
            tr("Bookmarks from &sheet numbers..."),
            lambda: make("sheets"),
            tip=tr("For a drawing set: a bookmark for each sheet, \"A-101  FIRST FLOOR PLAN\", "
                   "read from the title blocks"))
        self.a_bm_sort_page = self._act(tr("Sort bookmarks by &page"),
                                        lambda: bm().sort("page"))
        self.a_bm_sort_name = self._act(tr("Sort bookmarks by &name"),
                                        lambda: bm().sort("name"))
        self.a_bm_expand = self._act(tr("&Expand all bookmarks"), lambda: bm().expand_all())
        self.a_bm_collapse = self._act(tr("C&ollapse all bookmarks"),
                                       lambda: bm().collapse_all())
        self.a_bm_bold = self._act(tr("&Bold bookmark (on/off)"),
                                   lambda: bm().toggle_style("bold"))
        self.a_bm_italic = self._act(tr("&Italic bookmark (on/off)"),
                                     lambda: bm().toggle_style("italic"))
        self.a_bm_color = self._act(tr("Bookmark co&lor..."), lambda: bm().pick_color())
        self.a_toc = self._act(
            tr("Insert table of &contents..."), toc,
            tip=tr("Pages listing the bookmarks with their page numbers, each line a link to "
                   "its page (again: updates the one made before)"))
        self.bookmark_tools = [self.a_bm_add_view, self.a_bm_set_dest, None,
                               self.a_bm_headings, self.a_bm_tags, self.a_bm_sheets, None,
                               self.a_bm_sort_page, self.a_bm_sort_name, self.a_bm_expand,
                               self.a_bm_collapse, None, self.a_bm_bold, self.a_bm_italic,
                               self.a_bm_color]
        self.bookmark_actions = [a for a in self.bookmark_tools if a is not None] + [self.a_toc]
        self.bookmarks.set_menu_actions(self.bookmark_tools + [None, self.a_toc])  # (panel's ⋯)

    def bookmark_here(self):
        """Ctrl+B: a bookmark to what the window shows (not while typing in a text box)."""
        from PySide6.QtWidgets import QLineEdit, QPlainTextEdit, QTextEdit
        if self.view() is None or isinstance(QApplication.focusWidget(),
                                             (QLineEdit, QTextEdit, QPlainTextEdit)):
            return
        self._show_bookmarks()
        self.bookmarks.add_at_view()

    def bookmark_destination_here(self):
        if self.view() is None:
            return
        if self.bookmarks._index() is None:
            self._show_bookmarks()
            self.statusBar().showMessage(tr("Select a bookmark in the Bookmarks panel first"),
                                         4000)
            return
        if self.bookmarks.set_destination():
            self.statusBar().showMessage(tr("The bookmark now goes to this view"), 4000)

    def _build_actions(self):
        v = self.view
        self.a_new = self._act(tr("&New PDF..."), self.new_pdf, QKeySequence.New,
                               tr("Start a new PDF with a blank page (it asks for the page size)"))
        self.a_open = self._act(tr("&Open..."), self.open_dialog, QKeySequence.Open)
        self.a_save = self._act(tr("&Save"), self.save, QKeySequence.Save)
        self.a_save_as = self._act(tr("Save &As..."), self.save_as, QKeySequence.SaveAs)
        self.a_save_pdfa = self._act(tr("Save as P&DF/A..."), self.save_as_pdfa,
                                     tip=tr("Save an archival copy (PDF/A-2b): fonts embedded, "
                                            "colors defined, no scripts; the tab then shows it"))
        self.a_check_pdfa = self._act(tr("Chec&k PDF/A..."), self.check_pdfa,
                                      tip=tr("List what keeps this document from being PDF/A, "
                                             "page by page, and what Save as PDF/A fixes"))
        self.a_print = self._act(tr("&Print..."), self.print_doc, QKeySequence.Print)
        self.a_doc_props = self._act(tr("Doc&ument properties..."), self.document_properties,
                                     tip=tr("The document's title, author, subject and keywords, "
                                            "and what the file is"))
        self.a_close = self._act(tr("&Close tab"), lambda: self.close_tab(self.tabs.currentIndex()),
                                 "Ctrl+W")
        # (Ctrl+F4 too, Windows' own key for closing a document; Keyboard shortcuts changes
        # the first, Ctrl+W, and a key given there replaces both)
        self.a_close.setShortcuts([QKeySequence("Ctrl+W"), QKeySequence("Ctrl+F4")])
        # the next or previous document's tab, round from the last to the first, as in web
        # browsers and Acrobat (MrWorldAr, #217); in no menu: the palette and Keyboard
        # shortcuts have them
        self.a_next_tab = self._act(tr("Next tab"), lambda: self._step_tab(1), "Ctrl+Tab",
                                    tr("Show the next document's tab (after the last, the first)"))
        self.a_prev_tab = self._act(tr("Previous tab"), lambda: self._step_tab(-1),
                                    "Ctrl+Shift+Tab",
                                    tr("Show the previous document's tab (before the first, "
                                       "the last)"))
        self.addActions([self.a_next_tab, self.a_prev_tab])     # (keys from anywhere in it)
        if sys.platform == "darwin":
            # macOS: Quit (Command-Q, in the application menu) ends the whole program, from
            # any window, as Mac programs do
            self.a_exit = self._act(tr("E&xit"), self._quit_all, QKeySequence.Quit)
        else:
            self.a_exit = self._act(tr("E&xit"), self.close, "Alt+F4")
        self.a_detach = self._act(tr("Move tab to new &window"), self.detach_current, "Ctrl+Shift+N",
                                  tip=tr("Open this document in its own window (for a second "
                                         "monitor); drag the tab out of the tab bar does the same"))
        self.a_prefs = self._act(tr("Pre&ferences..."), self.preferences, "Ctrl+K",
                                 tip=tr("All the remembered options in one place (Ctrl+K)"))
        d = self._doc_view          # (a view-only tab: its original's undo history)
        self.a_undo = self._act(tr("&Undo"), lambda: d() and d().undo(), QKeySequence.Undo)
        self.a_redo = self._act(tr("&Redo"), lambda: d() and d().redo(), QKeySequence.Redo)
        self.a_find = self._act(tr("&Find"), self._focus_search, QKeySequence.Find)
        # (macOS: Command-H hides the program; Command-Option-F is its Find and Replace)
        replace_key = "Ctrl+Alt+F" if sys.platform == "darwin" else "Ctrl+H"
        self.a_replace = self._act(tr("R&eplace text..."), self.replace_text, replace_key,
                                   tip=tr("Find text in the page and replace it (Ctrl+H)")
                                   .replace("Ctrl+H", replace_key))
        # clipboard: text, markups, or pages (when the page list has the focus)
        self.a_copy = self._act(tr("&Copy"), lambda: self._clipboard("copy"), QKeySequence.Copy,
                                tip=tr("Copy the selected text, markups, or pages (in the page list)"))
        self.a_cut = self._act(tr("Cu&t"), lambda: self._clipboard("cut"), QKeySequence.Cut,
                               tip=tr("Cut the selected text (removes it from the page), markups or pages"))
        self.a_paste = self._act(tr("&Paste"), lambda: self._clipboard("paste"), QKeySequence.Paste,
                                 tip=tr("Paste markups, pages, a picture, or text (as a text box) "
                                        "where the mouse is"))
        self.a_select_all = self._act(tr("Select &all text"), lambda: self._clipboard("all"),
                                      QKeySequence.SelectAll,
                                      tip=tr("Select all the text on the current page (or all pages "
                                             "in the page list)"))
        self.a_duplicate = self._act(tr("&Duplicate"), lambda: self._clipboard("dup"), "Ctrl+D",
                                     tip=tr("Duplicate the selected markups, or the selected pages "
                                            "when the page list has the focus"))
        self.a_dup_pages = self._act(tr("D&uplicate pages"), lambda: self._page_clip("dup"),
                                     tip=tr("Duplicate the selected pages (page list must be unlocked)"))
        self.a_copy_pages = self._act(tr("Copy pa&ges"), lambda: self._page_clip("copy"))
        self.a_cut_pages = self._act(tr("Cut pages"), lambda: self._page_clip("cut"))
        self.a_paste_pages = self._act(tr("Paste pages after selected"), lambda: self._page_clip("paste"))
        # F3 and Shift+F3 on every system, as the manual says: Qt's own Find next is Ctrl+G
        # (Cmd+G) on a Mac and on GNOME, the key of Group since 1.23.1 (and of Go to page
        # before it), where a key on two commands runs neither
        self.a_find_next = self._act(tr("Find next"), lambda: self._find(False), "F3")
        self.a_find_prev = self._act(tr("Find previous"), lambda: self._find(True), "Shift+F3")
        self.a_zoom_in = self._act(tr("Zoom &in"), lambda: v() and v().zoom_in(), QKeySequence.ZoomIn)
        self.a_zoom_out = self._act(tr("Zoom &out"), lambda: v() and v().zoom_out(),
                                    QKeySequence.ZoomOut)
        self.a_fit_width = self._act(tr("Fit to &width"), lambda: v() and v().fit_width(), "Ctrl+2")
        self.a_fit_page = self._act(tr("Fit to &page"), lambda: v() and v().fit_page(), "Ctrl+0")
        self.a_actual = self._act(tr("&Actual size"), lambda: v() and v().set_zoom(1.0), "Ctrl+1")
        self.a_fit_content = self._act(tr("Fit to content"), lambda: v() and v().fit_content(),
                                       "Ctrl+3",
                                       tip=tr("Zoom so what is drawn on the page fills the "
                                              "window's width, leaving out its empty side "
                                              "margins"))
        # going to pages: the keys (Right, Left, Home, End) are the document's own, so these
        # carry no shortcut that would take arrows from a selection or Home / End from a box
        # being typed in; as commands they're in the palette and on the CAD command line
        self.a_next_page = self._act(tr("&Next page"), lambda: self._step_page(1),
                                     tip=tr("Next page (Right arrow or Page Down)"))
        self.a_prev_page = self._act(tr("&Previous page"), lambda: self._step_page(-1),
                                     tip=tr("Previous page (Left arrow or Page Up)"))
        # Back / Forward: where you were before a jump (a link, a bookmark, Go to page...),
        # also in another document (the owner, 19 Nov 2026)
        self.a_back = self._act(tr("&Back"), self.go_back, "Alt+Left",
                                tip=tr("Back to where you were before the last jump: a link, "
                                       "bookmark, Go to page... (Alt+Left)"))
        self.a_forward = self._act(tr("For&ward"), self.go_forward, "Alt+Right",
                                   tip=tr("Forward again, after Back (Alt+Right)"))
        self.a_back.setEnabled(False)
        self.a_forward.setEnabled(False)
        self._back, self._forward = [], []
        self.a_first_page = self._act(tr("&First page"), lambda: self._step_page(-10 ** 9),
                                      tip=tr("First page (Home)"))
        self.a_last_page = self._act(tr("&Last page"), lambda: self._step_page(10 ** 9),
                                     tip=tr("Last page (End)"))
        self.a_goto_page = self._act(tr("&Go to page..."), self._goto_page_box, "Ctrl+Alt+G",
                                     tip=tr("Type a page number in the page box and press Enter"))
        self.a_sidebar = self._act(tr("Page &thumbnails"), self._toggle_sidebar, "F4")
        self.a_sidebar.setCheckable(True)
        self.a_sidebar.setChecked(True)
        # Ctrl+Shift+Plus/Minus are caught by an event filter (see eventFilter): "+" needs
        # Shift on most keyboards, so normal shortcuts would collide with zoom (Ctrl++).
        # The key names are shown in the menu text after a tab.
        self.a_rot_l = self._act(tr("Rotate page &left\tCtrl+Shift+-"), lambda: self._page_op("rot", -90),
                                 tip=tr("Rotate page counter-clockwise (Ctrl+Shift+Minus)"))
        self.a_rot_r = self._act(tr("Rotate page &right\tCtrl+Shift++"), lambda: self._page_op("rot", 90),
                                 tip=tr("Rotate page clockwise (Ctrl+Shift+Plus)"))
        self.a_rot_l.setIconText(tr("Rotate left"))
        self.a_rot_r.setIconText(tr("Rotate right"))
        self.a_del_page = self._act(tr("&Delete pages"), lambda: self._page_op("del"),
                                    tip=tr("Delete the pages selected in the page list (Ctrl+click "
                                           "or Shift+click for several), or the current page; "
                                           "Delete in the page list does it too"))
        self.a_move_up = self._act(tr("Move page &up"), lambda: self._page_op("move", -1),
                                   "Ctrl+Shift+Up", tr("Move current page up (Ctrl+Shift+Up)"))
        self.a_move_down = self._act(tr("Move page do&wn"), lambda: self._page_op("move", 1),
                                     "Ctrl+Shift+Down", tr("Move current page down (Ctrl+Shift+Down)"))
        self.a_insert_pdf = self._act(tr("&Insert pages from file..."), self.insert_from_file)
        self.a_replace_pages = self._act(tr("Repl&ace pages..."), self.replace_pages,
                                         tip=tr("Replace the drawings of pages with a new "
                                                "revision's (by page or sheet number), keeping "
                                                "their markups, links and bookmarks"))
        self.a_combine = self._act(tr("Co&mbine files..."), self.combine_files,
                                   tip=tr("Combine several PDFs, in the order you choose, into one "
                                          "new PDF"))
        self.a_from_images = self._act(tr("Create PDF from &images..."), self.pdf_from_images,
                                       tip=tr("Make a PDF from pictures: scans, phone photos "
                                              "(JPG, PNG, TIFF...), one page each"))
        self.a_scan = self._act(tr("Scan..."), self.scan,      # (every letter of it is taken)
                                tip=tr("Scan pages from a scanner or printer (on the network "
                                       "or connected to this computer) into a PDF"))
        self.a_insert_blank = self._act(tr("Insert &blank page after current"),
                                        lambda: self._page_op("blank"))
        self.a_extract = self._act(tr("&Extract pages to new file..."), self.extract_pages)
        self.a_sheet_links = self._act(tr("Link sheet &callouts..."), self.link_sheet_callouts,
                                       tip=tr("Read the sheet numbers from the title blocks and make "
                                              "every callout, note and index line that names a sheet a "
                                              "link to it (also to PDFs in the same folder)"))
        self.a_uncrop = self._act(tr("Remove cro&p..."), lambda: self._page_op("uncrop"),
                                  tip=tr("Show the whole page again on this page or all pages"))
        self.a_add_space = self._act(tr("&Add space around page..."), self._add_page_space,
                                     tip=tr("Make the page bigger on the sides you choose, "
                                            "with everything on it staying where it is: room "
                                            "for comments, or to paste other sheets in"))
        self.a_page_size = self._act(tr("Page si&ze..."), self._page_size,
                                     tip=tr("Give pages another size, a paper size or your "
                                            "own, with nothing on them scaled"))
        # print production (print_production.py)
        self.a_page_boxes = self._act(tr("Set page &boxes..."), self._page_boxes,
                                      tip=tr("Trim box (the finished size), bleed box and art "
                                             "box of the pages, for printing"))
        self.a_fix_hairlines = self._act(tr("Fix &hairlines..."), self._fix_hairlines,
                                         tip=tr("Draw lines thinner than a width you choose at "
                                                "that width, so they don't print too faint"))
        self.a_print_check = self._act(tr("Check for p&rinting..."), self._print_check,
                                       tip=tr("Look for what often goes wrong at the printer: "
                                              "fonts not embedded, low-resolution or RGB "
                                              "pictures, mixed sheet sizes, no trim or bleed, "
                                              "hairlines"))
        self.a_show_boxes = self._act(tr("Show page bo&xes"), self._toggle_show_boxes,
                                      tip=tr("Outline the trim (green), bleed (red) and art "
                                             "(blue) boxes the pages have (on screen only)"))
        self.a_show_boxes.setCheckable(True)
        self.a_show_boxes.setChecked(self.settings.value("show_boxes", "false") == "true")
        DocumentView.show_boxes = self.a_show_boxes.isChecked()
        self.a_scale_bar = self._act(tr("Show scale &bar"), self._toggle_scale_bar,
                                     tip=tr("A graphic scale at the bottom left of each page "
                                            "that has a scale, in the drawing's units (on "
                                            "screen only: never printed or saved)"))
        self.a_scale_bar.setCheckable(True)
        self.a_scale_bar.setChecked(self.settings.value("scale_bar", "false") == "true")
        DocumentView.show_scale_bar = self.a_scale_bar.isChecked()
        # (issue #82) the markups on the page and those kept outside it, shown apart; off,
        # those outside it also give their room around the page back
        self.a_show_page_markups = self._act(
            tr("Show markups on the &page"), self._toggle_show_page_markups,
            tip=tr("Show or hide the markups on the pages (those kept outside the pages stay "
                   "as they are)"))
        self.a_show_page_markups.setCheckable(True)
        self.a_show_page_markups.setChecked(True)
        self.a_show_outside = self._act(
            tr("Show markups &outside pages"), self._toggle_show_outside,
            tip=tr("Show or hide the markups kept in the gray beside the pages (saved, not "
                   "printed); hidden, the room around the pages closes up"))
        self.a_show_outside.setCheckable(True)
        self.a_show_outside.setChecked(True)
        self.a_fit_markups = self._act(tr("Fit to page and &markups"), lambda: v() and v().fit_markups(),
                                       tip=tr("Zoom so the page and the markups kept beside it "
                                              "fit in the window"))
        self.a_ocr = self._act(tr("Recognize text (&OCR)..."), self.ocr,
                               tip=tr("Make scanned pages searchable and selectable"))
        self.a_batch = self._act(tr("&Batch processing..."), self.batch_processing,
                                 tip=tr("Do the same steps to many PDFs at once: OCR, PDF/A, "
                                        "Bates numbers, watermarks, flattening, smaller files"))
        self.a_props = self._act(tr("&Properties panel"), self._toggle_props, "F6")
        self.a_props.setCheckable(True)
        self.a_props.setChecked(True)
        self.a_cards = self._act(tr("Show &comment boxes"), self._toggle_cards)
        self.a_cards.setCheckable(True)
        self.a_cards.setChecked(self.settings.value("comment_boxes", "true") != "false")
        self.a_setup_sig = self._act(tr("Set up my &signature..."), lambda: self.setup_signature("signature"))
        self.a_setup_init = self._act(tr("Set up my &initials..."), lambda: self.setup_signature("initials"))
        self.a_security = self._act(tr("Security &properties (passwords && permissions)..."),
                                    self.security_properties,
                                    tip=tr("Require a password to open, and/or restrict printing, "
                                           "editing and copying (AES-256)"))
        self.a_remove_security = self._act(tr("&Remove security"), self.remove_security)
        self.a_sanitize = self._act(tr("Sa&nitize document..."), self.sanitize_document,
                                    tip=tr("Remove hidden data: document information, scripts, "
                                           "attached files, hidden text..."))
        self.a_clear_sigs = self._act(tr("&Clear all digital signatures..."), self.clear_signatures)
        self.a_timestamp = self._act(tr("&Timestamp document..."), self.timestamp_document,
                                     tip=tr("Add a trusted timestamp from a time server: proves the "
                                            "file existed, unchanged, at that time"))
        self.a_multi_sign = self._act(tr("&Multi-place signature or initials..."), self.multi_place)
        # who signs (the owner, 3 Dec 2026: he and his wife sign on the same computer): each
        # person's signature, initials and PIN; the button names the one signing
        self.signer_menu = QMenu(tr("Si&gning as"), self)
        self.signer_menu.aboutToShow.connect(self._fill_signer_menu)
        self.a_signer = self.signer_menu.menuAction()
        self._fill_signer_menu()
        self._show_signer()
        self.a_apply_placeholders = self._act(tr("&Apply all signature placeholders"),
                                              self.apply_placeholders)
        self.a_apply_sel_redact = self._act(tr("Apply &selected redactions"),
                                            lambda: self._apply_selected_redactions())
        # review
        self.a_next_markup = self._act(tr("&Next comment"), lambda: v() and v().goto_markup(1),
                                       "Alt+Down", tip=tr("Go to and select the next comment or markup"))
        self.a_prev_markup = self._act(tr("&Previous comment"), lambda: v() and v().goto_markup(-1),
                                       "Alt+Up", tip=tr("Go to and select the previous comment or markup"))
        self.a_show_markups = self._act(tr("&Show markups"), self._toggle_show_markups,
                                        tip=tr("Hide every comment and markup to see the page as if "
                                               "unmarked (nothing is deleted)"))
        self.a_show_markups.setCheckable(True)
        self.a_show_markups.setChecked(True)
        self.a_delete_markups = self._act(tr("&Delete comments..."), self.delete_comments)
        # replies, review status, comments exchanged as XFDF / FDF, summary (review.py)
        self.a_reply = self._act(tr("&Reply..."), self.reply_to_selected,
                                 tip=tr("Reply to the selected markup: replies show as a "
                                        "thread in the Markups list and in other PDF programs"))
        self.status_actions = {}
        for key, label in (("Accepted", tr("Accepted")), ("Rejected", tr("Rejected")),
                           ("Cancelled", tr("Cancelled")), ("Completed", tr("Completed")),
                           ("None", tr("No status")), ("Marked", tr("Marked"))):
            a = self._act(label, lambda _=False, k=key: self._set_review_status(k))
            a.setCheckable(True)
            self.status_actions[key] = a
        self.a_export_comments = self._act(
            tr("E&xport comments..."), self.export_comments,
            tip=tr("Save the comments, their replies and statuses as an XFDF or FDF file, to "
                   "send without the PDF"))
        self.a_import_comments = self._act(
            tr("&Import comments..."), self.import_comments,
            tip=tr("Add the comments of an XFDF or FDF file to this document (one undo step)"))
        self.a_summarize = self._act(
            tr("Summari&ze comments..."), self.summarize_comments,
            tip=tr("A new PDF listing every comment by page, author, date or type, with "
                   "replies and statuses, to print or save"))
        self.a_flatten_markups = self._act(tr("&Flatten comments..."), self.flatten_comments,
                                           tip=tr("Make comments and markups part of the page; "
                                                  "form fields stay fillable"))
        self.a_hl_fields = self._act(tr("&Highlight form fields"), self._toggle_hl_fields,
                                     tip=tr("Shade fillable form fields so they're easy to find "
                                            "(on screen only)"))
        self.a_hl_fields.setCheckable(True)
        self.a_hl_fields.setChecked(self.settings.value("highlight_fields", "true") != "false")
        DocumentView.highlight_fields = self.a_hl_fields.isChecked()
        self.a_next_field = self._act(tr("&Next form field\tTab"),
                                      lambda: self.view() and self.view().next_field(),
                                      tip=tr("Go to the next form field (Tab; Space or Enter fills it)"))
        self.a_detect_fields = self._act(
            tr("&Detect form fields..."), self.detect_form_fields,
            tip=tr("Find the blank lines, boxes and checkboxes of a flat (or scanned) form and "
                   "make fields there: you see what was found before anything changes"))
        self.a_field_props = self._act(
            tr("Field p&roperties..."), self.field_properties,
            tip=tr("The selected field's name, tooltip, required, calculation, format, range "
                   "and place in the tab order (select it with a form tool, or Tab to it)"))
        self.a_tab_order = self._act(
            tr("Set &tab order..."), self.set_tab_order,
            tip=tr("The order Tab goes through the page's fields: by rows, by columns or your "
                   "own"))
        self.a_check_required = self._act(
            tr("Check &required fields"), self.check_required_fields,
            tip=tr("Flag the required fields that are still empty (also done on Save and "
                   "Print)"))
        self.a_prev_field = self._act(tr("&Previous form field\tShift+Tab"),
                                      lambda: self.view() and self.view().next_field(back=True),
                                      tip=tr("Go to the previous form field (Shift+Tab)"))
        self.a_unlock = self._act(tr("&Unlock with password..."), self.unlock_doc)
        self.export_actions = []
        for eid, label, _flt, _ext in EXPORTS:
            a = self._act(label, lambda _=False, e=eid: self.export_as(e))
            self.export_actions.append(a)
        self.a_chest = self._act(tr("Tool &chest"), self._toggle_chest, "F8")
        self.a_chest.setCheckable(True)
        self.a_compare = self._act(tr("&Compare documents..."), self.compare_documents,
                                   tip=tr("Compare this document with another revision"))
        self.a_header = self._act(tr("&Header && footer, page numbers, Bates..."), self.header_footer)
        self.a_watermark = self._act(tr("&Watermark..."), self.watermark)
        self.a_background = self._act(tr("Bac&kground..."), self.background,
                                      tip=tr("Put a color, gradient or picture behind the page "
                                             "content, on this page or the whole document"))
        self.a_remove_bg = self._act(tr("Remove back&ground..."), self.remove_background)
        self.a_remove_wm = self._act(tr("Remove water&marks..."), self.remove_watermarks,
                                     tip=tr("Remove watermarks added by KanzonasPDF, Adobe Acrobat, "
                                            "PDF-XChange and other apps that mark them as watermarks"))
        self.a_compress = self._act(tr("&Compress (save a smaller copy)..."), self.compress)
        self.a_attachments = self._act(tr("A&ttachments..."), self.show_attachments,
                                       tip=tr("Files embedded in this PDF: open, save or delete them"))
        self.a_bookmarks = self._act(tr("&Bookmarks"),
                                     lambda: self._toggle_panel(self.bookmarks_dock), "F9")
        self.a_bookmarks.setCheckable(True)
        self.a_layers_panel = self._act(tr("La&yers panel"),
                                        lambda: self._toggle_panel(self.layers_dock),
                                        tip=tr("Show or hide the PDF's layers; pick the layer new "
                                               "markups go on"))
        self.a_objects_panel = self._act(tr("Ob&jects panel"),
                                         lambda: self._toggle_panel(self.objects_dock),
                                         tip=tr("The page's markups from front to back: select, "
                                                "lock or hide them"))
        self.a_sets_panel = self._act(tr("S&ets panel"),
                                      lambda: self._toggle_panel(self.sets_dock),
                                      tip=tr("The PDFs of a set and their sheets, as one list"))
        for a in (self.a_layers_panel, self.a_objects_panel, self.a_sets_panel):
            a.setCheckable(True)
        # (1.12) Sets (sets_panel.py)
        self.a_new_set = self._act(tr("New s&et..."), self._new_set,
                                   tip=tr("A set: several PDFs (one per sheet, say) browsed as "
                                          "one document in the Sets panel, without combining "
                                          "them"))
        self.a_open_set = self._act(tr("Open se&t..."), self._open_set_dialog,
                                    tip=tr("Open a set of PDFs in the Sets panel"))
        # Document > Accessibility (accessibility_ui.py)
        acc = [("check_accessibility", tr("Check &accessibility..."),
                tr("List what keeps this document from being accessible to screen readers "
                   "(PDF/UA, WCAG), and what the fixes here deal with")),
               ("auto_tag", tr("Auto-&tag..."),
                tr("Tag an untagged document: headings, paragraphs, lists, tables, figures "
                   "and reading order, for screen readers")),
               ("alt_text", tr("Alt te&xt..."),
                tr("Describe each figure for people who can't see it, or mark it "
                   "decorative")),
               ("reading_order", tr("&Reading order..."),
                tr("The current page's tags numbered in reading order over the page: drag "
                   "them to change it")),
               ("title_language", tr("Title and &language..."),
                tr("The title screen readers announce and the window shows, and the "
                   "document's language")),
               ("field_tooltips", tr("Form field t&ooltips..."),
                tr("The name screen readers say for each form field")),
               ("link_descriptions", tr("Lin&k descriptions..."),
                tr("What screen readers say for each link")),
               ("tab_order", tr("Ta&b order follows the tags"),
                tr("Tab moves through links and fields in the order of the document's tags, "
                   "on every page")),
               ("mark_decorative", tr("Mark as &decorative"),
                tr("Make the pictures and shapes selected with Edit objects artifacts "
                   "(decoration screen readers skip)")),
               ("embed_fonts", tr("&Embed fonts"),
                tr("Embed the standard fonts that aren't (Helvetica, Times, Courier...), as "
                   "Save as PDF/A does")),
               ("identify_pdfua", tr("Identify as PDF/&UA..."),
                tr("Say in the file's metadata that it meets PDF/UA-1 (once the check finds "
                   "nothing)"))]
        self.acc_actions = {}
        attrs = {"check_accessibility": "check", "auto_tag": "autotag", "alt_text": "alt",
                 "reading_order": "order",
                 "title_language": "title", "field_tooltips": "tips",
                 "link_descriptions": "links", "tab_order": "tabs", "mark_decorative": "decor",
                 "embed_fonts": "fonts", "identify_pdfua": "pdfua"}
        for name, text, tip in acc:
            a = self.acc_actions[name] = self._act(text, lambda _=False, n=name:
                                                   self.accessibility(n), tip=tip)
            setattr(self, "a_acc_" + attrs[name], a)         # (a_acc_check...: the ribbon's)
        self._build_bookmark_actions()
        self.a_search_redact = self._act(tr("&Search && redact..."), self.search_redact)
        self.a_apply_redact = self._act(tr("&Apply redactions..."), self.apply_redactions)
        self.a_digisign = self._act(tr("&Digitally sign with certificate..."), self.digital_sign)
        self.a_sig_details = self._act(tr("Digital signature &details..."), self.signature_details)
        self.a_set_scale = self._act(tr("Set &scale..."), self.set_scale)
        self.a_sheet_scales = self._act(tr("Read scales from &title blocks"), self.read_sheet_scales,
                                        tip=tr("Set each page's scale to what its title block says "
                                               "(1/4\" = 1'-0\", 1:50...), for the whole document"))
        self.a_measure_summary = self._act(tr("Measurement &summary..."), self.measure_summary)
        self.a_labels = self._act(tr("Show text &labels on toolbars"), self._toggle_labels)
        self.a_labels.setCheckable(True)
        self.a_labels.setChecked(self.settings.value("toolbar_labels", "false") == "true")
        self.theme_group = QActionGroup(self)
        self.theme_actions = {}
        match = tr("Match &Windows") if sys.platform == "win32" else tr("Match &system")
        for key, label in (("system", match), ("light", tr("&Light")),
                           ("dark", tr("&Dark"))):
            a = _action(label, self, checkable=True)
            a.triggered.connect(lambda _=False, k=key: self.set_theme(k))
            self.theme_group.addAction(a)
            self.theme_actions[key] = a
        self.theme_actions[paths.stored_str(self.settings, "theme", "system",
                                            self.theme_actions)].setChecked(True)
        # Mouse mode: Standard, Hand or CAD (mouse_modes.py), each with its own options
        self.mouse_group = QActionGroup(self)
        self.a_mouse_standard = self._act(tr("Mouse: Standard (arrow, the wheel scrolls)"),
                                          lambda: self.set_mouse_mode("standard"),
                                          tip=tr("Select text and markups with the arrow; the "
                                                 "wheel scrolls, Ctrl+wheel zooms"))
        self.a_mouse_hand = self._act(tr("Mouse: Hand (drag the page)"),
                                      lambda: self.set_mouse_mode("hand"),
                                      tip=tr("Drag to move the page; click a markup to select "
                                             "it; the wheel scrolls"))
        self.a_cad_mouse = self._act(tr("Mouse: CAD (wheel zooms, hold wheel to pan)"),
                                     lambda: self.set_mouse_mode("cad", toggle=True), "F2",
                                     tip=tr("Like AutoCAD: the scroll wheel zooms at the cursor; "
                                            "hold the wheel down and drag to move the sheet; a "
                                            "plus cursor; click, move, click for a box (left to "
                                            "right selects what's inside, right to left what it "
                                            "touches) or hold the button for a lasso; the CAD "
                                            "tab's commands (F2 switches CAD on and off)"))
        for a in (self.a_mouse_standard, self.a_mouse_hand, self.a_cad_mouse):
            a.setCheckable(True)
            self.mouse_group.addAction(a)
        self.a_free_pan = self._act(tr("Free page movement (drag the page past its edges)"),
                                    lambda: self._toggle_mouse_option("free_pan",
                                                                      self.a_free_pan),
                                    tip=tr("The Hand tool (or the held wheel) drags the page "
                                           "anywhere, up, down and sideways, even when the "
                                           "whole page fits in the window"))
        self.a_free_pan.setCheckable(True)
        # the CAD tab's commands (CAD mouse mode): select, then the command (cad_commands.py)
        self.cad_actions = {}
        for key, label, tip in (
                ("move", tr("&Move"), tr("Move the selection: base point, then where it goes")),
                ("copy", tr("&Copy"), tr("Copy the selection: base point, then where each copy "
                                         "goes")),
                ("rotate", tr("&Rotate"), tr("Turn the selection around a base point by an angle "
                                             "you type or click")),
                ("scale", tr("&Scale"), tr("Make the selection bigger or smaller around a base "
                                           "point")),
                ("mirror", tr("M&irror"), tr("Mirror the selection across a line you click")),
                ("delete", tr("&Delete"), tr("Delete the selection")),
                ("align", tr("&Align"), tr("Line the selection up with two pairs of points")),
                ("array", tr("Arra&y"), tr("Copies of the selection in rows and columns")),
                ("trim", tr("&Trim"), tr("Cut away the part of a line between the lines that "
                                         "cross it"))):
            a = self._act(label, lambda _=False, k=key: self.start_cad_command(k), tip=tip)
            a.setProperty("kz_id", "CAD " + english_name(label).replace("&", ""))
            self.cad_actions[key] = a
            setattr(self, "a_cad_" + key, a)
        self.a_page_wheel = self._act(tr("Scroll &one page per wheel step"),
                                      lambda: self._toggle_mouse_option("page_wheel",
                                                                        self.a_page_wheel),
                                      tip=tr("When the whole page fits in the window, each step "
                                             "of the scroll wheel moves to the next or previous "
                                             "page"))
        self.a_page_wheel.setCheckable(True)
        self._sync_mouse_actions()
        self.a_night = self._act(tr("&Night mode (white lines on black)"), self._toggle_night, "F12",
                                 tip=tr("Draw the pages like a CAD screen: lightness inverted, colors "
                                        "kept (black lines turn white, red stays red). Printing and "
                                        "export are not affected (F12)"))
        self.a_night.setCheckable(True)
        self.a_night.setChecked(self.settings.value("night_mode", "false") == "true")
        DocumentView.night_mode = self.a_night.isChecked()
        self.a_thin_lines = self._act(tr("Enhance &thin lines"), self._toggle_thin_lines,
                                      tip=tr("Draw every line at least one screen pixel wide, so "
                                             "the hairlines of CAD drawings stay dark and legible "
                                             "when zoomed out. Printing and export keep the true "
                                             "line widths"))
        self.a_thin_lines.setCheckable(True)
        self.a_thin_lines.setChecked(self.settings.value("thin_lines", "true") == "true")
        DocumentView.thin_lines = self.a_thin_lines.isChecked()
        self.a_line_weights = self._act(tr("Show line &weights"), self._toggle_line_weights,
                                        tip=tr("Draw lines at the widths the drawing gives them. "
                                               "Off, every line is drawn thin (one screen "
                                               "pixel), as CAD programs do with line weights "
                                               "hidden. Printing and export keep the true line "
                                               "widths"))
        self.a_line_weights.setCheckable(True)
        self.a_line_weights.setChecked(self.settings.value("line_weights", "true") == "true")
        DocumentView.line_weights = self.a_line_weights.isChecked()
        from . import autosave, measure
        measure.configure(self.settings)
        minutes = paths.stored_int(self.settings, "autosave_minutes", 5, 0, 60)
        self.autosave = autosave.Autosaver(self, minutes)
        annotations.forget_saved_transient()    # an Edit text size saved before 1.2.1
        DocumentView.open_view = paths.stored_str(self.settings, "open_view", "width",
                                                  ("width", "page", "actual", "last"))
        for kind in ("signature", "initials"):
            w = paths.stored_float(self.settings, "sig_width_" + kind, 0)
            if 14 <= w <= 600:
                DocumentView.SIG_WIDTH[kind] = w
        DocumentView.reopen_page = self.settings.value("reopen_page", "true") != "false"
        # grid and snapping (shared by all open documents, remembered)
        self.a_grid = self._act(tr("Show &grid"), self._apply_grid_settings,
                                tip=tr("Show a grid over the page (spacing in Grid settings)"))
        self.a_snap_grid = self._act(tr("Snap to g&rid"), self._apply_grid_settings,
                                     tip=tr("Points you draw or drag jump to the nearest grid "
                                            "intersection (hold Alt to place freely)"))
        self.a_snap_objects = self._act(tr("Snap to &objects"), self._apply_grid_settings,
                                        tip=tr("Points jump to nearby markup corners, ends and centers "
                                               "and to the drawing's line ends and midpoints "
                                               "(hold Alt to place freely)"))
        self.a_snap_page = self._act(tr("Snap to &page"), self._apply_grid_settings,
                                     tip=tr("Points jump to the page's corners, the middles of its "
                                            "edges, its center and its edges (hold Alt to place "
                                            "freely)"))
        for a, key in ((self.a_grid, "grid_on"), (self.a_snap_grid, "snap_grid"),
                       (self.a_snap_objects, "snap_objects"), (self.a_snap_page, "snap_page")):
            a.setCheckable(True)
            a.setChecked(self.settings.value(key, "false") == "true")
        self.a_grid_settings = self._act(tr("Grid &settings..."), self.grid_settings)
        self._apply_grid_settings(save=False)
        self.a_split = self._act(tr("&Split view"), self._toggle_split, "F10")
        self.a_split.setCheckable(True)
        self.a_rulers = self._act(tr("&Rulers"), self._toggle_rulers, "Ctrl+R",
                                  tip=tr("Rulers along the top and left of the page, in "
                                         "inches, millimeters or points (right-click one to "
                                         "change) (Ctrl+R)"))
        self.a_rulers.setCheckable(True)
        self.a_rulers.setChecked(self.settings.value("show_rulers", "false") == "true")
        self.a_shortcuts = self._act(tr("&Keyboard shortcuts..."), self.edit_shortcuts)
        self.a_markups = self._act(tr("&Markups list"), self._toggle_markups, "F7")
        self.a_markups.setCheckable(True)
        self.a_author = self._act(tr("&Author name for markups..."), self._set_author)
        self.a_spell = self._act(tr("Check &spelling"), self._toggle_spelling,
                                 tip=tr("Underline misspelled words while you type in comments, "
                                        "text boxes and Edit text; right-click one for corrections"))
        self.a_spell.setCheckable(True)
        from . import spelling
        self.a_spell.setChecked(spelling.enabled())
        # arrange: align / distribute / stacking order of the selected markups
        self.arrange_actions = {}
        for key, label, sc, fn in (
                ("al_left", tr("Align &left"), "", lambda: self._align("left")),
                ("al_hcenter", tr("Align &centers (horizontally)"), "", lambda: self._align("hcenter")),
                ("al_right", tr("Align &right"), "", lambda: self._align("right")),
                ("al_top", tr("Align &top"), "", lambda: self._align("top")),
                ("al_vmiddle", tr("Align &middles (vertically)"), "", lambda: self._align("vmiddle")),
                ("al_bottom", tr("Align &bottom"), "", lambda: self._align("bottom")),
                ("dist_h", tr("Distribute &horizontally"), "", lambda: v() and v().distribute("h")),
                ("dist_v", tr("Distribute &vertically"), "", lambda: v() and v().distribute("v")),
                ("z_front", tr("Bring to &front"), "Ctrl+Shift+]", lambda: v() and v().arrange("front")),
                ("z_forward", tr("Bring &forward"), "Ctrl+]", lambda: v() and v().arrange("forward")),
                ("z_backward", tr("Send bac&kward"), "Ctrl+[", lambda: v() and v().arrange("backward")),
                ("z_back", tr("Send to bac&k"), "Ctrl+Shift+[", lambda: v() and v().arrange("back"))):
            self.arrange_actions[key] = self._act(label, fn, sc or None)
        self.a_ribbon = self._act(tr("&Ribbon (instead of toolbars)"), self._toggle_ribbon,
                                  tip=tr("Office-style ribbon with labeled tabs; untick for the "
                                         "classic compact toolbars"))
        self.a_ribbon.setCheckable(True)
        self.a_ribbon.setChecked(self.settings.value("ui_mode", "ribbon") == "ribbon")
        self.a_collapse = self._act(tr("&Collapse ribbon"), self._toggle_collapse, "Ctrl+F1",
                                    tip=tr("Show only the ribbon's tab names (double-click a tab "
                                           "does the same)"))
        self.a_collapse.setCheckable(True)
        self.a_group_names = _action(tr("Show &group names on ribbon"), self, checkable=True)
        self.a_group_names.setToolTip(tr("Name each group of ribbon buttons (makes the ribbon taller)"))
        self.a_group_names.setChecked(self.settings.value("ribbon_group_names", "false") == "true")
        self.a_group_names.toggled.connect(self._toggle_group_names)
        self.a_menu_bar = _action(tr("Show &menu bar"), self, checkable=True)
        self.a_menu_bar.setShortcut(QKeySequence("Ctrl+Shift+M"))
        self.a_menu_bar.setToolTip(tr("With the ribbon, hide the menu bar to save space; the "
                                      "\u2630 button at the right of the ribbon tabs has every menu"))
        self.a_menu_bar.setChecked(self.settings.value("menu_bar", "true") != "false")
        self.a_menu_bar.toggled.connect(self._toggle_menu_bar)
        self.addAction(self.a_menu_bar)            # shortcut works while the menu bar is hidden
        if sys.platform == "darwin":
            # (the Mac's menu bar is at the top of the screen, always)
            self.a_menu_bar.setVisible(False)
        self.a_lock = self._act(tr("&Lock selected"), lambda: self._lock_selected(), "Ctrl+L",
                                tip=tr("Lock the selected markups: they can't be clicked, moved or "
                                       "selected on the page (unlock in the Objects panel)"))
        self.a_unlock_all = self._act(tr("&Unlock all markups"), lambda: self._unlock_all())
        # (1.12) groups of markups, and flipping, as Bluebeam's Group and Flip
        self.a_group = self._act(tr("&Group"), lambda: self.view() and
                                 self.view().group_selection(), "Ctrl+G",
                                 tip=self._group_cmd_tip())
        self.a_ungroup = self._act(tr("U&ngroup"), lambda: self.view() and
                                   self.view().ungroup_selection(), "Ctrl+Shift+G",
                                   tip=tr("Ungroup the selected group: its markups, or its lines, shapes "
                                          "and pictures, are on their own again (Ctrl+Shift+G)"))
        self.a_flip_h = self._act(tr("Flip &horizontally"), lambda: self.view() and
                                  self.view().flip_selection(True),
                                  tip=tr("Mirror the selection left for right, across its "
                                         "middle (a group as one)"))
        self.a_flip_v = self._act(tr("Flip &vertically"), lambda: self.view() and
                                  self.view().flip_selection(False),
                                  tip=tr("Mirror the selection top for bottom, across its "
                                         "middle (a group as one)"))
        self.align_ref_group = QActionGroup(self)
        self.align_ref_actions = {}
        # (menu text, the shorter text in the toolbar's "align to" box)
        self._align_ref_short = {}
        for key, label, short in (
                ("first", tr("Align to first selected"), tr("to first selected")),
                ("last", tr("Align to last selected"), tr("to last selected")),
                ("selection", tr("Align to whole selection"), tr("to whole selection")),
                ("page", tr("Align to page"), tr("to page"))):
            a = _action(label, self, checkable=True)
            a.triggered.connect(lambda _=False, k=key: self._set_align_ref(k))
            self.align_ref_group.addAction(a)
            self.align_ref_actions[key] = a
            self._align_ref_short[key] = short
        ref = paths.stored_str(self.settings, "align_ref", "first", self.align_ref_actions)
        self.align_ref_actions[ref].setChecked(True)
        self.a_flatten = self._act(tr("&Flatten..."), self.flatten,
                                   tip=tr("Make annotations and form fields a permanent part of the page"))
        self.a_delete_annot = self._act(tr("Delete selected annotation"),
                                        lambda: v() and v().delete_selected())
        self.a_manual = self._act(tr("&User manual"), self.show_manual, "F1")
        self.a_palette = self._act(tr("Command &palette..."), self.show_palette, "Ctrl+Shift+P",
                                   tip=tr("Type a few letters of any command or tool and run it "
                                          "from the list (Ctrl+Shift+P)"))
        self.a_about = self._act(tr("&About"), self.about)
        self.a_feedback = self._act(tr("&Report a problem or suggest an idea..."), self.open_feedback,
                                    tip=tr("Open KanzonasPDF's GitHub page for bug reports and "
                                           "ideas in your browser"))
        self.a_check_updates = self._act(tr("&Check for updates..."), self.check_updates,
                                         tip=tr("Ask GitHub whether a newer KanzonasPDF is out"))
        self.a_auto_updates = _action(tr("Check for updates &automatically"), self, checkable=True)
        self.a_auto_updates.setToolTip(tr("At the first start of the day and at 8 AM; only tells you, never installs"))
        from .updates import UpdateChecker
        self.a_auto_updates.setChecked(UpdateChecker(self.settings).enabled())
        self.a_auto_updates.toggled.connect(self._toggle_auto_updates)
        # View: full screen, presentation, page layout, reading view, read aloud, auto scroll
        reading.build_actions(self)

        self.tool_group = QActionGroup(self)
        self.tool_actions = {}
        for tid, label, sc, tip in TOOLS:
            a = _action(label, self, checkable=True)
            a.setShortcut(QKeySequence(sc))
            tip = kind_tip(tid, tip)
            a.setToolTip(tip)
            a.setStatusTip(tip)
            a.triggered.connect(lambda _=False, t=tid: self.set_tool(t))
            self.tool_group.addAction(a)
            self.tool_actions[tid] = a
        self.tool_group.triggered.connect(lambda _a: self._clear_chest())
        for tid, label, sc, tip in MEASURE_TOOLS + EXTRA_TOOLS:
            a = _action(label, self, checkable=True)
            if sc:
                a.setShortcut(QKeySequence(sc))
            tip = kind_tip(tid, tip)
            a.setToolTip(tip)
            a.setStatusTip(tip)
            a.triggered.connect(lambda _=False, t=tid: self.set_tool(t))
            self.tool_group.addAction(a)
            self.tool_actions[tid] = a
        for tid, label, tip in FORM_TOOLS:
            a = _action(label, self, checkable=True)
            a.setToolTip(tip)
            a.setStatusTip(tip)
            a.triggered.connect(lambda _=False, t=tid: self.set_tool(t))
            self.tool_group.addAction(a)
            self.tool_actions[tid] = a
        for tid, label, tip in DRAW_TOOLS:
            a = _action(label, self, checkable=True)
            # (its own name for Keyboard shortcuts and the palette's recent commands: the
            # Markup tab's Line is "Line" too)
            a.setProperty("kz_id", "Drawing " + english_name(label))
            tip = kind_tip(tid, tip)
            a.setToolTip(tip)
            a.setStatusTip(tip)
            a.triggered.connect(lambda _=False, t=tid: self.set_tool(t))
            self.tool_group.addAction(a)
            self.tool_actions[tid] = a
        self.a_to_drawing = _action(tr("Convert to drawing"), self)
        tip = tr("Page content: the selected shape and line markups drawn into the page as "
                 "they look, on the layer KanzonasPDF drawing (measurements, notes, stamps, "
                 "text and highlights stay markups)")
        self.a_to_drawing.setToolTip(tip)
        self.a_to_drawing.setStatusTip(tip)
        self.a_to_drawing.triggered.connect(self.convert_to_drawing)
        # (after every tool exists: CAD mode starts with Edit objects, one of the extra tools)
        self.tool_actions[self.tool].setChecked(True)

    def _build_menus(self):
        mb = self.menuBar()
        m = mb.addMenu(tr("&File"))
        m.addActions([self.a_new, self.a_open])
        self.recent_menu = m.addMenu(tr("Open &recent"))
        self._rebuild_recent()
        m.addActions([self.a_new_set, self.a_open_set])
        m.addActions([self.a_save, self.a_save_as, self.a_save_pdfa, self.a_check_pdfa])
        m.addActions([self.a_combine, self.a_from_images, self.a_scan, self.a_batch])
        em = m.addMenu(tr("&Export to"))
        em.addActions(self.export_actions)
        m.addAction(self.a_compare)
        m.addSeparator()
        m.addActions([self.a_doc_props, self.a_print])
        m.addSeparator()
        m.addAction(self.a_prefs)
        m.addSeparator()
        m.addActions([self.a_close, self.a_exit])
        m = mb.addMenu(tr("&Edit"))
        m.addActions([self.a_undo, self.a_redo])
        m.addSeparator()
        m.addActions([self.a_cut, self.a_copy, self.a_paste, self.a_duplicate, self.a_select_all])
        m.addSeparator()
        m.addAction(self.a_delete_annot)
        m.addSeparator()
        m.addActions([self.a_author, self.a_spell])
        m.addSeparator()
        m.addActions([self.a_find, self.a_find_next, self.a_find_prev, self.a_replace])
        m = self.view_menu = mb.addMenu(tr("&View"))
        m.addActions([self.a_zoom_in, self.a_zoom_out, self.a_actual, self.a_fit_width,
                      self.a_fit_page, self.a_fit_content, self.a_fit_markups])
        gm = m.addMenu(tr("Go to"))         # (every free letter is taken in this menu)
        gm.addActions([self.a_next_page, self.a_prev_page, self.a_first_page, self.a_last_page])
        gm.addSeparator()
        gm.addAction(self.a_goto_page)
        gm.addSeparator()
        gm.addActions([self.a_back, self.a_forward])
        m.addSeparator()
        reading.add_to_view_menu(self, m)
        m.addSeparator()
        m.addActions([self.a_sidebar, self.a_bookmarks, self.a_layers_panel, self.a_objects_panel,
                      self.a_sets_panel, self.a_props, self.a_chest, self.a_markups, self.a_cards])
        m.addSeparator()
        m.addAction(self.a_split)
        m.addAction(self.a_rulers)
        m.addAction(self.a_detach)
        m.addActions([self.a_mouse_standard, self.a_mouse_hand, self.a_cad_mouse])
        m.addAction(self.a_free_pan)
        m.addAction(self.a_page_wheel)
        m.addAction(self.a_night)
        m.addAction(self.a_thin_lines)
        m.addAction(self.a_line_weights)
        m.addAction(self.a_hl_fields)
        m.addAction(self.a_show_boxes)
        m.addAction(self.a_scale_bar)
        m.addSeparator()
        m.addActions([self.a_grid, self.a_snap_grid, self.a_snap_objects, self.a_snap_page,
                      self.a_grid_settings])
        m.addSeparator()
        tm = m.addMenu(tr("&Theme"))
        tm.addActions(list(self.theme_actions.values()))
        m.addAction(self.a_labels)
        m.addActions([self.a_ribbon, self.a_collapse, self.a_group_names, self.a_menu_bar])
        m.addSeparator()
        m.addAction(self.a_shortcuts)
        m = mb.addMenu(tr("&Arrange"))
        m.setToolTipsVisible(True)          # (Group grayed says why in its tooltip)
        acts = self.arrange_actions
        m.addActions([acts[k] for k in ("al_left", "al_hcenter", "al_right")])
        m.addActions([acts[k] for k in ("al_top", "al_vmiddle", "al_bottom")])
        rm = m.addMenu(tr("Align &relative to"))
        rm.addActions(list(self.align_ref_actions.values()))
        m.addSeparator()
        m.addActions([acts["dist_h"], acts["dist_v"]])
        m.addSeparator()
        m.addActions([acts[k] for k in ("z_front", "z_forward", "z_backward", "z_back")])
        m.addSeparator()
        m.addActions([self.a_group, self.a_ungroup, self.a_flip_h, self.a_flip_v])
        m.addSeparator()
        m.addActions([self.a_lock, self.a_unlock_all])
        m.addSeparator()
        hint = tr("Ctrl+click or drag a box with Select to pick several markups")
        if sys.platform == "darwin":
            from .macos import mac_keys
            hint = mac_keys(hint, symbols=False)          # (Cmd+click)
        hint = m.addAction(hint)
        hint.setEnabled(False)
        m = self.cad_menu = mb.addMenu(tr("&CAD"))
        m.addActions([self.cad_actions[k] for k in ("move", "copy", "rotate", "scale", "mirror",
                                                    "delete")])
        m.addSeparator()
        m.addActions([self.cad_actions[k] for k in ("align", "array", "trim")])
        m = mb.addMenu(tr("&Tools"))
        # every tool, the everyday ones first and the rest in submenus by kind, as on the
        # ribbon (the owner, 3 Dec 2026: 63 tools in one list was "almost overwhelming")
        t = self.tool_actions
        placed = []

        def acts(ids):
            got = [t[i] for i in ids if i in t]
            placed.extend(got)
            return got
        m.addActions(acts(TOOLS_MENU_FIRST))
        m.addSeparator()
        for title, ids in TOOLS_MENU_GROUPS:
            m.addMenu(title).addActions(acts(ids))
        dm = m.addMenu(tr("&Drawing"))
        dm.addActions(acts([d[0] for d in DRAW_TOOLS]))
        dm.addSeparator()
        dm.addAction(self.a_to_drawing)
        # (a tool in none of the groups is still listed)
        hidden = [t[k] for k in HIDDEN_TOOLS if k in t]
        m.addActions([a for a in self.tool_group.actions() if a not in placed + hidden])
        m.addSeparator()
        m.addAction(self.a_props)
        m.addSeparator()
        m.addActions([self.a_ocr, self.a_flatten])
        m.addSeparator()
        m.addAction(self.a_batch)
        m = mb.addMenu(tr("&Document"))
        m.addActions([self.a_header, self.a_watermark, self.a_remove_wm, self.a_background,
                      self.a_remove_bg])
        m.addSeparator()
        m.addAction(self.a_bookmarks)
        bmm = m.addMenu(tr("Bookmar&k tools"))
        for a in self.bookmark_tools:
            if a is None:
                bmm.addSeparator()
            else:
                bmm.addAction(a)
        m.addAction(self.a_toc)
        m.addAction(self.a_attachments)
        am = m.addMenu(tr("&Accessibility"))
        acts = self.acc_actions
        am.addActions([acts["check_accessibility"], acts["auto_tag"]])
        am.addSeparator()
        am.addActions([acts[k] for k in ("alt_text", "reading_order", "title_language",
                                         "field_tooltips",
                                         "link_descriptions", "tab_order", "mark_decorative",
                                         "embed_fonts")])
        am.addSeparator()
        am.addAction(acts["identify_pdfua"])
        m.addSeparator()
        rm = m.addMenu(tr("&Redaction"))
        rm.addActions([self.tool_actions["redact"], self.a_search_redact,
                       self.a_apply_sel_redact, self.a_apply_redact])
        m.addSeparator()
        m.addActions([self.a_compress, self.a_compare, self.a_flatten])
        m = mb.addMenu(tr("&Measure"))
        m.addActions([self.tool_actions[t[0]] for t in MEASURE_TOOLS])
        m.addSeparator()
        m.addActions([self.a_set_scale, self.a_sheet_scales, self.a_measure_summary])
        m.addAction(self.a_scale_bar)
        m = mb.addMenu(tr("&Review"))
        m.addActions([self.tool_actions["comment"], self.tool_actions["note"]])
        m.addSeparator()
        m.addActions([self.a_prev_markup, self.a_next_markup, self.a_markups])
        m.addSeparator()
        m.addAction(self.a_reply)
        sm = self.status_menu = m.addMenu(tr("Set s&tatus"))
        for key, a in self.status_actions.items():
            if key == "Marked":
                sm.addSeparator()
            sm.addAction(a)
        sm.aboutToShow.connect(self._status_menu_shown)
        m.addSeparator()
        m.addActions([self.a_show_markups, self.a_show_page_markups, self.a_show_outside,
                      self.a_cards])
        m.addSeparator()
        m.addActions([self.a_export_comments, self.a_import_comments, self.a_summarize])
        m.addSeparator()
        m.addActions([self.a_delete_markups, self.a_flatten_markups])
        m = mb.addMenu(tr("&Protect"))
        m.addActions([self.tool_actions["signature"], self.tool_actions["initials"],
                      self.tool_actions["date"], self.a_multi_sign])
        m.addMenu(self.signer_menu)
        # setting up (or replacing) your signature / initials lives in File > Preferences >
        # You: here it read like "add my signature to this document"
        m.addSeparator()
        m.addActions([self.tool_actions["placeholder"], self.a_apply_placeholders])
        m.addSeparator()
        m.addActions([self.a_digisign, self.a_timestamp, self.a_sig_details, self.a_clear_sigs])
        m.addSeparator()
        rm = m.addMenu(tr("Re&daction"))
        rm.addActions([self.tool_actions["redact"], self.a_search_redact,
                       self.a_apply_sel_redact, self.a_apply_redact])
        m.addAction(self.a_sanitize)
        m.addSeparator()
        m.addActions([self.a_security, self.a_remove_security, self.a_unlock])
        m = mb.addMenu(tr("F&orms"))
        m.addActions([self.tool_actions[t] for t, _, _ in FORM_TOOLS])
        m.addSeparator()
        m.addActions([self.a_detect_fields, self.a_field_props, self.a_tab_order])
        m.addSeparator()
        m.addAction(self.a_hl_fields)
        m.addActions([self.a_next_field, self.a_prev_field, self.a_check_required])
        hint = m.addAction(tr("To fill in a form: use Select or Hand and click a field"))
        hint.setEnabled(False)
        m = mb.addMenu(tr("Pa&ges"))      # (G: P is Protect's, issue #175)
        m.addActions([self.a_copy_pages, self.a_cut_pages, self.a_paste_pages, self.a_dup_pages])
        m.addSeparator()
        m.addActions([self.a_rot_l, self.a_rot_r])
        m.addActions([self.tool_actions["crop"], self.a_uncrop, self.a_add_space,
                      self.a_page_size])
        pm = m.addMenu(tr("Print pro&duction"))
        pm.addActions([self.a_page_boxes, self.a_fix_hairlines, self.a_print_check,
                       self.a_show_boxes])
        m.addSeparator()
        m.addActions([self.a_move_up, self.a_move_down, self.a_del_page])
        m.addSeparator()
        m.addActions([self.a_insert_pdf, self.a_replace_pages, self.a_insert_blank,
                      self.a_extract])
        m.addAction(self.a_toc)
        m.addSeparator()
        m.addAction(self.a_sheet_links)
        sep = QAction(self)
        sep.setSeparator(True)
        self.thumbs.addActions([self.a_copy_pages, self.a_cut_pages, self.a_paste_pages,
                                self.a_dup_pages, sep, self.a_rot_l, self.a_rot_r, self.a_del_page])
        m = mb.addMenu(tr("&Help"))
        m.addAction(self.a_manual)
        m.addAction(self.a_palette)
        m.addSeparator()
        m.addActions([self.a_check_updates, self.a_auto_updates])
        m.addSeparator()
        m.addActions([self.a_feedback, self.a_about])

    def _build_toolbars(self):
        tb = self.main_tb = QToolBar(tr("Main"))
        tb.setObjectName("main")
        tb.setMovable(False)
        self.addToolBar(tb)
        tb.addActions([self.a_open, self.a_save, self.a_print])
        tb.addSeparator()
        tb.addActions([self.a_undo, self.a_redo])
        tb.addSeparator()
        self.zoom_box = QComboBox()
        self.zoom_box.setEditable(True)
        self.zoom_box.addItems(ZOOM_PRESETS)
        # the fit commands at the end of the list (the owner, 15 Dec 2026: not more buttons)
        for a in self._zoom_box_fits():
            self.zoom_box.addItem(a.text().replace("&", ""))
        self.zoom_box.setMinimumWidth(80)
        self.zoom_box.lineEdit().returnPressed.connect(self._zoom_from_box)
        self.zoom_box.activated.connect(lambda _: self._zoom_from_box())
        # zoom and page groups are widgets so the ribbon layout can move them to the status bar
        self.zoom_group = self._group_widget([self.a_zoom_out, self.zoom_box, self.a_zoom_in])
        self._zoom_group_act = tb.addWidget(self.zoom_group)
        tb.addActions([self.a_fit_width, self.a_fit_page, self.a_cad_mouse])
        tb.addSeparator()
        tb.addActions([self.a_grid, self.a_snap_grid, self.a_snap_objects, self.a_snap_page])
        tb.addSeparator()
        self.page_spin = QSpinBox()
        self.page_spin.setMinimum(1)
        self.page_spin.setKeyboardTracking(False)
        self.page_spin.setButtonSymbols(QSpinBox.NoButtons)       # left/right buttons instead
        self.page_spin.setAlignment(Qt.AlignCenter)
        self.page_spin.valueChanged.connect(
            lambda n: self.view() and self.view().goto_page(n - 1, remember=True))
        self.prev_page_btn = QToolButton()
        self.prev_page_btn.setArrowType(Qt.LeftArrow)
        self.prev_page_btn.setToolTip(tr("Previous page (Left arrow key)"))
        self.prev_page_btn.clicked.connect(lambda: self._step_page(-1))
        self.next_page_btn = QToolButton()
        self.next_page_btn.setArrowType(Qt.RightArrow)
        self.next_page_btn.setToolTip(tr("Next page (Right arrow key)"))
        self.next_page_btn.clicked.connect(lambda: self._step_page(1))
        self.page_total = QLabel(" / 0 ")
        self.first_page_btn = QToolButton()
        self.first_page_btn.setText("\u23EE")
        self.first_page_btn.setToolTip(tr("First page"))
        self.first_page_btn.clicked.connect(lambda: self._step_page(-10 ** 9))
        self.last_page_btn = QToolButton()
        self.last_page_btn.setText("\u23ED")
        self.last_page_btn.setToolTip(tr("Last page"))
        self.last_page_btn.clicked.connect(lambda: self._step_page(10 ** 9))
        for b in (self.first_page_btn, self.prev_page_btn, self.next_page_btn, self.last_page_btn):
            b.setAutoRaise(True)
        self.nav_group = self._group_widget([QLabel(tr(" Page ")), self.first_page_btn,
                                             self.prev_page_btn, self.page_spin,
                                             self.next_page_btn, self.last_page_btn,
                                             self.page_total])
        # bottom-bar extras for the ribbon layout (PDF-XChange style): fit buttons and a slider
        self.zoom_slider = QSlider(Qt.Horizontal)
        self.zoom_slider.setRange(0, _SLIDER_STEPS)
        self.zoom_slider.setFixedWidth(110)
        self.zoom_slider.setToolTip(tr("Zoom: drag to zoom from 10% to 6400%"))
        self.zoom_slider.sliderMoved.connect(
            lambda val: self.view() and self.view().set_zoom(_slider_to_zoom(val)))
        self.view_group = self._group_widget([self.a_fit_page, self.a_fit_width, self.a_actual,
                                              self.zoom_slider])
        # (only the ribbon layout places it, in the status bar: the window holds it until
        # then, so it goes with the window; with no parent it stayed after a window closed)
        self.view_group.setParent(self)
        self.view_group.hide()
        self._nav_group_act = tb.addWidget(self.nav_group)
        spacer = QWidget()
        spacer.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Preferred)
        self._spacer_act = tb.addWidget(spacer)
        self.search = _FindBox()
        self.search.setPlaceholderText(tr("Find (Ctrl+F)"))
        self.search.setClearButtonEnabled(True)
        self.search.setMaximumWidth(260)
        self.search.returnPressed.connect(lambda: self._find(False))
        self.search.previousRequested.connect(lambda: self._find(True))
        self.search.textChanged.connect(lambda t: (not t) and self.view()
                                        and self.view().clear_search())
        # the Find box with its match count and up / down arrows, kept together wherever
        # the box goes (top toolbar or the ribbon's tab row)
        self.find_count = QLabel()
        self.find_count.setToolTip(tr("Match shown of the matches found"))
        self.find_prev_btn = QToolButton()
        self.find_prev_btn.setArrowType(Qt.UpArrow)
        self.find_prev_btn.setAutoRaise(True)
        self.find_prev_btn.setToolTip(tr("Previous match (Shift+Enter, Shift+F3)"))
        self.find_prev_btn.clicked.connect(lambda: self._find(True))
        self.find_next_btn = QToolButton()
        self.find_next_btn.setArrowType(Qt.DownArrow)
        self.find_next_btn.setAutoRaise(True)
        self.find_next_btn.setToolTip(tr("Next match (Enter, F3)"))
        self.find_next_btn.clicked.connect(lambda: self._find(False))
        self.find_group = QWidget()
        fl = QHBoxLayout(self.find_group)
        fl.setContentsMargins(0, 0, 0, 0)
        fl.setSpacing(2)
        for w in (self.search, self.find_count, self.find_prev_btn, self.find_next_btn):
            fl.addWidget(w)
        self._show_find_count(0, 0, False)
        self._search_act = tb.addWidget(self.find_group)

        self.addToolBarBreak()
        tt = self.tools_tb = QToolBar(tr("Tools"))
        tt.setObjectName("tools")
        tt.setMovable(False)
        self.addToolBar(tt)
        shapes = ("rect", "ellipse", "circle", "cloud", "mask", "polygon", "line", "arrow",
                  "polyline", "arc", "curve", "ink")
        main_tools = [self.tool_actions[t[0]] for t in TOOLS if t[0] not in shapes]
        tt.addActions(main_tools[:3])
        # (Edit objects beside Edit text, as on the ribbon's Home tab: it was missing here)
        tt.addAction(self.tool_actions["editobjects"])
        tt.addSeparator()
        tt.addActions(main_tools[3:main_tools.index(self.tool_actions["stamp"])])
        # shapes share one button: click = last used shape, arrow = pick another
        self.shapes_btn = QToolButton()
        self.shapes_btn.setPopupMode(QToolButton.MenuButtonPopup)
        smenu = QMenu(self.shapes_btn)
        smenu.addActions([self.tool_actions[t] for t in shapes])
        self.shapes_btn.setMenu(smenu)
        self.shapes_btn.setDefaultAction(self.tool_actions["rect"])
        smenu.triggered.connect(self.shapes_btn.setDefaultAction)
        tt.addWidget(self.shapes_btn)
        tt.addActions(main_tools[main_tools.index(self.tool_actions["stamp"]):])
        self.measure_btn = QToolButton()
        self.measure_btn.setPopupMode(QToolButton.MenuButtonPopup)
        mmenu = QMenu(self.measure_btn)
        mmenu.addActions([self.tool_actions[t[0]] for t in MEASURE_TOOLS])
        mmenu.addSeparator()
        mmenu.addActions([self.a_set_scale, self.a_sheet_scales, self.a_measure_summary])
        self.measure_btn.setMenu(mmenu)
        self.measure_btn.setDefaultAction(self.tool_actions["m_length"])
        mmenu.triggered.connect(lambda a: a.isCheckable() and self.measure_btn.setDefaultAction(a))
        tt.addWidget(self.measure_btn)
        tt.addSeparator()
        tt.addAction(self.a_ocr)
        tt.addActions([self.a_rot_l, self.a_rot_r])
        tt.addSeparator()
        forms_btn = self.forms_btn = QToolButton()
        forms_btn.setText(tr("Form fields"))
        forms_btn.setToolTip(tr("Form field tools: add text fields, checkboxes, option buttons, "
                                "dropdowns and signature fields"))
        forms_btn.setPopupMode(QToolButton.InstantPopup)
        fmenu = QMenu(forms_btn)
        fmenu.addActions([self.tool_actions[t] for t, _, _ in FORM_TOOLS])
        forms_btn.setMenu(fmenu)
        tt.addWidget(forms_btn)

        at = self.arrange_tb = QToolBar(tr("Arrange"))
        at.setObjectName("arrange")
        at.setMovable(False)
        self.addToolBar(at)
        acts = self.arrange_actions
        at.addActions([acts[k] for k in ("al_left", "al_hcenter", "al_right",
                                         "al_top", "al_vmiddle", "al_bottom")])
        self.align_ref_box = QComboBox()
        self.align_ref_box.setToolTip(tr("Align relative to: the first markup you selected (default), "
                                         "the last one selected, the whole selection, or the page"))
        for key, a in self.align_ref_actions.items():
            self.align_ref_box.addItem(self._align_ref_short[key], key)
        self.align_ref_box.setCurrentIndex(max(0, self.align_ref_box.findData(self._align_ref())))
        self.align_ref_box.activated.connect(
            lambda i: self._set_align_ref(self.align_ref_box.itemData(i)))
        at.addWidget(self.align_ref_box)
        at.addSeparator()
        at.addActions([acts["dist_h"], acts["dist_v"]])
        at.addSeparator()
        at.addActions([acts[k] for k in ("z_front", "z_forward", "z_backward", "z_back")])
        self._build_ribbon()

    def _build_sidebar(self):
        self.thumbs = _ThumbList()
        self.thumbs.setViewMode(QListWidget.ListMode)
        self.thumbs.setIconSize(QSize(120, 160))
        self.thumbs.setSpacing(4)
        self.thumbs.setUniformItemSizes(True)
        self.thumbs.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.thumbs.installEventFilter(self)          # resize: thumbnails follow the panel width
        # drag a thumbnail to a new position to reorder pages (only when unlocked)
        self.thumbs.setDefaultDropAction(Qt.MoveAction)
        self.thumbs.setDropIndicatorShown(True)
        self.thumbs.model().rowsMoved.connect(self._on_thumb_moved)
        self.thumbs.verticalScrollBar().valueChanged.connect(lambda *_: self._thumb_timer.start())
        self.lock_btn = QToolButton()
        self.lock_btn.setCheckable(True)
        self.lock_btn.setToolButtonStyle(Qt.ToolButtonTextBesideIcon)
        self.lock_btn.setSizePolicy(QSizePolicy.Ignored, QSizePolicy.Fixed)
        self.lock_btn.toggled.connect(self._set_pages_locked)
        side = QWidget()
        sl = QVBoxLayout(side)
        sl.setContentsMargins(0, 0, 0, 0)
        sl.setSpacing(2)
        sl.addWidget(self.lock_btn)
        sl.addWidget(self.thumbs)
        self.thumbs.currentRowChanged.connect(self._on_thumb_clicked)
        self.thumbs.setSelectionMode(QAbstractItemView.ExtendedSelection)   # Ctrl/Shift+click
        self.thumbs.setContextMenuPolicy(Qt.ActionsContextMenu)
        # each panel is a dock widget of its own (side_panels.py): several open at once,
        # stacked on either side; Pages is open at the start, the others below it, closed
        self.dock = side_panels.PanelDock("pages", tr("Pages"), side)
        # locked by default so pages can't be moved by accident; remembered between sessions
        locked = self.settings.value("pages_locked", "true") != "false"
        self.lock_btn.setChecked(locked)
        self._set_pages_locked(locked)
        self.dock.setMinimumWidth(70)
        self.addDockWidget(Qt.LeftDockWidgetArea, self.dock)

        from .bookmarks_panel import BookmarksPanel
        self.bookmarks = BookmarksPanel()
        self.bookmarks.current_page = lambda: self.view().current_page() if self.view() else 0
        self.bookmarks.jump.connect(
            lambda i: self.view() and self.view().goto_page(i, remember=True))
        self.bookmarks.changed.connect(lambda toc: self.view() and self.view().set_toc(toc))
        self.bookmarks.jump_to.connect(
            lambda i, to: self.view() and self.view().go_to_destination(i, to))
        self.bookmarks.current_view = lambda: self.view().view_destination() if self.view() else None
        self.bookmarks_dock = self._left_panel("bookmarks", tr("Bookmarks"), self.bookmarks)
        from .layers_panel import LayersPanel
        self.layers = LayersPanel()
        self.layers.toggled.connect(lambda n, on: self.view() and self.view().set_layer(n, on))
        self.layers.allToggled.connect(self._all_layers)
        self.layers.markupLayerChosen.connect(
            lambda x: self.view() and self.view().set_markup_layer(x or None))
        self.layers.newLayerRequested.connect(lambda: self.new_markup_layer())
        self.layers_dock = self._left_panel("layers", tr("Layers"), self.layers)
        from .objects_panel import ObjectsPanel
        self.objects = ObjectsPanel()
        self.objects.selectRequested.connect(self._objects_select)
        self.objects.flagsChanged.connect(self._objects_flags)
        self.objects.arrange.connect(lambda how: self.view() and self.view().arrange(how))
        self.objects_dock = self._left_panel("objects", tr("Objects"), self.objects)
        # (1.12) Sets: several PDFs browsed as one (doc_sets.py, sets_panel.py)
        from .sets_panel import SetsPanel
        self.sets = SetsPanel()
        self.sets.openRequested.connect(self._set_go)
        self.sets.stepRequested.connect(self._set_step)
        self.sets.combineRequested.connect(lambda files: self.combine_files(files))
        self.sets.setChanged.connect(self._set_shown)
        self.sets_dock = self._left_panel("sets", tr("Sets"), self.sets)
        self._objects_timer = QTimer(self, singleShot=True, interval=150)
        self._objects_timer.timeout.connect(self._refresh_objects)
        self.objects_dock.visibilityChanged.connect(lambda vis: vis and self._objects_timer.start())

        self.props = PropertiesPanel()
        self.props.propsChanged.connect(self._on_props_changed)
        self.props.objectsTurn.connect(
            lambda deg: self.view() is not None and self.view().rotate_objects(-deg))
        self.props.objectsWidth.connect(
            lambda w: self.view() is not None and self.view().set_object_width(w))
        self.props.objectsStyle.connect(self._objects_style)
        self.props.objectsText.connect(
            lambda ch: self.view() is not None and self.view().style_text_objects(ch))
        self.props.resetRequested.connect(self._reset_tool_defaults)
        self.props.countLayer.connect(self._count_layer_picked)
        self.props.newCountGroup.connect(self._new_count_group)
        self.props.countSetup.connect(self._count_setup)
        self.props.renumberCount.connect(
            lambda g: self.view() is not None and self.view().renumber_count_group(g) and
            self._refresh_props())
        scroll = QScrollArea()
        scroll.setWidget(self.props)
        scroll.setWidgetResizable(True)
        self.props_dock = side_panels.PanelDock("properties", tr("Properties"), scroll)
        self.props_dock.setMinimumWidth(220)
        self.addDockWidget(Qt.RightDockWidgetArea, self.props_dock)

        self.chest = ToolChestPanel()
        self.chest.use.connect(self._use_chest_tool)
        self.chest.addRequested.connect(self._add_to_chest)
        self.chest_dock = side_panels.PanelDock("toolchest", tr("Tool chest"), self.chest)
        self.addDockWidget(Qt.RightDockWidgetArea, self.chest_dock)
        self.tabifyDockWidget(self.props_dock, self.chest_dock)
        self.props_dock.raise_()
        self.resizeDocks([self.dock, self.props_dock], [180, 240], Qt.Horizontal)

        self.markups = MarkupsPanel()
        self.markups.activated.connect(lambda i, x: self.view() and self.view().reveal(i, x))
        self.markups.editRequested.connect(self._edit_markup)
        self.markups.deleteRequested.connect(self._delete_markup)
        self.markups.replyRequested.connect(
            lambda i, x: self.view() and self.view().reply_to(i, x))
        self.markups.statusRequested.connect(
            lambda i, x, k: self.view() and self.view().set_review_status(i, [x], k))
        self.markups.exportRequested.connect(
            lambda only: self.view() and self._export_comments(only))
        self.markups_dock = side_panels.PanelDock("markups", tr("Markups list"), self.markups)
        self.addDockWidget(Qt.BottomDockWidgetArea, self.markups_dock)
        self.markups_dock.hide()
        self.markups_dock.visibilityChanged.connect(self._markups_visible)
        for d in self._panels():
            # (every check mark: a panel shown, closed, or a tab brought in front or behind)
            d.visibilityChanged.connect(lambda _v: self._sync_panels())
        self._markups_timer = QTimer(self, singleShot=True, interval=400)
        self._markups_timer.timeout.connect(self._refresh_markups)

    # ---- helpers ----------------------------------------------------------
    def view(self):
        w = self.tabs.currentWidget()
        return w if isinstance(w, DocumentView) else None

    def _doc_view(self):
        """The view whose document is shown: a view-only tab's original (its own tab, which
        saves, undoes and redoes)."""
        v = self.view()
        if v is not None and getattr(v, "view_only_tab", False):
            return v._source
        return v

    def _update_save(self):
        """Save is grayed out while the document shown has nothing to save (the owner, 2 Dec
        2026: "When a document is saved, the save button should be grayed out")."""
        v = self._doc_view()
        self.a_save.setEnabled(v is not None and v.has_unsaved())

    def _update_ui(self):
        import shiboken6
        if not all(shiboken6.isValid(w) for w in (
                self, self.tabs, self.zoom_slider, self.zoom_box, self.page_spin,
                self.page_total, self.first_page_btn, self.prev_page_btn, self.next_page_btn,
                self.last_page_btn)):
            # (a closing window whose controls are already gone, while a view it showed
            # still sends its zoom or page: "Internal C++ object (QSlider) already deleted")
            return
        v = self.view()
        has = v is not None
        for a in (self.a_save, self.a_save_as, self.a_save_pdfa, self.a_check_pdfa,
                  self.a_print, self.a_doc_props, self.a_close, self.a_detach,
                  self.a_find,
                  self.a_find_next, self.a_find_prev, self.a_zoom_in, self.a_zoom_out,
                  self.a_fit_width, self.a_fit_page, self.a_actual, self.a_rot_l, self.a_rot_r,
                  self.a_del_page, self.a_move_up, self.a_move_down, self.a_extract, self.a_ocr, self.a_flatten, self.a_sheet_links,
                  self.a_replace_pages,
                  self.a_security, self.a_remove_security, self.a_sanitize, self.a_clear_sigs,
                  self.a_timestamp, self.a_multi_sign, self.a_apply_placeholders,
                  self.a_apply_sel_redact, self.a_unlock, self.a_set_scale, self.a_measure_summary,
                  self.a_sheet_scales,
                  self.a_compare, self.a_header, self.a_watermark, self.a_compress,
                  self.a_page_boxes, self.a_fix_hairlines, self.a_print_check,
                  self.a_background, self.a_remove_bg, self.a_remove_wm,
                  self.a_search_redact, self.a_apply_redact, self.a_digisign, self.a_sig_details,
                  self.a_detect_fields, self.a_field_props, self.a_tab_order,
                  self.a_check_required, self.a_export_comments, self.a_import_comments,
                  self.a_summarize, *self.export_actions, *self.acc_actions.values()):
            a.setEnabled(has)
        self._update_save()
        self.acc_actions["mark_decorative"].setEnabled(has and v.obj_sel is not None)
        for a in self.bookmark_actions:
            a.setEnabled(has)
        self.a_delete_annot.setEnabled(has and v.selection is not None)
        self.a_lock.setEnabled(has and v.selection is not None)
        self.a_unlock_all.setEnabled(has)
        why = v.group_problem() if has else ""
        self.a_group.setEnabled(has and why is None)
        # (grayed: its tooltip says why, the owner's choice of 12 Nov for markups and the
        # page's own objects selected together)
        tip = self._group_cmd_tip() + ("\n" + why if why else "")
        if sys.platform == "darwin":
            # (its key as the Mac shows it, ⇧⌘G, as _refresh_tips gives every other tip: the
            # macOS build's test_tooltip_keys caught "Ctrl+Shift+G" here)
            from .macos import mac_keys
            tip = mac_keys(tip)
        if self.a_group.toolTip() != tip:
            self.a_group.setToolTip(tip)
            self.a_group.setStatusTip(tip.replace("\n", " "))
        self.a_ungroup.setEnabled(has and v.can_ungroup())
        for a in (self.a_flip_h, self.a_flip_v):
            a.setEnabled(has and not v.read_only and (v.selection is not None or
                                                      v.obj_sel is not None))
        if hasattr(self, "_objects_timer"):
            self._objects_timer.start()
        # markups and the drawing's own objects (Edit objects, CAD mode) count alike: any
        # mix of kinds aligns and distributes
        n_sel = len(v.selected_xrefs()) + len(v.selected_objects()) if has else 0
        for key, a in self.arrange_actions.items():
            need = 3 if key.startswith("dist") else 2 if key.startswith("al_") and \
                self._align_ref() != "page" else 1
            # stacking order also works on pictures / shapes selected with Edit objects
            a.setEnabled(n_sel >= need or key.startswith("z_") and has
                         and v.obj_sel is not None)
        self.a_undo.setEnabled(has and v.can_undo())
        self.a_redo.setEnabled(has and v.can_redo())
        self.page_spin.setEnabled(has)
        self.prev_page_btn.setEnabled(has and v.current_page() > 0)
        self.first_page_btn.setEnabled(self.prev_page_btn.isEnabled())
        self.next_page_btn.setEnabled(has and v.current_page() < v.page_count() - 1)
        self.last_page_btn.setEnabled(self.next_page_btn.isEnabled())
        for a, b in ((self.a_next_page, self.next_page_btn), (self.a_prev_page, self.prev_page_btn),
                     (self.a_first_page, self.first_page_btn),
                     (self.a_last_page, self.last_page_btn)):
            a.setEnabled(b.isEnabled())
        self.a_goto_page.setEnabled(has)
        if has:
            self.page_spin.blockSignals(True)
            self.page_spin.setMaximum(v.page_count())
            self.page_spin.setValue(v.current_page() + 1)
            self.page_spin.blockSignals(False)
            self.page_total.setText(f" / {v.page_count()} ")
            self.zoom_box.setEditText(zoom_text(v.zoom))
            if not self.zoom_slider.isSliderDown():
                self.zoom_slider.blockSignals(True)
                self.zoom_slider.setValue(_zoom_to_slider(v.zoom))
                self.zoom_slider.blockSignals(False)
            self._show_page_scale(v)
            # (the file name itself is never translated, only the words around it)
            name = tr("{name} [protected]").format(name=_doc_name(v)) if v.read_only and \
                not getattr(v, "view_only_tab", False) else _doc_name(v)
            self.setWindowTitle(f"{'*' if v.dirty else ''}{name} - {_title_base()}")
            for i in range(self.tabs.count()):
                # only changed names: each set lays out the whole tab bar again
                w = self.tabs.widget(i)
                text = ("*" if w.dirty else "") + _doc_name(w, tab=True)
                if self.tabs.tabText(i) != text:
                    self.tabs.setTabText(i, text)
                tip = tr("Not saved yet") if w.untitled else w.path
                if self.tabs.tabToolTip(i) != tip:
                    self.tabs.setTabToolTip(i, tip)
        else:
            self.page_total.setText(" / 0 ")
            self._show_page_scale(None)
            self.setWindowTitle(_title_base())

    # ---- files --------------------------------------------------------------
    def _last_dir(self):
        """The folder file dialogs start in (the last one used)."""
        return paths.stored_str(self.settings, "last_dir")

    def open_dialog(self):
        start = self._last_dir()
        paths, _ = QFileDialog.getOpenFileNames(self, tr("Open PDF"), start, PDF_FILTER)
        for p in paths:
            self.open_file(p)

    def open_file(self, path):
        path = os.path.abspath(path)
        from . import doc_sets
        if path.lower().endswith(doc_sets.SUFFIX):
            self.open_set(path)          # (a set: its files in the Sets panel)
            return
        for win in [self] + [x for x in windows() if x is not self]:
            # (also in a pulled-out window: two copies of one file, each saved over the
            # other's changes)
            for i in range(win.tabs.count()):
                w = win.tabs.widget(i)
                if not w.untitled and os.path.normcase(w.path) == os.path.normcase(path):
                    # already open: show it, as it is on disk now if it changed since
                    if win._changed_on_disk(w) and win._may_reload(w):
                        w = win._reload_tab(w) or w
                    win.tabs.setCurrentWidget(w)
                    if win is not self:
                        win.showNormal() if win.isMinimized() else None
                        win.raise_()
                        win.activateWindow()
                    return
        v = self._load_view(path)
        if v is None:
            return
        idx = self.tabs.addTab(v, _doc_name(v, tab=True))
        self.tabs.setCurrentIndex(idx)
        self.settings.setValue("last_dir", os.path.dirname(path))
        self._add_recent(path)

    def _load_view(self, path):
        """A view of the PDF at path, wired to this window (not in a tab yet); None if it
        can't be opened (the reason is shown)."""
        from .document_view import OpenCanceled
        try:
            v = DocumentView(path)
        except OpenCanceled:
            return None
        except Exception as ex:
            QMessageBox.critical(self, tr("Could not open file"), f"{path}\n\n{ex}")
            return None
        self._connect_view(v)
        if getattr(v.doc, "is_repaired", False):
            # MuPDF rebuilt a damaged file to open it: parts may be missing, and saving over
            # it replaces the damaged original for good
            v.show_banner(tr("This file was damaged and has been repaired to open it: some "
                             "content may be missing. Use Save As to keep the original "
                             "as it is."))
        if v.read_only:
            # no box on opening (a protected sheet is often only read): the window title says
            # [protected], the status bar says why, and an attempt to change it explains
            QTimer.singleShot(0, lambda: self.statusBar().showMessage(
                tr("This PDF is protected against changes. You can "
                   "read, search and print it. Use Protect > Unlock with password if you have its "
                   "permissions password."), 10000))
        v.check_digital_signatures()
        state = self._file_states().get(os.path.normcase(path))
        if isinstance(state, dict) and state:
            v.initial_state = state            # reopen at the last page and zoom
        return v

    @staticmethod
    def _changed_on_disk(v):
        """True when v's file was replaced or changed since v read or saved it."""
        from .document_view import disk_stamp
        now = disk_stamp(v.path)
        was = getattr(v, "disk_stamp", None)
        return not v.untitled and now is not None and was is not None and now != was

    def _may_reload(self, v):
        """Before reloading v's file: ask when that drops unsaved changes."""
        v.commit_pending()
        if not v.dirty:
            return True
        self.tabs.setCurrentWidget(v)
        return QMessageBox.question(
            self, tr("File changed on disk"),
            tr("{name} has changed on disk since it was opened, and this tab has unsaved "
               "changes.\n\nReload it from disk and lose your changes?").format(
                name=os.path.basename(v.path)),
            QMessageBox.Yes | QMessageBox.No, QMessageBox.No) == QMessageBox.Yes

    def _reload_tab(self, v):
        """Show v's file as it is on disk now, in v's place (v and its unsaved changes are
        dropped). Returns the new view, or None if the file can't be opened."""
        i = self.tabs.indexOf(v)
        self._remember_state(v)
        nv = self._load_view(v.path)
        if nv is None or i < 0:
            return None
        current = self.tabs.currentIndex() == i
        self.tabs.insertTab(i + 1, nv, _doc_name(nv, tab=True))
        if current:
            self.tabs.setCurrentIndex(i + 1)
        v.commit_pending()
        v.dirty = False
        self.close_tab(i)
        return nv

    @staticmethod
    def _tabs_showing(path, exclude=None):
        """The tabs, in any window, that show the file at path [(window, view)], but exclude
        (the tab writing its own file: that's saving it)."""
        key = os.path.normcase(os.path.abspath(path))
        return [(w, v) for w in windows() for v in w._views()
                if v is not exclude and not v.untitled and os.path.normcase(v.path) == key]

    @staticmethod
    def _refuse_open_file(parent, path, exclude=None):
        """Before a file is written at path (Save As, Save as PDF/A, Extract pages, Combine
        files, the copies saved by Compress, Timestamp and Digital signature, a saved
        attachment): a file open in a tab is never written over (the owner, 9 Dec 2026: "I
        should not be allowed to overwrite it"). True: it's open, said so, write nothing."""
        if not MainWindow._tabs_showing(path, exclude):
            return False
        QMessageBox.warning(parent, tr("File is open"), tr(
            "{name} is open in KanzonasPDF. Close it first, or save under another "
            "name.").format(name=os.path.basename(path)))
        return True

    def _recent(self):
        """The remembered recent files (INI settings, when portable, give one entry as a str;
        anything else that isn't a list of names is ignored)."""
        recent = self.settings.value("recent") or []
        if isinstance(recent, str):
            recent = [recent]
        if not isinstance(recent, (list, tuple)):
            return []
        return [p for p in recent if isinstance(p, str) and p][:10]

    def _add_recent(self, path):
        from . import paths
        recent = [p for p in (paths.follow_drive(r) for r in self._recent()) if p != path]
        recent.insert(0, path)
        self.settings.setValue("recent", recent[:10])
        self._rebuild_recent()

    def _rebuild_recent(self):
        from . import paths
        self.recent_menu.clear()
        # portable: files on the stick follow it to its new drive letter on another PC
        recent = [paths.follow_drive(p) for p in self._recent()]
        for p in recent:
            a = self.recent_menu.addAction(p)
            a.triggered.connect(lambda _=False, p=p: self.open_file(p))
        self.recent_menu.setEnabled(bool(recent))

    def save(self):
        v = self._doc_view()
        if not v:
            return False
        if v.untitled:
            return self.save_as()
        from .document_view import disk_stamp
        gone = getattr(v, "disk_stamp", None) is not None and disk_stamp(v.path) is None
        if self._changed_on_disk(v) or gone:
            # another program (or a colleague) changed, replaced or removed the file since it
            # was opened here: saving would silently put this copy in its place
            box = QMessageBox(QMessageBox.Warning, tr("Save"), (tr(
                "{name} was deleted or moved since you opened it.") if gone else tr(
                "{name} was changed by another program since you opened it. Saving replaces "
                "that version with this one.")).format(name=os.path.basename(v.path)),
                parent=self)
            keep = box.addButton(tr("Save here anyway") if gone else tr("Replace it"),
                                 QMessageBox.DestructiveRole)
            other = box.addButton(tr("Save As..."), QMessageBox.AcceptRole)
            box.addButton(QMessageBox.Cancel)
            box.exec()
            if box.clickedButton() is other:
                return self.save_as()
            if box.clickedButton() is not keep:
                return False
        try:
            v.save()
        except Exception as ex:
            QMessageBox.critical(self, tr("Save failed"),
                                 tr("{error}\n\nIf the file is open in another program, close "
                                    "it or use Save As.").format(error=ex))
            return False
        self.autosave.discard(v)
        self.statusBar().showMessage(tr("Saved {path}").format(path=v.path), 4000)
        v.check_required_fields()           # (a notice only: the file is saved)
        return True

    def save_as(self):
        v = self._doc_view()
        if not v:
            return False
        path, _ = QFileDialog.getSaveFileName(self, tr("Save As"), v.path, PDF_FILTER)
        if not path:
            return False
        if self._refuse_open_file(self, path, exclude=v):
            return False
        try:
            v.save(path)
        except Exception as ex:
            QMessageBox.critical(self, tr("Save failed"), str(ex))
            return False
        self.autosave.discard(v)
        self._add_recent(v.path)
        self.settings.setValue("last_dir", os.path.dirname(v.path))
        self._update_ui()
        v.check_required_fields()
        return True

    def save_as_pdfa(self):
        v = self.view()
        if not v:
            return False
        from . import pdfa_ui
        return pdfa_ui.save_as_pdfa(self, v)

    def accessibility(self, name):
        """Document > Accessibility: name is the command in accessibility_ui."""
        v = self.view()
        if v is not None:
            from . import accessibility_ui
            getattr(accessibility_ui, name)(self, v)

    def check_pdfa(self):
        v = self.view()
        if v is not None:
            from . import pdfa_ui
            pdfa_ui.check_pdfa(self, v)

    def _confirm_close(self, v):
        v.commit_pending()               # typed text not yet confirmed counts as a change
        if not v.dirty:
            return True
        self.tabs.setCurrentWidget(v)
        r = QMessageBox.question(self, tr("Unsaved changes"),
                                 tr("Save changes to {name}?").format(
                                     name=os.path.basename(v.path)),
                                 QMessageBox.Save | QMessageBox.Discard | QMessageBox.Cancel)
        if r == QMessageBox.Save:
            return self.save()
        return r == QMessageBox.Discard

    def _connect_view(self, v):
        """Wire a document view to this window (the connections are kept so the view can
        move to another window, see move_view)."""
        v.set_tool(self.tool)
        v.show_comment_boxes = self.a_cards.isChecked()
        v.set_rulers(self.a_rulers.isChecked())
        conns = [
            (v.pointerMoved, lambda v=v: v is self.view() and self._show_pointer()),
            (v.toolUsed, lambda: self.set_tool(self.default_tool())),
            (v.selectionChanged, self._on_selection_changed),
            (v.openFileRequested, self._open_linked_pdf),
            (v.signedDocument, self._on_signed),
            (v.oneShotPlaced, self._after_one_shot),
            (v.selectToolRequested, lambda: self.set_tool("select")),
            (v.previousToolRequested, lambda: reading.escape_on_page(self)),
            (v.calibrateRequested, self._calibrate),
            (v.scaleDialogRequested, lambda i: self._scale_dialog(None, i)),
            # (the view is bound here: inside a lambda, sender() isn't the view that sent
            # the signal, so a check on it was never true and these never ran)
            (v.layersChanged, lambda v=v: v is self.view() and self._rebuild_thumbs()),
            (v.layersChanged, lambda v=v: v is self.view() and self._refresh_layers()),
            (v.scaleChanged, self._update_ui),
            (v.historyChanged, self._update_ui),
            (v.documentChanged, self._markups_timer.start),
            # (after the edit is done and what it made is selected: never during a drag)
            (v.documentChanged,
             lambda v=v: QTimer.singleShot(0, lambda: self._ask_outside(v))),
            (v.structureChanged, self._markups_timer.start),
            (v.requestSignature, self._sign_field),
            (v.textToolPropsChanged,
             lambda v=v: v is self.view() and self._refresh_props()),
            # (set many times in one step: Properties shows it once, after)
            (v.objectSelectionChanged,
             lambda v=v: v is self.view() and self._props_soon()),
            (v.toolDefaultsChanged,
             lambda _t, v=v: v is self.view() and self._refresh_props()),
            # (the Count tool's next number and groups, after each marker or delete)
            (v.documentChanged, lambda v=v: v is self.view() and self.tool == "m_count" and
             v.selected_model is None and self._props_soon()),
            (v.jumpFrom, lambda loc, v=v: self._note_jump(v, loc)),
            (v.linkAside, lambda link, v=v: self._link_aside(v, link)),
            (v.editorFormat,
             lambda fmt, v=v: v is self.view() and self._show_editor_format(fmt)),
            (v.pageChanged, self._on_page_changed),
            (v.pageLayoutChanged, lambda: reading.sync(self)),    # (the shown one's ticks)
            (v.zoomChanged, lambda _: self._update_ui()),
            (v.documentChanged, self._on_doc_changed),
            (v.pendingChanged, lambda v=v: self._update_save()),
            (v.structureChanged, self._on_structure_changed),
            (v.statusMessage, lambda m: self.statusBar().showMessage(m, 4000)),
            (v.searchChanged, self._on_search_changed),
        ]
        for sig, slot in conns:
            sig.connect(slot)
        v._kz_window_conns = conns
        who = signatures.current()
        for (person, kind), png in self._sig_cache.items():
            if person == who:
                v.set_sig_image(kind, png)

    def _disconnect_view(self, v):
        for sig, slot in getattr(v, "_kz_window_conns", []):
            try:
                sig.disconnect(slot)
            except (RuntimeError, TypeError):
                pass  # (not connected, or already gone)
        v._kz_window_conns = []

    # ---- tabs in other windows --------------------------------------------------------
    def detach_current(self):
        self.detach_tab(self.tabs.currentIndex())

    def detach_tab(self, index, pos=None):
        """Move the tab's document into a new window of its own (pos: where to put the
        window, screen coordinates; else a little offset from this one). The document isn't
        reopened: its unsaved changes and undo history come along."""
        v = self.tabs.widget(index)
        if v is None:
            return None
        win = MainWindow(primary=False)
        win._sig_cache = dict(self._sig_cache)
        if not self.isFullScreen():     # (full screen hides every panel for a while)
            win._restore_layout(self.saveState(LAYOUT_VERSION))     # the panels open here
        win.resize(self.size())
        win.move(pos - QPoint(120, 24) if pos is not None else self.pos() + QPoint(40, 40))
        win.show()
        self.move_view(v, win)
        win.raise_()
        win.activateWindow()
        return win

    def move_view(self, v, target, at=-1):
        """Move document view v from this window to target (at: tab position there)."""
        index = self.tabs.indexOf(v)
        if index < 0 or target is self:
            return
        v.commit_pending()
        title = self.tabs.tabText(index)
        self._split_source_gone(v)
        self._disconnect_view(v)
        self.tabs.removeTab(index)
        target.adopt_view(v, title, at)
        self._update_ui()
        if not self.primary and self.tabs.count() == 0:
            QTimer.singleShot(0, self.close)     # a pulled-out window with nothing left in it

    def adopt_view(self, v, title, at=-1):
        self._connect_view(v)
        at = self.tabs.count() if at < 0 else at
        self.tabs.insertTab(at, v, title)
        self.tabs.setCurrentIndex(at)
        self._update_ui()

    def receive_tab(self, src, index, at):
        """A tab dropped on this window's tab bar: from another window, or reordered."""
        if src is self:
            if 0 <= index != at and at >= 0:
                self.tabs.tabBar().moveTab(index, at)
            return
        v = src.tabs.widget(index)
        if v is not None:
            src.move_view(v, self, at)

    def drag_tab_out(self, index):
        """Drag a tab beyond the tab bar: drop it on another window's tabs to move it there,
        or anywhere else to open it in a new window at the pointer."""
        v = self.tabs.widget(index)
        if v is None:
            return
        drag = QDrag(self.tabs.tabBar())
        mime = QMimeData()
        mime.setData(TAB_MIME, f"{id(self)}:{index}".encode("ascii"))
        drag.setMimeData(mime)
        pix = v.grab().scaledToWidth(240, Qt.SmoothTransformation)
        drag.setPixmap(pix)
        drag.setHotSpot(QPoint(pix.width() // 2, 12))
        result = drag.exec(Qt.MoveAction)
        if result == Qt.IgnoreAction and self.tabs.indexOf(v) >= 0:
            self.detach_tab(self.tabs.indexOf(v), QCursor.pos())

    def _tab_menu(self, pos):
        bar = self.tabs.tabBar()
        index = bar.tabAt(pos)
        if index < 0:
            return
        menu = QMenu(self)
        menu.addAction(tr("Move to new window"), lambda: self.detach_tab(index))
        others = [w for w in windows() if w is not self and w.isVisible()]
        for w in others:
            name = w.tabs.tabText(w.tabs.currentIndex()) if w.tabs.count() else \
                tr("empty window")
            menu.addAction(tr("Move to window: {name}").format(name=name),
                           lambda _=False, w=w: self.move_view(self.tabs.widget(index), w))
        menu.addSeparator()
        menu.addAction(tr("Close tab"), lambda: self.close_tab(index))
        menu.exec(bar.mapToGlobal(pos))

    def close_tab(self, index):
        v = self.tabs.widget(index)
        if v is not None and getattr(v, "view_only_tab", False):
            self._drop_view_only(v)         # (the document stays open in its own tab)
            return
        if v is None or not self._confirm_close(v):
            return
        for win in windows():               # (its view-only tabs show nothing without it)
            for other in win._views():
                if getattr(other, "view_only_tab", False) and other._source is v:
                    win._drop_view_only(other)
        if v._cad_cmd is not None:
            v._cad_cmd.cancel()
        self._remember_state(v)
        self.autosave.discard(v)
        self._split_source_gone(v)
        self.tabs.removeTab(index)
        v.close_doc()
        v.deleteLater()
        self._update_ui()
        if not self.primary and self.tabs.count() == 0:
            QTimer.singleShot(0, self.close)     # a pulled-out window with nothing left in it

    def _drop_view_only(self, v):
        i = self.tabs.indexOf(v)
        if i >= 0:
            self._disconnect_view(v)
            self.tabs.removeTab(i)
        v.unmirror()                        # (before its document can change or close)
        v.deleteLater()
        self._update_ui()

    def _views(self):
        return [self.tabs.widget(i) for i in range(self.tabs.count())]

    def _views_drawn(self):
        """The documents open in this window, and the second (split) view, which draws one of
        them too: a view option (night mode, thin lines, Show markups) redraws both panes."""
        sv = getattr(self, "_split_view", None)
        return self._views() + ([sv] if sv is not None else [])

    @staticmethod
    def _all_views():
        """The documents open in every window (view options apply to all of them)."""
        return [v for w in windows() for v in w._views()]

    def closeEvent(self, e):
        """Closing the primary window closes every window (asking about unsaved changes in
        each) and remembers the session; closing a pulled-out window closes just its tabs."""
        others = [w for w in windows() if w is not self] if self.primary else []
        ending = getattr(self, "_windows_ending", False)
        if not ending and not getattr(self, "_close_confirmed", False):
            if not self._confirm_exit([(w, v) for w in [self] + others for v in w._views()]):
                e.ignore()
                return
        reading.window_closing(self)        # (out of full screen before the layout is saved)
        if not ending:
            # (when Windows ends KanzonasPDF, windows_ending saved the session with every
            # window's files; a pulled-out window closed first here would be left out)
            self._save_session(others)
        if self.primary:
            for w in others:
                w._close_confirmed = True
                w.close()
        if not ending:
            # (when Windows ends KanzonasPDF, the backups just written stay for next time)
            self.autosave.discard_all()
        QApplication.instance().removeEventFilter(self)
        _forget_window(next((r for r in _WINDOW_REFS if r() is self), None))
        e.accept()

    def _quit_all(self):
        """macOS Quit: close the primary window, which closes every window (asking about
        unsaved changes in each), from whichever window it was chosen in."""
        main = next((w for w in windows() if w.primary), self)
        main.close()

    def _save_session(self, others=()):
        """Each open document's page and zoom; from the primary window also the files open
        in all windows (Preferences > Start-up reopens them) and the window layout."""
        from . import autosave
        backups = autosave.folder()
        listed = autosave._index()
        session = []
        for w in [self] + list(others):
            for v in w._views():
                if getattr(v, "view_only_tab", False):
                    continue                # (a second look at a document open anyway)
                w._remember_state(v)
                # (a backup copy isn't reopened as a document; the backups folder may also be
                # a folder of documents)
                backup = _inside(v.path or "", backups) and os.path.basename(v.path) in listed
                if v.path and not v.untitled and os.path.exists(v.path) and not backup:
                    session.append(v.path)
        if self.primary:
            self.settings.setValue("session_files", json.dumps(session))
            self.settings.setValue("geometry", self.saveGeometry())
            self.settings.setValue("window_state", self.saveState(LAYOUT_VERSION))
        self.settings.sync()

    def windows_ending(self, *_):
        """Windows is ending KanzonasPDF without closing its windows: a setup updating it
        (the installer closes running copies) or the computer shutting down or signing out.
        Nothing can be asked now, so keep what closing keeps: the open files (reopened at
        start-up when that's on) and, for unsaved changes, backup copies that are offered
        the next time KanzonasPDF starts (unless backups are turned off)."""
        others = [w for w in windows() if w is not self]
        for w in [self] + others:
            # Qt quits after this, which closes the windows: no questions then, and the
            # backups stay
            w._windows_ending = True
            for v in w._views():
                v.commit_pending()
            if w.autosave.minutes:
                w.autosave.tick()
        self._save_session(others)

    def _confirm_exit(self, views):
        """Before the window closes: with one document, the usual Save / Discard / Cancel
        when it has unsaved changes. With several documents, one question for all of them
        (Preferences > Start-up turns off the question when none of them has unsaved
        changes): Save all / Don't save / Cancel. False = keep everything open."""
        for _w, v in views:
            v.commit_pending()          # typed text not yet confirmed counts as a change
        if len(views) < 2:
            return all(w._confirm_close(v) for w, v in views)
        dirty = [(w, v) for w, v in views if v.dirty]
        if not dirty and self.settings.value("confirm_exit", "true") == "false":
            return True
        answer = self._ask_exit(len(views), [os.path.basename(v.path or tr("Untitled"))
                                             for _w, v in dirty])
        if answer == "cancel":
            return False
        if answer == "save":
            for w, v in dirty:
                w.tabs.setCurrentWidget(v)
                if not w.save():        # a failed or canceled save keeps everything open
                    return False
        return True

    def _ask_exit(self, count, unsaved):
        """The question before closing with several documents open: 'save' (all the
        unsaved ones), 'discard' or 'cancel'. Closing the main window ends KanzonasPDF;
        closing a window a tab was pulled out into closes just that window."""
        box = QMessageBox(QMessageBox.Question, tr("Close KanzonasPDF") if self.primary else
                          tr("Close window"), "", parent=self)
        if unsaved:
            names = "\n".join("  " + n for n in unsaved[:12])
            if len(unsaved) > 12:
                names += "\n  " + tr("... and {n} more").format(n=len(unsaved) - 12)
            box.setText((tr("{count} documents are open; {unsaved} with unsaved changes:\n"
                            "{names}\n\nSave them before closing?") if self.primary else
                         tr("{count} documents are open in this window; {unsaved} with unsaved "
                            "changes:\n{names}\n\nSave them before closing the window?")).format(
                count=count, unsaved=len(unsaved), names=names))
            save = box.addButton(tr("Save all"), QMessageBox.AcceptRole)
            box.addButton(tr("Don't save"), QMessageBox.DestructiveRole)
            cancel = box.addButton(QMessageBox.Cancel)
            box.setDefaultButton(save)
        else:
            box.setText((tr("{count} documents are open. Close them all and exit?")
                         if self.primary else
                         tr("{count} documents are open in this window. Close them all?")).format(
                count=count))
            close = box.addButton(tr("Close all"), QMessageBox.AcceptRole)
            cancel = box.addButton(QMessageBox.Cancel)
            box.setDefaultButton(close)
            save = None
        box.setEscapeButton(cancel)
        box.exec()
        clicked = box.clickedButton()
        if clicked is cancel or clicked is None:
            return "cancel"
        return "save" if clicked is save else "discard"

    def restore_session(self):
        """Start-up: reopen the files that were open when KanzonasPDF was last closed (if
        that's turned on in Preferences > Start-up)."""
        if self.settings.value("restore_session", "false") != "true":
            return
        files = paths.stored_json(self.settings, "session_files", [])
        # a file whose unsaved changes were just offered as a recovered copy is open already
        recovered = {os.path.normcase(v.path) for w in windows() for v in w._views()
                     if getattr(v, "recovered", False) and v.path}
        for p in files:
            if isinstance(p, str) and os.path.exists(p) and \
                    os.path.normcase(p) not in recovered:
                self.open_file(p)

    def recover_backups(self):
        """Start-up: offer the automatic backup copies left by a run that didn't exit
        normally (a crash or power cut)."""
        from . import autosave
        try:
            items = autosave.leftovers()
        except OSError:
            return
        if not items:
            return
        names = "\n".join("  " + (os.path.basename(o) if o else os.path.basename(p))
                           for p, o, _t in items[:10])
        r = QMessageBox.question(
            self, tr("Recover unsaved changes?"),
            tr("KanzonasPDF didn't close normally last time. Automatic backup copies of these "
               "documents have unsaved changes:\n\n{names}\n\nOpen the copies now? Each opens "
               "with unsaved changes, and Save asks where to keep it. (They stay in the backups "
               "folder for 30 days either way: File > Preferences > Saving > Open backup "
               "folder.)").format(names=names))
        moved = autosave.set_aside(items)
        if r == QMessageBox.Yes:
            for p, original in moved:
                self._open_recovered(p, original)

    def _open_recovered(self, copy, original):
        """A backup copy offered after a crash: it opens with unsaved changes, named after its
        original file, and Save asks where to save it, offering the original file."""
        try:
            with open(copy, "rb") as f:
                doc = pymupdf.open(stream=f.read(), filetype="pdf")
            if not original:
                v = self._open_untitled(doc)
            else:
                v = DocumentView(original, doc=doc)
                v.recovered = True
                self._connect_view(v)
                self.tabs.setCurrentIndex(self.tabs.addTab(v, _doc_name(v, tab=True)))
        except Exception as ex:
            QMessageBox.critical(self, tr("Could not open file"), f"{copy}\n\n{ex}")
            return None
        v.dirty = True                  # closing it asks whether to save
        self._update_ui()
        return v

    def dragEnterEvent(self, e):
        if e.mimeData().hasUrls():
            e.acceptProposedAction()

    def dropEvent(self, e):
        for url in e.mimeData().urls():
            if url.isLocalFile():
                self.open_file(url.toLocalFile())

    # ---- printing -----------------------------------------------------------
    def print_doc(self):
        """File > Print: KanzonasPDF's print window, with a preview of each sheet."""
        v = self.view()
        if not v or not v.require_permission(pymupdf.PDF_PERM_PRINT, tr("Printing")):
            return
        v.check_required_fields()           # (a notice only: printing goes on)
        from .print_dialog import PrintDialog
        if PrintDialog(self, v).exec():
            self.statusBar().showMessage(tr("Sent to printer"), 4000)

    # ---- smart forms -------------------------------------------------------------
    def detect_form_fields(self):
        """Forms > Detect form fields...: on every page (or only the current one)."""
        v = self.view()
        if not v:
            return
        pages = list(range(v.doc.page_count))
        if v.doc.page_count > 1:
            box = QMessageBox(QMessageBox.Question, tr("Detect form fields"),
                              tr("Look for form fields on which pages?"), parent=self)
            every = box.addButton(tr("All pages"), QMessageBox.AcceptRole)
            this = box.addButton(tr("This page"), QMessageBox.AcceptRole)
            box.addButton(QMessageBox.Cancel)
            box.exec()
            if box.clickedButton() is this:
                pages = [v.current_page()]
            elif box.clickedButton() is not every:
                return
        from . import form_ui
        n = form_ui.detect_fields(v, pages)
        if n:
            self.statusBar().showMessage(tr("Made {n} form field(s) (Ctrl+Z undoes it).").format(
                n=n), 5000)

    def field_properties(self):
        v = self.view()
        if not v:
            return
        sel = v.selected_field()
        if sel is None:
            QMessageBox.information(self, tr("Field properties"), tr(
                "Select a field first: pick a form tool (Forms menu) and click the field, or "
                "press Tab to go to it."))
            return
        v.edit_field_properties(*sel)

    def set_tab_order(self):
        v = self.view()
        if not v:
            return
        sel = v.selected_field()
        index = sel[0] if sel else v.current_page()
        if not v.page_fields(index):
            QMessageBox.information(self, tr("Set tab order"),
                                    tr("Page {page} has no fields to fill in.").format(
                                        page=index + 1))
            return
        from . import form_ui
        form_ui.set_tab_order(v, index)

    def check_required_fields(self):
        v = self.view()
        if v and not v.check_required_fields():
            self.statusBar().showMessage(tr("Every required field is filled in."), 4000)

    # ---- tools / search / pages --------------------------------------------
    def set_tool(self, tool):
        if tool in ("signature", "initials") and not self._ensure_sig(tool):
            self.tool_actions[self.tool].setChecked(True)
            return
        if tool == "hand" and self._standard_mode():
            # (the owner, 18 Nov 2026: "When in select mode, the hand should not drag the page":
            # the Hand picked in Select mode is Select; the held wheel and Hand mode move it)
            tool = "select"
            self.statusBar().showMessage(tr("Mouse: Standard. The arrow selects and doesn't move "
                                            "the page: hold the wheel down to move it, or switch "
                                            "to the Hand mouse mode."), 6000)
        self.tool = tool
        if tool in ("hand", "select"):
            self._last_basic_tool = tool            # where signing / dating returns to
        self.tool_actions[tool].setChecked(True)
        for i in range(self.tabs.count()):
            self.tabs.widget(i).set_tool(tool)
        # keyboard focus to the page (unless you're typing somewhere), so Escape puts the
        # tool down even when it was picked from a toolbar button or a stamp menu
        v = self.view()
        typing = isinstance(QApplication.focusWidget(), (QLineEdit, QAbstractSpinBox, QPlainTextEdit,
                                                         QTextEdit))
        if v is not None and not typing:
            v.setFocus()
        self._refresh_props()

    def convert_to_drawing(self):
        """Drawing > Convert to drawing (and a markup's right-click menu): the selected shape
        and line markups become page drawing (DocumentView.convert_to_drawing)."""
        v = self.view()
        if v is None or v.read_only:
            return 0
        n = v.convert_to_drawing()
        if n:
            self._refresh_layers()
            self._refresh_props()
        return n

    def _standard_mode(self):
        from . import mouse_modes
        return mouse_modes.mode(self.settings) == "standard"

    def default_tool(self):
        """The mouse mode's tool (Hand; Select in Standard; Edit objects in CAD): the tool at
        start-up, and the one Escape and a placed signature / date go back to."""
        from . import mouse_modes
        return mouse_modes.default_tool(mouse_modes.mode(self.settings))

    def _after_one_shot(self):
        """After placing a signature, initials or a date: back to the default tool."""
        if self.tool in ("signature", "initials", "date"):
            self.set_tool(self.default_tool())

    # ---- properties panel / tool defaults -------------------------------------
    def _refresh_props(self):
        v = self.view()
        ed = self._editing_box()
        if ed is not None:
            self._show_editor_format(ed.shown_format())
            return
        self._editor_shown = None
        if v is not None and v.selected_model is not None:
            m = v.selected_model
            if m["kind"] == "m_count":
                # (its number too, and the document's groups and layers: counts.py)
                self.props.show_target(m["kind"], dict(m["props"], n=m.get("n", 1)),
                                       selected=True)
                self._show_count_rows(v, selected=True)
            else:
                self.props.show_target(m["kind"], m["props"], selected=True)
        elif v is not None and v.obj_sel:
            # the page's own objects (Edit objects, CAD mode): their rotation, line width
            items = v.obj_sel[1]
            self.props.show_objects(v.describe_objects(items), v.objects_angle(),
                                    text=any(it["kind"] == "text" for it in items),
                                    width=v.object_line_width(), style=v.object_style(),
                                    turned=v.objects_turned(),
                                    text_style=v.object_text_style(),
                                    drawn=v.objects_drawn())
        elif (self.tool in annotations.DEFAULTS and self.tool != "image") or \
                self.tool in annotations.PAGE_TEXT_TOOLS or self.tool in annotations.DRAW_TOOLS:
            # (the Image tool writes into the page: no markup settings apply; Edit text has
            # its font settings here, for new text or the line open)
            style = self._style_tool()
            self.props.show_target(style, annotations.tool_props(style))
            if self.tool == "m_count" and v is not None:
                self._show_count_rows(v, selected=False)
        else:
            self.props.show_target(None, None, tool=self.tool)

    def _show_count_rows(self, v, selected):
        """Properties for Count markers (issue #107): the document's groups, its layers, and
        the layer the selected marker is on, or the one the next markers go on and the next
        number."""
        from . import counts, markup_layers
        layers = [(x, name) for x, name, _on in markup_layers.layers(v.doc)]
        found = counts.markers(v.doc)
        groups, last = counts.summary(v.doc, found)
        self.props.read_only_counts = v.read_only
        if selected:
            group = counts.group_of(v.selected_model)
            problem = counts.problem_text(group, *counts.problems(found, group))
            self.props.count_rows(groups, layers, v.selection_layer() or 0, problem=problem,
                                  group=group)
            return
        group = (annotations.tool_props("m_count").get("group") or "").strip() or \
            counts.DEFAULT_GROUP
        problem = counts.problem_text(group, *counts.problems(found, group))
        self.props.count_rows(groups, layers, v.count_layer, next_n=last.get(group, 0) + 1,
                              problem=problem, group=group)

    def _count_layer_picked(self, layer):
        """The layer picked in a Count's Properties: the selected markers move to it, or the
        next ones go on it ("new": a new layer, named first)."""
        v = self.view()
        if v is None:
            return
        if layer == "new":
            if v.read_only:
                return
            name, ok = QInputDialog.getText(self, tr("New layer"), tr("Name of the new layer:"),
                                            text=tr("Markups"))
            if not ok or not name.strip():
                self._refresh_props()
                return
            layer = v.new_markup_layer(name.strip())
            self._refresh_layers()
        if v.selected_model is not None and v.selected_model["kind"] == "m_count":
            v.move_selection_to_layer(layer or None)
        else:
            v.count_layer = layer
        self._refresh_props()

    def _count_setup(self, group):
        """Properties > Quantities and waste... for a Count group (takeoff.group_setup)."""
        from . import counts, measure_ui, takeoff
        v = self.view()
        if v is None or v.read_only:
            return
        group = (group or "").strip() or counts.DEFAULT_GROUP
        items, waste = takeoff.group_setup(v.doc, group)
        dlg = measure_ui.CountSetupDialog(self, group, items, waste)
        if self.run_count_setup(dlg):
            new_items, new_waste = dlg.values()
            if (new_items, new_waste) != (items, waste):
                v.set_count_setup(group, new_items, new_waste)

    def run_count_setup(self, dlg):
        """Show the dialog; True when OK was pressed. (Tests replace it.)"""
        return dlg.exec() == dlg.DialogCode.Accepted

    def _new_count_group(self):
        """New count (the Count tool's Properties): the next group, "Count 2" and on, whose
        first marker is number 1, on the layer the Layers tab says."""
        from . import counts
        v = self.view()
        if v is None:
            return
        props = dict(annotations.tool_props("m_count"))
        props["group"] = counts.next_group_name(v.doc, taken=[props.get("group") or ""])
        # (a color of its own, so the new list stands out: the owner, 19 Nov)
        props["stroke"] = counts.next_color(counts.markers(v.doc), props.get("stroke"))
        self._set_count_tool(props)
        v.count_layer = None
        self._refresh_props()
        self.statusBar().showMessage(tr("New count: {group}. Rename it in Properties if you "
                                        "like; the next marker is number 1.").format(
            group=props["group"]), 6000)

    def _props_soon(self):
        """Properties shown again once the current step is done (the page's object selection
        is set several times in one edit)."""
        t = getattr(self, "_props_timer", None)
        if t is None:
            t = self._props_timer = QTimer(self)
            t.setSingleShot(True)
            t.setInterval(0)
            t.timeout.connect(self._refresh_props)
        t.start()

    def _style_tool(self):
        """The tool whose settings Properties shows and changes: with Edit text, the line's
        own ("edittext") while a line of the page is open to edit, else the settings for
        new text ("addtext": a click on an empty spot types new text, the owner, 8 Dec
        2026: one tool for both); any other tool's own."""
        if self.tool != "edittext":
            return self.tool
        v = self.view()
        ed = v._inline if v is not None else None
        if ed is not None and not getattr(ed, "_done", False) and \
                getattr(ed, "kz_tool", None) == "edittext":
            return "edittext"
        return "addtext"

    def _editing_box(self):
        """The Edit text box open on the page (a line being edited or new text typed), if
        Properties is showing its settings."""
        v = self.view()
        ed = v._inline if v is not None else None
        if ed is None or v.selected_model is not None or getattr(ed, "_done", False) or \
                getattr(ed, "kz_tool", None) != self._style_tool():
            return None
        return ed

    def _show_editor_format(self, fmt):
        """Properties shows the style of the words selected in the box being edited (None:
        the box closed; Properties shows the tool's own settings again)."""
        if fmt is None or self._editing_box() is None:
            self._refresh_props()           # (the tool's own settings)
            return
        # (all the box's styles, Text color, Underline and Strikethrough too, also for Edit
        # text, whose own settings have none of them: they're the words', not the tool's)
        style = self._style_tool()
        props = dict(annotations.tool_props(style))
        shown = dict(fmt)
        props.update(shown)
        self._editor_shown = shown
        self.props.show_target(style, props)

    def _on_props_changed(self, props):
        v = self.view()
        ed = self._editing_box()
        shown = getattr(self, "_editor_shown", None)
        if ed is not None and shown is not None:
            # while the box is open, Bold, Italic, Underline, Strikethrough, the size and the
            # color (and Add text's font) change its selected words (all its text when none
            # are selected), not the tool's settings
            changed = [k for k in shown if k in props and props[k] != shown[k]]
            for k in changed:
                ed.apply_format(k, props[k])
            style = self._style_tool()
            saved = dict(annotations.tool_props(style))
            if "font" not in shown and props.get("font", saved.get("font")) != saved.get("font"):
                saved["font"] = props.get("font") or ""     # (a font: the whole box, as before)
                annotations.set_tool_props(style, saved)
                v.text_tool_props_changed()
            if changed:
                self._show_editor_format(ed.shown_format())
            return
        if v is not None and v.selected_model is not None:
            v.update_selected_props(props)
        elif annotations.OVERRIDE["tool"] == self.tool:
            before = annotations.tool_props(self.tool).get("group")
            annotations.OVERRIDE["props"] = dict(props)
            self._count_group_picked(v, before, props)
        elif annotations.has_tool_props(self._style_tool()):
            style = self._style_tool()
            before = annotations.tool_props(style).get("group")
            annotations.set_tool_props(style, props)
            if v is not None and style in annotations.PAGE_TEXT_TOOLS:
                v.text_tool_props_changed()
            self._count_group_picked(v, before, props)

    def _set_count_tool(self, props):
        """The Count tool's settings: a Tool Chest entry's while one is in use, else its own."""
        if annotations.OVERRIDE["tool"] == "m_count":
            annotations.OVERRIDE["props"] = dict(props)
        else:
            annotations.set_tool_props("m_count", props)

    def _count_group_picked(self, v, before, props):
        """The Count tool's group changed (its own settings or a Tool Chest entry's): a group
        of the document gives the next markers its markers' layer, color, text size and
        opacity (the owner, 19 Nov); then its next number (counts.py)."""
        if self.tool != "m_count" or v is None or props.get("group") == before:
            return
        from . import counts
        found = counts.markers(v.doc)
        look = counts.look_of(found, props.get("group"))
        if look:
            v.count_layer = v.count_group_layer(props["group"])
            self._set_count_tool(dict(props, **look))
        self._refresh_props()

    def _reset_tool_defaults(self):
        if annotations.has_tool_props(self._style_tool()):
            annotations.reset_tool_props(self._style_tool())
            self._refresh_props()

    def _open_linked_pdf(self, path, page):
        self._note_here()                   # (Back comes back to this document)
        self.open_file(path)
        v = self.view()
        if v is not None and page >= 0 and os.path.normcase(v.path or "") == os.path.normcase(path):
            import shiboken6

            def jump():                 # the tab may be closed again before the timer fires
                if shiboken6.isValid(v) and not v.doc.is_closed:
                    v.goto_page(min(page, v.page_count() - 1))
            QTimer.singleShot(200, jump)

    def _on_selection_changed(self):
        if self.sender() is self.view():
            self._refresh_props()
            self._update_ui()

    def _chest_showing(self):
        """True when the tool chest is on screen (not just a tab behind Properties)."""
        return side_panels.showing(self.chest_dock)

    def _toggle_chest(self):
        """Tool chest (F8, View tab): open it, or close it if it's already showing. When it
        shares the panel with Properties and is the hidden tab, bring it to the front."""
        self._toggle_panel(self.chest_dock)

    def _toggle_props(self):
        self._toggle_panel(self.props_dock)

    def _toggle_cards(self):
        on = self.a_cards.isChecked()
        self.settings.setValue("comment_boxes", "true" if on else "false")
        for win in windows():           # (every window shows the same)
            win.a_cards.setChecked(on)
            for w in win._views():
                w.show_comment_boxes = on
                for pw in w.pages:
                    pw.update()

    # ---- rotate keys (Ctrl+Shift+Plus / Minus) ------------------------------
    _PLUS_KEYS = (Qt.Key_Plus, Qt.Key_Equal)
    _MINUS_KEYS = (Qt.Key_Minus, Qt.Key_Underscore)

    # the only events looked at below: every event of the app passes through here (opening
    # a 2,000-page set sends it 55,000), so the others leave at once
    _FILTERED = frozenset((QEvent.Resize, QEvent.KeyPress, QEvent.ShortcutOverride,
                           QEvent.Show))

    def eventFilter(self, obj, e):
        t = e.type()
        if t not in self._FILTERED:
            return False
        if t == QEvent.Show:
            if obj is getattr(self, "thumbs", None):
                self._thumb_timer.start()       # the Pages panel shown: draw what's in view
            return False
        if QApplication.closingDown():
            return False            # the app is being torn down: nothing here is safe to touch
        if t == QEvent.Resize and obj is getattr(self, "thumbs", None):
            # after the list has laid out its new size (dropped if the list is gone by then: a
            # window closed right after a resize)
            QTimer.singleShot(0, obj, self._fit_thumbs)
        if t == QEvent.KeyPress and obj is getattr(self, "thumbs", None) and \
                e.key() in (Qt.Key_Delete, Qt.Key_Backspace) and not e.modifiers():
            self._page_op("del")                        # Delete in the page list: those pages
            return True
        if t == QEvent.KeyPress and e.key() == Qt.Key_Escape and \
                getattr(self, "cad_line", None) is not None and self.cad_line.edit.text() and \
                QApplication.focusWidget() is not self.cad_line.edit and self.isActiveWindow():
            self.cad_line.edit.clear()          # (and Escape goes on to the page as well)
        if t == QEvent.KeyPress and e.key() == Qt.Key_Escape and not e.modifiers() and \
                self.isActiveWindow() and self._escape_goes_to_page():
            # after a toolbar button, a ribbon tab or a dialog took the keyboard focus, Escape
            # still clears the selection / puts the tool down, as if the page had focus
            v = self.view()
            if v is not None:
                v.setFocus()
                v.keyPressEvent(e)
                return True
        if t == QEvent.KeyPress and e.key() in (Qt.Key_Tab, Qt.Key_Backtab) and \
                not e.modifiers() & ~Qt.ShiftModifier and self.isActiveWindow() and \
                self._escape_goes_to_page():
            # after a toolbar button or a ribbon tab took the keyboard focus, Tab still goes
            # through the form's fields (Hand and Select) and Space fills a checkbox, as if the
            # page had focus (the owner, 2 Dec 2026: Tab went through the ribbon's buttons)
            v = self.view()
            if v is not None and v.tool in ("hand", "select") and \
                    v.next_field(back=e.key() == Qt.Key_Backtab or
                                 bool(e.modifiers() & Qt.ShiftModifier)):
                v.setFocus()
                return True
        if t in (QEvent.ShortcutOverride, QEvent.KeyPress) and self.cad_typing(obj, e):
            if t == QEvent.ShortcutOverride:
                e.accept()              # not a shortcut: the letter goes to the command line
                return True
            self.cad_command_line().take_key(e)
            return True
        if t in (QEvent.ShortcutOverride, QEvent.KeyPress):
            mods = e.modifiers()
            if (mods & Qt.ControlModifier and mods & Qt.ShiftModifier
                    and e.key() in self._PLUS_KEYS + self._MINUS_KEYS
                    and self.isActiveWindow()):
                if t == QEvent.ShortcutOverride:
                    e.accept()          # tell Qt "not a shortcut", so Ctrl++ (zoom) can't claim it
                    return True
                self._page_op("rot", 90 if e.key() in self._PLUS_KEYS else -90)
                return True
        return super().eventFilter(obj, e)

    def _escape_goes_to_page(self):
        """True when Escape should go to the page: no menu or dialog is open and the keyboard
        focus isn't somewhere Escape means something (a text box, a list, the page itself)."""
        from PySide6.QtWidgets import QAbstractButton
        if QApplication.activePopupWidget() is not None or QApplication.activeModalWidget() is not None:
            return False
        fw = QApplication.focusWidget()
        if fw is None:
            return True
        return isinstance(fw, (QAbstractButton, QToolBar, QTabWidget)) or \
            type(fw).__name__ in ("QTabBar", "_TabBar", "Ribbon")

    def _focus_search(self):
        self.search.setFocus()
        self.search.selectAll()

    def _find(self, backwards):
        v = self.view()
        if not v:
            return
        if not v.find(self.search.text(), backwards) and self.search.text():
            self.statusBar().showMessage(tr("No matches"), 4000)
        self._show_find_count(*v.search_position())

    def _on_search_changed(self, n, total, searching):
        if self.sender() is self.view():       # another tab's search doesn't show here
            self._show_find_count(n, total, searching)

    def _show_find_count(self, n, total, searching):
        """The count beside the Find box: '3 of 120' ('120+' while still searching)."""
        v = self.view()
        if not total and not searching:
            text = tr("No matches") if v is not None and v.search_text() is not None else ""
        elif not n:
            text = tr("Searching...")
        else:
            text = tr("{n} of {total}").format(n=n, total=f"{total}+" if searching else total)
        self.find_count.setText(text)
        self.find_count.setVisible(bool(text))
        self._refit_ribbon_corner()
        for b in (self.find_prev_btn, self.find_next_btn):
            b.setEnabled(total > 0)

    def _zoom_box_fits(self):
        """The fit commands the zoom box lists after its percentages (Fit to page and markups:
        issue #82, the page with what's beside it)."""
        return (self.a_fit_width, self.a_fit_content, self.a_fit_page, self.a_fit_markups)

    def _zoom_from_box(self):
        v = self.view()
        if not v:
            return
        for a in self._zoom_box_fits():
            if self.zoom_box.currentText() == a.text().replace("&", ""):
                a.trigger()
                self._update_ui()
                return
        z = parse_zoom(self.zoom_box.currentText())
        if z is not None:
            v.set_zoom(z / 100)
        self._update_ui()

    def _page_op(self, op, arg=None):
        v = self.view()
        if not v:
            if op == "blank":           # nothing open: a new PDF is the blank page
                self.new_pdf()
            return
        cur = v.current_page()
        if op in ("del", "move", "blank") and not self._pages_unlocked():
            return
        if op == "rot":
            v.rotate_page(cur, arg)
        elif op == "del":
            pages = self._selected_pages()
            if len(pages) == 1:
                text = tr("Delete page {page}?").format(page=pages[0] + 1)
            else:
                names = ", ".join(str(i + 1) for i in pages[:12]) + \
                    (", ..." if len(pages) > 12 else "")
                text = tr("Delete these {n} pages ({pages})?").format(n=len(pages), pages=names)
            if QMessageBox.question(self, tr("Delete pages"), text) == QMessageBox.Yes and \
                    v.delete_pages(pages):
                self.statusBar().showMessage(
                    tr("Deleted {n} page(s) (Ctrl+Z undoes it)").format(n=len(pages)), 4000)
        elif op == "move":
            v.move_page(cur, arg)
        elif op == "blank":
            v.insert_blank(cur + 1)
        elif op == "uncrop":
            scope = v._ask_pages_scope(tr("Remove crop"), tr("Remove the crop from which pages?"))
            if scope is not None:
                v.remove_crop(cur, scope == "all")
            v.setFocus()                # so Escape still puts the Crop tool down

    def _page_size(self):
        v = self.view()
        if v is None:
            return
        from .page_space import PageSizeDialog
        PageSizeDialog(self, v).exec()
        v.setFocus()

    def _add_page_space(self):
        v = self.view()
        if v is None:
            return
        from .page_space import AddSpaceDialog
        AddSpaceDialog(self, v).exec()
        v.setFocus()

    def combine_files(self, files=None):
        """Combine files (files: these to start with, a set's; else the document in front)."""
        from .combine import CombineDialog
        v = self.view()
        first = [v.path] if v is not None and not v.untitled and v.path and \
            os.path.isfile(v.path) else []
        if files:
            first = list(files)
            v = next((w for w in self._all_views() if w.dirty and not w.untitled and
                      os.path.normcase(w.path or "") in {os.path.normcase(f) for f in files}),
                     None)
        if first and v is not None and v.dirty:
            QMessageBox.information(self, tr("Combine files"), tr("The current document has unsaved "
                                                                  "changes; the combined PDF uses the saved file."))
        dlg = CombineDialog(self, self._last_dir(), first)
        dlg.check_target = lambda path: not self._refuse_open_file(dlg, path)
        if dlg.exec() and dlg.result_path:
            self.open_file(dlg.result_path)
            self.statusBar().showMessage(tr("Combined into {path}").format(path=dlg.result_path),
                                         5000)
            self._ocr_new_pdf(dlg.result_path, dlg.ocr_pages)

    def pdf_from_images(self):
        from .combine import CombineDialog, IMAGE_FILTER
        start = self._last_dir()
        paths, _ = QFileDialog.getOpenFileNames(self, tr("Create PDF from images"), start,
                                                IMAGE_FILTER)
        if not paths:
            return
        dlg = CombineDialog(self, os.path.dirname(paths[0]), paths, images=True)
        dlg.check_target = lambda path: not self._refuse_open_file(dlg, path)
        if dlg.exec() and dlg.result_path:
            self.open_file(dlg.result_path)
            self.statusBar().showMessage(tr("Created {path}").format(path=dlg.result_path), 5000)
            self._ocr_new_pdf(dlg.result_path, dlg.ocr_pages)

    def _ocr_new_pdf(self, path, pages):
        """Recognize the text on the pages a new PDF made from pictures (Combine files' "Make
        the pictures searchable"), then save it, so the file made has the text in it."""
        v = self.view()
        if not pages or v is None or v.untitled or os.path.abspath(v.path or "") != \
                os.path.abspath(path):
            return
        v.run_ocr(pages, paths.stored_str(self.settings, "ocr_accuracy", "auto"))
        if v.dirty:
            self.save()

    def scan(self):
        """File > Scan: pages from a scanner (scan_dialog.py; nothing of it loads before)."""
        from .scan_dialog import ScanDialog
        dlg = ScanDialog(self)
        dlg.exec()
        dlg.deleteLater()

    def insert_from_file(self):
        """Pages > Insert pages from file: PDFs and pictures (each picture a page). With
        nothing open they make a new, unsaved PDF."""
        from .combine import IMAGE_EXTS, is_image
        from . import paths as paths_mod       # (paths: the files chosen, below)
        v = self.view()
        if v and not self._pages_unlocked():
            return
        pics = " ".join("*" + e for e in IMAGE_EXTS)
        paths, _ = QFileDialog.getOpenFileNames(
            self, tr("Insert pages from"), self._last_dir(),
            tr("PDFs and pictures") + f" (*.pdf {pics});;" + tr("PDF files") + " (*.pdf);;"
            + tr("Pictures") + f" ({pics})")
        if not paths:
            return
        self.settings.setValue("last_dir", os.path.dirname(paths[0]))
        from .combine import owner_passwords, ask_owner_password
        try:            # (a PDF that doesn't allow copying needs its permissions password)
            owner = owner_passwords(paths, lambda p: ask_owner_password(self, p))
        except PermissionError as ex:
            QMessageBox.information(self, tr("Protected document"), str(ex))
            return
        pictures = any(map(is_image, paths))
        if not v:
            from . import new_pdf
            size = new_pdf.ask(self, self.settings) if pictures else \
                new_pdf.remembered_size(self.settings)
            if size is None:
                return
            got = self._insert_options(False, pictures) if pictures else (0, False)
            if got is None:
                return
            from .combine import insert_files
            doc = pymupdf.open()
            try:
                made = insert_files(doc, paths, 0, size, owner)
            except Exception as ex:
                doc.close()
                QMessageBox.critical(self, tr("Insert pages"), str(ex))
                return
            v = self._open_untitled(doc)
            v.dirty = True              # closing it asks whether to save
            self._update_ui()
            if got[1] and made:
                v.run_ocr(made, paths_mod.stored_str(self.settings, "ocr_accuracy", "auto"))
            return
        got = self._insert_options(True, pictures)
        if got is None:
            return
        at = {0: v.current_page() + 1, 1: -1, 2: 0}[got[0]]
        made = v.insert_files(paths, at, owner)    # shows what went wrong itself
        if got[1] and made:
            v.run_ocr(made, paths_mod.stored_str(self.settings, "ocr_accuracy", "auto"))

    def _insert_options(self, where, pictures):
        """Pages > Insert pages from file's question: where the pages go (where) and, with
        pictures among them, whether their text is recognized (OCR; the owner, 12 Nov: as an
        option; remembered with Combine files' and Create PDF from images'). Returns (0 after
        the current page, 1 at the end, 2 at the beginning; ocr) or None when cancelled."""
        paths_mod = paths
        dlg = QDialog(self)
        dlg.setWindowTitle(tr("Insert pages"))
        lay = QVBoxLayout(dlg)
        box = None
        if where:
            lay.addWidget(QLabel(tr("Insert:")))
            box = QComboBox()
            box.addItems([tr("After current page"), tr("At the end"), tr("At the beginning")])
            lay.addWidget(box)
        ocr = QCheckBox(tr("Make the pictures searchable (recognize text, OCR)"))
        ocr.setChecked(paths_mod.stored_str(self.settings, "import_ocr", "false") == "true")
        ocr.setVisible(pictures)
        lay.addWidget(ocr)
        btns = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        btns.accepted.connect(dlg.accept)
        btns.rejected.connect(dlg.reject)
        lay.addWidget(btns)
        self._insert_dialog = dlg           # (tests answer it)
        try:
            if dlg.exec() != QDialog.Accepted:
                return None
        finally:
            self._insert_dialog = None
        if pictures:
            self.settings.setValue("import_ocr", "true" if ocr.isChecked() else "false")
        return (box.currentIndex() if box is not None else 0), pictures and ocr.isChecked()

    def replace_pages(self):
        """Pages > Replace pages: the drawings of pages here become a new revision's (pages
        picked by number, or matched by sheet number and reviewed), keeping the pages, their
        markups, links, form fields and bookmarks. One undo step."""
        v = self.view()
        if not v:
            return
        if not v.allowed(pymupdf.PDF_PERM_MODIFY):
            v.modify(lambda: None)              # (refuses, saying why)
            return
        from . import dialogs
        path = dialogs.open_file(self, tr("Replace pages with pages from"), PDF_FILTER,
                                 self._last_dir())
        if not path:
            return
        self.settings.setValue("last_dir", os.path.dirname(path))
        from .combine import unlock_copy, ask_owner_password
        try:
            src = pymupdf.open(path)
        except Exception as ex:
            QMessageBox.critical(self, tr("Replace pages"),
                                 tr("Couldn't open {name}:\n{error}").format(
                                     name=os.path.basename(path), error=ex))
            return
        try:
            if src.needs_pass:
                QMessageBox.information(self, tr("Replace pages"),
                                        tr("{name} is password-protected: open it, remove its "
                                           "password and save it first.").format(
                                            name=os.path.basename(path)))
                return
            try:            # (a PDF that doesn't allow copying needs its permissions password)
                unlock_copy(src, path, lambda p: ask_owner_password(self, p))
            except PermissionError as ex:
                QMessageBox.information(self, tr("Protected document"), str(ex))
                return
            from .replace_pages_ui import ReplacePagesDialog
            dlg = ReplacePagesDialog(self, v.doc, src, os.path.basename(path), v.current_page())
            if dlg.exec() != QDialog.Accepted or not dlg.result_pairs:
                return
            QApplication.setOverrideCursor(Qt.WaitCursor)
            try:
                report = v.replace_pages(src, dlg.result_pairs, dlg.scaled())
            finally:
                QApplication.restoreOverrideCursor()
        finally:
            src.close()
        if report is None:
            return
        msg = tr("{n} page(s) replaced (Ctrl+Z undoes it)").format(n=report["pages"])
        self.statusBar().showMessage(msg, 6000)
        if report["check"]:
            pages = ", ".join(str(i + 1) for i, _n in report["check"])
            QMessageBox.information(
                self, tr("Replace pages"),
                msg + "\n\n" + tr("{n} link(s) lay over words of the old drawing that aren't in "
                                   "the same place on the new one. They were kept where they "
                                   "were: check them on page(s) {pages}.").format(
                    n=sum(k for _i, k in report["check"]), pages=pages))
        self._update_ui()

    def new_pdf(self):
        """File > New PDF: an unsaved document with one blank page of the chosen size; Save
        asks where to save it."""
        from . import new_pdf
        size = new_pdf.ask(self, self.settings)
        if size is None:
            return None
        return self._open_untitled(new_pdf.blank_doc(size))

    def _open_untitled(self, doc):
        """Show a new, unsaved document in a tab named Untitled N."""
        from PySide6.QtCore import QStandardPaths
        folder = self._last_dir() or \
            QStandardPaths.writableLocation(QStandardPaths.DocumentsLocation)
        taken = {os.path.basename(w.path).lower() for w in
                 (x for win in windows() for x in win._views())}
        n = 1
        while True:
            # (a name of our own for a new document, in the user's language)
            name = tr("Untitled {n}.pdf").format(n=n)
            if name.lower() not in taken and not os.path.exists(os.path.join(folder, name)):
                break
            n += 1
        v = DocumentView(os.path.join(folder, name), doc=doc)
        self._connect_view(v)
        idx = self.tabs.addTab(v, _doc_name(v, tab=True))
        self.tabs.setCurrentIndex(idx)
        self.statusBar().showMessage(tr("{name} isn't saved yet: Save (Ctrl+S) asks where to "
                                        "save it").format(name=name), 5000)
        return v

    def extract_pages(self):
        v = self.view()
        if not v or not v.require_permission(pymupdf.PDF_PERM_COPY, tr("Extracting")):
            return
        n = v.page_count()
        cur = v.current_page() + 1
        text, ok = QInputDialog.getText(self, tr("Extract pages"),
                                        tr("Page range (1-{n}), e.g. 3-7:").format(n=n),
                                        text=f"{cur}-{cur}")
        if not ok:
            return
        try:
            parts = text.replace(" ", "").split("-")
            first = int(parts[0])
            last = int(parts[-1])
            if not 1 <= first <= last <= n:
                raise ValueError
        except ValueError:
            QMessageBox.warning(self, tr("Extract pages"), tr("Invalid page range."))
            return
        base = os.path.splitext(v.path)[0]
        path, _ = QFileDialog.getSaveFileName(self, tr("Save extracted pages"),
                                              f"{base}_p{first}-{last}.pdf", PDF_FILTER)
        if not path:
            return
        if not v.untitled and os.path.normcase(os.path.abspath(path)) == os.path.normcase(v.path):
            QMessageBox.warning(self, tr("Extract pages"), tr("Choose a new file name: the extracted "
                                                              "pages can't replace the document they come from."))
            return
        if self._refuse_open_file(self, path):
            return
        try:
            v.extract_pages(first - 1, last - 1, path)
        except Exception as ex:
            QMessageBox.critical(self, tr("Extract pages"),
                                 tr("Couldn't save the pages:\n{error}").format(error=ex))
            return
        self.statusBar().showMessage(tr("Saved {path}").format(path=path), 4000)

    def ocr(self):
        v = self.view()
        if not v:
            return
        from . import ocr as ocrmod
        n = v.page_count()
        dlg = QDialog(self)
        dlg.setWindowTitle(tr("Recognize text (OCR)"))
        form = QFormLayout(dlg)
        rb_all = QRadioButton(tr("All"))
        rb_cur = QRadioButton(tr("Current page ({page})").format(page=v.current_page() + 1))
        rb_custom = QRadioButton(tr("Pages:"))
        custom = QLineEdit()
        custom.setPlaceholderText(tr("e.g. 1-3, 7 (of {n})").format(n=n))
        custom.textEdited.connect(lambda _t: rb_custom.setChecked(True))
        rb_all.setChecked(True)
        row = QHBoxLayout()
        for w in (rb_all, rb_cur, rb_custom, custom):
            row.addWidget(w)
        form.addRow(tr("Pages:"), row)
        skip = QCheckBox(tr("Skip pages that already contain text"))
        skip.setChecked(True)
        skip.setToolTip(tr("Pages that already have text (not scanned) are left alone, so their "
                           "text isn't duplicated"))
        form.addRow("", skip)
        acc = QComboBox()
        for key in ("auto", "fast", "normal", "high"):
            acc.addItem(ocrmod.ACCURACY_LABELS[key], key)
        acc.setCurrentIndex(max(0, acc.findData(paths.stored_str(self.settings, "ocr_accuracy",
                                                                 "auto"))))
        acc.setToolTip(tr("Accuracy is how sharp a page image the recognizer gets. Higher is slower "
                          "and uses more memory; Auto starts fast and redoes a page sharper only "
                          "when its text is small or unclear."))
        form.addRow(tr("Accuracy:"), acc)
        btns = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        btns.button(QDialogButtonBox.Ok).setText(tr("Recognize"))
        btns.accepted.connect(dlg.accept)
        btns.rejected.connect(dlg.reject)
        form.addRow(btns)
        if not dlg.exec():
            return
        if rb_cur.isChecked():
            pages = [v.current_page()]
        elif rb_custom.isChecked():
            pages = parse_page_list(custom.text(), n)
            if not pages:
                QMessageBox.warning(self, tr("OCR"), tr("Type pages between 1 and {n}, for "
                                                        "example 1-3, 7.").format(n=n))
                return
        else:
            pages = list(range(n))
        if skip.isChecked():
            with_text = [i for i in pages if v.page_has_text(i)]
            pages = [i for i in pages if i not in with_text]
            if not pages:
                QMessageBox.information(self, tr("OCR"), tr("The chosen page(s) already have text, so "
                                                            "there's nothing to recognize. Untick \"Skip pages that "
                                                            "already contain text\" to OCR them anyway (their text "
                                                            "may then be duplicated)."))
                return
        accuracy = acc.currentData()
        self.settings.setValue("ocr_accuracy", accuracy)
        v.run_ocr(pages, accuracy)

    def batch_processing(self):
        """Tools > Batch processing: the same steps on many files (batch_ui.py)."""
        from .batch_ui import BatchWindow
        BatchWindow.open_for(self)

    def flatten(self):
        """Document > Flatten...: markups and form fields, or the form fields only, of all
        pages or the current one, made part of the page."""
        v = self.view()
        if not v:
            return
        has_fields = any(True for page in v.doc for _w in page.widgets())
        dlg = FlattenDialog(self, has_fields)
        if not dlg.exec():
            return
        pages = None if dlg.pages.currentIndex() == 0 else [v.current_page()]
        if dlg.rb_fields.isChecked():
            if pages and not any(True for _w in v.doc[pages[0]].widgets()):
                QMessageBox.information(self, tr("Flatten"),
                                        tr("This page has no form fields to flatten."))
                return
            v.flatten(pages, annots=False)
        else:
            if not self._flatten_redactions_first(v, pages):
                return
            v.flatten(pages)
        self.statusBar().showMessage(tr("Flattened"), 4000)

    def _flatten_redactions_first(self, v, pages):
        """Before Flatten: redaction marks that aren't applied yet stay marks (the text under
        them is still there). Offer to apply them first. False: don't flatten."""
        n = v.pending_redactions(pages)
        if not n:
            return True
        if pages is None:
            text = tr("This document has {n} redaction mark(s) that aren't applied yet. Flatten "
                      "leaves them as marks: what's under them stays in the file until they're "
                      "applied.\n\nApply the redactions first? (This applies every mark in the "
                      "document.)")
        else:
            text = tr("This page has {n} redaction mark(s) that aren't applied yet. Flatten "
                      "leaves them as marks: what's under them stays in the file until they're "
                      "applied.\n\nApply the redactions first? (This applies every mark in the "
                      "document.)")
        box = QMessageBox(QMessageBox.Warning, tr("Flatten"), text.format(n=n), parent=self)
        apply_btn = box.addButton(tr("Apply them first"), QMessageBox.AcceptRole)
        keep_btn = box.addButton(tr("Keep them as marks"), QMessageBox.DestructiveRole)
        box.addButton(QMessageBox.Cancel)
        box.setDefaultButton(apply_btn)
        box.exec()
        if box.clickedButton() is keep_btn:
            return True
        if box.clickedButton() is not apply_btn:
            return False
        self.apply_redactions()
        return not v.pending_redactions()           # (unless that was canceled)

    # ---- signing ---------------------------------------------------------------------
    def _cache_sig(self, kind, png):
        """png is the signing person's signature or initials: keep it, and give it to this
        window's documents (the ones that place another's)."""
        self._sig_cache[(signatures.current(), kind)] = png
        for i in range(self.tabs.count()):
            v = self.tabs.widget(i)
            if v.sig_images.get(kind, (None,))[0] is not png:
                v.set_sig_image(kind, png)

    def _fill_signer_menu(self):
        """Signing as: everyone with a signature here (the one signing checked), Add a person,
        and the list in Preferences."""
        m = self.signer_menu
        m.clear()
        who = signatures.current()
        group = QActionGroup(m)
        for person in signatures.people():
            a = m.addAction(signatures.name(person).replace("&", "&&"))
            a.setCheckable(True)
            a.setChecked(person == who)
            group.addAction(a)
            a.triggered.connect(lambda _=False, p=person: self.set_signer(p))
        m.addSeparator()
        m.addAction(tr("&Add a person..."), self.add_signer)
        m.addAction(tr("&People and their signatures..."), lambda: self.preferences("you"))

    def _show_signer(self):
        """The Signing as button names the person signing."""
        person = signatures.name()
        self.a_signer.setIconText(self.fontMetrics().elidedText(person, Qt.ElideRight, 110))
        tip = tr("Signing as {name}: choose who signs, or add a person").format(name=person)
        self.a_signer.setToolTip(tip)
        self.a_signer.setStatusTip(tip)

    def set_signer(self, who):
        """Sign as another person, in every window."""
        signatures.set_current(who)
        for w in windows():
            w._signer_changed(w is self)

    def _signer_changed(self, here=True):
        self._show_signer()
        if self.tool in ("signature", "initials"):
            # the tool on places the new person's (here: after their PIN, if any), or goes off
            if not (here and self._ensure_sig(self.tool)):
                self.set_tool(self._last_basic_tool)

    def add_signer(self):
        person, ok = QInputDialog.getText(self, tr("Add a person"),
                                          tr("Name of the person who will sign:"))
        person = person.strip()
        if not ok or not person:
            return
        self.set_signer(signatures.add_person(person))
        self.statusBar().showMessage(
            tr("Signing as {name}. Their signature is set up the first time they sign.")
            .format(name=person), 6000)

    def setup_signature(self, kind):
        dlg = signatures.SignatureSetup(self, kind)
        if dlg.exec() and dlg.png:
            self._cache_sig(kind, dlg.png)
            self.statusBar().showMessage(tr("Your initials are saved.") if kind == "initials"
                                         else tr("Your signature is saved."), 4000)

    def _on_signed(self):
        """The first signature in a document asks whether to protect it too: Just sign
        (Enter, Escape) or Protect with a password..., and Don't ask again stops asking (the
        owner, 22 Dec 2026: a Yes/No question didn't make signing without protecting
        obvious; the question stays)."""
        from PySide6.QtWidgets import QCheckBox
        v = self.sender()
        if v is None or v.security is not None or getattr(v, "_asked_protect", False) or \
                self.settings.value("ask_protect_signed", "true") == "false":
            return
        v._asked_protect = True
        box = QMessageBox(QMessageBox.Question, tr("Protect signed document?"), "", parent=self)
        box.setText(tr("Signed. Do you also want to protect this document against changes?"))
        box.setInformativeText(
            tr("Most signed documents don't need it: choose Just sign.\n\nProtecting sets a "
               "permissions password when you save. Anyone can still open, read and print it, "
               "and you can unlock it later with the password. It asks PDF programs not to "
               "allow changes, but doesn't prove that nothing changed: a digital signature "
               "does (Protect > Digitally sign with certificate...).\n\nTip: keep an unsigned "
               "copy if you may need to change it."))
        just = box.addButton(tr("Just sign"), QMessageBox.AcceptRole)
        protect = box.addButton(tr("Protect with a password..."), QMessageBox.ActionRole)
        box.setDefaultButton(just)
        box.setEscapeButton(just)
        again = QCheckBox(tr("Don't ask again"))
        box.setCheckBox(again)

        def answered(_result):
            if again.isChecked():
                self.settings.setValue("ask_protect_signed", "false")
            chosen = box.clickedButton() is protect
            box.deleteLater()
            if chosen:
                self.security_properties(preset_restrict=True)
        box.finished.connect(answered)
        # (in front of the window until answered, without holding up the program: open(),
        # not exec(), as _ask_outside)
        box.open()
        self._protect_box = box

    def _sign_field(self, index, xref):
        v = self.sender()
        page = v.doc[index]
        w = page.load_widget(xref)
        # an initials field (made with the Initials field tool, or named so by another app)
        kind = "initials" if "initial" in (w.field_name or "").lower() else "signature"
        rect = w.rect
        # signed once: another click asks before signing it again (the owner, 3 Dec 2026)
        old = v.field_signature(index, xref)
        if old:
            ask = tr("This field already has initials. Replace them?") if kind == "initials" \
                else tr("This field is already signed. Replace the signature?")
            if QMessageBox.question(self, tr("Already signed"), ask,
                                    QMessageBox.Yes | QMessageBox.No,
                                    QMessageBox.No) != QMessageBox.Yes:
                return
        if not self._ensure_sig(kind):
            return
        v.place_signature(index, kind, field_rect=rect, field=xref, replace=old)

    # ---- protection ----------------------------------------------------------------------
    PERMS = [  # (flag, label, allowed by default when restricting)
        (pymupdf.PDF_PERM_PRINT | pymupdf.PDF_PERM_PRINT_HQ, tr("Printing"), True),
        (pymupdf.PDF_PERM_COPY, tr("Copying text and images"), True),
        (pymupdf.PDF_PERM_ANNOTATE, tr("Adding comments and markups"), False),
        (pymupdf.PDF_PERM_FORM, tr("Filling in form fields and signing"), True),
        (pymupdf.PDF_PERM_MODIFY, tr("Changing the document (text, pages, content)"), False),
        (pymupdf.PDF_PERM_ASSEMBLE, tr("Inserting, deleting and rotating pages"), False),
    ]

    def document_properties(self):
        """File > Document properties...: see and change the title, author, subject and
        keywords (doc_properties)."""
        v = self.view()
        if v is None:
            return
        from . import doc_properties
        if doc_properties.show(self, v):
            self._update_ui()

    def security_properties(self, preset_restrict=False):
        import json
        v = self.view()
        if v is None:
            return
        if not v.owner_authorized():
            # encrypted with a permissions password (even one that allows editing): changing
            # the protection needs that password
            self.unlock_doc()
            if not v.owner_authorized():
                return
        st = v.security_state()
        dlg = QDialog(self)
        dlg.setWindowTitle(tr("Security properties"))
        lay = QVBoxLayout(dlg)
        state = tr("encrypted ({method})").format(method=st["method"]) if st["encrypted"] \
            else tr("no security")
        now = QLabel(tr("Current: {state} - changes pending until you save").format(state=state)
                     if v.security is not None else tr("Current: {state}").format(state=state))
        lay.addWidget(now)

        def pw_pair():
            a, b = QLineEdit(), QLineEdit()
            for e in (a, b):
                e.setEchoMode(QLineEdit.Password)
            b.setPlaceholderText(tr("Type it again"))
            return a, b
        open_on = QCheckBox(tr("Require a password to open the document"))
        open_pw, open_pw2 = pw_pair()
        lay.addWidget(open_on)
        f1 = QFormLayout()
        f1.addRow(tr("Open password"), open_pw)
        f1.addRow("", open_pw2)
        lay.addLayout(f1)
        note1 = QLabel(tr("Real protection: without it, nobody can read the file. If you forget "
                          "it, the file can't be recovered."))
        note1.setWordWrap(True)
        note1.setStyleSheet("color: gray;")
        lay.addWidget(note1)
        restrict = QCheckBox(tr("Restrict printing, editing and copying"))
        own_pw, own_pw2 = pw_pair()
        lay.addWidget(restrict)
        f2 = QFormLayout()
        f2.addRow(tr("Permissions password"), own_pw)
        f2.addRow("", own_pw2)
        lay.addLayout(f2)
        lay.addWidget(QLabel(tr("Allow:")))
        boxes = []
        for flag, label, default in self.PERMS:
            c = QCheckBox(label)
            c.setChecked(default)
            boxes.append((flag, c))
            lay.addWidget(c)
        filled = v.form_filled() or preset_restrict
        if filled:
            # a filled-in or signed form is protected to keep its answers: lock its fields
            for flag, c in boxes:
                if flag == pymupdf.PDF_PERM_FORM:
                    c.setChecked(False)
            note_form = QLabel(tr("This form is filled in or signed: its fields will be locked "
                                  "(read-only in every PDF reader) so the answers can't be changed. "
                                  "Tick \"Filling in form fields\" to let others change them."))
            note_form.setWordWrap(True)
            note_form.setStyleSheet("color: gray;")
            lay.addWidget(note_form)
        note2 = QLabel(tr("Restrictions are honored by Acrobat, PDF-XChange, Bluebeam and this app, "
                          "but some free tools ignore them; form fields that aren't allowed to be "
                          "filled in are also made read-only, which every reader honors. Use an "
                          "open password for anything confidential."))
        note2.setWordWrap(True)
        note2.setStyleSheet("color: gray;")
        lay.addWidget(note2)
        # presets (security policies): which options and permissions, never the passwords
        prow = QHBoxLayout()
        presets = QComboBox()
        saved = {k: p for k, p in paths.stored_json(self.settings, "security_presets", {}).items()
                 if isinstance(p, dict)}
        presets.addItem(tr("(choose a saved policy)"))
        presets.addItems(sorted(saved))
        save_p = QPushButton(tr("Save as policy..."))
        prow.addWidget(QLabel(tr("Policy:")))
        prow.addWidget(presets, 1)
        prow.addWidget(save_p)
        lay.addLayout(prow)

        def sync():
            for w in (open_pw, open_pw2):
                w.setEnabled(open_on.isChecked())
            for w in (own_pw, own_pw2):
                w.setEnabled(restrict.isChecked())
            for _f, c in boxes:
                c.setEnabled(restrict.isChecked())
        open_on.toggled.connect(sync)
        restrict.toggled.connect(sync)
        restrict.setChecked(preset_restrict)

        def load_preset(i):
            p = saved.get(presets.itemText(i))
            if not p:
                return
            open_on.setChecked(p.get("open", False))
            restrict.setChecked(p.get("restrict", False))
            for flag, c in boxes:
                c.setChecked(bool(p.get("perms", 0) & flag))
        presets.activated.connect(load_preset)

        def save_preset():
            name, ok = QInputDialog.getText(dlg, tr("Save security policy"), tr("Policy name:"))
            if ok and name.strip():
                saved[name.strip()] = {"open": open_on.isChecked(), "restrict": restrict.isChecked(),
                                       "perms": sum(f for f, c in boxes if c.isChecked())}
                self.settings.setValue("security_presets", json.dumps(saved))
                if presets.findText(name.strip()) < 0:
                    presets.addItem(name.strip())
        save_p.clicked.connect(save_preset)
        sync()
        btns = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        btns.rejected.connect(dlg.reject)

        def accept():
            if open_on.isChecked() and (not open_pw.text() or open_pw.text() != open_pw2.text()):
                QMessageBox.warning(dlg, tr("Security"), tr("The open passwords are empty or don't match."))
                return
            if restrict.isChecked() and (not own_pw.text() or own_pw.text() != own_pw2.text()):
                QMessageBox.warning(dlg, tr("Security"),
                                    tr("The permissions passwords are empty or don't match."))
                return
            if open_on.isChecked() and restrict.isChecked() and open_pw.text() == own_pw.text():
                QMessageBox.warning(dlg, tr("Security"), tr("Use a different password for permissions: "
                                                            "with the same one, anyone who can open it can change it."))
                return
            dlg.accept()
        btns.accepted.connect(accept)
        lay.addWidget(btns)
        if dlg.exec() != QDialog.Accepted:
            return
        pending = v.security is not None and (v.security.get("open_pw") or
                                              v.security.get("owner_pw"))
        if not open_on.isChecked() and not restrict.isChecked() and \
                (st["encrypted"] and v.security is None or pending) and \
                QMessageBox.question(
                    self, tr("Security properties"),
                    tr("Neither a password to open nor restrictions are ticked: this takes the "
                       "document's password protection off when you save.\n\nRemove its "
                       "protection?"), QMessageBox.Yes | QMessageBox.No,
                    QMessageBox.No) != QMessageBox.Yes:
            return
        perms = pymupdf.PDF_PERM_ACCESSIBILITY | sum(f for f, c in boxes if c.isChecked())
        v.set_security(open_pw.text() if open_on.isChecked() else "",
                       own_pw.text() if restrict.isChecked() else "", perms)
        self.statusBar().showMessage(tr("Security will be applied when you save."), 5000)
        self._update_ui()

    def remove_security(self):
        v = self.view()
        if v is None:
            return
        if not v.owner_authorized():
            self.unlock_doc()
            if not v.owner_authorized():
                return
        v.set_security("", "", -1)
        self.statusBar().showMessage(tr("Security will be removed when you save."), 5000)
        self._update_ui()

    def sanitize_document(self):
        v = self.view()
        if v is None:
            return
        dlg = QDialog(self)
        dlg.setWindowTitle(tr("Sanitize document"))
        lay = QVBoxLayout(dlg)
        lay.addWidget(QLabel(tr("Remove from this document:")))
        boxes = {}
        for key, label, default in v.SANITIZE_OPTIONS:
            c = QCheckBox(label)
            c.setChecked(default)
            boxes[key] = c
            lay.addWidget(c)
        btns = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        btns.accepted.connect(dlg.accept)
        btns.rejected.connect(dlg.reject)
        lay.addWidget(btns)
        if dlg.exec() == QDialog.Accepted:
            v.sanitize({k: c.isChecked() for k, c in boxes.items()})
            self.statusBar().showMessage(tr("Sanitized. Save to keep it (Undo is available)."), 5000)

    def clear_signatures(self):
        v = self.view()
        if v is None:
            return
        if QMessageBox.question(self, tr("Clear all digital signatures"),
                                tr("Remove every digital signature from this document? The "
                                   "signature fields stay, empty. Visible signature images "
                                   "you placed aren't affected.")) != QMessageBox.Yes:
            return
        n = v.clear_signatures()
        self.statusBar().showMessage(tr("Removed {n} digital signature(s).").format(n=n), 5000)
        self._update_ui()

    def timestamp_document(self):
        from . import digisign
        v = self.view()
        if v is None or self._blocked_by_security(v, tr("Timestamping")):
            return
        if v.dirty:
            QMessageBox.information(self, tr("Timestamp"), tr("Save your changes first."))
            return
        url, ok = QInputDialog.getItem(self, tr("Timestamp document"),
                                       tr("Time server (free, needs internet):"),
                                       digisign.TIME_SERVERS, 0, True)
        if not ok or not url.strip():
            return
        base, ext = os.path.splitext(v.path)
        out, _ = QFileDialog.getSaveFileName(self, tr("Save timestamped copy"),
                                             base + "_timestamped.pdf", "PDF (*.pdf)")
        if not out:
            return
        if self._refuse_open_file(self, out):
            return
        QApplication.setOverrideCursor(Qt.WaitCursor)
        try:
            v.timestamp(url.strip(), out)
        except Exception as ex:
            QApplication.restoreOverrideCursor()
            QMessageBox.warning(self, tr("Timestamp"),
                                tr("Couldn't get a timestamp from {url}:\n{error}\n\nCheck your "
                                   "internet connection or try another server.").format(
                                    url=url, error=ex))
            return
        QApplication.restoreOverrideCursor()
        self.open_file(out)

    def multi_place(self):
        v = self.view()
        if v is None:
            return
        dlg = QDialog(self)
        dlg.setWindowTitle(tr("Multi-place signature or initials"))
        form = QFormLayout(dlg)
        what = QComboBox()
        what.addItem(tr("Initials"), "initials")
        what.addItem(tr("Signature"), "signature")
        form.addRow(tr("Place"), what)
        pages = QComboBox()
        pages.addItems([tr("All pages"), tr("All pages except the first"), tr("All pages except the last"),
                        tr("Pages...")])
        rng = QLineEdit()
        rng.setPlaceholderText(tr("e.g. 1-3, 5, 8"))
        form.addRow(tr("On"), pages)
        form.addRow("", rng)
        where = QComboBox()
        where.addItem(tr("Same spot as the last one I placed"), "same")
        spot_names = {"bottom right": tr("Bottom right corner"),
                      "bottom left": tr("Bottom left corner"),
                      "bottom center": tr("Bottom center"),
                      "top right": tr("Top right corner"), "top left": tr("Top left corner")}
        for spot in v.SIG_SPOTS:
            where.addItem(spot_names.get(spot, spot), spot)
        if not getattr(v, "_last_sig_spot", {}):
            where.setCurrentIndex(1)
        form.addRow(tr("Where"), where)
        btns = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        btns.accepted.connect(dlg.accept)
        btns.rejected.connect(dlg.reject)
        form.addRow(btns)
        if dlg.exec() != QDialog.Accepted:
            return
        n = v.page_count()
        choice = pages.currentIndex()
        if choice == 0:
            sel = list(range(n))
        elif choice == 1:
            sel = list(range(1, n))
        elif choice == 2:
            sel = list(range(n - 1))
        else:
            sel = self._parse_pages(rng.text(), n)
            if not sel:
                QMessageBox.warning(self, tr("Multi-place"), tr("Type pages like 1-3, 5."))
                return
        kind = what.currentData()
        if not self._ensure_sig(kind):
            return
        spot = where.currentData()
        if spot == "same" and kind not in getattr(v, "_last_sig_spot", {}):
            spot = "bottom right"
        placed = v.place_signature_on_pages(kind, sel, spot)
        self.statusBar().showMessage(
            (tr("Placed your initials on {n} page(s).") if kind == "initials" else
             tr("Placed your signature on {n} page(s).")).format(n=placed), 5000)

    @staticmethod
    def _parse_pages(text, n):
        out = []
        for part in text.replace(" ", "").split(","):
            if not part:
                continue
            try:
                if "-" in part:
                    a, b = part.split("-", 1)
                    out += list(range(int(a) - 1, int(b)))
                else:
                    out.append(int(part) - 1)
            except ValueError:
                return []
        return sorted({p for p in out if 0 <= p < n})

    def _ensure_sig(self, kind):
        """Make sure the signing person's saved signature / initials is loaded (asks for their
        PIN) and is what this window's documents place."""
        png = self._sig_cache.get((signatures.current(), kind))
        if png is None:
            png = signatures.get_image(self, kind)
            if png is None:
                return False
        self._cache_sig(kind, png)
        return True

    def apply_placeholders(self):
        v = self.view()
        if v is None:
            return
        found = v.placeholders()
        if not found:
            QMessageBox.information(self, tr("Placeholders"), tr("This document has no signature "
                                                                 "placeholders. Add them with Protect > Add signature placeholder."))
            return
        for kind in sorted({k for _i, _x, k, _r in found}):
            if not self._ensure_sig(kind):
                return
        n = v.apply_placeholders()
        self.statusBar().showMessage(tr("Filled {n} placeholder(s).").format(n=n), 5000)

    def _apply_selected_redactions(self):
        v = self.view()
        if v is None:
            return
        if QMessageBox.question(self, tr("Apply selected redactions"),
                                tr("Permanently remove what's under the selected redaction "
                                   "marks? Other marks stay pending.")) != QMessageBox.Yes:
            return
        n = v.apply_selected_redactions()
        if not n:
            QMessageBox.information(self, tr("Apply selected redactions"),
                                    tr("Select one or more redaction marks first (Select tool)."))

    # ---- objects panel / locking ----------------------------------------------------------
    def _refresh_objects(self):
        if side_panels.showing(self.objects_dock):
            self.objects.refresh(self.view())

    def _objects_select(self, xrefs):
        v = self.view()
        if v is None:
            return
        index = v.current_page()
        objs = {x: (lk, hd) for x, _l, lk, hd in v.page_objects(index)}
        free = [x for x in xrefs if not objs.get(x, (True, True))[0]]
        if len(free) < len(xrefs):
            self.statusBar().showMessage(tr("Locked objects can't be selected: untick Lock first."), 4000)
        if free:
            if self.tool != "select":
                self.set_tool("select")
            v._set_selection(index, free)

    def _objects_flags(self, xrefs, locked, hidden):
        v = self.view()
        if v is not None:
            v.set_object_flags(v.current_page(), xrefs, locked, hidden)

    def _lock_selected(self):
        v = self.view()
        if v is not None:
            n = v.lock_selected()
            self.statusBar().showMessage(tr("Locked {n} markup(s). Unlock them in the Objects "
                                            "panel or with Arrange > Unlock all markups.").format(
                                                n=n), 5000)

    def _unlock_all(self):
        v = self.view()
        if v is not None:
            self.statusBar().showMessage(tr("Unlocked {n} markup(s).").format(n=v.unlock_all()),
                                         4000)

    def _toggle_show_markups(self):
        on = self.a_show_markups.isChecked()
        DocumentView.show_markups = on
        for w in windows():
            w.a_show_markups.setChecked(on)
            for v in w._views_drawn():
                v.refresh_markup_display()
        self.statusBar().showMessage(tr("Markups shown") if on else
                                     tr("Markups hidden (they're still in the document)"), 4000)

    def delete_comments(self):
        v = self.view()
        if v is None:
            return
        dlg = QDialog(self)
        dlg.setWindowTitle(tr("Delete comments"))
        form = QFormLayout(dlg)
        who = QComboBox()
        who.addItem(tr("Everyone's"), None)
        me = annotations.author()
        who.addItem(tr("Only mine ({name})").format(name=me), me)
        for name in v.markup_authors():
            if name != me:
                who.addItem(tr("Only by {name}").format(name=name or tr("(no name)")), name)
        form.addRow(tr("Delete comments and markups"), who)
        where = QComboBox()
        where.addItems([tr("On all pages"), tr("On this page only")])
        form.addRow("", where)
        btns = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        btns.accepted.connect(dlg.accept)
        btns.rejected.connect(dlg.reject)
        form.addRow(btns)
        if dlg.exec() != QDialog.Accepted:
            return
        n = v.delete_markups(who.currentData(),
                             None if where.currentIndex() == 0 else [v.current_page()])
        self.statusBar().showMessage(tr("Deleted {n} comment(s) and markup(s). Undo brings "
                                        "them back.").format(n=n), 5000)

    def flatten_comments(self):
        v = self.view()
        if not v:
            return
        choices = [tr("All pages"), tr("Current page only")]
        pick, ok = QInputDialog.getItem(
            self, tr("Flatten comments"), tr("Make comments and markups part of the page.\n"
                                             "They'll look the same, but no PDF program sees them as markups any more:\n"
                                             "they can't be edited, moved, hidden or deleted as such. Form fields stay fillable.\n\n"
                                             "Not a security lock: programs that edit page content (Acrobat, PDF-XChange)\n"
                                             "can still change the page. To make changes detectable, digitally sign it\n"
                                             "with the lock against changes (certify).\n"
                                             "\n(Undo works until you close the file.)\n\nWhich pages?"), choices, 0, False)
        if not ok:
            return
        pages = None if pick == choices[0] else [v.current_page()]
        if self._flatten_redactions_first(v, pages):
            v.flatten(pages, widgets=False)
            self.statusBar().showMessage(tr("Comments flattened"), 4000)

    # ---- print production ------------------------------------------------------------
    def _page_boxes(self):
        v = self.view()
        if v is None:
            return
        from .print_production_ui import PageBoxesDialog
        PageBoxesDialog(self, v).exec()

    def _fix_hairlines(self):
        v = self.view()
        if v is None:
            return
        from .print_production_ui import HairlinesDialog
        HairlinesDialog(self, v).exec()

    def _print_check(self):
        v = self.view()
        if v is None:
            return
        from .print_production_ui import check_for_printing
        check_for_printing(self, v)

    def _toggle_show_boxes(self):
        on = self.a_show_boxes.isChecked()
        DocumentView.show_boxes = on
        self.settings.setValue("show_boxes", "true" if on else "false")
        for w in windows():
            w.a_show_boxes.setChecked(on)
            for v in w._views_drawn():
                for pw in v.pages:
                    pw.update()

    def _toggle_hl_fields(self):
        on = self.a_hl_fields.isChecked()
        DocumentView.highlight_fields = on
        self.settings.setValue("highlight_fields", "true" if on else "false")
        for w in windows():
            w.a_hl_fields.setChecked(on)
            for v in w._views_drawn():
                for pw in v.pages:
                    pw.update()

    def unlock_doc(self):
        v = self.view()
        if not v:
            return
        if v.owner_authorized():
            QMessageBox.information(self, tr("Unlock"), tr("This document isn't protected."))
            return
        pw, ok = QInputDialog.getText(self, tr("Unlock"), tr("Permissions (owner) password:"),
                                      QLineEdit.Password)
        if ok and pw:
            if v.unlock(pw):
                self.statusBar().showMessage(tr("Unlocked: you can edit this document and change "
                                                "its security now."), 4000)
            else:
                QMessageBox.warning(self, tr("Unlock"), tr("That password doesn't unlock editing."))
            self._update_ui()

    # ---- export ------------------------------------------------------------------------
    def export_as(self, eid):
        v = self.view()
        if not v or not v.require_permission(pymupdf.PDF_PERM_COPY, tr("Exporting")):
            return
        _id, label, flt, ext = next(e for e in EXPORTS if e[0] == eid)
        base = os.path.splitext(v.path)[0]
        path, _ = QFileDialog.getSaveFileName(self, tr("Export"), f"{base}.{ext}", flt)
        if not path:
            return
        pages = None
        if v.page_count() > 1:
            choices = [tr("All pages"), tr("Current page")]
            pick, ok = QInputDialog.getItem(self, tr("Export"), tr("Pages:"), choices, 0, False)
            if not ok:
                return
            pages = None if pick == choices[0] else [v.current_page()]
        units = None
        if eid == "dxf":
            # export.UNITS' keys are what to_dxf takes: shown in the user's language
            names = {"inches": tr("inches"), "millimeters": tr("millimeters"),
                     "PDF points (1:1)": tr("PDF points (1:1)")}
            keys = list(export.UNITS)
            shown = [names.get(k, k) for k in keys]
            unit, ok = QInputDialog.getItem(
                self, tr("AutoCAD export"), tr("Drawing units (1 inch on paper = 1 unit if inches):"),
                shown, 0, False)
            if not ok:
                return
            units = keys[shown.index(unit)]
        data = v.doc.tobytes()
        if eid in ("png", "jpg"):
            base_out = os.path.splitext(path)[0]
            # one picture per page, named plan_p1.png...: the save dialog only checked the name
            # typed, so ask once before replacing any of them
            there = [p for p in (export.image_path(base_out, eid, i) for i in
                                 (range(v.page_count()) if pages is None else pages))
                     if os.path.exists(p)]
            ask = tr("{name} already exists. Replace it?") if len(there) == 1 else \
                tr("{n} of the pictures already exist, such as {name}. Replace them?")
            if there and QMessageBox.question(self, tr("Export"), ask.format(
                    n=len(there), name=os.path.basename(there[0]))) != QMessageBox.Yes:
                return
            job = lambda: export.to_images(data, base_out, eid, 200, pages)
        elif eid == "dxf":
            job = lambda: export.to_dxf(data, path, pages, units)
        else:
            fn = {"word": export.to_word, "excel": export.to_excel,
                  "ppt": export.to_powerpoint, "txt": export.to_text}[eid]
            if eid in ("word", "ppt"):
                # scanned pages are matched to the installed fonts: the list is made here, on
                # this thread (a scan of it under way is advanced by a timer on this thread)
                from . import text_edit
                text_edit._system_fonts()
            job = lambda: fn(data, path, pages)
        dlg = QProgressDialog(tr("Exporting to {format}...").format(
            format=label.replace('&', '').rstrip('.')), None, 0, 0, self)
        dlg.setWindowTitle(tr("Export"))
        dlg.setWindowModality(Qt.WindowModal)
        dlg.setMinimumDuration(300)
        pool = ThreadPoolExecutor(max_workers=1)
        fut = pool.submit(job)
        while not fut.done():
            QApplication.processEvents()
            time.sleep(0.03)
        dlg.close()
        pool.shutdown(wait=False)
        try:
            result = fut.result()
        except Exception as ex:
            QMessageBox.critical(self, tr("Export failed"), str(ex))
            return
        msg = tr("Exported to {path}").format(path=path)
        if eid == "excel" and result == 0:
            msg += "\n\n" + tr("No tables were detected, so each page's text was exported row "
                               "by row.")
        elif eid in ("png", "jpg"):
            msg = tr("Exported {n} image(s) next to {path}").format(n=len(result), path=path)
        elif eid == "dxf":
            msg += "\n\n" + tr("{lines} lines, {curves} curves and {text} text items. Images in "
                               "the PDF aren't included.").format(
                lines=result['lines'], curves=result['curves'], text=result['text'])
        elif eid == "ppt":
            msg += "\n\n" + tr("Each page is a slide: its text in text boxes you can edit, "
                               "over a picture of the rest of the page. Its text is also in the "
                               "speaker notes.")
        if eid in ("word", "ppt") and isinstance(result, dict):
            def _page_list(numbers, most=12):
                return ", ".join(map(str, numbers[:most])) + (", ..." if len(numbers) > most
                                                              else "")
            if result.get("rebuilt"):
                msg += "\n\n" + tr("Scanned pages ({pages}) were written from their recognized "
                                   "text, in the fonts matched to the scan. Check the text "
                                   "against the scan: recognition can misread letters.").format(
                    pages=_page_list(result["rebuilt"]))
            if result.get("unread"):
                msg += "\n\n" + tr("Scanned pages without recognized text ({pages}) are "
                                   "pictures in the document. Run Tools > Recognize text (OCR)... "
                                   "on them first to get their text.").format(
                    pages=_page_list(result["unread"]))
        QMessageBox.information(self, tr("Export"), msg)

    # ---- measurement ---------------------------------------------------------------
    def _scale_dialog(self, pdf_len=None, page_index=None):
        from .measure_ui import ScaleDialog
        v = self.view()
        if not v:
            return
        page_index = v.current_page() if page_index is None else page_index
        page = v.doc[page_index]
        dlg = ScaleDialog(self, page, pdf_len, v.page_count())
        if dlg.exec() and dlg.result_scale:
            f, unit, label, all_pages = dlg.result_scale
            pages = range(v.page_count()) if all_pages else [page_index]
            v.set_page_scale(list(pages), f, unit, label)
            self.statusBar().showMessage(v.page_scale_text(page_index), 5000)
            self._update_ui()

    def set_scale(self):
        self._scale_dialog()

    def _show_page_scale(self, v):
        """The current page's scale in the status bar and on the Measure tab (red 'not set'
        when it has none); both open Set scale when clicked."""
        panel = getattr(self, "scale_panel", None)
        if v is None:
            self.scale_label.show_scale("", True, "")
            if panel is not None:
                panel.show_scale(None, "")
            return
        i = v.current_page()
        text = v.page_scale_text(i)
        scale = v.page_scale(i)
        tip = text + "\n" + tr("Click to set the scale (Measure > Set scale)")
        self.scale_label.show_scale(text, scale[3], tip)
        if panel is not None:
            panel.show_scale(scale, tip)

    def _toggle_scale_bar(self):
        on = self.a_scale_bar.isChecked()
        DocumentView.show_scale_bar = on
        self.settings.setValue("scale_bar", "true" if on else "false")
        for w in windows():
            w.a_scale_bar.setChecked(on)
            for v in w._views_drawn():
                for pw in v.pages:
                    pw.update()
        if on:
            self.statusBar().showMessage(tr("Scale bar on: it shows on the pages that have a "
                                            "scale (on screen only)"), 4000)

    def _ask_outside(self, v):
        """The first time in a document that what was just drawn, pasted or moved (the
        selection) reaches outside its page: say it won't print or show elsewhere, and ask
        how such markups print (the Print window's Markups outside pages starts
        that way); Don't ask again stops the question (the owner, 11 Nov)."""
        import shiboken6
        if not shiboken6.isValid(v) or v.doc.is_closed or v.selection is None or \
                getattr(v, "_beside_asked", False) or \
                self.settings.value("ask_beside", "true") == "false":
            return
        index = v.selection[0]
        if not 0 <= index < v.doc.page_count:
            return
        page = v.doc[index]
        shown = page.cropbox - (page.cropbox.x0, page.cropbox.y0, page.cropbox.x0,
                                page.cropbox.y0)
        found = annotations.load_annots(page, v.selected_xrefs())
        outside = any(not shown.contains(a.rect) for a in found.values())
        del found
        if not outside:
            return
        v._beside_asked = True
        box = QMessageBox(QMessageBox.Question, tr("Markups outside the page"), "", parent=self)
        box.setText(tr("This markup is partly or wholly outside the page."))
        box.setInformativeText(
            tr("KanzonasPDF keeps it and shows it in the gray beside the page, but other PDF "
               "programs don't show it, and it doesn't print unless you choose so.\n\nPrint "
               "markups outside the page? On the same sheet, the page prints smaller to make "
               "room; on an extra sheet after the page, the page prints at its size (a drawing "
               "stays at scale). Nothing in the document changes. You can change this each "
               "time in the Print window (Markups outside pages)."))
        no = box.addButton(tr("Don't print them"), QMessageBox.RejectRole)
        same = box.addButton(tr("Same sheet"), QMessageBox.AcceptRole)
        extra = box.addButton(tr("Extra sheet"), QMessageBox.AcceptRole)
        box.setDefaultButton(no)
        again = QCheckBox(tr("Don't ask again"))
        box.setCheckBox(again)
        if not v.show_outside:
            self.statusBar().showMessage(tr("Markups outside pages are hidden: turn on Review "
                                            "> Show markups outside pages to see them"), 6000)

        def answered(_result):
            got = box.clickedButton()
            self.settings.setValue("print_beside", "same" if got is same else
                                   "extra" if got is extra else "no")
            if again.isChecked():
                self.settings.setValue("ask_beside", "false")
            box.deleteLater()
        box.finished.connect(answered)
        # (in front of the window until answered, without holding up the program: open(),
        # not exec(), so nothing waits on it, the tests and the random battery included)
        box.open()
        self._outside_box = box

    def _toggle_show_page_markups(self):
        on = self.a_show_page_markups.isChecked()
        DocumentView.show_page_markups = on
        for w in windows():
            w.a_show_page_markups.setChecked(on)
            for v in w._views():
                v.set_outside_shown(page=on)

    def _toggle_show_outside(self):
        on = self.a_show_outside.isChecked()
        DocumentView.show_outside = on
        for w in windows():
            w.a_show_outside.setChecked(on)
            for v in w._views():
                v.set_outside_shown(outside=on)

    def link_sheet_callouts(self):
        """Pages > Link sheet callouts...: sheet numbers from the title blocks, then a link on
        every callout, note and index line that names one of the sheets."""
        from .sheets_ui import SheetLinksDialog
        from . import sheets
        v = self.view()
        if not v or not v.require_permission(pymupdf.PDF_PERM_ANNOTATE, tr("Adding links")):
            return
        folder = os.path.dirname(v.path) if v.path and os.path.isdir(os.path.dirname(v.path)) else None
        dlg = SheetLinksDialog(self, v.doc, folder)
        if dlg.exec() != QDialog.Accepted or not dlg.result_plan:
            return
        pl = dlg.result_plan
        made = {}

        def do():
            made["links"], made["marks"] = sheets.apply(v.doc, pl, show_box=dlg.box.isChecked(),
                                                        bookmarks=dlg.marks.isChecked())
        pages = sorted({i for i, _r, _t in pl["links"]})
        v.modify(do, pages or [], permission=pymupdf.PDF_PERM_ANNOTATE)
        if dlg.marks.isChecked():
            v.documentChanged.emit()
        if made.get("marks"):
            msg = tr("{links} link(s) made on {pages} page(s); {marks} bookmark(s) added "
                     "(Ctrl+Z undoes it)").format(links=made.get('links', 0), pages=len(pages),
                                                  marks=made['marks'])
        else:
            msg = tr("{links} link(s) made on {pages} page(s) (Ctrl+Z undoes it)").format(
                links=made.get('links', 0), pages=len(pages))
        self.statusBar().showMessage(msg, 6000)
        self._update_ui()

    def read_sheet_scales(self):
        """Measure > Read scales from title blocks: every page gets the scale its own title
        block (or first scale note) says; pages without one, or marked not to scale, are left
        as they are and listed."""
        from . import measure
        v = self.view()
        if not v:
            return
        scales, none, nts = {}, [], []
        for i in range(v.page_count()):
            note = v.sheet_scale_note(i)
            if note is None:
                none.append(i + 1)
            elif note["ratio"] is None:
                nts.append(i + 1)
            else:
                scales[i] = (measure.scale_from_preset(note["ratio"]), note["unit"], note["label"])
        if scales:
            v.set_page_scales(scales)
        lines = [tr("Scale set on {n} of {total} page(s) from what the sheets say.").format(
                     n=len(scales), total=v.page_count())
                 if scales else tr("No sheet in this document says its scale.")]
        if len(set(scales.values())) > 1:
            lines.append(tr("The sheets use different scales; each page got its own."))
        if nts:
            lines.append(tr("Marked not to scale, left as is: page {pages}").format(
                pages=", ".join(map(str, nts[:20]))))
        if none:
            lines.append(tr("No scale note found, left as is: page {pages}").format(
                pages=", ".join(map(str, none[:20])) + (" ..." if len(none) > 20 else "")))
        lines.append(tr("A sheet printed at reduced size still says its original scale: check "
                        "one dimension, and use Calibrate Tape Measure if it is off."))
        QMessageBox.information(self, tr("Read scales from title blocks"), "\n\n".join(lines))
        if scales:
            self.statusBar().showMessage(v.page_scale_text(v.current_page()), 5000)
            self._update_ui()

    def _calibrate(self, index, pdf_len):
        self._scale_dialog(pdf_len, index)

    def measure_summary(self):
        from .measure_ui import SummaryDialog
        v = self.view()
        if v:
            SummaryDialog(self, v.doc).exec()

    # ---- tool chest ------------------------------------------------------------------
    def _clear_chest(self):
        if annotations.OVERRIDE["tool"] is not None and not getattr(self, "_from_chest", False):
            annotations.OVERRIDE.update(tool=None, props=None)
            self._refresh_props()

    def _use_chest_tool(self, tool, props):
        self._from_chest = True
        annotations.OVERRIDE.update(tool=tool, props=props)
        self.set_tool(tool)
        self._from_chest = False
        self._refresh_props()
        self.statusBar().showMessage(tr("Tool chest: next markups use this style. "
                                        "Pick a tool from the toolbar to go back to defaults."), 5000)

    def _add_to_chest(self):
        v = self.view()
        if v is not None and v.selected_model is not None and v.selected_model["kind"] != "field":
            m = v.selected_model
            tool = tool_for(m)
            props = m["props"]
            name = (props.get("label") or annotations.LABELS.get(tool, tool)).replace("image:", "")
        elif self.tool in annotations.DEFAULTS:
            tool, props = self.tool, annotations.tool_props(self.tool)
            name = annotations.LABELS.get(tool, tool)
        else:
            QMessageBox.information(self, tr("Tool chest"), tr("Select a markup (or pick a markup "
                                                               "tool) first, then click Add."))
            return
        if tool is None:
            return
        self.chest.add(tool, props, name)

    # ---- document tools ------------------------------------------------------------
    def _all_layers(self, on):
        v = self.view()
        if v:
            v.set_all_layers(on)
            self.layers.set_layers(v.layer_configs())

    def _refresh_layers(self):
        v = self.view()
        self.layers.set_layers(v.layer_configs() if v else [])
        from . import markup_layers
        self.layers.set_markup_layers(markup_layers.layers(v.doc) if v else [],
                                      v.markup_layer if v else None)

    def new_markup_layer(self, move_selection=False):
        """Layers panel > New layer (or a markup's right-click > Layer > New layer): a layer
        for markups, which new markups then go on (and the selected ones, from the menu)."""
        v = self.view()
        if v is None or v.read_only:
            return None
        name, ok = QInputDialog.getText(self, tr("New layer"), tr("Name of the new layer:"),
                                        text=tr("Markups"))
        name = name.strip()
        if not ok or not name:
            return None
        x = v.new_markup_layer(name)
        if x:
            v.set_markup_layer(x)
            if move_selection:
                v.move_selection_to_layer(x)
        self._refresh_layers()
        return x

    # ---- Sets (1.12: doc_sets.py, sets_panel.py) -----------------------------------------
    def _show_sets(self):
        side_panels.show(self, self.sets_dock)

    def _new_set(self):
        self._show_sets()
        before = self.sets.docset
        self.sets.new_set_dialog()
        if self.sets.docset is not None and self.sets.docset is not before:
            self._set_first()

    def _open_set_dialog(self):
        self._show_sets()
        before = self.sets.docset
        self.sets.open_set_dialog()
        if self.sets.docset is not None and self.sets.docset is not before:
            self._set_first()

    def open_set(self, path):
        """Open the set at path in the Sets panel, and its first sheet."""
        self._show_sets()
        if self.sets.open_set(path) is not None:
            self._set_first()

    def _set_first(self):
        from . import doc_sets
        ds = self.sets.docset
        first = next((f for f in ds.files if doc_sets.page_count(f)), None) if ds else None
        if first is not None:
            self._set_go(first, 0)

    def _set_go(self, path, page):
        """Show page of the set's file path: its tab if it's open, else opened. A file the
        set opened and left unchanged is closed when the set goes on to another (browsing a
        set of 60 sheets leaves no 60 tabs)."""
        key = os.path.normcase(os.path.abspath(path))
        for v in list(self._views()):
            if getattr(v, "_kz_from_set", False) and not v.dirty and not v.untitled and \
                    os.path.normcase(v.path or "") != key and \
                    not (self.split_dock.isVisible() and self.split_dock.chosen() == id(v)):
                self.close_tab(self.tabs.indexOf(v))
        opened = {id(v) for v in self._all_views()}
        self._note_here()                   # (Back comes back to the sheet before)
        self.open_file(path)
        v = self.view()
        if v is None or os.path.normcase(v.path or "") != key:
            return
        if id(v) not in opened:
            v._kz_from_set = True
        v.goto_page(max(0, min(page, v.doc.page_count - 1)))
        self.sets.show_current(v.path, v.current_page())

    def _set_step(self, by):
        v = self.view()
        ds = self.sets.docset
        if ds is None:
            return
        if v is None or ds.index_of(v.path) is None:
            self._set_first()       # (the document in front isn't in the set: its start)
            return
        from . import doc_sets

        def count(f):
            # (the open document's own page count: pages added or deleted, not saved yet)
            if os.path.normcase(f) == os.path.normcase(v.path):
                return v.doc.page_count
            return doc_sets.page_count(f)
        to = ds.step(v.path, v.current_page(), by, count)
        if to is None:
            self.statusBar().showMessage(tr("The last sheet of the set") if by > 0 else
                                         tr("The first sheet of the set"), 3000)
            return
        self._set_go(*to)

    def _set_shown(self):
        v = self.view()
        if v is not None and not v.untitled:
            self.sets.show_current(v.path, v.current_page())

    def _show_bookmarks(self):
        side_panels.show(self, self.bookmarks_dock)

    def _refresh_bookmarks(self):
        v = self.view()
        self.bookmarks.set_toc(v.get_toc(simple=False) if v else [])

    def header_footer(self):
        from .page_tools import HeaderFooterDialog
        v = self.view()
        if v:
            dlg = HeaderFooterDialog(self, v.page_count())
            if dlg.exec() and dlg.spec:
                v.add_header_footer(dlg.spec)

    def watermark(self):
        from .page_tools import WatermarkDialog
        v = self.view()
        if v:
            dlg = WatermarkDialog(self, v.page_count())
            if dlg.exec() and dlg.spec:
                v.add_watermark(dlg.spec)

    def background(self):
        from .page_tools import BackgroundDialog
        v = self.view()
        if v:
            dlg = BackgroundDialog(self, v.page_count(), v.current_page())
            if dlg.exec() and dlg.spec:
                v.add_background(dlg.spec, dlg.page_list)

    def remove_background(self):
        from .page_tools import PageChoice
        from . import background as B
        v = self.view()
        if not v:
            return
        have = [i for i in range(v.page_count()) if B.has_background(v.doc[i])]
        if not have:
            QMessageBox.information(self, tr("Remove background"), tr("No page in this document has a "
                                                                      "background added with Document > Background."))
            return
        dlg = QDialog(self)
        dlg.setWindowTitle(tr("Remove background"))
        lay = QVBoxLayout(dlg)
        lay.addWidget(QLabel(tr("{n} page(s) have a background added with Document > "
                                "Background. Remove it from:").format(n=len(have))))
        choice = PageChoice(v.page_count(), v.current_page())
        lay.addWidget(choice)
        err = QLabel()
        err.setStyleSheet("color: #c00;")
        lay.addWidget(err)
        btns = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        lay.addWidget(btns)
        btns.rejected.connect(dlg.reject)

        def ok():
            try:
                dlg.pages_ = choice.pages()
            except ValueError as e:
                err.setText(str(e))
                return
            dlg.accept()
        btns.accepted.connect(ok)
        if dlg.exec():
            v.remove_background([i for i in dlg.pages_ if i in have])

    def remove_watermarks(self):
        from .page_tools import PageChoice, has_watermark
        v = self.view()
        if not v:
            return
        have = [i for i in range(v.page_count()) if has_watermark(v.doc[i])]
        if not have:
            QMessageBox.information(
                self, tr("Remove watermarks"), tr("No watermark found that can be removed. KanzonasPDF "
                                                  "finds watermarks added with Document > Watermark and by apps that mark them as "
                                                  "watermarks (Adobe Acrobat, PDF-XChange and others). Text or pictures that are "
                                                  "simply part of the page can be taken out with Erase content or Edit objects."))
            return
        dlg = QDialog(self)
        dlg.setWindowTitle(tr("Remove watermarks"))
        lay = QVBoxLayout(dlg)
        lay.addWidget(QLabel(tr("{n} page(s) have a watermark. Remove it from:").format(
            n=len(have))))
        choice = PageChoice(v.page_count(), v.current_page())
        lay.addWidget(choice)
        err = QLabel()
        err.setStyleSheet("color: #c00;")
        lay.addWidget(err)
        btns = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        lay.addWidget(btns)
        btns.rejected.connect(dlg.reject)

        def ok():
            try:
                dlg.pages_ = choice.pages()
            except ValueError as e:
                err.setText(str(e))
                return
            dlg.accept()
        btns.accepted.connect(ok)
        if dlg.exec():
            v.remove_watermarks([i for i in dlg.pages_ if i in have])

    def compress(self):
        from . import page_tools
        v = self.view()
        if not v:
            return
        # page_tools.COMPRESS's keys are what compress() takes: shown in the user's language
        keys = list(page_tools.COMPRESS)
        preset, ok = QInputDialog.getItem(self, tr("Compress"), tr("Image quality:"), keys,
                                          keys.index(tr("Smaller (100 dpi images)")), False)
        if not ok:
            return
        base = os.path.splitext(v.path)[0]
        path, _ = QFileDialog.getSaveFileName(self, tr("Save smaller copy"), base + "_small.pdf", PDF_FILTER)
        if not path:
            return
        if self._refuse_open_file(self, path):
            return
        QApplication.setOverrideCursor(Qt.WaitCursor)
        try:
            # (a protected document's copy keeps its passwords and permissions)
            data, password, protect = v.copy_protection()
            before, after = page_tools.compress(data, path, preset, password, protect)
            parts = self._size_breakdown(path)
        except Exception as ex:
            QApplication.restoreOverrideCursor()
            QMessageBox.critical(self, tr("Compress failed"), str(ex))
            return
        QApplication.restoreOverrideCursor()
        text = tr("Saved {path}\n\n{before} MB \u2192 {after} MB ({percent}% smaller)").format(
            path=path, before=f"{before / 1e6:.2f}", after=f"{after / 1e6:.2f}",
            percent=f"{100 - after * 100 / max(1, before):.0f}") + parts
        if QMessageBox.question(self, tr("Compress"),
                                text + "\n\n" + tr("Open the smaller copy now?")) == \
                QMessageBox.Yes:
            self.open_file(path)

    @staticmethod
    def _size_breakdown(path):
        """The lines after Compress's sizes: what the copy's bytes are spent on."""
        from . import shrink
        try:
            b = shrink.breakdown(path)
        except Exception:
            return ""   # (a copy this can't read through: the sizes alone are shown)
        mb = lambda n: f"{n / 1e6:.2f}"
        lines = ["", "", tr("What the copy holds:"),
                 tr("Pictures: {mb} MB ({n})").format(mb=mb(b["pictures"]), n=b["count"])]
        for size, w, h, dpi in b["largest"]:
            if size < 0.05 * max(1, b["pictures"]):
                break
            lines.append("    " + (tr("{w} \u00d7 {h} pixels, {dpi} dpi: {mb} MB") if dpi else
                                    tr("{w} \u00d7 {h} pixels: {mb} MB")).format(
                w=w, h=h, dpi=dpi, mb=mb(size)))
        lines += [tr("Fonts: {mb} MB").format(mb=mb(b["fonts"])),
                  tr("Page drawing and text: {mb} MB").format(mb=mb(b["drawing"]))]
        if b["attachments"]:
            lines.append(tr("Attachments: {mb} MB").format(mb=mb(b["attachments"])))
        lines.append(tr("Everything else: {mb} MB").format(mb=mb(b["other"])))
        return "\n".join(lines)

    def search_redact(self):
        v = self.view()
        if not v:
            return
        text, ok = QInputDialog.getText(self, tr("Search & redact"),
                                        tr("Mark every occurrence of this text for redaction:"))
        if ok and text.strip():
            term = text.strip()
            hidden = v.hidden_matches(term)
            n = v.search_redact(term)
            extra = v.redaction_places(hidden)
            msg = (tr("Marked {n} occurrence(s) on the pages.").format(n=n) if n else
                   tr("No matches on the pages."))
            if extra and not n:
                if QMessageBox.question(
                        self, tr("Search & redact"),
                        tr("Not on the pages, but found in {places}.\n\nRemove it from there "
                           "now? (Fields, links, stamps and attachments containing it are "
                           "deleted; in notes, bookmarks and properties it's replaced by "
                           "[redacted]. Undo works until you close the file.)").format(
                            places=", ".join(extra))) == QMessageBox.Yes:
                    v.remove_term(term)
                    self.statusBar().showMessage(tr("Removed. Save to make it permanent."), 6000)
                return
            if extra:
                msg += "\n\n" + tr("Also found in {places}. Those can't be covered with a box. "
                                   "When you apply the redactions, fields, links, stamps and "
                                   "attachments containing it are deleted; in notes, bookmarks "
                                   "and properties it's replaced by [redacted].").format(
                    places=", ".join(extra))
            if n:
                msg += "\n\n" + tr("Review the marks, then use Apply redactions.")
            QMessageBox.information(self, tr("Search & redact"), msg)

    def apply_redactions(self):
        v = self.view()
        if not v:
            return
        n = v.pending_redactions()
        if not n:
            QMessageBox.information(self, tr("Redaction"), tr("Nothing is marked for redaction yet. "
                                                              "Use the Redact tool or Search & redact first."))
            return
        box = QMessageBox(QMessageBox.Warning, tr("Apply redactions"),
                          tr("Permanently remove everything under {n} redaction mark(s)? Text, "
                             "images and drawings there are deleted, not just covered.\n\n"
                             "Undo works until you close the file.").format(n=n), parent=self)
        scrub = QCheckBox(tr("Remove hidden information (metadata, attachments, hidden text, scripts)"))
        scrub.setChecked(True)
        box.setCheckBox(scrub)
        box.setStandardButtons(QMessageBox.Apply | QMessageBox.Cancel)
        if box.exec() == QMessageBox.Apply:
            v.apply_redactions(scrub.isChecked())
            self.statusBar().showMessage(
                tr("Applied {n} redaction(s). Save to make it permanent.").format(n=n), 6000)

    # ---- digital signatures ----------------------------------------------------------
    def _blocked_by_security(self, v, what):
        """Signing or timestamping a password-protected PDF isn't supported (the signing
        library can't read the encryption PyMuPDF writes). Explain instead of failing."""
        pending = v.security is not None and (v.security.get("open_pw") or v.security.get("owner_pw"))
        if v.security_state()["encrypted"] or pending:
            QMessageBox.information(
                self, what, tr("{what} isn't possible on a password-protected PDF yet.\n\n"
                               "Use Protect > Remove security and save, then sign. Note that "
                               "adding a password after signing changes the file and makes the "
                               "signature invalid, so sign the final version.").format(what=what))
            return True
        return False

    def digital_sign(self):
        from . import digisign
        v = self.view()
        if not v or self._blocked_by_security(v, tr("Digital signing")):
            return
        dlg = QDialog(self)
        dlg.setWindowTitle(tr("Digitally sign with a certificate"))
        lay = QVBoxLayout(dlg)
        info = QLabel(tr("A digital signature proves who signed and that the document hasn't "
                         "changed since. Tip: place your visible signature first (Sign tool), "
                         "then sign digitally. The signed copy is saved as a new file."))
        info.setWordWrap(True)
        lay.addWidget(info)
        form = QFormLayout()
        mine = QRadioButton(tr("My personal certificate") if os.path.exists(digisign.my_cert_path())
                            else tr("My personal certificate (created now)"))
        other = QRadioButton(tr("Certificate file from a certificate authority / my company (.pfx, .p12)"))
        win = QRadioButton(tr("Certificate stored in Windows (cards and tokens too)"))
        win_list = QComboBox()
        win_certs = []
        if os.name == "nt":
            try:
                from . import wincerts
                win_certs = wincerts.list_certificates()
            except Exception:
                win_certs = []
        for c in win_certs:
            issuer = tr("yourself") if c["self_signed"] else c["issuer"]
            date = c["expires"].strftime("%Y-%m-%d")
            label = (tr("{name}  (issued by {issuer}, EXPIRED {date})") if c["expired"] else
                     tr("{name}  (issued by {issuer}, expires {date})")).format(
                name=c["name"], issuer=issuer, date=date)
            win_list.addItem(label, c["thumbprint"])
        if not win_certs:
            win_list.addItem(tr("No signing certificates in your Windows Personal store"))
            win.setEnabled(False)
            win_list.setEnabled(False)
        last = paths.stored_str(self.settings, "sign_windows_cert")
        if last and win_list.findData(last) >= 0:
            win_list.setCurrentIndex(win_list.findData(last))
        win_list.currentIndexChanged.connect(lambda _: win.setChecked(True))
        source = paths.stored_str(self.settings, "sign_source")
        if win_certs and (source == "windows"
                          or (not source and not all(c["expired"] for c in win_certs))):
            win.setChecked(True)
        else:
            mine.setChecked(True)
        cert_path = QLineEdit()
        browse = QPushButton(tr("Browse..."))
        browse.clicked.connect(lambda: cert_path.setText(QFileDialog.getOpenFileName(
            dlg, tr("Certificate"), "", tr("Certificates") + " (*.pfx *.p12)")[0]
            or cert_path.text()))
        row = QHBoxLayout()
        row.addWidget(cert_path)
        row.addWidget(browse)
        password = QLineEdit()
        password.setEchoMode(QLineEdit.Password)
        reason = QComboBox()
        reason.setEditable(True)
        reason.addItems([tr("I approve this document"), tr("I am the author of this document"),
                         tr("I have reviewed this document"), tr("I agree to the terms")])
        location = QLineEdit()
        lock = QCheckBox(tr("Lock the document: no further changes allowed (certify)"))
        if os.name == "nt":
            form.addRow(win)
            form.addRow(tr("Windows certificate"), win_list)
        else:                           # (no Windows certificate store here)
            win.hide()
            win_list.hide()
        form.addRow(mine)
        form.addRow(other)
        form.addRow(tr("Certificate file"), row)
        form.addRow(tr("Certificate password"), password)
        form.addRow(tr("Reason"), reason)
        form.addRow(tr("Location"), location)
        form.addRow(lock)
        lay.addLayout(form)
        btns = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        btns.accepted.connect(dlg.accept)
        btns.rejected.connect(dlg.reject)
        lay.addWidget(btns)
        if not dlg.exec():
            return
        try:
            if win.isChecked():
                from . import wincerts
                thumb = win_list.currentData()
                signer = wincerts.WindowsSigner(thumb)
                self.settings.setValue("sign_windows_cert", thumb)
                self.settings.setValue("sign_source", "windows")
            elif mine.isChecked():
                path = digisign.my_cert_path()
                if not os.path.exists(path):
                    name, ok = QInputDialog.getText(self, tr("Create your certificate"),
                                                    tr("Your full name (shown as the signer):"),
                                                    text=annotations.author())
                    if not ok or not name.strip():
                        return
                    email, _ok = QInputDialog.getText(self, tr("Create your certificate"),
                                                      tr("Email (optional):"))
                    if not password.text():
                        QMessageBox.warning(self, tr("Certificate"), tr("Choose a certificate password "
                                                                        "in the signing dialog to protect your certificate."))
                        return
                    digisign.create_certificate(name.strip(), email.strip(), "", password.text())
            else:
                path = cert_path.text()
                if not os.path.isfile(path):
                    QMessageBox.warning(self, tr("Certificate"), tr("Choose a certificate file."))
                    return
            if not win.isChecked():
                signer = digisign.load_signer(path, password.text())
                self.settings.setValue("sign_source", "file")
        except Exception as ex:
            QMessageBox.warning(self, tr("Certificate"),
                                tr("Couldn't use that certificate: {error}").format(error=ex))
            return
        if getattr(v, "sig_results", None) and v.dirty:
            # a signature covers the file's bytes as they are: signing a rewritten file (the
            # changes made since opening) would break the signatures already in it
            QMessageBox.warning(self, tr("Digital signature"), tr(
                "This PDF is already digitally signed. Changes made since it was opened would "
                "break that signature: close it without saving them and open it again to "
                "add another signature."))
            return
        base = os.path.splitext(v.path)[0]
        out, _ = QFileDialog.getSaveFileName(self, tr("Save signed copy as"), base + "_signed.pdf",
                                             PDF_FILTER)
        if not out:
            return
        if self._refuse_open_file(self, out):
            return
        data = v.signing_bytes()
        try:
            digisign.sign(data, out, signer, reason.currentText(), location.text(),
                          lock.isChecked())
        except Exception as ex:
            QMessageBox.critical(self, tr("Signing failed"), str(ex))
            return
        self.open_file(out)

    def signature_details(self):
        v = self.view()
        if not v:
            return
        res = getattr(v, "sig_results", [])
        if not res:
            QMessageBox.information(self, tr("Digital signatures"), tr("This document has no digital "
                                                                       "(certificate) signatures."))
            return
        lines = []
        for r in res:
            lines.append(r["summary"])
            if r.get("reason"):
                lines.append("   " + tr("Reason: {reason}").format(reason=r['reason']))
            if r.get("email"):
                lines.append("   " + tr("Email: {email}").format(email=r['email']))
            if r.get("fingerprint"):
                lines.append("   " + tr("Certificate fingerprint: {fingerprint}...").format(
                    fingerprint=r['fingerprint'][:32]))
        box = QMessageBox(QMessageBox.Information, tr("Digital signatures"), "\n".join(lines), parent=self)
        untrusted = [r for r in res if r.get("fingerprint") and not r.get("trusted")]
        trust_btn = box.addButton(tr("Trust these signers on this computer"), QMessageBox.ActionRole) \
            if untrusted else None
        box.addButton(QMessageBox.Close)
        box.exec()
        if trust_btn is not None and box.clickedButton() is trust_btn:
            from . import digisign
            for r in untrusted:
                digisign.trust(r["fingerprint"])
            v.check_digital_signatures()

    # ---- compare --------------------------------------------------------------------
    def _toggle_spelling(self, on):
        from . import spelling
        spelling.set_enabled(on)
        for w in windows():
            w.a_spell.setChecked(on)

    def _toggle_auto_updates(self, on):
        self.settings.setValue("update_check", "true" if on else "false")
        for w in windows():
            if w.a_auto_updates.isChecked() != on:
                w.a_auto_updates.setChecked(on)

    def replace_text(self):
        from .replace_dialog import ReplaceDialog
        v = self.view()
        if not v:
            return
        sel = (v.selected_text() or "").strip().split("\n")[0]
        ReplaceDialog(self, v, sel).exec()

    def compare_documents(self):
        from . import compare
        from .compare_ui import CompareModeDialog
        v = self.view()
        if not v:
            return
        path, _ = QFileDialog.getOpenFileName(self, tr("Compare with which earlier revision?"),
                                              os.path.dirname(v.path), PDF_FILTER)
        if not path:
            return
        try:
            with open(path, "rb") as f:
                old = f.read()
        except OSError as ex:
            QMessageBox.critical(self, tr("Compare"), str(ex))
            return
        try:
            probe = pymupdf.open(stream=old, filetype="pdf")
        except Exception:
            probe = None                # (not a PDF: the comparison reports it)
        if probe is not None and probe.needs_pass:
            # a protected earlier revision: its password, as when opening it
            prompt = tr("{name} is protected:").format(name=os.path.basename(path))
            while True:
                pw, ok = QInputDialog.getText(self, tr("Password required"), prompt,
                                              QLineEdit.Password)
                if not ok:
                    probe.close()
                    return
                if probe.authenticate(pw):
                    break
                prompt = tr("Wrong password. {name} is protected:").format(
                    name=os.path.basename(path))
            old = probe.tobytes()       # (compared in memory, unlocked)
        if probe is not None:
            probe.close()
        new = v.doc.tobytes()
        old_name, new_name = os.path.basename(path), os.path.basename(v.path)
        try:
            texty = compare.has_text(v.doc) and \
                compare.has_text(pymupdf.open(stream=old, filetype="pdf"))
        except Exception:
            texty = False
        choice = CompareModeDialog(self, old_name, new_name, texty)
        if choice.exec() != QDialog.Accepted:
            return
        mode = choice.mode()
        dlg = QProgressDialog(tr("Comparing pages..."), None, 0, 0, self)
        dlg.setWindowTitle(tr("Compare"))
        dlg.setWindowModality(Qt.WindowModal)
        dlg.setMinimumDuration(300)
        pool = ThreadPoolExecutor(max_workers=1)
        if mode == "text":
            fut = pool.submit(compare.compare_text, old, new, None, old_name, new_name)
        else:
            fut = pool.submit(compare.compare, old, new, 110, None, old_name, new_name)
        while not fut.done():
            QApplication.processEvents()
            time.sleep(0.03)
        dlg.close()
        pool.shutdown(wait=False)
        try:
            data, counts = fut.result()
        except Exception as ex:
            QMessageBox.critical(self, tr("Compare failed"), str(ex))
            return
        import tempfile
        # (a name of our own for the result; the two file names in it stay as they are)
        stem = tr("Compare - {old} vs {new}.pdf").format(old=os.path.splitext(old_name)[0],
                                                         new=os.path.splitext(new_name)[0])
        out = os.path.join(tempfile.mkdtemp(prefix="kzcompare"), stem)
        with open(out, "wb") as f:
            f.write(data)
        self.open_file(out)
        self.markups_dock.show()
        found = tr("Found {changes} change(s) on {pages} of {total} page(s).").format(
            changes=sum(counts), pages=sum(1 for c in counts if c), total=len(counts)) + "\n\n"
        if mode == "text":
            QMessageBox.information(self, tr("Compare"), found + tr(
                                    "Blue = words added in this revision; a red mark shows "
                                    "where words of the earlier one were removed (its comment "
                                    "says which). Pictures added, removed or resized are boxed. "
                                    "Every change is listed in the Markups list and on the "
                                    "summary page at the end. Use Save As to keep the comparison."))
        else:
            QMessageBox.information(self, tr("Compare"), found + tr(
                                    "Red = only in the earlier revision, blue = only in this one. "
                                    "Each change is clouded and listed in the Markups list. "
                                    "Use Save As to keep the comparison."))

    # ---- appearance -------------------------------------------------------------------
    TOOLBAR_ICON_KEYS = {"a_back": "back", "a_forward": "forward",
                         "a_open": "open", "a_save": "save", "a_print": "print", "a_undo": "undo",
                         "a_redo": "redo", "a_zoom_in": "zoom_in", "a_zoom_out": "zoom_out",
                         "a_fit_width": "fit_width", "a_fit_page": "fit_page", "a_ocr": "ocr",
                         "a_rot_l": "rot_l", "a_rot_r": "rot_r", "a_cad_mouse": "cad_mouse",
                         "a_free_pan": "free_pan", "a_mouse_standard": "select",
                         "a_mouse_hand": "hand",
                         "a_grid": "grid", "a_snap_grid": "snap_grid", "a_snap_objects": "snap_objects",
                         "a_snap_page": "snap_page"}

    def _lock_icon(self, locked=None):
        """The Pages panel's lock button: a closed or open lock, in the theme's color."""
        if locked is None:
            locked = self.lock_btn.isChecked()
        self.lock_btn.setIcon(theme.icon_named("lock-outline" if locked
                                               else "lock-open-variant-outline"))

    def _apply_icons(self):
        if getattr(self, "lock_btn", None) is not None:
            self._lock_icon()
        for attr, key in self.TOOLBAR_ICON_KEYS.items():
            getattr(self, attr).setIcon(theme.icon(key))
        for key, a in self.arrange_actions.items():
            a.setIcon(theme.icon(key))
        for attr, name in self.RIBBON_ICONS.items():
            getattr(self, attr).setIcon(theme.icon_named(name))
        for tid, a in self.tool_actions.items():
            a.setIcon(theme.icon(tid))
        for key, a in getattr(self, "cad_actions", {}).items():
            a.setIcon(theme.icon("cad_" + key))
        self.forms_btn.setIcon(theme.icon("forms"))
        for a, name in getattr(self, "_strip_icons", []):
            a.setIcon(theme.icon_named(name))
        reading.apply_icons(self)
        labels = self.a_labels.isChecked()
        style = Qt.ToolButtonTextUnderIcon if labels else Qt.ToolButtonIconOnly
        for tb in (self.main_tb, self.tools_tb, self.arrange_tb):
            tb.setToolButtonStyle(style)
            tb.setIconSize(QSize(20, 20))
        if self.a_ribbon.isChecked() and not labels:
            self.main_tb.setIconSize(QSize(16, 16))      # slim quick bar above the ribbon
        for b in (self.shapes_btn, self.measure_btn, self.forms_btn):
            b.setToolButtonStyle(style)
        self._refresh_tips()
        self.zoom_box.setToolTip(tr("Zoom level: pick one or type a percentage and press Enter"))
        self.page_spin.setToolTip(tr("Current page: type a page number and press Enter"))
        self.search.setToolTip(tr("Find text in this document (Ctrl+F). Enter or F3 = next match, "
                                  "Shift+Enter or Shift+F3 = previous"))
        # (the face's own tip, with its key, comes first: _GroupTip)
        self.shapes_btn.setProperty("kz_group_tip", tr(
            "Shapes: click for the shape shown, or the arrow to pick another (rectangle, "
            "ellipse, circle, cloud, mask, polygon, line, arrow, polyline, arc, curve, pen). "
            "Hold Shift for squares, circles and straight lines"))
        self.measure_btn.setProperty("kz_group_tip", tr(
            "Measure: click for the tool shown, or the arrow for length, dimension, polylength, "
            "area, count, calibrate and scale"))
        if not hasattr(self, "_group_tip"):
            self._group_tip = _GroupTip(self)
            self.shapes_btn.installEventFilter(self._group_tip)
            self.measure_btn.installEventFilter(self._group_tip)
        for b in (self.shapes_btn, self.measure_btn):
            b.setToolTip(_GroupTip.text(b))

    def _refresh_tips(self):
        """Every command's tool tip says what it does and how to reach it from the keyboard:
        its shortcut (the one set in Keyboard shortcuts), or on the CAD tab the letters typed
        on the command line. Ribbon buttons, toolbars and split buttons show their command's
        tip, so this covers them all. Called again when shortcuts or the language change."""
        from .cad_commands import ALIASES
        tips = dict(BUTTON_TIPS)
        tips.update({"a_" + k: v for k, v in ARRANGE_TIPS.items()})
        keyed = [(k, getattr(self, k)) for k in self.TOOLBAR_ICON_KEYS] + \
            [("a_" + k, a) for k, a in self.arrange_actions.items()]
        typed = {}
        for alias, cmd in ALIASES.items():          # the shortest name for each command
            if alias.isalpha() and len(alias) < len(typed.get(cmd, alias + "x")):
                typed[cmd] = alias.upper()
        cad = {id(a): typed.get(k) for k, a in getattr(self, "cad_actions", {}).items()}
        named = {id(a): key for key, a in keyed}
        acts = {}
        for a in list(self.findChildren(QAction)) + [a for _k, a in keyed] + \
                list(self.tool_actions.values()):
            acts[id(a)] = a
        special = {"a_rot_l": "Ctrl+Shift+Minus", "a_rot_r": "Ctrl+Shift+Plus"}
        for i, a in acts.items():
            if a.isSeparator() or a.menu() is not None:
                continue
            key = named.get(i)
            now = a.toolTip()
            if key in tips:
                base = tips[key]
            elif a.property("kz_tip_set") == now:       # (unchanged since the last time)
                base = a.property("kz_tip") or ""
            else:
                # the command's own tip, without a key it ends with (a tool's "Rectangle (R)":
                # after the key is changed, the old one mustn't stay)
                base = now
                for old in {a.shortcut().toString(),
                            a.shortcut().toString(QKeySequence.NativeText),
                            *(getattr(self, "_default_shortcuts", {}).get(n, "")
                              for n in self._names_of(a))}:
                    if old and base.endswith(f" ({old})"):
                        base = base[:-len(old) - 3]
                a.setProperty("kz_tip", base)
            if not base:
                continue
            sc = special.get(key) or a.shortcut().toString(QKeySequence.NativeText)
            if sc:
                extra = sc
            elif cad.get(i):
                extra = tr("type {0} and press Enter").format(cad[i])
            else:
                extra = ""
            plain = a.shortcut().toString()
            if extra and (f"({extra})" in base or (plain and f"({plain})" in base)):
                extra = ""                               # (the tip says it already)
            added = f" ({extra})" if extra else ""
            tip = base + added
            if sys.platform == "darwin":
                # (Command and Option, as the Mac's keyboard says, also in the tip's own text)
                from .macos import mac_keys
                tip = mac_keys(tip)
            if a.toolTip() != tip:
                a.setToolTip(tip)
            a.setProperty("kz_tip_set", a.toolTip())

    def _names_of(self, a):
        """The names Keyboard shortcuts knows the command a by (for its built-in key)."""
        if not hasattr(self, "_shortcut_names"):
            self._shortcut_names = {}
            for n, x in self._shortcut_actions().items():
                self._shortcut_names.setdefault(id(x), []).append(n)
        return self._shortcut_names.get(id(a), [])

    def _toggle_labels(self):
        self.settings.setValue("toolbar_labels", "true" if self.a_labels.isChecked() else "false")
        self._apply_icons()

    def set_theme(self, mode):
        self.settings.setValue("theme", mode)
        app = QApplication.instance()
        theme.apply(app, mode)
        # widgets with style sheets keep their old colors until re-polished. Python's garbage
        # collector is held off while the list is made: run in the middle of it, it can delete
        # a widget no longer used (a closed dialog) that the list already holds, and reading
        # that one crashed; one deleted while the others are polished is skipped.
        import gc
        import shiboken6
        collecting = gc.isenabled()
        gc.disable()
        try:
            widgets = app.allWidgets()
        finally:
            if collecting:
                gc.enable()
        for wdg in widgets:
            if not shiboken6.isValid(wdg):
                continue
            wdg.style().unpolish(wdg)
            wdg.style().polish(wdg)
            wdg.update()
        for w in windows():
            if mode in w.theme_actions:
                w.theme_actions[mode].setChecked(True)
            w._apply_icons()
            w._update_ui()              # ("Scale not set": a red that reads on the theme)

    # ---- remembered page & zoom per file ------------------------------------------------
    def _file_states(self):
        return paths.stored_json(self.settings, "file_states", {})

    def _remember_state(self, v):
        import json
        if v is None or not hasattr(v, "pages") or not v.pages or v.untitled:
            return
        states = self._file_states()
        key = os.path.normcase(v.path)
        states.pop(key, None)                      # moves to the end: the most recent
        states[key] = {"page": v.current_page(), "zoom": round(v.zoom, 4)}
        if v.page_layout != "continuous" or v.cover_page:
            # (View > Page layout, remembered per document like the zoom)
            states[key].update(layout=v.page_layout, cover=v.cover_page)
        if len(states) > 200:                      # keep the 200 most recent
            states = dict(list(states.items())[-200:])
        self.settings.setValue("file_states", json.dumps(states))

    # ---- split view -----------------------------------------------------------------------
    def _build_split(self):
        """Split view (F10): the second view's pane in a splitter with the documents, under
        them or beside them (split_view.py)."""
        from .split_view import SplitPane
        from PySide6.QtWidgets import QSplitter
        self.takeCentralWidget()            # (the tabs; setCentralWidget would delete them)
        self.central_split = QSplitter(Qt.Vertical)
        self.central_split.setChildrenCollapsible(False)
        self.central_split.addWidget(self.tabs)
        # (named as the dock it was before 1.12: the window and the tests show and hide it)
        self.split_dock = SplitPane(self)
        self.central_split.addWidget(self.split_dock)
        self.setCentralWidget(self.central_split)
        self.split_dock.hide()
        self.split_dock.side.blockSignals(True)
        self.split_dock.side.setChecked(self.settings.value("split_side", "false") == "true")
        self.split_dock.side.blockSignals(False)
        self._apply_split_orientation()
        self.split_dock.visibilityChanged.connect(self._split_visible)
        self.split_dock.sourceChanged.connect(self._attach_split)
        self.split_dock.orientationChanged.connect(self._split_orientation_changed)
        self._split_view = None
        self.tabs.currentChanged.connect(lambda _: self.split_dock.isVisible() and
                                         self._split_front_changed())

    def _toggle_split(self):
        self.split_dock.setVisible(self.a_split.isChecked())

    def _split_visible(self, vis):
        self.a_split.setChecked(vis)
        if vis:
            self._attach_split()
            total = sum(self.central_split.sizes()) or 2
            self.central_split.setSizes([total // 2, total - total // 2])
        else:
            self.split_dock.set_view(None)
            self._split_view = None

    def _apply_split_orientation(self):
        self.central_split.setOrientation(
            Qt.Horizontal if self.split_dock.side.isChecked() else Qt.Vertical)

    def _split_orientation_changed(self):
        self.settings.setValue("split_side", "true" if self.split_dock.side.isChecked()
                               else "false")
        self._apply_split_orientation()
        total = sum(self.central_split.sizes()) or 2
        self.central_split.setSizes([total // 2, total - total // 2])

    def _split_documents(self):
        views = [v for v in self._views() if not getattr(v, "view_only_tab", False)]
        names = [self.tabs.tabText(i) for i in range(len(views))]
        return views, names

    def _split_source(self):
        """The view the second view shows: the one in front, or the one chosen."""
        chosen = self.split_dock.chosen()
        if chosen != "front":
            for v in self._views():
                if id(v) == chosen:
                    return v
        return self.view()

    def _split_front_changed(self):
        """Another tab came to the front: the second view follows it when it shows the
        document in front; Sync pairs it with the new one."""
        self._refresh_split_list()
        if self.split_dock.chosen() == "front":
            self._attach_split()
        else:
            self.split_dock._relink()

    def _refresh_split_list(self):
        views, names = self._split_documents()
        chosen = self.split_dock.chosen()
        pinned = next((v for v in views if id(v) == chosen), None)
        self.split_dock.fill_documents(views, names, pinned)

    def _split_source_gone(self, v):
        """View v is closing or moving to another window: a second view showing it shows
        the document in front instead (or closes, with none left)."""
        if self._split_view is None or getattr(self._split_view, "_source", None) is not v:
            if self.split_dock.isVisible():
                QTimer.singleShot(0, self._refresh_split_list)
            return
        self.split_dock.set_view(None)
        self._split_view = None
        self.split_dock.fill_documents([], [], None)        # (back to the one in front)
        QTimer.singleShot(0, self._reattach_split)

    def _reattach_split(self):
        if not self.split_dock.isVisible():
            return
        if self.view() is None:
            self.split_dock.hide()
        else:
            self._attach_split()

    def _attach_split(self):
        """Show a second, independently scrolled view of the chosen document."""
        self._refresh_split_list()
        v = self._split_source()
        if v is None:
            self.split_dock.set_view(None)
            self._split_view = None
            return
        sv = DocumentView.mirror(v)
        self._split_view = sv
        self.split_dock.set_view(sv)
        self.split_dock.setWindowTitle(
            tr("Second view: {name} (scroll independently; edit in the main view)").format(
                name=os.path.basename(v.path)))

    # ---- keyboard shortcuts --------------------------------------------------------------
    @staticmethod
    def action_name(a):
        """An action's name as the user sees it: its menu text without the & and the "..."
        (and without a Chinese menu's access key after the name: "文本框(&X)")."""
        return MainWindow.text_name(a.text())

    @staticmethod
    def text_name(text):
        """A menu text as a name (action_name)."""
        text = re.sub(r"\(&[^&)]\)", "", text.split("\t")[0])
        return text.replace("&&", "\x00").replace("&", "").replace("\x00", "&").strip() \
            .rstrip(".")

    def _shortcut_actions(self):
        """{stable id: QAction} for every action that can have a shortcut. The id is the
        action's English name (also in another language), so shortcuts saved by name and the
        palette's recent commands survive a change of language; action_name(a) is the name
        to show."""
        out = {}
        tools = getattr(self, "tool_actions", {})
        hidden = {id(tools[k]) for k in HIDDEN_TOOLS if k in tools}
        for a in self.findChildren(QAction):
            if a.parent() is not self or id(a) in hidden:   # (panels' own small menus)
                continue
            name = a.property("kz_id") or \
                action_english(a).split("\t")[0].replace("&", "").strip().rstrip(".")
            if name and not a.menu() and name not in out:
                out[name] = a
        return out

    def _apply_saved_shortcuts(self):
        """Give the commands the shortcuts saved in Keyboard shortcuts (the built-in ones
        for the rest). Called again in every window when they're changed or reset."""
        saved = paths.stored_json(self.settings, "shortcuts", {})
        acts = self._shortcut_actions()
        # the built-in shortcuts, so only the ones a user changes are saved (a later release
        # can then improve a default the user never touched)
        if not hasattr(self, "_default_shortcuts"):
            self._default_shortcuts = {n: a.shortcut().toString() for n, a in acts.items()}
        renamed = {"CAD-style mouse (wheel zooms, hold wheel to pan)":     # before 1.5
                   "Mouse: CAD (wheel zooms, hold wheel to pan)",
                   "Dot": "Numbered dot",                                # before 1.15.15
                   "Fit width": "Fit to width", "Fit page": "Fit to page",  # before 1.20.13
                   "Fit content": "Fit to content",
                   "Fit page and markups": "Fit to page and markups",
                   # (saved in Spanish, Italian or Chinese before 1.22 under another text
                   # translated alike: english_name)
                   "Strikeout": "Strike", "Sticky note": "Note", "Attached file": "Attach file",
                   "Canceled": "Cancelled", "Bookmark": "Bookmarks", "Page": "Pages"}
        saved = {renamed.get(n, n): seq for n, seq in saved.items() if isinstance(seq, str)}
        # a key the user put on a command stays theirs: a later release's new default for
        # another command (O for Circle in 1.6.3) would put it on two, and run neither
        taken = {seq for n, seq in saved.items() if seq and n in acts}
        for name, a in acts.items():
            seq = saved.get(name, self._default_shortcuts.get(name, ""))
            if name not in saved and seq in taken:
                seq = ""
            if seq != a.shortcut().toString():
                a.setShortcut(QKeySequence(seq))
        self._second_keys(acts)
        self._refresh_tips()

    def _second_keys(self, acts):
        """Commands that answer a second key, as in most programs: Redo Ctrl+Shift+Z besides
        Ctrl+Y (the owner, 8 Dec 2026), Zoom in Ctrl+= besides Ctrl+Plus (no Shift needed on
        most keyboards), Full screen Ctrl+Shift+L besides F11 (its key before 1.20.13). Qt's
        standard keys can list both, but an action set with one QKeySequence gets only the
        first. Not when the command was given another key in Keyboard shortcuts, nor when
        another command has the second key (then neither would run)."""
        for a, default, alt in ((self.a_redo, QKeySequence(QKeySequence.Redo),
                                 QKeySequence("Ctrl+Shift+Z")),
                                (self.a_zoom_in, QKeySequence(QKeySequence.ZoomIn),
                                 QKeySequence("Ctrl+=")),
                                (self.a_full_screen, QKeySequence("F11"),
                                 QKeySequence("Ctrl+Shift+L"))):
            first = a.shortcut()
            used = any(b is not a and alt in b.shortcuts() for b in acts.values())
            if first == default and first != alt and not used:
                if a.shortcuts() != [first, alt]:
                    a.setShortcuts([first, alt])
            elif len(a.shortcuts()) > 1:
                a.setShortcut(first)

    def edit_shortcuts(self):
        import json
        from PySide6.QtWidgets import QTableWidget, QTableWidgetItem, QKeySequenceEdit, QHeaderView
        acts = self._shortcut_actions()
        dlg = QDialog(self)
        dlg.setWindowTitle(tr("Keyboard shortcuts"))
        dlg.resize(560, 600)
        lay = QVBoxLayout(dlg)
        intro = QLabel(tr("Click a shortcut and press the new key combination. "
                          "Clear it with Backspace. Ctrl+Shift+Plus/Minus always rotate."))
        intro.setWordWrap(True)         # (longer in other languages: don't widen the dialog)
        lay.addWidget(intro)
        filt = QLineEdit()
        filt.setPlaceholderText(tr("Filter"))
        lay.addWidget(filt)
        shown = {n: self.action_name(a) for n, a in acts.items()}     # in the user's language
        names = sorted(acts, key=lambda n: shown[n].lower())
        table = QTableWidget(len(names), 2)
        table.setHorizontalHeaderLabels([tr("Command"), tr("Shortcut")])
        table.verticalHeader().hide()
        table.horizontalHeader().setSectionResizeMode(0, QHeaderView.Stretch)
        editors = {}
        for r, name in enumerate(names):
            item = QTableWidgetItem(shown[name])
            item.setFlags(item.flags() & ~Qt.ItemIsEditable)
            table.setItem(r, 0, item)
            ed = QKeySequenceEdit(acts[name].shortcut())
            table.setCellWidget(r, 1, ed)
            editors[name] = ed
        # (the English name finds a command too)
        filt.textChanged.connect(lambda t: [table.setRowHidden(
            r, t.lower() not in shown[n].lower() and t.lower() not in n.lower())
            for r, n in enumerate(names)])
        lay.addWidget(table)
        row = QHBoxLayout()
        reset = QPushButton(tr("Reset all to defaults"))
        row.addWidget(reset)
        row.addStretch(1)
        btns = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        row.addWidget(btns)
        lay.addLayout(row)
        btns.accepted.connect(dlg.accept)
        btns.rejected.connect(dlg.reject)

        def do_reset():
            self.settings.remove("shortcuts")
            for w in windows():
                w._apply_saved_shortcuts()
                w._apply_icons()
            QMessageBox.information(dlg, tr("Keyboard shortcuts"),
                                    tr("The default shortcuts are back."))
            dlg.reject()
        reset.clicked.connect(do_reset)
        if not dlg.exec():
            return
        seen, clashes = {}, []
        for name, ed in editors.items():
            seq = ed.keySequence().toString()
            if seq:
                if seq in seen:
                    clashes.append(f"{seq}: {shown[seen[seq]]} / {shown[name]}")
                seen[seq] = name
        if clashes:
            # a key on two commands runs neither: change nothing until that's sorted out
            QMessageBox.warning(self, tr("Keyboard shortcuts"),
                                tr("Nothing was changed: these shortcuts are used twice:")
                                + "\n" + "\n".join(clashes))
            return
        defaults = getattr(self, "_default_shortcuts", {})
        saved = {}
        for name, ed in editors.items():
            seq = ed.keySequence().toString()
            if seq != defaults.get(name, ""):
                saved[name] = seq
        self.settings.setValue("shortcuts", json.dumps(saved))
        for w in windows():             # (every open window)
            w._apply_saved_shortcuts()
            w._apply_icons()

    def _toggle_markups(self):
        self._toggle_panel(self.markups_dock)

    def _markups_visible(self, vis):
        if vis:
            self._refresh_markups()

    def _refresh_markups(self):
        if self.markups_dock.isVisible():
            v = self.view()
            # only the pages whose markups changed are read again (all after undo, page
            # changes, or switching documents)
            self.markups.refresh(v.doc if v else None, v.take_markup_changes() if v else None)

    # ---- grid and snapping -------------------------------------------------------------
    def _apply_grid_settings(self, *_, save=True):
        from . import snapping
        DocumentView.grid_on = self.a_grid.isChecked()
        DocumentView.snap_grid = self.a_snap_grid.isChecked()
        DocumentView.snap_objects = self.a_snap_objects.isChecked()
        DocumentView.snap_page = self.a_snap_page.isChecked()
        unit = paths.stored_str(self.settings, "grid_unit", "in", snapping.UNITS)
        value = paths.stored_float(self.settings, "grid_value", 0.5, 0.001, 10000)
        major = paths.stored_int(self.settings, "grid_major", 4, 1, 100)
        DocumentView.grid_spacing = value * snapping.UNITS[unit]
        DocumentView.grid_major = major
        if save:
            for a, key in ((self.a_grid, "grid_on"), (self.a_snap_grid, "snap_grid"),
                           (self.a_snap_objects, "snap_objects"), (self.a_snap_page, "snap_page")):
                self.settings.setValue(key, "true" if a.isChecked() else "false")
        if hasattr(self, "tabs"):
            for w in windows():         # (the other windows' check marks and pages follow)
                for name in ("a_grid", "a_snap_grid", "a_snap_objects", "a_snap_page"):
                    getattr(w, name).setChecked(getattr(self, name).isChecked())
                for v in w._views():
                    for pw in v.pages:
                        pw.update()
                    v._cad_prepare_soon()   # (CAD mode: snap points made ready while idle)

    def grid_settings(self):
        from PySide6.QtWidgets import QDoubleSpinBox
        from . import snapping
        dlg = QDialog(self)
        dlg.setWindowTitle(tr("Grid settings"))
        form = QFormLayout(dlg)
        value = QDoubleSpinBox()
        value.setDecimals(3)
        value.setRange(0.001, 10000)
        unit = QComboBox()
        for k, name in snapping.unit_names().items():
            unit.addItem(name, k)
        unit.setCurrentIndex(max(0, unit.findData(paths.stored_str(self.settings, "grid_unit",
                                                                   "in"))))
        value.setValue(paths.stored_float(self.settings, "grid_value", 0.5, 0.001, 10000))
        row = QWidget()
        rl = QHBoxLayout(row)
        rl.setContentsMargins(0, 0, 0, 0)
        rl.addWidget(value)
        rl.addWidget(unit)
        form.addRow(tr("Grid spacing (on paper)"), row)
        major = QSpinBox()
        major.setRange(1, 100)
        major.setValue(paths.stored_int(self.settings, "grid_major", 4, 1, 100))
        form.addRow(tr("Darker line every"), major)
        show = QCheckBox(tr("Show grid"))
        show.setChecked(self.a_grid.isChecked())
        snap = QCheckBox(tr("Snap to grid"))
        snap.setChecked(self.a_snap_grid.isChecked())
        objs = QCheckBox(tr("Snap to objects"))
        objs.setChecked(self.a_snap_objects.isChecked())
        pagebox = QCheckBox(tr("Snap to page"))
        pagebox.setChecked(self.a_snap_page.isChecked())
        for c in (show, snap, objs, pagebox):
            form.addRow("", c)
        hint = QLabel(tr("Hold Alt while drawing or dragging to place a point without snapping."))
        hint.setWordWrap(True)
        form.addRow(hint)
        btns = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        btns.accepted.connect(dlg.accept)
        btns.rejected.connect(dlg.reject)
        form.addRow(btns)
        if dlg.exec() != QDialog.Accepted:
            return
        self.settings.setValue("grid_value", value.value())
        self.settings.setValue("grid_unit", unit.currentData())
        self.settings.setValue("grid_major", major.value())
        self.a_grid.setChecked(show.isChecked())
        self.a_snap_grid.setChecked(snap.isChecked())
        self.a_snap_objects.setChecked(objs.isChecked())
        self.a_snap_page.setChecked(pagebox.isChecked())
        self._apply_grid_settings()

    def show_attachments(self):
        from PySide6.QtWidgets import QTableWidget, QTableWidgetItem, QHeaderView
        v = self.view()
        if v is None:
            return
        dlg = QDialog(self)
        dlg.setWindowTitle(tr("Attachments"))
        dlg.resize(640, 360)
        lay = QVBoxLayout(dlg)
        table = QTableWidget(0, 3)
        table.setHorizontalHeaderLabels([tr("File"), tr("Size"), tr("Where")])
        table.horizontalHeader().setSectionResizeMode(0, QHeaderView.Stretch)
        table.setSelectionBehavior(QAbstractItemView.SelectRows)
        table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        lay.addWidget(table)
        rows = []

        def fill():
            rows[:] = v.attachments()
            table.setRowCount(len(rows))
            for r, (pg, _key, name, size, _desc) in enumerate(rows):
                table.setItem(r, 0, QTableWidgetItem(name))
                table.setItem(r, 1, QTableWidgetItem(f"{size / 1024:,.0f} KB"))
                table.setItem(r, 2, QTableWidgetItem(tr("Page {page}").format(page=pg + 1)
                                                     if pg is not None else tr("Document")))
            empty.setVisible(not rows)
        empty = QLabel(tr("This PDF has no attached files. Use the Attach file tool to add one."))
        lay.addWidget(empty)

        def current():
            r = table.currentRow()
            return rows[r] if 0 <= r < len(rows) else None
        btns = QHBoxLayout()
        for label, fn in ((tr("Open"), lambda c: v.open_attachment(c[0], c[1], c[2])),
                          (tr("Save as..."), lambda c: v.save_attachment(c[0], c[1], c[2])),
                          (tr("Go to"), lambda c: c[0] is not None and v.reveal(c[0], c[1])),
                          (tr("Delete"), lambda c: (v.delete_attachment(c[0], c[1]), fill()))):
            b = QPushButton(label)
            b.clicked.connect(lambda _=False, f=fn: current() and f(current()))
            btns.addWidget(b)
        btns.addStretch(1)
        close = QPushButton(tr("Close"))
        close.clicked.connect(dlg.accept)
        btns.addWidget(close)
        lay.addLayout(btns)
        table.cellDoubleClicked.connect(lambda r, _c: v.open_attachment(rows[r][0], rows[r][1], rows[r][2]))
        fill()
        dlg.exec()

    def _goto_page_box(self):
        """View > Go to > Go to page... (Ctrl+Alt+G): the page box, ready to type a number in."""
        if self.view() is None:
            return
        box = self.page_spin
        if not box.isVisible():             # (a pulled-out window shows its own bar)
            from PySide6.QtWidgets import QInputDialog
            v = self.view()
            n, ok = QInputDialog.getInt(self, tr("Go to page"), tr("Page:"),
                                        v.current_page() + 1, 1, v.page_count())
            if ok:
                v.goto_page(n - 1, remember=True)
            return
        box.setFocus()
        box.selectAll()

    # ---- a link's place aside: Ctrl+middle-click (the owner, 19 Nov 2026) -------------
    LINK_ASIDE = "link_middle_click"    # settings: "tab" or "split" (else asked)

    def _link_aside(self, v, link):
        """Ctrl+middle-click on a link to a page of this document: its place in a view-only
        tab beside this one, or in the split view, as Preferences > Mouse says (asked the
        first time, with Remember my choice)."""
        choice = self.settings.value(self.LINK_ASIDE, "")
        if choice not in ("tab", "split"):
            choice = self._ask_link_aside()
        if choice == "split":
            self._link_in_split(v, link)
        elif choice == "tab":
            self._link_in_tab(v, link)

    def _ask_link_aside(self):
        box = QMessageBox(self)
        box.setWindowTitle(tr("Open the link"))
        box.setText(tr("Open the link's place in a new tab, or in the split view?"))
        tab = box.addButton(tr("New tab"), QMessageBox.AcceptRole)
        split = box.addButton(tr("Split view"), QMessageBox.AcceptRole)
        box.addButton(QMessageBox.Cancel)
        remember = QCheckBox(tr("Remember my choice (Preferences > Mouse changes it)"))
        box.setCheckBox(remember)
        box.exec()
        clicked = box.clickedButton()
        choice = "tab" if clicked is tab else "split" if clicked is split else None
        if choice and remember.isChecked():
            self.settings.setValue(self.LINK_ASIDE, choice)
        return choice

    def _link_in_tab(self, v, link):
        """A view-only tab of v's document, right of it, showing the link's place."""
        import shiboken6
        source = v._source if getattr(v, "view_only_tab", False) else v
        mv = DocumentView.mirror(source)
        mv.view_only_tab = True
        mv._fitted = True                   # (no first-view fitting: it shows the link's place)
        self._connect_view(mv)
        at = self.tabs.indexOf(v) + 1 if self.tabs.indexOf(v) >= 0 else self.tabs.count()
        self.tabs.insertTab(at, mv, _doc_name(mv, tab=True))
        self.tabs.setCurrentIndex(at)
        self._update_ui()

        def show():
            if shiboken6.isValid(mv) and not mv.doc.is_closed:
                mv.set_zoom(source.zoom)
                mv.follow_link(link)
        QTimer.singleShot(0, show)

    def _link_in_split(self, v, link):
        """The split view, showing v's document at the link's place."""
        import shiboken6
        source = v._source if getattr(v, "view_only_tab", False) else v
        if not self.split_dock.isVisible():
            self.split_dock.show()
        if source is not self.view():
            # (from a view-only tab: the split view shows its original, picked in its list)
            self._refresh_split_list()
            box = self.split_dock.doc_box
            box.setCurrentIndex(max(0, box.findData(id(source))))
        if self._split_view is None or self._split_view._source is not source:
            self._attach_split()
        if self._split_view is not None:
            self._split_view._fitted = True     # (no first-view fitting: the link's place)

        def show():
            sv = self._split_view
            if sv is not None and shiboken6.isValid(sv) and sv._source is source:
                sv.set_zoom(source.zoom)
                sv.follow_link(link)
        QTimer.singleShot(0, show)

    # ---- Back / Forward (the owner, 19 Nov 2026) ------------------------------------
    HISTORY = 100                       # places kept each way

    def _place(self, v, loc=None):
        """A place for Back / Forward: the view, its file (to open it again once its tab is
        closed) and where in it (DocumentView.location)."""
        import weakref
        loc = loc if loc is not None else v.location()
        if loc is None:
            return None
        # (the view weakly: a closed tab's view isn't kept alive by the history, where it
        # would still be listed among the open documents, DocumentView._views)
        return dict(loc, view=weakref.ref(v), path=None if v.untitled else v.path)

    @staticmethod
    def _view_of(place):
        ref = place.get("view") if place else None
        return ref() if ref is not None else None

    @classmethod
    def _same_place(cls, a, b):
        return a is not None and b is not None and \
            cls._view_of(a) is not None and cls._view_of(a) is cls._view_of(b) and \
            a["page"] == b["page"] and abs(a["y"] - b["y"]) < 2

    def _note_jump(self, v, loc):
        """A jump leaves loc in v: Back comes back to it; Forward starts again."""
        place = self._place(v, loc)
        if place is None or (self._back and self._same_place(self._back[-1], place)):
            return
        self._back.append(place)
        del self._back[:-self.HISTORY]
        self._forward.clear()
        self._sync_nav()

    def _note_here(self):
        """A jump to another document is about to leave the one shown."""
        v = self.view()
        if v is not None and getattr(v, "doc", None) is not None:
            self._note_jump(v, v.location())

    def go_back(self):
        self._travel(self._back, self._forward)

    def go_forward(self):
        self._travel(self._forward, self._back)

    def _travel(self, source, dest):
        """Back (source: the places behind) or Forward: show the last place of source that can
        still be shown, and keep where you are now on dest for the way back."""
        v = self.view()
        here = self._place(v) if v is not None and getattr(v, "doc", None) is not None \
            else None
        while source:
            place = source.pop()
            if self._same_place(place, here):
                continue
            if self._show_place(place):
                if here is not None:
                    dest.append(here)
                    del dest[:-self.HISTORY]
                break
        self._sync_nav()

    def _show_place(self, place):
        """Show a remembered place: its tab, in whichever window has it, or its file opened
        again when the tab was closed. False when it can't be shown (closed and never saved,
        or the file is gone)."""
        import shiboken6
        import weakref
        v = self._view_of(place)
        if v is not None and shiboken6.isValid(v) and getattr(v, "doc", None) is not None \
                and not v.doc.is_closed:
            for win in windows():
                i = win.tabs.indexOf(v)
                if i >= 0:
                    win.tabs.setCurrentIndex(i)
                    if win is not self:
                        win.raise_()
                        win.activateWindow()
                    v.restore_location(place)
                    return True
        path = place.get("path")
        if not path or not os.path.exists(path):
            return False
        self.open_file(path)
        v = self.view()
        if v is None or os.path.normcase(v.path or "") != os.path.normcase(path):
            return False
        # (the same document again: later places of the closed tab now mean this one)
        gone = place.get("view")
        for p in self._back + self._forward:
            if p.get("view") is gone or (p.get("path") == path and self._view_of(p) is None):
                p["view"] = weakref.ref(v)
        QTimer.singleShot(0, lambda v=v: shiboken6.isValid(v) and v.restore_location(place))
        return True

    def _sync_nav(self):
        self.a_back.setEnabled(bool(self._back))
        self.a_forward.setEnabled(bool(self._forward))

    def _step_page(self, delta):
        v = self.view()
        if v is not None:
            # (two pages side by side: a spread at a time; First / Last page are jumps Back
            # comes back from, a step to the next page isn't)
            v.goto_page(v.page_after(v.current_page(), delta), remember=abs(delta) > 1)

    def set_mouse_mode(self, m, toggle=False):
        """Standard, Hand or CAD. toggle (F2, the CAD button): CAD again goes back to the
        mode used before it."""
        from . import mouse_modes
        old = mouse_modes.mode(self.settings)
        if toggle and m == "cad" and old == "cad":
            m = self.settings.value("mouse_before_cad")
            if m not in ("standard", "hand"):   # (CAD since before 1.5: its default tool)
                m = "standard" if self.settings.value("start_tool", "hand") == "select" \
                    else "hand"
        if m == "cad" and old != "cad":
            self.settings.setValue("mouse_before_cad", old)
        self.settings.setValue("mouse_mode", m)
        self.apply_mouse_mode()
        for w in windows():                 # (a pulled-out window too; this ends CAD commands)
            w.set_tool(mouse_modes.default_tool(m))
            if m == "cad" and old != "cad":
                w.show_cad_tab()            # (its commands are what CAD mode is for)
        self.statusBar().showMessage(tr("Mouse: {mode}. {what}").format(
            mode=mouse_modes.labels()[m], what=mouse_modes.descriptions()[m]), 5000)

    def apply_mouse_mode(self):
        """After the mode or one of its options changed: every window and document follows."""
        from . import mouse_modes
        mouse_modes.apply(self.settings)
        for w in windows():
            w._sync_mouse_actions()
        from . import cad_select, cad_draw
        for v in self._all_views():
            cad_select.drop(v)      # (a box drawn under the old options goes)
            cad_draw.cancel(v)      # (and a shape started with a click)
            v.apply_canvas()        # open canvas around the pages, or not
            v._tool_cursor()        # a plus in CAD mode

    def show_cad_tab(self):
        """Bring the ribbon's CAD tab to the front (switching to CAD mode), when it's shown."""
        ribbon = getattr(self, "ribbon", None)
        cad_tab = getattr(self, "_cad_tab", None)
        if ribbon is None or cad_tab is None:
            return
        i = ribbon.indexOf(cad_tab)
        if i >= 0 and ribbon.isTabVisible(i):
            ribbon.setCurrentIndex(i)

    def _split_tools(self, *ids):
        """A ribbon button for these tools (ribbon.split_button): the first is its face, the
        arrow lists them all. A tool this version doesn't have is left out."""
        from .ribbon import split_button
        return split_button([self.tool_actions[k] for k in ids if k in self.tool_actions])

    def _sync_mouse_actions(self):
        from . import mouse_modes
        m = mouse_modes.mode(self.settings)
        {"standard": self.a_mouse_standard, "hand": self.a_mouse_hand,
         "cad": self.a_cad_mouse}[m].setChecked(True)
        self.a_free_pan.setChecked(mouse_modes.option(self.settings, m, "free_pan"))
        self.a_page_wheel.setChecked(mouse_modes.option(self.settings, m, "page_wheel"))
        self.a_page_wheel.setEnabled(m != "cad")      # (in CAD mode the wheel zooms)
        ribbon = getattr(self, "ribbon", None)
        cad_tab = getattr(self, "_cad_tab", None)
        if ribbon is not None and cad_tab is not None:
            i = ribbon.indexOf(cad_tab)
            show = m == "cad" and mouse_modes.option(self.settings, "cad", "cad_tab")
            if i >= 0 and ribbon.isTabVisible(i) != show:
                if not show and ribbon.currentIndex() == i:
                    ribbon.setCurrentIndex(0)
                ribbon.setTabVisible(i, show)
        menu = getattr(self, "cad_menu", None)
        if menu is not None:
            menu.menuAction().setVisible(m == "cad")
        if m == "cad" or getattr(self, "cad_line", None) is not None:
            self.show_cad_line()

    def start_cad_command(self, key):
        """A CAD tab command on the current document (cad_commands.py)."""
        v = self.view()
        if v is None:
            return
        for other in self._views():         # one command at a time in a window
            if other._cad_cmd is not None:
                other._cad_cmd.cancel()
        if key == "delete" and (v.obj_sel is not None or v.selection is not None):
            v.delete_everything_selected()
            return
        if key == "delete" and not v.cad_select:
            self.statusBar().showMessage(tr("Delete: select what to delete first."), 4000)
            return
        from . import cad_commands
        line = self.cad_command_line()
        line.last = ("cad", key)            # Enter on an empty command line runs it again
        cmd = cad_commands.COMMANDS[key](v, line)
        if cmd.start():
            v.setFocus()

    def cad_command_line(self):
        """The command line along the bottom of the window (cad_commands.CommandLine): in CAD
        mode always, otherwise while a CAD command runs."""
        if getattr(self, "cad_line", None) is None:
            from . import cad_commands
            tb = self.cad_bar = QToolBar(tr("CAD command line"))
            tb.setObjectName("cad_command_line")
            tb.setMovable(False)
            tb.toggleViewAction().setVisible(False)
            self.cad_line = cad_commands.CommandLine(self)
            tb.addWidget(self.cad_line)
            self.addToolBar(Qt.BottomToolBarArea, tb)
        return self.cad_line

    def show_cad_line(self):
        from . import mouse_modes
        line = self.cad_command_line()
        show = mouse_modes.mode(self.settings) == "cad" or line.command is not None
        if not show:
            line.edit.clear()
            line._hide_list()
        self.cad_bar.setVisible(show)

    def cad_typing(self, obj, e):
        """CAD mode: a key typed over the drawing goes to the command line (letters, digits, a
        space after them; Enter when no command runs), as in AutoCAD, instead of being a one-letter tool
        shortcut. Not when a box to type in has the focus, or with Ctrl or Alt held."""
        from .document_view import DocumentView
        if DocumentView.mouse_mode != "cad" or not DocumentView.type_to_line or \
                not self.isActiveWindow():
            return False                # (option off: click in the line to type a command)
        fw = QApplication.focusWidget()
        if fw is None or obj is not fw or fw.window() is not self:
            return False
        from PySide6.QtWidgets import (QAbstractSpinBox, QComboBox, QLineEdit, QPlainTextEdit,
                                       QTextEdit)
        if isinstance(fw, (QLineEdit, QTextEdit, QPlainTextEdit, QAbstractSpinBox)) or \
                isinstance(fw, QComboBox) and fw.isEditable():
            return False
        if e.modifiers() & (Qt.ControlModifier | Qt.AltModifier | Qt.MetaModifier):
            return False
        v = self.view()
        if v is not None and v.field_focus is not None and \
                e.key() in (Qt.Key_Return, Qt.Key_Enter, Qt.Key_Space):
            return False                    # Space / Enter fill the form field Tab moved to
        if v is not None and any(w._poly for w in v.pages) and \
                e.key() in (Qt.Key_Return, Qt.Key_Enter):
            return False                    # Enter finishes the polygon being drawn
        typed = getattr(self, "cad_line", None) is not None and self.cad_line.edit.text()
        if e.modifiers() & Qt.ShiftModifier and not typed:
            return False                    # Shift+letter tool shortcuts (Shift+M Length...)
        if e.key() in (Qt.Key_Return, Qt.Key_Enter):
            return v is None or v._cad_cmd is None
        text = e.text()
        if text == " " and not (getattr(self, "cad_line", None) and self.cad_line.edit.text()):
            return False                # (a space starts nothing: Space keeps its usual job)
        return bool(text) and text.isprintable()

    def _toggle_mouse_option(self, key, action):
        """View > Free page movement / Scroll one page per wheel step: for the mode in use."""
        from . import mouse_modes
        m = mouse_modes.mode(self.settings)
        mouse_modes.set_option(self.settings, m, key, action.isChecked())
        self.apply_mouse_mode()
        if key == "page_wheel":
            self.statusBar().showMessage(
                tr("Scroll wheel: one page per step when the whole page fits (zoom with Fit to page)")
                if action.isChecked() else tr("Scroll wheel: smooth scrolling"), 4000)

    def preferences(self, section=None):
        """File > Preferences; section "you" opens it at You (Signing as)."""
        from .preferences import PreferencesDialog
        dlg = PreferencesDialog(self)
        if section == "you":
            dlg.sections.setCurrentIndex(dlg.you_index)
        dlg.exec()

    def _toggle_thin_lines(self):
        on = self.a_thin_lines.isChecked()
        DocumentView.thin_lines = on
        self.settings.setValue("thin_lines", "true" if on else "false")
        for w in windows():
            w.a_thin_lines.setChecked(on)
            for v in w._views_drawn():
                v.redraw_pages()
        self.statusBar().showMessage(tr("Thin lines drawn at least a pixel wide") if on else
                                     tr("Lines drawn at their true width"), 3000)

    def _objects_style(self, changed):
        """Properties on the page's own shapes: a color, the Line style, an arrowhead or the
        Arrowhead size."""
        v = self.view()
        if v is None:
            return
        heads = {k: changed[k] for k in ("start", "end", "mid") if k in changed}
        if "head_size" in changed:
            heads["size"] = changed["head_size"]
        v.style_objects(stroke=changed.get("stroke"), fill=changed.get("fill"),
                        dash=changed.get("dash"), heads=heads or None)

    def _toggle_line_weights(self):
        on = self.a_line_weights.isChecked()
        DocumentView.line_weights = on
        self.settings.setValue("line_weights", "true" if on else "false")
        for w in windows():
            w.a_line_weights.setChecked(on)
            for v in w._views_drawn():
                v._dlists.clear()           # (made again, thin or as drawn)
                v.redraw_pages()
        self.statusBar().showMessage(tr("Lines drawn at their line weights") if on else
                                     tr("Every line drawn thin (line weights hidden)"), 3000)

    def _toggle_night(self):
        on = self.a_night.isChecked()
        DocumentView.night_mode = on
        self.settings.setValue("night_mode", "true" if on else "false")
        for w in windows():
            w.a_night.setChecked(on)
            for v in w._views_drawn():
                v.redraw_pages()
        self.statusBar().showMessage(tr("Night mode on: pages drawn white on black (F12 turns it "
                                        "off); printing and export are unchanged") if on else
                                     tr("Night mode off"), 4000)

    # ---- ribbon --------------------------------------------------------------------------
    # short labels for ribbon buttons (the menus keep the full names)
    RIBBON_LABELS = {
        "a_fit_width": tr("Fit to width"), "a_fit_page": tr("Fit to page"), "a_actual": tr("Actual size"),
        "a_cad_mouse": tr("CAD"), "a_mouse_standard": tr("Select"), "a_mouse_hand": tr("Hand"),
        "a_free_pan": tr("Free movement"), "a_grid": tr("Grid"),
        "a_snap_grid": tr("Snap to grid", ctx="ribbon"),
        "a_snap_objects": tr("Snap to objects", ctx="ribbon"), "a_snap_page": tr("Snap to page", ctx="ribbon"),
        "a_grid_settings": tr("Grid settings"),
        "a_set_scale": tr("Set scale"), "a_sheet_scales": tr("Sheet scales"), "a_measure_summary": tr("Summary"), "a_ocr": tr("OCR"),
        "a_rot_l": tr("Rotate left"), "a_rot_r": tr("Rotate right"), "a_lock": tr("Lock"),
        "a_unlock_all": tr("Unlock all"), "a_prev_markup": tr("Previous"), "a_next_markup": tr("Next"),
        "a_group": tr("Group", ctx="verb"), "a_ungroup": tr("Ungroup"), "a_flip_h": tr("Flip left/right"),
        "a_flip_v": tr("Flip up/down"),
        "a_markups": tr("Markups list"), "a_show_markups": tr("Show markups"),
        "a_cards": tr("Comment boxes"), "a_delete_markups": tr("Delete comments"),
        "a_flatten_markups": tr("Flatten comments"), "a_multi_sign": tr("Multi-place"),
        "a_setup_sig": tr("My signature"), "a_setup_init": tr("My initials"),
        "a_apply_placeholders": tr("Apply all"), "a_digisign": tr("Digital sign"),
        "a_timestamp": tr("Timestamp"), "a_sig_details": tr("Signature details"),
        "a_clear_sigs": tr("Clear signatures"), "a_search_redact": tr("Search and redact"),
        "a_apply_sel_redact": tr("Apply selected"), "a_apply_redact": tr("Apply all"),
        "a_security": tr("Security"), "a_remove_security": tr("Remove security"), "a_unlock": tr("Unlock"),
        "a_sanitize": tr("Sanitize"), "a_hl_fields": tr("Highlight fields"),
        "tool_dot": tr("Numbered dot", ctx="ribbon"),
        "a_detect_fields": tr("Detect fields"), "a_field_props": tr("Field properties"),
        "a_tab_order": tr("Tab order"), "a_check_required": tr("Check required"), "a_move_up": tr("Move up"),
        "a_move_down": tr("Move down"), "a_del_page": tr("Delete"), "a_insert_pdf": tr("Insert file"), "a_replace_pages": tr("Replace"), "a_sheet_links": tr("Sheet callouts"), "a_combine": tr("Combine files", ctx="ribbon"), "a_from_images": tr("From images"), "a_new": tr("New PDF"), "a_scan": tr("Scan"),
        "a_insert_blank": tr("Blank page"), "a_extract": tr("Extract"), "a_header": tr("Header and footer"),
        "a_watermark": tr("Watermark"), "a_background": tr("Background"),
        "a_remove_bg": tr("Remove background"), "a_remove_wm": tr("Remove watermarks"), "a_bookmarks": tr("Bookmarks"), "a_attachments": tr("Attachments"),
        "a_compress": tr("Compress"), "a_compare": tr("Compare"), "a_flatten": tr("Flatten"),
        "a_sidebar": tr("Pages panel"), "a_props": tr("Properties"), "a_chest": tr("Tool chest", ctx="ribbon"), "a_night": tr("Night mode"),
        "a_split": tr("Split view"), "a_labels": tr("Toolbar labels"), "a_shortcuts": tr("Shortcuts"),
        "a_manual": tr("User manual"), "a_palette": tr("Command palette"), "a_ribbon": tr("Ribbon", ctx="ribbon"), "a_collapse": tr("Collapse"), "a_group_names": tr("Group names"), "a_menu_bar": tr("Menu bar"),
        "a_zoom_in": tr("Zoom in"), "a_zoom_out": tr("Zoom out"), "a_open": tr("Open"), "a_save": tr("Save"),
        "a_print": tr("Print"), "al_left": tr("Left"), "al_hcenter": tr("Center"), "al_right": tr("Right"),
        "al_top": tr("Top"), "al_vmiddle": tr("Middle"), "al_bottom": tr("Bottom"),
        "dist_h": tr("Horizontally"), "dist_v": tr("Vertically"), "z_front": tr("To front"),
        "z_forward": tr("Forward"), "z_backward": tr("Backward"), "z_back": tr("To back"),
        "tool_redact": tr("Redact"), "tool_placeholder": tr("Placeholder"),
        "tool_erasecontent": tr("Erase content", ctx="ribbon"), "tool_capture": tr("Capture"),
        "tool_crop": tr("Crop"), "a_uncrop": tr("Remove crop"), "a_add_space": tr("Add space"), "a_page_size": tr("Page size", ctx="ribbon"),
        "tool_link": tr("Links", ctx="ribbon"),
        "a_page_boxes": tr("Page boxes"), "a_fix_hairlines": tr("Fix hairlines"),
        "a_print_check": tr("Check for printing"), "a_show_boxes": tr("Show boxes"),
        "a_scale_bar": tr("Scale bar"), "a_show_page_markups": tr("On the page"),
        "a_show_outside": tr("Outside pages"), "a_fit_markups": tr("Fit with markups"),
        "tool_editobjects": tr("Edit objects"), "tool_addtext": tr("Add text"),
        "tool_attach": tr("Attach file", ctx="ribbon"),
        "tool_m_calibrate": tr("Calibrate"),
    }
    RIBBON_ICONS = {
        "a_actual": "numeric-1-box-outline", "a_set_scale": "ruler-square", "a_sheet_scales": "text-box-search-outline", "a_sheet_links": "link-variant-plus",
        "a_measure_summary": "sigma", "a_grid_settings": "cog-outline", "a_lock": "lock-outline", "a_group": "group", "a_ungroup": "ungroup",
        "a_flip_h": "flip-horizontal", "a_flip_v": "flip-vertical",
        "a_unlock_all": "lock-open-variant-outline", "a_prev_markup": "chevron-up",
        "a_next_markup": "chevron-down", "a_markups": "format-list-bulleted",
        "a_show_markups": "eye-outline", "a_cards": "card-text-outline",
        "a_delete_markups": "comment-remove-outline", "a_flatten_markups": "layers-outline",
        "a_multi_sign": "content-copy", "a_setup_sig": "account-edit-outline",
        "a_setup_init": "account-edit", "a_apply_placeholders": "check-all",
        "a_digisign": "certificate-outline", "a_timestamp": "clock-check-outline",
        "a_sig_details": "shield-search", "a_clear_sigs": "shield-remove-outline",
        "a_search_redact": "text-search", "a_apply_sel_redact": "marker-check",
        "a_apply_redact": "check-decagram", "a_security": "shield-lock-outline",
        "a_remove_security": "shield-off-outline", "a_unlock": "lock-open-outline",
        "a_sanitize": "broom", "a_hl_fields": "format-color-highlight",
        "a_detect_fields": "text-box-search-outline", "a_field_props": "form-select",
        "a_tab_order": "order-numeric-ascending", "a_check_required": "asterisk",
        "a_move_up": "arrow-up-bold-outline", "a_move_down": "arrow-down-bold-outline",
        "a_del_page": "file-remove-outline", "a_insert_pdf": "file-plus-outline",
        "a_replace_pages": "file-replace-outline",
        "a_combine": "file-document-multiple-outline",
        "a_insert_blank": "file-outline", "a_uncrop": "crop-free",
        "a_add_space": "arrow-expand-all",
        "a_page_size": "resize",
        "a_page_boxes": "border-outside", "a_fix_hairlines": "format-line-weight",
        "a_print_check": "printer-search", "a_show_boxes": "border-style",
        "a_scale_bar": "map-legend",
        "a_show_page_markups": "file-eye-outline", "a_show_outside": "selection-ellipse-arrow-inside",
        "a_fit_markups": "fit-to-screen-outline",
        "a_from_images": "file-image-outline", "a_new": "file-document-plus-outline",
        "a_scan": "scanner", "a_extract": "file-export-outline",
        "a_header": "page-layout-header-footer", "a_watermark": "watermark", "a_background": "format-color-fill",
        "a_remove_bg": "format-color-marker-cancel", "a_remove_wm": "water-off-outline",
        "a_bookmarks": "bookmark-outline", "a_attachments": "paperclip",
        "a_compress": "zip-box-outline", "a_compare": "compare", "a_flatten": "layers-triple-outline",
        "a_sidebar": "page-layout-sidebar-left", "a_props": "tune-variant",
        "a_chest": "toolbox-outline", "a_split": "view-split-vertical", "a_rulers": "ruler-square", "a_labels": "label-outline",
        "a_shortcuts": "keyboard-outline", "a_manual": "help-circle-outline", "a_palette": "console-line",
        "a_night": "weather-night", "a_to_drawing": "vector-arrange-below",
        "a_signer": "account-switch-outline",
        "a_ribbon": "view-dashboard-outline", "a_collapse": "chevron-double-up", "a_group_names": "label-outline", "a_menu_bar": "menu",
    }

    def _build_ribbon(self):
        from .ribbon import Ribbon, Stack, Icons, split_button, menu_button
        t = self.tool_actions
        A_ = self.arrange_actions
        for attr, label in self.RIBBON_LABELS.items():
            if attr.startswith("tool_"):
                t[attr[5:]].setIconText(label.replace("&&", "&"))
            elif attr in A_:
                A_[attr].setIconText(label)
            else:
                getattr(self, attr).setIconText(label.replace("&&", "&"))
        self.ribbon_align_box = QComboBox()
        for i in range(self.align_ref_box.count()):
            self.ribbon_align_box.addItem(self.align_ref_box.itemText(i), self.align_ref_box.itemData(i))
        self.ribbon_align_box.setCurrentIndex(self.align_ref_box.currentIndex())
        self.ribbon_align_box.setToolTip(self.align_ref_box.toolTip())
        self.ribbon_align_box.activated.connect(
            lambda i: self._set_align_ref(self.ribbon_align_box.itemData(i)))
        from .scale_display import ScalePanel
        self.scale_panel = ScalePanel(self.a_set_scale, self.a_scale_bar)
        r = self.ribbon = Ribbon()
        # Every tab fits a 1366-pixel-wide screen in English, Spanish and Italian, at Windows' own
        # font (tests/test_ribbon_fits.py): commands used less often share a button with an
        # arrow (split_button) or are listed under the group's arrow (its last element), the
        # ones used most stay large. The same layout in every language.
        snap = [self.a_snap_objects, self.a_snap_grid, self.a_snap_page, self.a_grid]
        r.add_tab(tr("Home"), [
            # first, the three ways the mouse works: Select (the arrow), Hand, CAD
            (tr("Mouse"), "large", [self.a_mouse_standard, self.a_mouse_hand, self.a_cad_mouse]),
            (tr("Tools"), "large", [t["edittext"], t["editobjects"],
                                    Stack([t["capture"], t["erasecontent"]])]),
            # (Area highlight, Underline and Strike under Highlight's arrow, Note under
            # Comment's, Callout under Text box's: each face shows the one last used)
            (tr("Mark up text"), "small", [
                split_button([t["highlight"], t["areahighlight"], t["underline"],
                              t["strikeout"]]),
                split_button([t["comment"], t["note"]]),
                split_button([t["textbox"], t["callout"]])]),
            (tr("Insert"), "large", [t["stamp"], t["image"], Stack([t["attach"], t["link"]])]),
            # (the status bar has the zoom too)
            (tr("Zoom"), "small", [self.a_fit_width, self.a_fit_page, self.a_actual,
                                   Icons([self.a_zoom_out, self.a_zoom_in])]),
            # (Initials under Sign's arrow; both on the Protect tab)
            (tr("Sign"), "large", [split_button([t["signature"], t["initials"]], large=True)]),
        ])
        # only markups here (PDF viewers can edit those); the Image tool and Erase content change
        # the page itself and live on the Home tab with Add text and Edit objects
        r.add_tab(tr("Markup"), [
            # (similar tools share a button, its face the one last used (the owner, 10 Dec
            # 2026): Area highlight under Highlight, Note under Comment, Text box under
            # Callout; the Spanish and Italian tabs were full)
            (tr("Text"), "small", [split_button([t["highlight"], t["areahighlight"]]),
                                   t["underline"], t["strikeout"],
                                   split_button([t["comment"], t["note"]])]),
            (tr("Callout & stamps"), "large", [split_button([t["callout"], t["textbox"]],
                                                            large=True),
                                               t["dot"], t["stamp"], t["attach"], t["legend"]]),
            (tr("Shapes"), "small", [t["rect"], t["ellipse"], t["circle"], t["cloud"], t["mask"],
                                     t["polygon"], t["line"], t["arrow"], t["polyline"], t["arc"],
                                     t["curve"], t["ink"]]),
            (tr("Erase"), "large", [t["eraser"]]),
            (tr("Styles"), "small", [self.a_props, self.a_chest]),
        ])
        # (1.17, the owner, 23 Nov 2026) drawing that isn't a markup: written into the page
        # itself, on the layer KanzonasPDF drawing; Edit objects selects and changes it
        r.add_tab(tr("Drawing"), [
            (tr("Draw"), "small", [t[k] for k, _l, _t in DRAW_TOOLS]),
            (tr("Convert"), "large", [self.a_to_drawing]),
            (tr("Edit"), "large", [t["editobjects"]]),
            (tr("Order"), "small", [A_["z_front"], A_["z_forward"], A_["z_backward"],
                                    A_["z_back"]]),
            (tr("Group"), "small", [self.a_group, self.a_ungroup]),
            (tr("Styles"), "small", [self.a_props]),
        ])
        # snapping is offered where it's used: Measure, Arrange (lining markups up) and View;
        # Grid settings (a window) under the group's arrow
        r.add_tab(tr("Measure"), [
            (tr("Measure"), "large", [t["m_length"], t["m_poly"], t["m_area"], t["m_count"]]),
            (tr("More"), "small", [t["m_angle"], t["m_radius"], t["m_dim"], t["m_perimeter"],
                                   t["m_volume"], t["m_cutout"], t["space"],
                                   t["findsimilar"], t["m_calibrate"]]),
            # the page's scale in large type opens Set scale (so no separate button for it),
            # with the Show scale bar switch beside it
            (tr("Page scale"), "large", [self.scale_panel]),
            (tr("Scale & snap"), "small", [self.a_sheet_scales, self.a_measure_summary] + snap,
             [self.a_grid_settings]),
        ])
        r.add_tab(tr("Arrange"), [
            (tr("Align"), "small", [A_["al_left"], A_["al_hcenter"], A_["al_right"], A_["al_top"],
                                    A_["al_vmiddle"], A_["al_bottom"]]),
            (tr("Align to"), "small", [self.ribbon_align_box]),
            (tr("Distribute"), "small", [A_["dist_h"], A_["dist_v"]]),
            (tr("Order"), "small", [A_["z_front"], A_["z_forward"], A_["z_backward"], A_["z_back"]]),
            (tr("Group"), "small", [self.a_group, self.a_ungroup, self.a_flip_h, self.a_flip_v]),
            (tr("Lock"), "small", [self.a_lock, self.a_unlock_all]),     # (small: room for Group)
            (tr("Snap"), "small", snap, [self.a_grid_settings]),
        ])
        r.add_tab(tr("Review"), [
            (tr("Add"), "large", [t["comment"], t["note"]]),
            (tr("Navigate"), "large", [self.a_prev_markup, self.a_next_markup, self.a_markups]),
            (tr("Show"), "small", [self.a_show_markups, self.a_show_page_markups,
                                   self.a_show_outside, self.a_cards]),
            (tr("Manage"), "large", [self.a_delete_markups, self.a_flatten_markups]),
        ])
        r.add_tab(tr("Protect"), [
            (tr("Sign"), "large", [t["signature"], t["initials"], t["date"], self.a_multi_sign,
                                   menu_button(self.a_signer)]),
            (tr("Placeholders"), "small", [t["placeholder"], self.a_apply_placeholders]),
            (tr("Digital signatures"), "small", [self.a_digisign, self.a_timestamp,
                                                 self.a_sig_details, self.a_clear_sigs]),
            (tr("Redact"), "small", [t["redact"], self.a_search_redact, self.a_apply_sel_redact,
                                     self.a_apply_redact]),
            (tr("Security"), "large", [self.a_security, self.a_remove_security, self.a_unlock,
                                       self.a_sanitize]),
        ])
        r.add_tab(tr("Forms"), [
            (tr("Add fields"), "large", [t[k] for k, _l, _t in FORM_TOOLS]),
            (tr("Smart forms"), "small", [self.a_detect_fields, self.a_field_props,
                                          self.a_tab_order, self.a_check_required]),
            (tr("Show"), "large", [self.a_hl_fields]),
        ])
        r.add_tab(tr("Pages"), [
            (tr("Rotate"), "large", [self.a_rot_l, self.a_rot_r]),
            (tr("Crop"), "small", [t["crop"], self.a_uncrop, self.a_add_space,
                                   self.a_page_size]),
            # (Extract and Replace pages share one button; moving pages is mostly done by
            # dragging them in the Pages panel: Move up and down under the arrow)
            (tr("Organize"), "small", [self.a_insert_pdf, self.a_insert_blank, self.a_del_page,
                                       split_button([self.a_extract, self.a_replace_pages])],
             [self.a_move_up, self.a_move_down]),
            (tr("Create"), "small", [self.a_new, self.a_combine, self.a_from_images,
                                     self.a_scan], [self.a_new_set, self.a_open_set]),
            # (what's put on every page shares a button: header and footer, watermark,
            # background)
            (tr("Document"), "small", [
                split_button([self.a_header, self.a_watermark, self.a_background]),
                self.a_bookmarks, self.a_compare, self.a_compress],
             # (and accessibility: the rest of it in Document > Accessibility)
             [self.a_attachments, self.a_sheet_links, self.a_acc_check, self.a_acc_autotag,
              self.a_acc_alt]),
            (tr("Convert"), "large", [self.a_ocr, self.a_flatten]),
        ])
        # print production (1.8): what a sheet needs before a plotter or a print shop
        r.add_tab(tr("Print"), [
            (tr("Print"), "large", [self.a_print]),
            (tr("Prepare"), "large", [self.a_page_boxes, self.a_fix_hairlines,
                                      self.a_print_check]),
            (tr("Show"), "large", [self.a_show_boxes]),
            (tr("Crop"), "large", [t["crop"], self.a_uncrop]),
        ])
        r.add_tab(tr("View"), [
            # (the other panels under the arrow, and on the panel strip)
            (tr("Panels"), "small", [self.a_sidebar, self.a_props, self.a_markups, self.a_chest,
                                     self.a_split],
             [self.a_bookmarks, self.a_layers_panel, self.a_objects_panel, self.a_sets_panel]),
            # (Free pan, a setting seldom changed, under the arrow: Rulers took its place)
            # (Show line weights under the arrow: a fifth button starts a column of its own,
            # and the Spanish and Italian View tabs would no longer fit a 1366-pixel screen)
            (tr("Display"), "small", [self.a_night, self.a_show_markups, self.a_hl_fields,
                                      self.a_rulers], [self.a_free_pan, self.a_line_weights]),
            (tr("Grid & snap"), "small", snap, [self.a_grid_settings]),
            # (Collapse is also a double-click on a tab, or Ctrl+F1)
            (tr("Ribbon"), "small", [self.a_ribbon, self.a_menu_bar],
             [self.a_collapse, self.a_group_names]),
            (tr("Help"), "large", [self.a_palette, self.a_shortcuts, self.a_manual]),
        ])
        # (1.10) full screen, presentation, page layouts, Reading view, read aloud, auto scroll
        r.add_tab(tr("Reading"), reading.ribbon_groups(self))
        c = self.cad_actions
        r.add_tab(tr("CAD"), [
            (tr("Select"), "large", [self.tool_actions["select"],
                                     self.tool_actions["editobjects"]]),
            # AutoCAD's Modify panel (Align, used less, under the arrow)
            (tr("Modify"), "small", [c["move"], c["copy"], c["rotate"], c["scale"], c["mirror"],
                                     c["delete"], c["array"], c["trim"]], [c["align"]]),
            # what's used most next to the CAD commands, so CAD mode needs no other tab for it
            # (the one-letter markup shortcuts type into the command line in CAD mode); similar
            # tools share a button with an arrow for the others, as on AutoCAD's ribbon
            (tr("Markup"), "small", [
                self._split_tools("rect", "cloud", "polygon", "mask"),
                self._split_tools("circle", "arc"),
                self._split_tools("line", "polyline", "curve", "ink"), t["arrow"],
                self._split_tools("textbox", "callout"),
                self._split_tools("stamp", "image", "legend")]),
            # measuring and the snaps it uses (icons, as on AutoCAD's status bar)
            (tr("Measure"), "small", [
                self._split_tools(*["m_length"] + [k for k, *_r in MEASURE_TOOLS
                                                   if k != "m_length"]),
                Icons([self.a_snap_objects, self.a_snap_grid, self.a_snap_page])]),
            # the page's own text and drawing: erase, stacking order, align, change or add words
            (tr("Edit"), "small", [
                t["erasecontent"],
                split_button([A_[k] for k in ("z_front", "z_forward", "z_backward", "z_back")]),
                split_button([A_[k] for k in ("al_left", "al_hcenter", "al_right", "al_top",
                                              "al_vmiddle", "al_bottom", "dist_h", "dist_v")]),
                t["edittext"]]),
        ])
        self._cad_tab = r.widget(r.count() - 1)
        self._sync_mouse_actions()          # the CAD tab: only in CAD mouse mode
        r.collapsedChanged.connect(self._ribbon_collapsed)
        # quick-access icons in the tab row (left), find box and menu button (right), like
        # LibreOffice: no separate toolbar row above the ribbon
        q = self.quick_tb = QToolBar()
        q.setIconSize(QSize(16, 16))
        q.setStyleSheet("QToolBar { border: 0; padding: 0; spacing: 0; }")
        q.addActions([self.a_open, self.a_save, self.a_print])
        q.addSeparator()
        q.addActions([self.a_undo, self.a_redo])
        q.addSeparator()
        q.addActions([self.a_back, self.a_forward])
        r.setCornerWidget(q, Qt.TopLeftCorner)
        self.ribbon_right = QWidget()
        rh = QHBoxLayout(self.ribbon_right)
        rh.setContentsMargins(0, 0, 2, 0)
        rh.setSpacing(2)
        self.menu_btn = QToolButton()
        self.menu_btn.setText("\u2630")
        self.menu_btn.setToolTip(tr("Menus (shown when the menu bar is hidden: View > Show menu bar)"))
        self.menu_btn.setPopupMode(QToolButton.InstantPopup)
        self.menu_btn.setAutoRaise(True)
        menu = QMenu(self.menu_btn)
        for a in self.menuBar().actions():
            menu.addAction(a)
        self.menu_btn.setMenu(menu)
        rh.addWidget(self.menu_btn)
        r.setCornerWidget(self.ribbon_right, Qt.TopRightCorner)
        # keep every menu command's shortcut working when the menu bar is hidden
        def walk(m):
            for a in m.actions():
                if a.menu() is not None:
                    walk(a.menu())
                elif not a.isSeparator() and a not in self.actions():
                    self.addAction(a)
        for top in self.menuBar().actions():
            if top.menu() is not None:
                walk(top.menu())
        self.addToolBarBreak()
        rt = self.ribbon_tb = QToolBar(tr("Ribbon"))
        rt.setObjectName("ribbon")
        rt.setMovable(False)
        rt.toggleViewAction().setVisible(False)
        rt.setContentsMargins(0, 0, 0, 0)
        rt.layout().setContentsMargins(0, 0, 0, 0)
        rt.addWidget(r)
        r.set_group_names(self.a_group_names.isChecked())
        self.addToolBar(rt)
        r.setCurrentIndex(ribbon_tab_to_open(self.settings, r.count()))
        r.currentChanged.connect(lambda i: self.settings.setValue(
            "ribbon_tab_name", RIBBON_TABS[i] if 0 <= i < len(RIBBON_TABS) else ""))
        if self.settings.value("ribbon_collapsed", "false") == "true":
            r.set_collapsed(True)
        self._apply_ui_mode()

    def _apply_ui_mode(self):
        ribbon = self.a_ribbon.isChecked()
        self._place_quick(ribbon)
        self.ribbon_tb.setVisible(ribbon)
        self.tools_tb.setVisible(not ribbon)
        self.arrange_tb.setVisible(not ribbon)
        self.a_collapse.setEnabled(ribbon)
        self.a_group_names.setEnabled(ribbon)
        self.a_menu_bar.setEnabled(ribbon)

    def _toggle_ribbon(self):
        self.settings.setValue("ui_mode", "ribbon" if self.a_ribbon.isChecked() else "classic")
        self._apply_ui_mode()
        self._apply_icons()

    def _step_tab(self, step):
        n = self.tabs.count()
        if n > 1:
            self.tabs.setCurrentIndex((self.tabs.currentIndex() + step) % n)

    def _fill_tab_list(self, menu):
        """The tab list's menu: every open document, the one shown checked."""
        menu.clear()
        cur = self.tabs.currentIndex()
        for i in range(self.tabs.count()):
            a = menu.addAction(self.tabs.tabText(i).replace("&", "&&"))
            a.setToolTip(self.tabs.tabToolTip(i))
            a.setCheckable(True)
            a.setChecked(i == cur)
            a.triggered.connect(lambda _=False, i=i: self.tabs.setCurrentIndex(i))
        menu.setToolTipsVisible(True)

    def _refit_ribbon_corner(self):
        """Lay the ribbon's tab row out again for what its right corner holds now (the Find
        box, its match count and arrows): Qt sizes a corner widget only when the ribbon
        lays itself out, so after the window was maximized, or the count grew, the arrows
        could be cut off until the next resize (issue #150)."""
        import shiboken6
        r = getattr(self, "ribbon", None)
        if r is not None and shiboken6.isValid(r):
            QApplication.sendEvent(r, QEvent(QEvent.LayoutRequest))

    def changeEvent(self, e):
        super().changeEvent(e)
        if e.type() == QEvent.WindowStateChange:
            QTimer.singleShot(0, self._refit_ribbon_corner)     # (maximized, restored)

    def _place_quick(self, ribbon):
        """Ribbon: zoom and page boxes go to the status bar, Find to the tab row, and the
        top toolbar row disappears. Classic: everything back in the top toolbar."""
        tb, sb = self.main_tb, self.statusBar()
        in_tb = self._zoom_group_act is not None
        if ribbon and in_tb:
            for act in (self._zoom_group_act, self._nav_group_act, self._search_act):
                tb.removeAction(act)
            self._zoom_group_act = self._nav_group_act = self._search_act = None
            sb.addPermanentWidget(self.nav_group)
            sb.addPermanentWidget(self.view_group)
            sb.addPermanentWidget(self.zoom_group)
            self.ribbon_right.layout().insertWidget(0, self.find_group)
            self.search.setFixedWidth(170)
            QTimer.singleShot(0, self._refit_ribbon_corner)
        elif not ribbon and not in_tb:
            sb.removeWidget(self.zoom_group)
            sb.removeWidget(self.nav_group)
            sb.removeWidget(self.view_group)
            self.search.setMinimumWidth(0)
            self.search.setMaximumWidth(260)
            self._zoom_group_act = tb.insertWidget(self.a_fit_width, self.zoom_group)
            self._nav_group_act = tb.insertWidget(self._spacer_act, self.nav_group)
            self._search_act = tb.addWidget(self.find_group)
        for w in (self.zoom_group, self.nav_group, self.find_group):
            w.show()
        sb.unsqueeze(self.view_group)
        self.view_group.setVisible(ribbon)
        QTimer.singleShot(0, sb, sb.fit)       # (dropped if the bar is gone by then)
        tb.setVisible(not ribbon)
        self.menuBar().setVisible(not ribbon or self.a_menu_bar.isChecked())
        self.menu_btn.setVisible(ribbon and not self.a_menu_bar.isChecked()
                                 and sys.platform != "darwin")

    def _toggle_menu_bar(self, on):
        self.settings.setValue("menu_bar", "true" if on else "false")
        self._apply_ui_mode()

    def _toggle_group_names(self, on):
        self.settings.setValue("ribbon_group_names", "true" if on else "false")
        self.ribbon.set_group_names(on)

    def _toggle_collapse(self):
        self.ribbon.set_collapsed(self.a_collapse.isChecked())

    def _ribbon_collapsed(self, on):
        self.a_collapse.setChecked(on)
        self.settings.setValue("ribbon_collapsed", "true" if on else "false")

    def _align_ref(self):
        for key, a in self.align_ref_actions.items():
            if a.isChecked():
                return key
        return "first"

    def _set_align_ref(self, key):
        self.align_ref_actions[key].setChecked(True)
        self.settings.setValue("align_ref", key)
        for box in (getattr(self, "align_ref_box", None), getattr(self, "ribbon_align_box", None)):
            if box is not None:
                box.setCurrentIndex(max(0, box.findData(key)))
        self._update_ui()

    def _align(self, how):
        v = self.view()
        if v is not None:
            v.align(how, self._align_ref())

    def _set_author(self):
        name, ok = QInputDialog.getText(self, tr("Author name"),
                                        tr("Name recorded on your markups, stamps and comments:"),
                                        text=annotations.author())
        if ok:
            annotations.set_author(name.strip())
            self._refresh_props()

    def _toggle_sidebar(self):
        self._toggle_panel(self.dock)

    def show_palette(self):
        """Command palette (Ctrl+Shift+P): type to find any command or tool, Enter runs it."""
        from .palette import CommandPalette
        CommandPalette(self).exec()

    def show_manual(self):
        """Help > User manual (F1). Opened with a tool picked (other than Select or Hand), it
        opens at that tool's topic."""
        from .help import manual_dialog
        if getattr(self, "_manual", None) is None:
            self._manual = manual_dialog(self)
        if not self._manual.isVisible():
            a = getattr(self, "tool_actions", {}).get(self.tool)
            if a is not None and self.tool not in ("select", "hand"):
                from . import i18n
                from .manual import manual_language
                name = self.action_name(a)
                if manual_language() != i18n.language():   # (no manual of its own: the English one)
                    name = self.text_name(action_english(a))
                show_tool_topic(self._manual, self.tool, name)
        self._manual.show()
        self._manual.raise_()
        self._manual.activateWindow()

    FEEDBACK_URL = "https://github.com/keithlyding/KanzonasPDF/issues/new/choose"

    def open_feedback(self):
        """Help > Report a problem or suggest an idea: GitHub's form, in the browser."""
        from PySide6.QtCore import QUrl
        from PySide6.QtGui import QDesktopServices
        QDesktopServices.openUrl(QUrl(self.FEEDBACK_URL))
        self.statusBar().showMessage(tr("Opened the feedback page in your browser. Please don't "
                                        "attach confidential PDFs."), 6000)

    def about(self):
        from . import branding, paths
        dlg = QDialog(self)
        dlg.setWindowTitle(tr("About {app}").format(app=APP_NAME))
        lay = QVBoxLayout(dlg)
        logo = QLabel()
        logo.setPixmap(branding.logo_pixmap(110))
        logo.setStyleSheet("background: #f7f9fa; border-radius: 6px; padding: 6px;")
        lay.addWidget(logo)
        version = tr("{title} (portable)").format(title=__version__) if paths.is_portable() \
            else __version__
        text = QLabel(tr(
            "Version {version}. A free, fast PDF reader and editor.<br><br>"
            "Built on PyMuPDF {pymupdf} (MuPDF) and Qt (PySide6).<br>"
            "Free software under the GNU Affero General Public License 3.0.<br>"
            "Source code and downloads: <a href='https://github.com/keithlyding/KanzonasPDF'>"
            "github.com/keithlyding/KanzonasPDF</a><br><br>"
            "If KanzonasPDF saves you time, a star on its GitHub page helps other people find "
            "it.").format(version=version, pymupdf=pymupdf.VersionBind))
        text.setOpenExternalLinks(True)
        text.setWordWrap(True)
        lay.addWidget(text)
        btns = QDialogButtonBox(QDialogButtonBox.Ok)
        btns.accepted.connect(dlg.accept)
        lay.addWidget(btns)
        dlg.exec()

    def _edit_markup(self, index, xref):
        v = self.view()
        if v:
            v.reveal(index, xref)
            v.edit_annot_text(index, xref)

    def _delete_markup(self, index, xref):
        v = self.view()
        if v and v.is_reply(index, xref):
            v.delete_reply(index, xref)         # (a reply alone, not its markup)
            return
        if v:
            if v.markup_locked(index, xref):
                QMessageBox.information(self, tr("Delete"), v.locked_note())
                return
            v.select_xref(index, xref)
            v.delete_selected()

    # ---- review: replies, status, comments exchanged, summary (review.py) ----------------
    def reply_to_selected(self):
        v = self.view()
        if v is None:
            return
        if v.selection is None:
            self.statusBar().showMessage(tr("Select a markup to reply to it."), 5000)
            return
        v.reply_to(*v.selection)

    def _set_review_status(self, key):
        v = self.view()
        if v is None:
            return
        if v.selection is None:
            self.statusBar().showMessage(tr("Select the markups to set their status."), 5000)
            self._status_menu_shown()
            return
        index, xref = v.selection
        if key == "Marked":
            st = v.selected_status()
            key = "Unmarked" if st and st[1] else "Marked"
        v.set_review_status(index, v.selected_xrefs(), key)

    def _status_menu_shown(self):
        v = self.view()
        st = v.selected_status() if v is not None else None
        state, marked = st if st else ("", False)
        for key, a in self.status_actions.items():
            a.setChecked(bool(st) and (marked if key == "Marked" else
                                       (state == key or (key == "None" and not state))))

    def export_comments(self):
        self._export_comments(None)

    def _export_comments(self, only):
        v = self.view()
        if v is not None:
            from . import review_ui
            review_ui.export_comments(self, v, only)

    def import_comments(self):
        v = self.view()
        if v is not None:
            from . import review_ui
            review_ui.import_comments(self, v)

    def summarize_comments(self):
        v = self.view()
        if v is not None:
            from . import review_ui
            review_ui.summarize_comments(self, v)

    # ---- updates ---------------------------------------------------------------
    def _updater(self):
        if getattr(self, "_upd", None) is None:
            from .updates import UpdateChecker
            self._upd = UpdateChecker(self.settings, self)
            self._upd.found.connect(self._update_found)
            self._upd.result.connect(
                lambda t: QMessageBox.information(self, tr("Check for updates"), t))
            self._upd.checked.connect(self._update_checked)
            self._upd.failed.connect(self._update_failed)
            self._upd.found.connect(lambda *_a: self._update_failed(None))
        return self._upd

    def start_update_check(self):
        """Called a few seconds after start-up. The automatic check follows the Kanzonas apps'
        shared rule (update_schedule): the first start of the day checks, and while KanzonasPDF
        is open it checks at 8 AM; never at another time, and never again by itself after a
        check that failed (the notice's Try again does). First, after Update now ran a setup,
        says if the update didn't take."""
        self._update_outcome()
        if self._updater().start_check_due():
            self._upd.check(manual=False)
        if getattr(self, "_update_timer", None) is None:
            self._update_timer = QTimer(self)
            self._update_timer.setSingleShot(True)
            self._update_timer.timeout.connect(self._update_timer_fired)
        self._aim_update_timer()

    def _aim_update_timer(self, now=None):
        """The timer aimed at the next 8 AM, but looking at the clock at least once an hour (a
        timer may not count time asleep; a time zone or daylight saving change moves 8 AM)."""
        from . import update_schedule
        now = time.time() if now is None else now
        self._update_target = update_schedule.next_eight(now)
        self._update_timer.start(update_schedule.wait_ms(now, self._update_target))

    def _update_timer_fired(self):
        from . import update_schedule
        now = time.time()
        if update_schedule.eight_due(now, getattr(self, "_update_target", None)) and \
                self._updater().enabled():
            self._upd.check(manual=False)
        self._aim_update_timer(now)

    def _update_checked(self, text):
        """An automatic check found nothing newer: said in the status bar for a few seconds."""
        self._update_failed(None)
        self.statusBar().showMessage(tr("Checked for updates: {result}").format(result=text),
                                     8000)

    def _update_failed(self, text):
        """An automatic check couldn't reach GitHub: a notice at the bottom of the window that
        stays (nothing to close before going on) until it's closed or a check succeeds, with
        Try again. text None takes it away."""
        old = getattr(self, "_update_problem", None)
        if old is not None:
            self.statusBar().removeWidget(old)
            old.deleteLater()
            self._update_problem = None
        if text is None:
            return
        bar = QWidget()
        h = QHBoxLayout(bar)
        h.setContentsMargins(0, 0, 0, 0)
        h.addWidget(QLabel(text))
        again = QPushButton(tr("Try again"))
        again.setToolTip(tr("Ask GitHub again now"))
        close = QPushButton(tr("Close"))
        again.clicked.connect(lambda: (self._update_failed(None),
                                       self.statusBar().showMessage(
                                           tr("Checking for updates..."), 4000),
                                       self._updater().check(manual=False)))
        close.clicked.connect(lambda: self._update_failed(None))
        h.addWidget(again)
        h.addWidget(close)
        self._update_problem = bar
        self.statusBar().clearMessage()      # a status message would keep the notice hidden
        self.statusBar().addWidget(bar)
        bar.show()

    def check_updates(self):
        self._update_failed(None)
        self.statusBar().showMessage(tr("Checking for updates..."), 4000)
        self._updater().check(manual=True)

    def _update_found(self, version, url):
        from PySide6.QtGui import QDesktopServices
        from PySide6.QtCore import QUrl
        if self._upd.manual:
            # asked for: answer in a box, like the "up to date" answer
            self._update_box(version, url)
            return
        old = getattr(self, "_update_bar", None)
        if old is not None:
            self.statusBar().removeWidget(old)
            old.deleteLater()
        bar = QWidget()
        h = QHBoxLayout(bar)
        h.setContentsMargins(0, 0, 0, 0)
        h.addWidget(QLabel(tr("<b>KanzonasPDF {version} is available</b> (you have "
                              "{current}).").format(version=version, current=__version__)))
        news = QPushButton(tr("What's new"))
        news.setToolTip(tr("What changed since your version"))
        get = QPushButton(tr("Download"))
        get.setToolTip(tr("Open the release page to download the installer or portable zip")
                       if sys.platform == "win32" else
                       tr("Open the release page to download the new version"))
        upd = QPushButton(tr("Update now")) if self._self_update_url() else None
        if upd is not None:
            upd.setToolTip(self._update_now_text())
        skip = QPushButton(tr("Skip this version"))
        close = QPushButton(tr("Later"))

        def done():
            self.statusBar().removeWidget(bar)
            bar.deleteLater()
            self._update_bar = None
        get.clicked.connect(lambda: (QDesktopServices.openUrl(QUrl(url)), done()))
        skip.clicked.connect(lambda: (self.settings.setValue("update_skip", version), done()))
        close.clicked.connect(done)
        if upd is not None:
            upd.clicked.connect(lambda: (done(), self.update_now()))
        news.clicked.connect(lambda: self._update_box(version, url, done))
        for b in (news, upd, get, skip, close):
            if b is not None:
                h.addWidget(b)
        self._update_bar = bar
        self.statusBar().clearMessage()      # a status message would keep the notice hidden
        self.statusBar().addWidget(bar)
        bar.show()

    def _update_box(self, version, url, done=None):
        """The update box: the short notes of every version newer than this one (what changed
        since your version), then Update now / Download / Later. done: closes the notice in
        the status bar when the user updates or downloads."""
        from PySide6.QtGui import QDesktopServices
        from PySide6.QtCore import QUrl
        from PySide6.QtWidgets import QDialog, QDialogButtonBox, QTextBrowser
        from . import i18n, updates
        dlg = QDialog(self)
        dlg.setWindowTitle(tr("Check for updates"))
        lay = QVBoxLayout(dlg)
        lay.addWidget(QLabel(tr("KanzonasPDF {version} is available (you have {current}).").format(
            version=version, current=__version__)))
        lay.addWidget(QLabel("<b>" + tr("What's new since your version") + "</b>"))
        notes = QTextBrowser()
        notes.setOpenExternalLinks(True)
        parts = []
        for v, text, page in updates.notes_since(self._upd.releases, lang=i18n.language()):
            parts.append("### " + tr("Version {version}").format(version=v))
            parts.append(text or "[" + tr("What's new in {version}").format(version=v)
                         + "](" + page + ")")
        notes.setMarkdown("\n\n".join(parts))
        lay.addWidget(notes)
        how = tr("Download opens the release page in your browser.")
        if sys.platform == "darwin":
            # (an unsigned Mac app doesn't replace itself: the new disk image is installed
            # like the first one; there is none for Intel Macs)
            from . import macos
            if macos.intel():
                how += " " + tr("The Mac version is for Macs with Apple silicon (M1 or "
                                "newer) only: there's no version for Intel Macs yet.")
            else:
                how += " " + tr("Download {file} there, open it and drag KanzonasPDF to "
                                "Applications, replacing the old one. Your settings are "
                                "kept.").format(file=macos.DMG)
        info = QLabel((self._update_now_text() + "\n\n" if self._self_update_url() else "")
                      + how)
        info.setWordWrap(True)
        lay.addWidget(info)
        box = QDialogButtonBox()
        upd = (box.addButton(tr("Update now"), QDialogButtonBox.AcceptRole)
               if self._self_update_url() else None)
        get = box.addButton(tr("Download"), QDialogButtonBox.AcceptRole)
        box.addButton(tr("Later"), QDialogButtonBox.RejectRole)
        chosen = []
        box.clicked.connect(lambda b: (chosen.append(b), dlg.accept()))
        lay.addWidget(box)
        dlg.resize(600, 520)
        dlg.exec()
        if chosen and chosen[0] in (upd, get) and done is not None:
            done()
        if upd is not None and chosen and chosen[0] is upd:
            self.update_now()
        elif chosen and chosen[0] is get:
            QDesktopServices.openUrl(QUrl(url))

    def _self_update_url(self):
        """Download address of what updates this copy in place: the new portable zip, or for
        an installed copy the new setup. None when it can't update itself."""
        from . import updates
        upd = getattr(self, "_upd", None)
        if upd is None:
            return None
        if updates.can_self_update():
            return updates.asset_url(upd.release)
        if updates.can_install_update():
            return updates.asset_url(upd.release, updates.setup_name(self._new_version()))
        if updates.can_update_deb():
            return updates.asset_url(upd.release, updates.deb_name(self._new_version()))
        if updates.can_update_appimage():
            return updates.asset_url(upd.release, updates.APPIMAGE)
        return None

    def _new_version(self):
        """The version of the release found ('1.6' for the tag v1.6)."""
        return str((self._upd.release or {}).get("tag_name", "")).strip().lstrip("vV")

    def _update_now_text(self):
        from . import updates
        if updates.can_self_update():
            return tr("Update now downloads it, closes KanzonasPDF, replaces the program files "
                      "in this folder (your data folder is kept) and starts it again.")
        if updates.can_update_deb():
            return tr("Update now downloads the new .deb package, checks it, closes "
                      "KanzonasPDF (after asking to save your work) and installs it: your "
                      "computer asks for your password to install it. KanzonasPDF starts "
                      "again when it's done. Your settings are kept.")
        if updates.can_update_appimage():
            return tr("Update now downloads the new AppImage, checks it, closes KanzonasPDF "
                      "(after asking to save your work), puts it in place of {name} and starts "
                      "it again. Your settings are kept.").format(
                          name=os.path.basename(updates.running_appimage()))
        return tr("Update now downloads the new setup, checks it, closes KanzonasPDF (after "
                  "asking to save your work) and installs the new version over this one; "
                  "KanzonasPDF starts again when it's done. Your settings are kept.")

    def update_now(self):
        """Update now: in place, the portable way or with the new setup."""
        from . import updates
        if updates.downloading():
            QMessageBox.information(self, tr("Update"),
                                    tr("The new version is already downloading."))
            return
        if updates.can_self_update():
            self.update_portable()
        elif updates.can_install_update():
            self.update_installed()
        elif updates.can_update_deb():
            self.update_deb()
        elif updates.can_update_appimage():
            self.update_appimage()

    def _update_outcome(self):
        """After Update now: when the version running is still the old one, the quiet setup
        stopped (something kept its files in use, or it was refused): say so once, with its log,
        and offer to run that setup with its windows, which say what's in the way."""
        from . import __version__, updates
        out = updates.update_outcome(self.settings)
        if out is None or out["ok"]:
            return
        if out["setup"].endswith(".deb"):          # (the .deb package's Update now)
            self._deb_update_outcome(out)
            return
        box = QMessageBox(self)
        box.setIcon(QMessageBox.Warning)
        box.setWindowTitle(tr("Update"))
        text = tr("The update to KanzonasPDF {new} didn't finish: this is still {old}. Windows "
                  "may have kept one of its files in use.").format(new=out["version"],
                                                               old=__version__)
        if out["log"] and os.path.exists(out["log"]):
            text += "\n\n" + tr("The setup's log: {path}").format(path=out["log"])
        box.setText(text)
        run = None
        if out["setup"] and os.path.exists(out["setup"]):
            box.setInformativeText(tr("Run the setup now to finish it: it shows what's in the "
                                      "way and can close it."))
            run = box.addButton(tr("Run the setup"), QMessageBox.AcceptRole)
        else:
            box.setInformativeText(tr("Download the setup from the release page and run it."))
        box.addButton(QMessageBox.Close)
        box.exec()
        if run is not None and box.clickedButton() is run:
            import subprocess
            subprocess.Popen([out["setup"]], close_fds=True)

    def _deb_update_outcome(self, out):
        """The .deb's Update now didn't install the new version (the password wasn't given,
        or apt-get failed: what it said is in the log): say so, and how to install it."""
        from . import __version__
        box = QMessageBox(self)
        box.setIcon(QMessageBox.Warning)
        box.setWindowTitle(tr("Update"))
        text = tr("The update to KanzonasPDF {new} didn't finish: this is still {old}. The "
                  "password may not have been given, or another program was installing "
                  "software at the time.").format(new=out["version"], old=__version__)
        if out["log"] and os.path.exists(out["log"]):
            text += "\n\n" + tr("What apt-get said: {path}").format(path=out["log"])
        box.setText(text)
        if out["setup"] and os.path.exists(out["setup"]):
            box.setInformativeText(tr("To install it yourself, run this in a terminal:")
                                   + "\nsudo apt install " + out["setup"])
        else:
            box.setInformativeText(tr("Download the .deb package from the release page and "
                                      "install it."))
        box.setTextInteractionFlags(Qt.TextSelectableByMouse)
        box.addButton(QMessageBox.Close)
        box.exec()

    def _close_all_for_update(self):
        """Close every window before an update (asking about unsaved changes in all of them,
        also when Update now was clicked in a pulled-out window). False: the user kept a
        document open."""
        main = next((w for w in windows() if w.primary), self)
        return main.close() and not any(w.isVisible() for w in windows())

    def update_installed(self):
        """Installed copy: download the new setup, close (saving first) and run it quietly
        over this installation; it starts KanzonasPDF again."""
        from PySide6.QtWidgets import QProgressDialog
        from . import paths, updates
        url = self._self_update_url()
        if not url:
            return
        version = self._new_version()
        dl = updates.InstallerUpdater(url, version, self, expected_sha256=updates.asset_digest(
            self._upd.release, updates.setup_name(version)))
        prog = QProgressDialog(tr("Downloading the new KanzonasPDF..."), tr("Cancel"), 0, 0, self)
        prog.setWindowTitle(tr("Update"))
        prog.setMinimumDuration(0)
        prog.canceled.connect(dl.cancel)

        def progress(got, total):
            if total > 0:
                prog.setMaximum(total)
                prog.setValue(got)

        def failed(msg):
            prog.close()
            QMessageBox.warning(self, tr("Update"), msg + "\n\n" + tr(
                "You can still download the setup from the release page and run it."))

        def ready(setup):
            import shutil
            import subprocess
            prog.close()
            if not self._close_all_for_update():    # a document kept open: not now
                shutil.rmtree(os.path.dirname(setup), ignore_errors=True)
                return
            updates.remember_update(self.settings, version, setup)
            subprocess.Popen(updates.installer_command(setup, paths.app_dir()), close_fds=True)
            QApplication.quit()
        dl.progress.connect(progress)
        dl.failed.connect(failed)
        dl.ready.connect(ready)
        dl.start()

    def update_deb(self):
        """Installed from the .deb package: download the new one and check it, close (saving
        first), and let apt-get install it (the computer asks for the password); KanzonasPDF
        starts again when it's done."""
        from PySide6.QtWidgets import QProgressDialog
        from . import updates
        url = self._self_update_url()
        if not url:
            return
        version = self._new_version()
        dl = updates.DebUpdater(url, version, self, expected_sha256=updates.asset_digest(
            self._upd.release, updates.deb_name(version)))
        prog = QProgressDialog(tr("Downloading the new KanzonasPDF..."), tr("Cancel"), 0, 0, self)
        prog.setWindowTitle(tr("Update"))
        prog.setMinimumDuration(0)
        prog.canceled.connect(dl.cancel)

        def progress(got, total):
            if total > 0:
                prog.setMaximum(total)
                prog.setValue(got)

        def failed(msg):
            prog.close()
            QMessageBox.warning(self, tr("Update"), msg + "\n\n" + tr(
                "You can still download the .deb package from the release page and install "
                "it."))

        def ready(deb):
            import shutil
            import subprocess
            prog.close()
            if not self._close_all_for_update():    # a document kept open: not now
                shutil.rmtree(os.path.dirname(deb), ignore_errors=True)
                return
            updates.remember_update(self.settings, version, deb)
            # (started once this process has ended: a new KanzonasPDF started while this
            # one still runs would hand its files to this one and quit)
            subprocess.Popen(updates.deb_install_command(deb), env=updates.restart_env(),
                             cwd=os.path.expanduser("~"), close_fds=True,
                             start_new_session=True, stdin=subprocess.DEVNULL,
                             stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            QApplication.quit()
        dl.progress.connect(progress)
        dl.failed.connect(failed)
        dl.ready.connect(ready)
        dl.start()

    def update_appimage(self):
        """Linux AppImage: download the new one next to it and check it, put it in place of
        the running file, close (saving first) and start it. When this user can't replace
        the file, the release page opens instead."""
        from PySide6.QtCore import QUrl
        from PySide6.QtGui import QDesktopServices
        from PySide6.QtWidgets import QProgressDialog
        from . import updates
        url = self._self_update_url()
        target = updates.running_appimage()
        if not url or not target:
            return
        page = updates._page(self._upd.release or {})
        why = updates.appimage_unwritable(target)
        if why:
            QMessageBox.information(self, tr("Update"), tr(
                "KanzonasPDF can't replace {path}: {reason}\n\nThe release page opens so you "
                "can download the new {name} yourself.").format(
                    path=target, reason=why, name=updates.APPIMAGE))
            QDesktopServices.openUrl(QUrl(page))
            return
        dl = updates.AppImageUpdater(url, target, self, expected_sha256=updates.asset_digest(
            self._upd.release, updates.APPIMAGE))
        prog = QProgressDialog(tr("Downloading the new KanzonasPDF..."), tr("Cancel"), 0, 0, self)
        prog.setWindowTitle(tr("Update"))
        prog.setMinimumDuration(0)
        prog.canceled.connect(dl.cancel)

        def progress(got, total):
            if total > 0:
                prog.setMaximum(total)
                prog.setValue(got)

        def failed(msg):
            prog.close()
            QMessageBox.warning(self, tr("Update"), msg + "\n\n" + tr(
                "You can still download {name} from the release page and put it in place "
                "of this one.").format(name=updates.APPIMAGE))

        def ready(new):
            import subprocess
            prog.close()
            # in place first (the running program keeps its own copy open until it ends),
            # then close: a document kept open just means the new version starts next time
            try:
                updates.replace_appimage(new, target)
            except OSError as e:
                try:
                    os.remove(new)
                except OSError:
                    pass  # (in use or already gone: the error shown below is what matters)
                QMessageBox.warning(self, tr("Update"), tr(
                    "The new version couldn't be put in place of {path} ({error}). The "
                    "release page opens so you can download it yourself.").format(
                        path=target, error=e))
                QDesktopServices.openUrl(QUrl(page))
                return
            if not self._close_all_for_update():    # a document kept open: not now
                QMessageBox.information(self, tr("Update"), tr(
                    "The new version is in place. It starts the next time you open "
                    "KanzonasPDF."))
                return
            cwd = os.environ.get("OWD") or os.path.expanduser("~")
            # (started once this process has ended: see updates.restart_command)
            subprocess.Popen(updates.restart_command(target), env=updates.restart_env(),
                             cwd=cwd if os.path.isdir(cwd) else None,
                             close_fds=True, start_new_session=True,
                             stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                             stderr=subprocess.DEVNULL)
            QApplication.quit()
        dl.progress.connect(progress)
        dl.failed.connect(failed)
        dl.ready.connect(ready)
        dl.start()

    def update_portable(self):
        """Portable copy: download the new version, then close and let a script swap the files."""
        import tempfile
        from PySide6.QtWidgets import QProgressDialog
        from . import paths, updates
        url = self._self_update_url()
        if not url:
            return
        app_dir = paths.app_dir()
        dl = updates.PortableUpdater(url, app_dir, self,
                                     expected_sha256=updates.asset_digest(self._upd.release))
        prog = QProgressDialog(tr("Downloading the new KanzonasPDF..."), tr("Cancel"), 0, 0, self)
        prog.setWindowTitle(tr("Update"))
        prog.setMinimumDuration(0)
        prog.canceled.connect(dl.cancel)

        def progress(got, total):
            if total > 0:
                prog.setMaximum(total)
                prog.setValue(got)

        def failed(msg):
            prog.close()
            QMessageBox.warning(self, tr("Update"), msg + "\n\n" + tr(
                "You can still download KanzonasPDF-portable.zip from the release page and unzip "
                "it over this folder."))

        def ready(new):
            import subprocess
            prog.close()
            # a new folder only this user can write to (mkdtemp), not a fixed name in Temp
            # that another program could put its own script at before it runs
            script = os.path.join(tempfile.mkdtemp(prefix="kzupdate"), "kanzonas-update.cmd")
            with open(script, "w", encoding="mbcs" if os.name == "nt" else "utf-8") as f:
                f.write(updates.swap_script(os.getpid(), new, app_dir))
            if not self._close_all_for_update():    # a document kept open: try again later
                import shutil
                shutil.rmtree(os.path.join(app_dir, updates.STAGING), ignore_errors=True)
                shutil.rmtree(os.path.dirname(script), ignore_errors=True)
                return
            subprocess.Popen(["cmd", "/c", script],
                             creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0),
                             close_fds=True)
            QApplication.quit()
        dl.progress.connect(progress)
        dl.failed.connect(failed)
        dl.ready.connect(ready)
        dl.start()

    # ---- signals from views --------------------------------------------------
    def _on_tab_changed(self, _):
        from . import cad_select, cad_draw
        current = self.view()
        for v in self._views():             # a CAD command belongs to the tab it ran in
            if v is not current:
                if v._cad_cmd is not None:
                    v._cad_cmd.cancel()
                cad_select.drop(v)          # (and a box or lasso being drawn there)
                cad_draw.cancel(v)          # (or a shape started with a click)
        self._rebuild_thumbs()
        self._refresh_bookmarks()
        self._refresh_layers()
        self._set_shown()
        self._markups_timer.start()
        self._refresh_props()
        # the count beside Find is the shown tab's own search ("3 of 120"), nothing once the
        # last document is closed (it stayed with no document to go through)
        if current is not None:
            self._show_find_count(*current.search_position())
        else:
            self._show_find_count(0, 0, False)
        reading.sync(self)
        reading.page_changed(self)
        self._show_pointer()
        self._update_ui()

    def _toggle_rulers(self):
        on = self.a_rulers.isChecked()
        self.settings.setValue("show_rulers", "true" if on else "false")
        for w in windows():
            w.a_rulers.setChecked(on)
            for v in w._views():
                v.set_rulers(on)

    def _set_reuse(self, on):
        self.settings.setValue("reuse_tools", "true" if on else "false")
        DocumentView.reuse_tools = bool(on)
        for w in windows():
            if w.reuse_btn.isChecked() != bool(on):
                w.reuse_btn.setChecked(bool(on))

    def _show_pointer(self):
        """The status bar: the page's size as shown, and where the pointer is on it."""
        from . import rulers
        v = self.view()
        if v is None or not v.pages:
            self.pointer_label.setText("")
            return
        unit = rulers.units()
        pos = v.pointer_pos()
        index = pos[0] if pos is not None else v.current_page()
        if not 0 <= index < len(v.page_rects):
            self.pointer_label.setText("")
            return
        r = v.page_rects[index]
        text = "%s \u00d7 %s %s" % (rulers.fmt(rulers.to_units(r.width, unit), unit),
                                    rulers.fmt(rulers.to_units(r.height, unit), unit), unit)
        if pos is not None:
            text += "   (%s, %s)" % (rulers.fmt(rulers.to_units(pos[1], unit), unit),
                                     rulers.fmt(rulers.to_units(pos[2], unit), unit))
        self.pointer_label.setText(text)

    def _on_page_changed(self, page):
        if self.sender() is not self.view():
            return
        reading.page_changed(self)
        self._set_shown()           # (the sheet marked in the Sets panel)
        # Scrolling to another page selects it in the page list. A page reached by clicking
        # in the list (Ctrl+click, Shift+click, right-click) keeps the pages selected there.
        if not self._thumb_nav and self.thumbs.currentRow() != page:
            from PySide6.QtCore import QItemSelectionModel
            self.thumbs.blockSignals(True)
            self.thumbs.setCurrentRow(page, QItemSelectionModel.ClearAndSelect)
            self.thumbs.blockSignals(False)
        self._update_ui()

    def _on_doc_changed(self):
        v = self.sender()
        if v is self.view():
            self._thumbs_changed(v)
            reading.page_changed(self)
        self._update_ui()

    def _on_structure_changed(self):
        if self.sender() is self.view():
            self._rebuild_thumbs()
            self._refresh_bookmarks()
        self._update_ui()

    def _pages_unlocked(self):
        """True if the page order may change. While it's locked, ask once whether to unlock:
        the lock covers every command that moves, adds or removes pages, not just dragging."""
        if not self.lock_btn.isChecked():
            return True
        if QMessageBox.question(
                self, tr("Page order locked"),
                tr("The page order is locked, so pages can't be moved, added or removed.\n\n"
                   "Unlock it and continue? (Lock it again with the lock button above the page "
                   "list.)")) != QMessageBox.Yes:
            return False
        self.lock_btn.setChecked(False)
        return True

    def _set_pages_locked(self, locked):
        self.thumbs.setDragDropMode(QAbstractItemView.NoDragDrop if locked
                                    else QAbstractItemView.InternalMove)
        self.lock_btn.setText(tr("Locked") if locked else tr("Unlocked"))
        self._lock_icon(locked)
        self.lock_btn.setToolTip(tr("Page order locked: pages can't be moved, added or removed "
                                    "(click to unlock)") if locked else
                                 tr("Unlocked: drag pages to reorder them; move, insert, delete, "
                                    "cut, paste and duplicate pages (click to lock)"))
        self.thumbs.setToolTip(tr("Unlock (button above) to drag pages") if locked
                               else tr("Drag pages to reorder them"))
        self.settings.setValue("pages_locked", "true" if locked else "false")

    @staticmethod
    def _narrowable(panel):
        """Let a side panel get narrower than its contents (they scroll sideways)."""
        area = QScrollArea()
        area.setWidget(panel)
        area.setWidgetResizable(True)
        area.setFrameShape(QScrollArea.NoFrame)
        return area

    THUMB_MAX = 600             # px: the widest a thumbnail gets, with the Pages panel wide

    def _fit_thumbs(self):
        """Thumbnails grow and shrink with the Pages panel's width (the owner, 1 Dec 2026),
        from 36 to THUMB_MAX pixels wide; ones drawn smaller than now shown are drawn again
        (_thumb_step), the rest scaled down."""
        w = self.thumbs.viewport().width() - 34          # room for the page number
        w = max(36, min(self.THUMB_MAX, w))
        if self.thumbs.iconSize().width() != w:
            self.thumbs.setIconSize(QSize(w, w * 4 // 3))
        self._thumb_timer.start()           # (other rows, or bigger ones, to draw)

    def _thumb_px(self):
        """How wide thumbnails are drawn now (device pixels): the width shown, in steps of 40
        so a panel being dragged wider doesn't draw them again at every pixel; 120 at least."""
        w = self.thumbs.iconSize().width() * self.thumbs.devicePixelRatioF()
        return max(120, int(-(-w // 40) * 40))

    @staticmethod
    def _thumb_area(entry):
        """Pixels a kept thumbnail holds (an entry drawn before 1.17.9 or unknown: 120 x 160)."""
        w = entry[2] if entry is not None and len(entry) > 2 else 120
        return w * w * 4 // 3

    def _on_thumb_moved(self, *_):
        """Thumbnail dragged: apply the new order to the PDF after Qt finishes the drop (it
        moves one row at a time when several pages are dragged), as one undo step."""
        v = self.view()
        if v is not None and not getattr(self, "_thumb_order_queued", False):
            self._thumb_order_queued = True
            QTimer.singleShot(0, lambda: self._apply_thumb_order(v))

    def _apply_thumb_order(self, v):
        self._thumb_order_queued = False
        if v is not self.view():
            return
        # each thumbnail is labeled with the number of the page it shows
        order = [int(self.thumbs.item(i).text()) - 1 for i in range(self.thumbs.count())]
        item = self.thumbs.currentItem()
        show = int(item.text()) - 1 if item is not None else None
        if order != sorted(order) and not v.reorder_pages(order, show):
            self._rebuild_thumbs()          # refused (protected document): back as it is

    # ---- clipboard -----------------------------------------------------------------
    def _clipboard(self, op):
        """Edit > Copy / Cut / Paste / Select all: pages when the page list has the focus,
        otherwise text or markups in the document."""
        v = self.view()
        if v is None:
            return
        if op == "dup" and not self.thumbs.hasFocus() and v.tool in ("editobjects", "edittext") and \
                v.obj_sel is not None:
            if not v.duplicate_objects():
                self.statusBar().showMessage(tr("Nothing was duplicated"), 3000)
            return
        if op == "dup" and not self.thumbs.hasFocus():
            n = v.duplicate_selected()
            self.statusBar().showMessage(tr("Duplicated {n} markup(s)").format(n=n) if n else
                                         tr("Select markups (or pages in the page list) first"), 3000)
            return
        if self.thumbs.hasFocus():
            if op == "all":
                self.thumbs.selectAll()
            else:
                self._page_clip(op)
            return
        if op == "copy":
            what = v.copy()
            self.statusBar().showMessage({"text": tr("Text copied"),
                                          "pagetext": tr("Text copied with its styles: "
                                                         "Ctrl+V pastes it as page text"),
                                          "pagecontent": tr("Copied: Ctrl+V pastes it into "
                                                            "a page, here or in another "
                                                            "document"),
                                          "markups": tr("Markups copied"),
                                          "picture": tr("Picture copied: Ctrl+V pastes it "
                                                        "into the page")}.get(
                what, tr("Select text or markups first")), 3000)
        elif op == "cut":
            what = v.cut()
            if what == "blocked":
                return                  # (it said why)
            self.statusBar().showMessage({"text": tr("Text cut"), "pagetext": tr("Text cut"),
                                          "pagecontent": tr("Cut: Ctrl+V pastes it into a "
                                                            "page, here or in another "
                                                            "document"),
                                          "markups": tr("Markups cut")}.get(
                what, tr("Select text or markups first")), 3000)
        elif op == "paste":
            what = v.paste()
            if what is None:
                self.statusBar().showMessage(tr("Nothing to paste"), 3000)
        elif op == "all":
            if self.tool != "select":
                self.set_tool("select")
            self.statusBar().showMessage(
                tr("Selected {n} characters").format(n=v.select_all_text()), 3000)

    def _selected_pages(self):
        rows = sorted(self.thumbs.row(i) for i in self.thumbs.selectedItems())
        v = self.view()
        return rows or ([v.current_page()] if v else [])

    def _page_clip(self, op):
        from . import clip
        v = self.view()
        if v is None:
            return
        if op != "copy" and not self._pages_unlocked():
            return
        if op in ("copy", "cut", "dup") and not v.require_permission(pymupdf.PDF_PERM_COPY, tr("Copying pages")):
            return
        pages = self._selected_pages()
        if op in ("copy", "cut"):
            clip.put("pages", v.pages_bytes(pages))
            if op == "cut" and v.delete_pages(pages):
                self.statusBar().showMessage(tr("Cut {n} page(s)").format(n=len(pages)), 3000)
            else:
                self.statusBar().showMessage(tr("Copied {n} page(s)").format(n=len(pages)), 3000)
        elif op == "paste":
            kind, data = clip.get()
            if kind != "pages":
                self.statusBar().showMessage(tr("Copy some pages first (Pages > Copy pages)"), 3000)
                return
            v.paste_pages(data, max(pages) + 1)
        elif op == "dup":
            v.duplicate_pages(pages)
            self.statusBar().showMessage(tr("Duplicated {n} page(s)").format(n=len(pages)), 3000)

    _thumb_nav = False                  # going to a page clicked in the page list

    def _on_thumb_clicked(self, row):
        v = self.view()
        if v and row >= 0:
            self._thumb_nav = True
            try:
                v.goto_page(row, remember=True)
            finally:
                self._thumb_nav = False

    # ---- thumbnails (drawn a few at a time, only for the rows in view) ----------------
    # Each document keeps the thumbnails it drew (DocumentView.thumb_icons, by page xref), so
    # switching tabs shows them at once, pages added, removed or moved keep theirs, and an
    # edit draws again only the pages it changed (DocumentView.take_thumb_changes). Only the
    # rows in view, and a few around them, are drawn: a 2,000-page set doesn't draw 2,000.
    THUMB_BUDGET = 0.03         # seconds of thumbnail drawing per turn of the event loop
    THUMB_MARGIN = 8            # rows above and below the ones in view drawn ahead
    THUMB_KEEP = 400            # thumbnails kept per document (about 30 MB), the oldest go
    THUMB_KEEP_ALL = 1200       # ...and for all open documents together (about 80 MB)
    _thumbs_of = None           # the view the page list shows
    _thumb_index = {}           # page xref -> its row (= page index)
    _thumb_blank = None

    def _blank_thumb(self):
        """A white page for a row not drawn yet, as big as a thumbnail gets: Qt doesn't
        enlarge an icon, and the rows all take the first row's height (uniform sizes), so a
        smaller blank made the rows change height as they were drawn, and the list moved."""
        if self._thumb_blank is None:
            blank = QPixmap(self.THUMB_MAX, self.THUMB_MAX * 4 // 3)
            blank.fill(Qt.white)
            self._thumb_blank = QIcon(blank)
        return self._thumb_blank

    def _rebuild_thumbs(self):
        """Bring the page list up to date with the current document: made again for another
        document or another page order, else renumbered where it is. Thumbnails drawn
        before are shown at once; the changed ones in view are drawn again."""
        self._thumb_timer.stop()
        v = self.view()
        self.thumbs.blockSignals(True)
        try:
            if v is None:
                self.thumbs.clear()
                self._thumbs_of, self._thumb_index, self._thumb_queue = None, {}, []
                return
            self._stale_thumbs(v)
            n = v.page_count()
            xrefs = [v.doc.page_xref(i) for i in range(n)]
            t = self.thumbs
            if self._thumbs_of is v and t.count() == n and \
                    all(t.item(i).data(Qt.UserRole) == x for i, x in enumerate(xrefs)):
                for i in range(n):              # (after a drag: rows in place, new numbers)
                    if t.item(i).text() != str(i + 1):
                        t.item(i).setText(str(i + 1))
            else:
                t.clear()
                cache, blank = v.thumb_icons, self._blank_thumb()
                for i, x in enumerate(xrefs):
                    got = cache.get(x)
                    item = QListWidgetItem(got[0] if got else blank, str(i + 1))
                    item.setData(Qt.UserRole, x)
                    t.addItem(item)
            self._thumbs_of = v
            self._thumb_index = {x: i for i, x in reversed(list(enumerate(xrefs)))}
            t.setCurrentRow(v.current_page())
        finally:
            self.thumbs.blockSignals(False)
        self._thumb_timer.start()

    @staticmethod
    def _stale_thumbs(v):
        """Mark the thumbnails of the pages v changed since last time to be drawn again (they
        stay shown until then)."""
        changed = v.take_thumb_changes()
        cache = v.thumb_icons
        for x in (cache if changed is None else changed):
            if x in cache:
                cache[x][1] = False

    def _thumbs_changed(self, v):
        """v's pages changed (not their order): draw the changed ones in view again."""
        if v is self._thumbs_of:
            self._stale_thumbs(v)
            self._thumb_timer.start()

    def _visible_thumb_rows(self):
        t = self.thumbs
        if not t.count():
            return []
        r = t.viewport().rect()
        x = t.spacing() + 2             # (the spacing around the rows is no row's)

        def row_at(y, step):
            for k in range(0, 3 * t.spacing() + 3):
                row = t.indexAt(QPoint(x, y + k * step)).row()
                if row >= 0:
                    return row
            return -1
        first = row_at(r.top(), 1)
        last = row_at(r.bottom(), -1)
        if first < 0:
            return []
        if last < 0:
            last = t.count() - 1
        return list(range(first, last + 1))

    def _thumb_rows(self):
        """The rows to have drawn: the ones in view first, then a few below and above."""
        rows = self._visible_thumb_rows()
        if not rows:
            return []
        m, n = self.THUMB_MARGIN, self.thumbs.count()
        return rows + list(range(rows[-1] + 1, min(n, rows[-1] + 1 + m))) + \
            list(range(rows[0] - 1, max(-1, rows[0] - 1 - m), -1))

    def _thumb_step(self):
        v = self.view()
        if v is None or v is not self._thumbs_of or not self.thumbs.isVisible():
            # (the Pages panel hidden: drawn once it shows, see eventFilter)
            self._thumb_timer.stop()
            return
        cache = v.thumb_icons
        px = self._thumb_px()
        todo = self._thumb_todo(cache, px)
        start = time.monotonic()
        while todo and time.monotonic() - start < self.THUMB_BUDGET:
            r, x = todo.pop(0)
            i = self._thumb_index.get(x)
            if i is None or i >= v.page_count() or v.doc.page_xref(i) != x:
                self._rebuild_thumbs()          # (the list no longer matches the pages)
                return
            page = v.doc[i]
            s = min(px / page.rect.width, px * 4 / 3 / page.rect.height)
            # (from the page's render on screen when it has one: a heavy sheet isn't
            # rendered again just for its thumbnail)
            from .page_widget import thumbnail
            icon = QIcon(QPixmap.fromImage(thumbnail(v, i, s)))
            cache[x] = [icon, True, px]
            cache.move_to_end(x)
            self.thumbs.item(r).setIcon(icon)
        self._thumb_queue = [r for r, _x in todo]
        if not todo:
            self._trim_thumbs(v)
            # (thumbnails set can move the rows by one: a row come into view since is drawn
            # on the next turn, not left blank)
            if not self._thumb_todo(cache, px):
                self._thumb_timer.stop()

    def _thumb_todo(self, cache, px):
        """[(row, page xref)] of the rows in view and around them still to draw at px wide
        (the others are marked as used last, so they're kept longest)."""
        todo = []
        for r in self._thumb_rows():
            x = self.thumbs.item(r).data(Qt.UserRole)
            got = cache.get(x)
            if got is None or not got[1] or len(got) < 3 or got[2] < px:
                todo.append((r, x))
            else:
                cache.move_to_end(x)            # (in view: kept longest)
        return todo

    def _trim_other_thumbs(self, v):
        """Ten long documents open kept 400 thumbnails each: the other documents' oldest go
        first, so all of them together keep at most THUMB_KEEP_ALL (they're drawn again when
        their document is shown). Only documents open in a tab count: a view no longer in one
        is closed, or waiting for Python's collector to free it (see gc_main.py), and kept
        nothing anyone sees."""
        from .document_view import DocumentView
        views = []
        for win in windows():
            for i in range(win.tabs.count()):
                o = win.tabs.widget(i)
                if isinstance(o, DocumentView) and o is not v and o not in views and \
                        getattr(o, "thumb_icons", None) and not o.doc.is_closed:
                    views.append(o)
        # (counted in pixels: THUMB_KEEP_ALL thumbnails of 120 x 160, fewer of bigger ones)
        budget = self.THUMB_KEEP_ALL * 120 * 160
        area = self._thumb_area
        total = sum(area(e) for e in (getattr(v, "thumb_icons", None) or {}).values()) + \
            sum(area(e) for o in views for e in o.thumb_icons.values())
        for o in views:
            if total <= budget:
                break
            cache = o.thumb_icons
            for x in list(cache):           # (least recently in view first)
                if total <= budget:
                    break
                total -= area(cache.pop(x))

    def _trim_thumbs(self, v):
        """Keep at most THUMB_KEEP thumbnails' worth of a document's (120 x 160 pixels each, so
        fewer bigger ones): the ones least recently in view go (their rows show a blank page
        until they're in view again)."""
        self._trim_other_thumbs(v)
        cache = v.thumb_icons
        area = self._thumb_area
        budget = self.THUMB_KEEP * 120 * 160
        total = sum(area(e) for e in cache.values())
        if total <= budget:
            return
        t = self.thumbs
        keep = {t.item(r).data(Qt.UserRole) for r in self._thumb_rows()}
        gone = []
        for x in [x for x in cache if x not in keep]:
            if total <= budget:
                break
            total -= area(cache[x])
            gone.append(x)
        for x in gone:
            del cache[x]
            r = self._thumb_index.get(x)
            if v is self._thumbs_of and r is not None and r < t.count() and \
                    t.item(r).data(Qt.UserRole) == x:
                t.item(r).setIcon(self._blank_thumb())
