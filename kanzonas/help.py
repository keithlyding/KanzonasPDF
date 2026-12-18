"""KanzonasPDF's side of the help window (Help > User manual, F1).

help_window.py is the Kanzonas help window, copied in unchanged from Kanzonas-Site (help/) by
tools/update_help.py; never edit it here. What is KanzonasPDF's own comes from here: the
manual (manual.py, manual_es.py, manual_it.py, manual_zh_CN.py, manual_de.py,
manual_fr.py), the All commands chapter made from the menus (command_help.py), the pictures, the icons, dark mode, the text size
setting and the translator.
"""
from PySide6.QtCore import QSize
from PySide6.QtWidgets import QLabel, QWidget

from . import help_window
from .i18n import tr

help_window.set_translator(tr)

ICONS = {"back": "arrow-left", "forward": "arrow-right", "contents": "format-list-numbered"}


def manual_dialog(parent=None):
    """The help window with KanzonasPDF's manual; parent is the main window (its All commands
    chapter, ribbon pictures and settings come from it) or None."""
    from . import manual, theme
    win = parent if hasattr(parent, "_shortcut_actions") else None
    extra = []
    if win is not None:
        from . import command_help
        extra.append(("commands", tr("All commands"), command_help.chapter(win)))
    return help_window.ManualDialog(
        manual.manual_html(), parent, title=tr("KanzonasPDF user manual"), extra=extra,
        pictures=lambda name, dark: picture(name, win, dark),
        icons=lambda name: theme.icon_named(ICONS[name]), dark=theme.is_dark,
        settings=getattr(parent, "settings", None))


def picture(name, win, dark):
    """The image for <img src="kz:name"> in the manual, or None. name:
    ribbon/<tab>/<group>   a group of the ribbon, as the window shows it now (its English
                           names; shown in the language in use)
    icon/<tool>            a tool's icon (theme.ICONS)
    page/<sample>          a sample page with markups on it (help_pictures.py)"""
    kind, _, rest = name.partition("/")
    if kind == "icon":
        from . import theme
        px = theme.icon(rest).pixmap(QSize(20, 20))
        return px.toImage() if not px.isNull() else None
    if kind == "ribbon" and win is not None:
        return _ribbon_group(win, *rest.split("/", 1)) if "/" in rest else None
    if kind == "page":
        from . import help_pictures
        return help_pictures.page(rest, dark)
    return None


def _ribbon_group(win, tab, group):
    """A picture of the ribbon group named group (English) on the tab named tab."""
    ribbon = getattr(win, "ribbon", None)
    if ribbon is None:
        return None
    want_tab, want_group = tr(tab).replace("&", ""), tr(group).replace("&", "")
    for i in range(ribbon.count()):
        if ribbon.tabText(i).replace("&", "") != want_tab:
            continue
        page = ribbon.widget(i)
        for lab in page.findChildren(QLabel):
            if lab.text().replace("&", "") == want_group:
                box = lab.parentWidget()
                if not page.isVisible():
                    # A tab never shown has no layout yet and paints blank: lay it out
                    # the way it would be shown, without switching the ribbon's tab.
                    for w in [page] + page.findChildren(QWidget):
                        w.ensurePolished()
                    page.resize(ribbon.currentWidget().size())
                    for w in [page] + page.findChildren(QWidget):
                        if w.layout() is not None:
                            w.layout().activate()
                return box.grab(box.rect()).toImage()
    return None
