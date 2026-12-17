"""The Kanzonas help window: a manual shown one chapter at a time (template A, with D's
colored "Tip:" label; the owner's choice, 10 Dec 2026; spacing widened at the owner's
request: 150% line height, 12 px after a paragraph).

This file is the Kanzonas help template. Its source of truth is the Kanzonas-Site repository
(help/); each app copies it in unchanged and passes in what is its own: the manual's HTML, the
window's title, extra chapters (an app's generated list of commands), its pictures, icons, dark
mode, settings and translator (set_translator).

Contents on the left: the chapters, numbered, each with its topics (its <h3> headings, numbered
7.1, 7.2...). The search box finds a word or several, in any chapter, as you type (from the
second letter; Enter searches for one): the left side then lists the places found (its chapter
and topic, and the words around it; the first 200, and how many more), Enter goes to the next
one and Shift+Enter to the one before, and every one in the chapter shown is marked. The
window can be maximized. Back and Forward (Alt+Left, Alt+Right) go through the places visited; A- and A+
(Ctrl+minus, Ctrl+plus, Ctrl+wheel) change the text size, remembered.

The manual is HTML: <h1> the title, then a paragraph of introduction, then the chapters.
  <h2 id="...">Name</h2>          a chapter
  <h3 id="...">Name</h3>          a topic (numbered here, listed under its chapter); the same
                                  ids in every language
  <p class="shortcut">C</p>       its keyboard shortcut, shown as keys
  <p class="where">View menu</p>  where it is, in gray under the name
  <p class="tip">...</p>          a tip, in a box with a colored "Tip:"
  <img src="kz:...">              a picture the app draws when it's shown (pictures=)
  <span class="cap">...</span>    a picture's caption, in gray
"""

import bisect
import html
import re
import unicodedata

from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QColor, QFont, QKeySequence, QPalette, QShortcut, QTextCharFormat, \
    QTextCursor, QTextDocument, QImage
from PySide6.QtWidgets import (QDialog, QHBoxLayout, QLabel, QLineEdit, QListWidget,
                               QListWidgetItem, QPushButton, QSplitter, QStackedWidget, QStyle,
                               QTextBrowser, QTextEdit, QToolButton, QTreeWidget,
                               QTreeWidgetItem, QVBoxLayout)

_translate = None


def set_translator(fn):
    """fn(text) -> text in the language shown, for the window's own words (English until
    set)."""
    global _translate
    _translate = fn


def tr(text):
    return _translate(text) if _translate is not None else text


TEMPLATE_VERSION = "3.0.6"     # raised with every change here (help/README.md in Kanzonas-Site)
CJK = re.compile("[\u3040-\u30ff\u3400-\u4dbf\u4e00-\u9fff\uac00-\ud7af\uf900-\ufaff]")  # kana, CJK ideographs, Hangul

SIZES = (9, 10, 11, 12, 13, 14, 16, 18, 20)     # text sizes A- and A+ step through (points)
DEFAULT_SIZE = 12
COLUMN = 760            # widest the text gets at the default size (px); wider windows center it
HOME = -1               # the contents page (before chapter 1)
LISTED = 200            # places found listed on the left (Enter and F3 go through them all)
LIVE_FROM = 2          # letters typed before searching starts as you type (Enter: any)


# ---- colors (template A, the owner's choice, 10 Dec 2026: blue numbered headings, tips in
# a pale box with a colored "Tip:") ----------------------------------------------------------
def colors(dark):
    if dark:
        return {"accent": "#7fb2ff", "tipbg": "#3a3520", "tip": "#e0b84a", "key": "#3a3f47",
                "gray": "#9a9a9a", "found": "#6b5a00", "here": "#a86400"}
    return {"accent": "#1f5fa8", "tipbg": "#fff6d6", "tip": "#9a6b00", "key": "#e6e9ee",
            "gray": "#707070", "found": "#fff17a", "here": "#ffb347"}


def set_style(doc, dark, size):
    """The look and text size of doc. Qt takes a page's text size from the document's default
    font, not from body's font-size in the style sheet (up to 3.0.3 A+ and A- only changed the
    margins)."""
    font = QFont(doc.defaultFont())
    font.setPointSizeF(size)
    doc.setDefaultFont(font)
    doc.setDefaultStyleSheet(style_sheet(dark, size))


def style_sheet(dark, size):
    c = colors(dark)
    return f"""
body {{ font-size: {size}pt; }}
h1 {{ color: {c["accent"]}; font-size: {size * 2}pt; margin-bottom: 8px; }}
h2 {{ color: {c["accent"]}; font-size: {round(size * 1.8)}pt; margin-top: 18px;
      margin-bottom: 8px; }}
h3 {{ color: {c["accent"]}; font-size: {round(size * 1.3)}pt; margin-top: {size * 2}px;
      margin-bottom: 4px; }}
p, li {{ line-height: 150%; }}
p {{ margin-top: 4px; margin-bottom: 12px; }}
li {{ margin-bottom: 6px; }}
.where {{ color: {c["gray"]}; margin-top: 0px; }}
.keys {{ margin-bottom: 2px; }}
.key {{ background-color: {c["key"]}; font-family: monospace; }}
.crumb {{ color: {c["gray"]}; font-size: {size - 1}pt; }}
.cap {{ color: {c["gray"]}; font-size: {size - 1}pt; }}
.intro {{ font-size: {size + 1}pt; }}
td {{ padding: 3px; }}
"""


# ---- searching ---------------------------------------------------------------------------
def _fold_char(c):
    if c == "\u00a0":
        return " "
    d = unicodedata.normalize("NFD", c)
    return (d[0] if d else c).lower()[:1] or c


def fold(text):
    """Lower case without accents, one character for each character of text (so a place
    found in the folded text is the same place in text)."""
    return "".join(_fold_char(c) for c in text)


QUOTES = "\"\u201c\u201d\u201e\u00ab\u00bb"   # " “ ” „ « »


def terms(query):
    """What's typed, folded, as (text, whole): a word typed plainly, or what's between quotes
    (a word or a phrase) to be found as whole words only. A quote not closed yet runs to the
    end."""
    out = []
    for i, part in enumerate(re.split("[%s]" % QUOTES, fold(query))):
        if i % 2:
            phrase = " ".join(part.split())
            if phrase:
                out.append((phrase, True))
        else:
            out.extend((w, False) for w in part.split())
    return out


def find_all(text, term, whole_start, whole_end):
    """Where term is in text; whole_start / whole_end: only where no letter or digit is right
    before / right after it."""
    found = []
    start = text.find(term)
    while start >= 0:
        end = start + len(term)
        if not ((whole_start and start > 0 and text[start - 1].isalnum())
                or (whole_end and end < len(text) and text[end].isalnum())):
            found.append(start)
        start = text.find(term, start + 1)
    return found


# ---- the manual, cut into chapters -------------------------------------------------------
class Chapter:
    def __init__(self, cid, title, body):
        self.id = cid
        self.title = title
        self.body = body
        # its topics: [(id, name)]
        self.topics = [(m.group(1), _plain(m.group(2)))
                       for m in re.finditer(r'<h3 id="([^"]+)">(.*?)</h3>', body, re.S)]


def _plain(html):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", html)).replace("&amp;", "&") \
        .replace("&gt;", ">").replace("&lt;", "<").strip()


def chapters(html, extra=()):
    """(title, intro html, [Chapter]) of the manual's HTML, extra chapters added at the end."""
    m = re.search(r"<h1>(.*?)</h1>", html, re.S)
    title = _plain(m.group(1)) if m else ""
    first = html.find("<h2 ")
    intro = html[m.end() if m else 0:first if first >= 0 else len(html)]
    out = [Chapter(c.group(1), _plain(c.group(2)), c.group(3))
           for c in re.finditer(r'<h2 id="([^"]+)">(.*?)</h2>(.*?)(?=<h2 id=|\Z)', html, re.S)]
    return title, intro, out + list(extra)


def _keys(text):
    """A shortcut as keys: "Ctrl+Shift+H, F3" -> each one in a gray key."""
    parts = re.split(r"(,\s*| or | o | oppure | / )", text)
    return "".join(p if i % 2 else '<span class="key">&nbsp;%s&nbsp;</span>' % p.strip()
                   for i, p in enumerate(parts))


def render(ch, number, dark, previous=None, following=None):
    """A chapter's HTML as shown: its number and name, its topics numbered, shortcuts as
    keys, tips in a box, and links to the chapters before and after it."""
    c = colors(dark)
    body = ch.body
    count = [0]

    def topic(m):
        count[0] += 1
        return '<h3><a name="%s"></a>%d.%d&nbsp; %s</h3>' % (m.group(1), number, count[0],
                                                             m.group(2))
    body = re.sub(r'<h3 id="([^"]+)">(.*?)</h3>', topic, body, flags=re.S)
    # a shortcut with a where line under it: the two sit together under the topic's name
    body = re.sub(r'<p class="shortcut">(.*?)</p>(?=\s*<p class="where">)',
                  lambda m: '<p class="keys">%s %s</p>' % (tr("Shortcut:"), _keys(m.group(1))),
                  body, flags=re.S)
    body = re.sub(r'<p class="shortcut">(.*?)</p>',
                  lambda m: "<p>%s %s</p>" % (tr("Shortcut:"), _keys(m.group(1))), body,
                  flags=re.S)
    body = re.sub(r'<p class="tip">(.*?)</p>',
                  lambda m: ('<table width="100%%" cellpadding="8" cellspacing="0" '
                             'style="background-color:%s; margin-top:4px; margin-bottom:12px">'
                             '<tr><td><b style="color:%s">%s</b> %s</td></tr></table>'
                             % (c["tipbg"], c["tip"], tr("Tip:"), m.group(1))), body,
                  flags=re.S)
    nav = ""
    if previous is not None or following is not None:
        # previous, following: (chapter index, its label)
        left = ('<a href="kzchapter:%d">&#8592; %s</a>' % previous if previous is not None
                else "")
        right = ('<a href="kzchapter:%d">%s &#8594;</a>' % following if following is not None
                 else "")
        nav = ('<hr><table width="100%%"><tr><td>%s</td><td align="right">%s</td></tr></table>'
               % (left, right))
    title = html.escape(ch.title)
    return ('<p class="crumb"><a href="kzchapter:%d">%s</a> &#8250; %d. %s</p>'
            '<h2><a name="%s"></a>%d. %s</h2>%s%s'
            % (HOME, tr("Contents"), number, title, ch.id, number, title, body, nav))


def render_home(title, intro, chs):
    rows = "".join('<li><a href="kzchapter:%d">%s</a></li>' % (i, html.escape(ch.title))
                   for i, ch in enumerate(chs))
    return "<h1>%s</h1>%s<h2>%s</h2><ol>%s</ol>" % (title, intro, tr("Contents"), rows)


class _Browser(QTextBrowser):
    """The page: kz: pictures come from the dialog; Ctrl+wheel changes the text size."""

    def __init__(self, dialog):
        super().__init__()
        self.dialog = dialog

    def loadResource(self, kind, url):
        if kind == QTextDocument.ImageResource and url.scheme() == "kz":
            img = self.dialog.picture(url.path() or url.toString()[3:])
            if img is not None:
                return img
            return QImage()
        return super().loadResource(kind, url)

    def wheelEvent(self, e):
        if e.modifiers() & Qt.ControlModifier:
            self.dialog.text_size(1 if e.angleDelta().y() > 0 else -1)
            e.accept()
            return
        super().wheelEvent(e)

    def resizeEvent(self, e):
        super().resizeEvent(e)
        self.dialog._center()


class ManualDialog(QDialog):
    """manual: the manual's HTML. extra: [(id, title, html)] chapters added at the end.
    pictures(name, dark) -> QImage or None, for <img src="kz:name">. icons(name) -> QIcon for
    "back", "forward" and "contents". dark() -> True when the app is dark. settings: where
    the text size is kept (QSettings, under settings_key)."""

    def __init__(self, manual, parent=None, title="", extra=(), pictures=None, icons=None,
                 dark=None, settings=None, settings_key="manual_size"):
        super().__init__(parent)
        # (a window of its own with a maximize button: a dialog has none on Windows)
        self.setWindowFlags(Qt.Window | Qt.WindowTitleHint | Qt.WindowSystemMenuHint
                            | Qt.WindowMinMaxButtonsHint | Qt.WindowCloseButtonHint)
        self.setWindowTitle(title)
        self.resize(1080, 760)
        self._pictures_of, self._icons, self._dark = pictures, icons, dark
        self.settings, self.settings_key = settings, settings_key
        size = DEFAULT_SIZE
        if self.settings is not None:
            try:
                size = int(self.settings.value(settings_key, DEFAULT_SIZE))
            except (TypeError, ValueError):     # (a value saved by hand that isn't a number)
                size = DEFAULT_SIZE
        self.size = size if size in SIZES else DEFAULT_SIZE
        self._pictures = {}

        self.title, self.intro, self.chapters = chapters(
            manual, [Chapter(cid, name, body) for cid, name, body in extra])
        self.current = None
        self.history, self.ahead = [], []
        self._docs = {}             # chapter -> (QTextDocument as shown, its text folded,
                                    # its text, where its topics start), for searching
        self.matches = []           # [(chapter, start, length)]
        self.at = -1                # the match shown
        self._query = None

        lay = QVBoxLayout(self)
        bar = QHBoxLayout()
        self.back_btn = QToolButton()
        self.back_btn.setIcon(self._icon("back", QStyle.SP_ArrowBack))
        self.back_btn.setToolTip(tr("Back (Alt+Left)"))
        self.back_btn.clicked.connect(self.back)
        self.fwd_btn = QToolButton()
        self.fwd_btn.setIcon(self._icon("forward", QStyle.SP_ArrowForward))
        self.fwd_btn.setToolTip(tr("Forward (Alt+Right)"))
        self.fwd_btn.clicked.connect(self.forward)
        home = QToolButton()
        home.setIcon(self._icon("contents", QStyle.SP_FileDialogListView))
        home.setToolTip(tr("Contents"))
        home.clicked.connect(lambda: self.go(HOME))
        for b in (self.back_btn, self.fwd_btn, home):
            bar.addWidget(b)
        self.find = QLineEdit()
        self.find.setClearButtonEnabled(True)
        self.find.setPlaceholderText(tr("Search the manual: Enter for the next place, "
                                        "Shift+Enter for the one before"))
        self.find.setAccessibleName(tr("Search the manual"))
        self.find.installEventFilter(self)
        bar.addWidget(self.find, 1)
        self.count = QLabel("")
        bar.addWidget(self.count)
        self.not_found = QLabel("")
        bar.addWidget(self.not_found)
        smaller, bigger = QToolButton(), QToolButton()
        smaller.setText("A\u2212")
        smaller.setToolTip(tr("Smaller text (Ctrl+minus)"))
        smaller.clicked.connect(lambda: self.text_size(-1))
        bigger.setText("A+")
        bigger.setToolTip(tr("Larger text (Ctrl+plus)"))
        bigger.clicked.connect(lambda: self.text_size(1))
        bar.addWidget(smaller)
        bar.addWidget(bigger)
        lay.addLayout(bar)

        split = QSplitter()
        self.side = QStackedWidget()
        self.contents = QTreeWidget()
        self.contents.setHeaderHidden(True)
        self.contents.setAccessibleName(tr("Contents"))
        self.contents.itemClicked.connect(self._picked)
        self.contents.itemActivated.connect(self._picked)
        self.results = QListWidget()
        self.results.setAccessibleName(tr("Places found"))
        self.results.setWordWrap(True)
        self.results.itemClicked.connect(lambda it: self.show_match(it.data(Qt.UserRole)))
        self.results.itemActivated.connect(lambda it: self.show_match(it.data(Qt.UserRole)))
        self.side.addWidget(self.contents)
        self.side.addWidget(self.results)
        split.addWidget(self.side)
        self.text = _Browser(self)
        self.text.setOpenLinks(False)
        self.text.anchorClicked.connect(self._link)
        self.text.verticalScrollBar().valueChanged.connect(self._follow)
        split.addWidget(self.text)
        split.setStretchFactor(1, 1)
        split.setSizes([280, 800])
        lay.addWidget(split, 1)

        row = QHBoxLayout()
        self.prev_btn = QPushButton("\u2190 " + tr("Previous chapter"))
        self.next_btn = QPushButton(tr("Next chapter") + " \u2192")
        close = QPushButton(tr("Close"))
        for b in (self.prev_btn, self.next_btn, close):
            # (Enter in the search box goes to the next place found, never presses a button)
            b.setAutoDefault(False)
            b.setDefault(False)
        self.prev_btn.clicked.connect(lambda: self.go(self.current - 1))
        self.next_btn.clicked.connect(lambda: self.go(self.current + 1))
        close.clicked.connect(self.close)
        row.addWidget(self.prev_btn)
        row.addStretch(1)
        row.addWidget(self.next_btn)
        row.addWidget(close)
        lay.addLayout(row)

        self._fill_contents()
        self._search_timer = QTimer(self, singleShot=True, interval=150)
        self._search_timer.timeout.connect(lambda: self._search(live=True))
        self.find.textChanged.connect(self._typed)
        QShortcut(QKeySequence.Find, self, activated=self._focus_find)
        QShortcut(QKeySequence("Alt+Left"), self, activated=self.back)
        QShortcut(QKeySequence("Alt+Right"), self, activated=self.forward)
        QShortcut(QKeySequence.ZoomIn, self, activated=lambda: self.text_size(1))
        QShortcut(QKeySequence("Ctrl+="), self, activated=lambda: self.text_size(1))
        QShortcut(QKeySequence.ZoomOut, self, activated=lambda: self.text_size(-1))
        QShortcut(QKeySequence("F3"), self, activated=self.find_next)
        QShortcut(QKeySequence("Shift+F3"), self, activated=self.find_previous)
        self.go(HOME, remember=False)

    # ---- what's shown ------------------------------------------------------------------
    def dark(self):
        if self._dark is not None:
            return bool(self._dark())
        return self.palette().color(QPalette.Window).lightness() < 128

    def _icon(self, name, standard):
        icon = self._icons(name) if self._icons is not None else None
        return icon if icon is not None and not icon.isNull() else \
            self.style().standardIcon(standard)

    def _fill_contents(self):
        self.contents.clear()
        top = QTreeWidgetItem([tr("Contents")])
        top.setData(0, Qt.UserRole, (HOME, None))
        self.contents.addTopLevelItem(top)
        for i, ch in enumerate(self.chapters):
            it = QTreeWidgetItem(["%d. %s" % (i + 1, ch.title)])
            it.setData(0, Qt.UserRole, (i, None))
            for k, (tid, name) in enumerate(ch.topics):
                sub = QTreeWidgetItem(it, ["%d.%d %s" % (i + 1, k + 1, name)])
                sub.setData(0, Qt.UserRole, (i, tid))
            self.contents.addTopLevelItem(it)

    def html_of(self, index):
        if index == HOME:
            return render_home(self.title, self.intro, self.chapters)
        ch = self.chapters[index]
        def label(i):
            if i == HOME:
                return (HOME, html.escape(tr("Contents")))
            return (i, "%d. %s" % (i + 1, html.escape(self.chapters[i].title)))
        return render(ch, index + 1, self.dark(), label(index - 1),
                      label(index + 1) if index + 1 < len(self.chapters) else None)

    def go(self, index, anchor=None, remember=True, scroll=None):
        """Show chapter index (HOME: the contents page), at anchor (a topic's id) or scroll."""
        index = max(HOME, min(len(self.chapters) - 1, index))
        if remember and self.current is not None:
            self.history.append((self.current, self.text.verticalScrollBar().value()))
            self.ahead.clear()
        if index != self.current:
            self.current = index
            set_style(self.text.document(), self.dark(), self.size)
            self.text.setHtml(self.html_of(index))
            self._center()
        self._mark()
        if anchor:
            self.text.scrollToAnchor(anchor)
        else:
            self.text.verticalScrollBar().setValue(scroll or 0)
        self.prev_btn.setEnabled(index > HOME)
        self.next_btn.setEnabled(index + 1 < len(self.chapters))
        self.back_btn.setEnabled(bool(self.history))
        self.fwd_btn.setEnabled(bool(self.ahead))
        self._follow()

    def show_topic(self, name):
        """Show the topic named name, or else the first whose name starts with it, or else has
        it as a word ("Note": Sticky note), or, for a name in Chinese, Japanese or Korean (no
        spaces between words, so no word boundary to find), has it anywhere; False when there's
        none (F1 with a tool picked)."""
        want = fold(name).strip()
        if not want:
            return False
        tests = (lambda t: t == want, lambda t: t.startswith(want),
                 lambda t: re.search(r"\b%s\b" % re.escape(want), t) is not None)
        if CJK.search(want):
            tests += (lambda t: want in t,)
        for test in tests:
            for i, ch in enumerate(self.chapters):
                for tid, title in ch.topics:
                    if test(fold(title)):
                        self.go(i, tid)
                        return True
        return False

    def back(self):
        if self.history:
            self.ahead.append((self.current, self.text.verticalScrollBar().value()))
            index, scroll = self.history.pop()
            self.go(index, remember=False, scroll=scroll)

    def forward(self):
        if self.ahead:
            self.history.append((self.current, self.text.verticalScrollBar().value()))
            index, scroll = self.ahead.pop()
            self.go(index, remember=False, scroll=scroll)

    def _picked(self, item):
        index, tid = item.data(0, Qt.UserRole)
        self.go(index, tid)

    def _link(self, url):
        if url.scheme() == "kzchapter":
            self.go(int(url.path() or url.toString().split(":", 1)[1]))
            return
        if url.scheme() in ("http", "https", "mailto"):
            from PySide6.QtGui import QDesktopServices
            QDesktopServices.openUrl(url)
            return
        anchor = url.fragment() or url.toString().lstrip("#")
        for i, ch in enumerate(self.chapters):
            if ch.id == anchor or any(t == anchor for t, _n in ch.topics):
                self.go(i, None if ch.id == anchor else anchor)
                return

    def _follow(self, *_):
        """The contents mark the chapter and topic being read."""
        if self.current is None or self.side.currentWidget() is not self.contents:
            return
        top = self.contents.topLevelItem(self.current + 1)
        if top is None:
            return
        item = top
        ch = self.chapters[self.current] if self.current >= 0 else None
        if ch is not None and ch.topics:
            self.text.document().size()     # (lays the whole chapter out first: until then,
                                            # the place at the top of the view can be far down)
            pos = self.text.cursorForPosition(self.text.viewport().rect().topLeft()).position()
            heads = self._topic_positions(self.text.document())
            k = sum(1 for p in heads if p <= pos + 1) - 1
            if 0 <= k < top.childCount():
                item = top.child(k)
        if self.current >= 0:
            top.setExpanded(True)
        self.contents.blockSignals(True)
        self.contents.setCurrentItem(item)
        self.contents.blockSignals(False)

    @staticmethod
    def _topic_positions(doc):
        out = []
        b = doc.begin()
        while b.isValid():
            if b.blockFormat().headingLevel() == 3:
                out.append(b.position())
            b = b.next()
        return out

    def _center(self):
        """The text in a column of a comfortable width, centered in a wide window."""
        width = self.text.viewport().width()
        column = COLUMN * self.size / DEFAULT_SIZE
        margin = max(20, (width - column) / 2)
        doc = self.text.document()
        if abs(doc.documentMargin() - margin) > 1:
            doc.setDocumentMargin(margin)

    def text_size(self, step):
        i = SIZES.index(self.size) if self.size in SIZES else SIZES.index(DEFAULT_SIZE)
        i = max(0, min(len(SIZES) - 1, i + step))
        if SIZES[i] == self.size:
            return
        self.size = SIZES[i]
        if self.settings is not None:
            self.settings.setValue(self.settings_key, self.size)
        bar = self.text.verticalScrollBar()
        frac = bar.value() / bar.maximum() if bar.maximum() else 0
        index, self.current = self.current, None
        self._docs.clear()
        self.go(index, remember=False)
        bar.setValue(round(frac * bar.maximum()))

    def picture(self, name):
        """The image for <img src="kz:name"> (the app's pictures=), kept once made."""
        key = (name, self.dark())
        if key not in self._pictures:
            self._pictures[key] = (self._pictures_of(name, key[1])
                                   if self._pictures_of is not None else None)
        return self._pictures[key]

    # ---- searching ---------------------------------------------------------------------
    def _focus_find(self):
        self.find.setFocus()
        self.find.selectAll()

    def eventFilter(self, obj, e):
        from PySide6.QtCore import QEvent
        if obj is self.find and e.type() == QEvent.KeyPress:
            if e.key() in (Qt.Key_Return, Qt.Key_Enter):
                if e.modifiers() & Qt.ShiftModifier:
                    self.find_previous()
                else:
                    self.find_next()
                return True
            if e.key() == Qt.Key_Down and self.side.currentWidget() is self.results:
                self.results.setFocus()
                return True
            if e.key() == Qt.Key_Escape and self.find.text():
                self.find.clear()
                return True
        return super().eventFilter(obj, e)

    def _typed(self, text):
        self.not_found.setText("")
        self._search_timer.start()

    def _doc(self, index):
        """Chapter index as shown (the same text and places as on screen), for searching."""
        doc = self._docs.get(index)
        if doc is None:
            doc = QTextDocument()
            set_style(doc, self.dark(), self.size)
            doc.setHtml(self.html_of(index))
            raw = doc.toRawText()
            self._docs[index] = doc = (doc, fold(raw), raw, self._topic_positions(doc))
        return doc

    def _search(self, live=False):
        """Find what's typed in every chapter: the words together, or else, in a paragraph
        that has them all, each of them. What's in quotes is found as whole words only.
        live (as you type): not for a single letter, which is found everywhere (Enter)."""
        query = self.find.text()
        if query == self._query:
            return
        ts = terms(query)
        short = sum(len(t) for t, _whole in ts) < LIVE_FROM
        self.matches, self.at = [], -1
        if live and short and ts:
            self._query = None          # (Enter searches for it)
            ts = []
        else:
            self._query = query
        if not ts:
            self.count.setText("")
            self.side.setCurrentWidget(self.contents)
            self._mark()
            self._follow()
            return
        phrase = " ".join(t for t, _whole in ts)
        for i in range(len(self.chapters)):
            text = re.sub(r"\s", " ", self._doc(i)[1])
            for start in find_all(text, phrase, ts[0][1], ts[-1][1]):
                self.matches.append((i, start, len(phrase)))
        if not self.matches and len(ts) > 1:
            for i in range(len(self.chapters)):
                text = self._doc(i)[1]
                pos = 0
                for para in re.split("[\u2029\u2028]", text):
                    para = re.sub(r"\s", " ", para)
                    found = [find_all(para, t, whole, whole) for t, whole in ts]
                    if all(found):
                        for (t, _whole), starts in zip(ts, found):
                            self.matches.extend((i, pos + s, len(t)) for s in starts)
                    pos += len(para) + 1
            self.matches.sort()
        self._list_results()
        self.count.setText(tr("{n} found").format(n=len(self.matches)) if self.matches
                           else tr("Not found"))
        self._mark()

    def _list_results(self):
        self.results.clear()
        for n, (i, start, length) in enumerate(self.matches[:LISTED]):
            _doc, _folded, raw, heads = self._doc(i)
            k = bisect.bisect_right(heads, start) - 1
            where = "%d. %s" % (i + 1, self.chapters[i].title)
            if 0 <= k < len(self.chapters[i].topics):
                where = "%d.%d %s" % (i + 1, k + 1, self.chapters[i].topics[k][1])
            a, b = max(0, start - 40), min(len(raw), start + length + 50)
            # (a picture, the start and end of a table, a new paragraph: a space)
            snippet = re.sub(r"[\s\ufffc\ufdd0\ufdd1]+", " ", raw[a:b]).strip()
            it = QListWidgetItem("%s\n%s%s%s" % (where, "\u2026" if a else "", snippet,
                                               "\u2026" if b < len(raw) else ""))
            it.setData(Qt.UserRole, n)
            self.results.addItem(it)
        more = len(self.matches) - LISTED
        if more > 0:
            it = QListWidgetItem(tr("{n} more: Enter goes through them all").format(n=more))
            it.setFlags(Qt.NoItemFlags)
            self.results.addItem(it)
        self.side.setCurrentWidget(self.results if self.matches else self.contents)

    def find_next(self):
        return self._step(1)

    def find_previous(self):
        return self._step(-1)

    def _step(self, d):
        self._search_timer.stop()
        self._search()
        if not self.matches:
            if self.find.text().strip():
                self.not_found.setText(tr("Not found"))
            return False
        self.not_found.setText("")
        if self.at < 0:
            # the first place after what's shown (or before it, going back)
            here = (self.current, self.text.textCursor().position())
            later = [n for n, m in enumerate(self.matches) if (m[0], m[1]) > here]
            earlier = [n for n, m in enumerate(self.matches) if (m[0], m[1]) < here]
            n = (later[0] if later else 0) if d > 0 else (earlier[-1] if earlier else -1)
        else:
            n = self.at + d
        self.show_match(n % len(self.matches))
        return True

    def show_match(self, n):
        self.at = n
        i, start, length = self.matches[n]
        if i != self.current:
            self.go(i)
        cur = QTextCursor(self.text.document())
        cur.setPosition(start)
        cur.setPosition(start + length, QTextCursor.KeepAnchor)
        self.text.setTextCursor(cur)
        self.text.ensureCursorVisible()
        self._mark()
        self.count.setText(tr("{n} of {total}").format(n=n + 1, total=len(self.matches)))
        self.results.blockSignals(True)
        self.results.setCurrentRow(n if n < LISTED else -1)
        self.results.blockSignals(False)

    def _mark(self):
        """Every place found in the chapter shown, marked; the current one stronger."""
        c = colors(self.dark())
        sels = []
        for n, (i, start, length) in enumerate(self.matches):
            if i != self.current:
                continue
            s = QTextEdit.ExtraSelection()
            cur = QTextCursor(self.text.document())
            cur.setPosition(start)
            cur.setPosition(start + length, QTextCursor.KeepAnchor)
            s.cursor = cur
            fmt = QTextCharFormat()
            fmt.setBackground(QColor(c["here"] if n == self.at else c["found"]))
            if self.dark():
                fmt.setForeground(QColor("#ffffff"))
            s.format = fmt
            sels.append(s)
        self.text.setExtraSelections(sels)

    def showEvent(self, e):
        super().showEvent(e)
        self._center()
