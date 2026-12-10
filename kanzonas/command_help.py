"""The manual's last chapter, All commands: every command the command palette (Ctrl+Shift+P)
and the CAD command line find, with its menu, its shortcut and what it does, made from the
program's own commands so it's never out of date (the owner, 10 Dec 2026: "all the commands
for cad mode and the command palette need to be listed together with a description in a
section in the help file").

What a command does is its tooltip (or status-bar tip). Commands whose tooltip only repeats
their name get theirs from DESCRIPTIONS (by English name); tests/test_help_window.py fails if
one has neither.
"""

import html
import re

from PySide6.QtGui import QKeySequence

from .i18n import tr


def _descriptions():
    """{English name: what the command does} for commands whose tooltip is only their name."""
    return {
        "Save As": tr("Save the document under another name or in another folder"),
        "Print": tr("Print the document"),
        "Close tab": tr("Close the document shown (it asks first when there are unsaved "
                        "changes)"),
        "Exit": tr("Close the program"),
        "Delete selected annotation": tr("Delete the selected markups"),
        "Author name for markups": tr("The name recorded on your markups and printed on "
                                      "stamps"),
        "Find": tr("Find a word or phrase in the document"),
        "Find next": tr("Go to the next place the word searched for is found"),
        "Find previous": tr("Go to the place before, where the word searched for is found"),
        "Zoom in": tr("Show the page larger"),
        "Zoom out": tr("Show the page smaller"),
        "Actual size": tr("Show the page at its printed size (100%)"),
        "Page thumbnails": tr("Show or hide the Pages panel: a small picture of each page"),
        "Bookmarks": tr("Show or hide the Bookmarks panel"),
        "Properties panel": tr("Show or hide the Properties panel: the color, border and "
                               "style of what's selected or of the tool"),
        "Tool chest": tr("Show or hide the Tool chest: your saved markups, ready to place"),
        "Markups list": tr("Show or hide the list of the document's markups"),
        "Split view": tr("Show the document twice, side by side, to see two places at once"),
        "Grid settings": tr("The grid's spacing, color and whether markups snap to it"),
        "Match system": tr("Light or dark, as the operating system is set"),
        "Match Windows": tr("Light or dark, as Windows is set"),          # (its name on Windows)
        "Light": tr("Dark text on a light background"),
        "Dark": tr("Light text on a dark background"),
        "Show text labels on toolbars": tr("Show each toolbar button's name beside its icon"),
        "Keyboard shortcuts": tr("See and change the keyboard shortcuts of every command"),
        "Align centers (horizontally)": tr("Line the selected items up on their centers, one "
                                           "above the other"),
        "Align middles (vertically)": tr("Line the selected items up on their middles, side "
                                         "by side"),
        "Align to first selected": tr("Align to the item selected first"),
        "Align to last selected": tr("Align to the item selected last"),
        "Align to whole selection": tr("Align to the box around everything selected"),
        "Align to page": tr("Align to the page's edges and center"),
        "Unlock all markups": tr("Let every locked markup be moved and changed again"),
        "Header  footer, page numbers, Bates": tr("Add a header and footer, page numbers or "
                                                   "Bates numbers to the pages"),
        "Search  redact": tr("Find words or patterns (phone numbers, e-mail addresses...) "
                             "and mark them for redaction"),
        "Apply redactions": tr("Black out for good what every redaction mark covers"),
        "Compress (save a smaller copy)": tr("Save a copy of the document that takes less "
                                             "space"),
        "Set scale": tr("Set the drawing's scale, so measurements read in real units"),
        "Measurement summary": tr("A list of the document's measurements, with totals"),
        "Digitally sign with certificate": tr("Sign the document with a digital certificate, "
                                              "so changes after signing can be detected"),
        "Digital signature details": tr("Who signed the document, when, and whether it was "
                                        "changed after"),
        "User manual": tr("This manual"),
        "About": tr("The program's version, license and credits"),
        "Copy pages": tr("Copy the pages selected in the page list, to paste them in this "
                         "document or another"),
        "Cut pages": tr("Cut the pages selected in the page list, to paste them somewhere else"),
        "Paste pages after selected": tr("Paste the pages copied or cut after the page selected "
                                         "in the page list"),
        "Insert pages from file": tr("Insert the pages of another PDF (or pictures) into this "
                                     "document"),
        "Insert blank page after current": tr("Add an empty page, the size of the current one, "
                                              "after it"),
        "Extract pages to new file": tr("Save the selected pages as a new PDF"),
        "Show comment boxes": tr("Show or hide the boxes beside the page with the comments' "
                                 "text"),
        "Set up my signature": tr("Draw, type or load your signature, kept for signing "
                                  "documents"),
        "Set up my initials": tr("Draw, type or load your initials, kept for initialing pages"),
        "Remove security": tr("Remove the document's password and restrictions (you need its "
                              "owner password)"),
        "Clear all digital signatures": tr("Remove every digital signature from the document"),
        "Multi-place signature or initials": tr("Place your signature or initials on many "
                                                "pages at once"),
        "Apply all signature placeholders": tr("Sign or initial every signature placeholder in "
                                               "the document"),
        "Apply selected redactions": tr("Black out for good what the selected redaction marks "
                                        "cover"),
        "Delete comments": tr("Delete the document's comments and markups (you choose which)"),
        "Accepted": tr("Set the selected comment's review status to Accepted"),
        "Rejected": tr("Set the selected comment's review status to Rejected"),
        "Cancelled": tr("Set the selected comment's review status to Cancelled"),
        "Completed": tr("Set the selected comment's review status to Completed"),
        "No status": tr("Take the review status off the selected comment"),
        "Marked": tr("Mark or unmark the selected comment (a check mark only you use)"),
        "Unlock with password": tr("Open a protected document's restricted features with its "
                                   "password"),
        "Microsoft Word (.docx)": tr("Save the document as a Word file"),
        "Microsoft Excel (.xlsx)": tr("Save the document's tables as an Excel file"),
        "Microsoft PowerPoint (.pptx)": tr("Save each page as a PowerPoint slide"),
        "AutoCAD drawing (.dxf)": tr("Save the pages' lines and text as an AutoCAD drawing"),
        "Images (PNG)": tr("Save each page as a PNG picture"),
        "Images (JPEG)": tr("Save each page as a JPEG picture"),
        "Plain text (.txt)": tr("Save the document's text as a plain text file"),
        "Watermark": tr("Add a text or picture watermark to the pages"),
        "Remove background": tr("Remove a background color or picture from the pages"),
        "Sort bookmarks by page": tr("Put the bookmarks in the order of the pages they go to"),
        "Sort bookmarks by name": tr("Put the bookmarks in alphabetical order"),
        "Expand all bookmarks": tr("Open every bookmark that has bookmarks under it"),
        "Collapse all bookmarks": tr("Close every bookmark that has bookmarks under it"),
        "Bold bookmark (on/off)": tr("Make the selected bookmark bold, or plain again"),
        "Italic bookmark (on/off)": tr("Make the selected bookmark italic, or plain again"),
        "Bookmark color": tr("Choose the selected bookmark's color"),
    }


def _plain(text):
    return " ".join(re.sub(r"[^\w]+", " ", text.lower().replace("&", "")).split())


def description(name, action, shown):
    """What the command named name (English) does, in the language in use, or ""."""
    tip = (action.statusTip() or action.toolTip() or "").strip()
    keys = action.shortcut().toString(QKeySequence.NativeText)
    if keys and tip.endswith("(%s)" % keys):
        tip = tip[:-len(keys) - 2].rstrip()
    tip = re.sub(r"\s*\(([A-Z]|(Ctrl|Shift|Alt)\+[^)]*)\)$", "", tip)
    plain_name = _plain(shown)
    if not tip or _plain(tip) in (plain_name, _plain(name)):
        return _descriptions().get(name, "")
    return tip


def commands(win):
    """[(group, [(shown name, menu path, shortcut, description)])] in the menu bar's order;
    commands in no menu (panels' buttons, the Drawing tab's tools) come last."""
    from .palette import Finder
    f = Finder(win)
    by_action = {a: n for n, a in f.actions.items()}
    groups, seen = {}, set()
    for a, path in f.paths.items():         # (the menu bar's order)
        name = by_action.get(a)
        if name is None or name in seen:
            continue
        seen.add(name)
        groups.setdefault(path.split(" > ")[0], []).append((name, a, path))
    other = tr("Other commands")
    for name, a in f.actions.items():
        if name not in seen:
            groups.setdefault(other, []).append((name, a, ""))
    out = []
    for group, rows in groups.items():
        out.append((group, [(f.names.get(n, n), path,
                             a.shortcut().toString(QKeySequence.NativeText),
                             description(n, a, f.names.get(n, n))) for n, a, path in rows]))
    return out


def cad_commands(win):
    """[(name, short names, description)] of the CAD tab's commands."""
    from . import cad_commands as cc
    out = []
    for key, name in cc.names().items():
        short = sorted((a for a, k in cc.ALIASES.items() if k == key), key=len)
        a = getattr(win, "a_cad_" + key, None)
        tip = (a.statusTip() or a.toolTip()) if a is not None else ""
        out.append((name, ", ".join(s.upper() for s in short), tip))
    return out


def chapter(win):
    """The chapter's HTML (its topics are <h3>s: the CAD commands, then one per menu)."""
    e = html.escape
    parts = ["<p>" + e(tr(
        "Every command of the program, by menu, with its shortcut and what it does. Type "
        "any of them in the command palette (Help > Command palette, Ctrl+Shift+P), or, in "
        "CAD mode, on the command line at the bottom of the window: from the second letter "
        "it lists the commands whose name starts with what you typed.")) + "</p>"]
    parts.append('<h3 id="commands-cad">%s</h3>' % e(tr("CAD command line")))
    parts.append("<p>" + e(tr(
        "In CAD mode, type a command's short name or the start of its name over the drawing "
        "and press Enter. Enter on an empty line repeats the last command.")) + "</p>")
    parts.append('<table width="100%" cellspacing="0" cellpadding="4" border="1" '
                 'style="border-style:solid">')
    parts.append("<tr><th align=left>%s</th><th align=left>%s</th><th align=left>%s</th></tr>"
                 % (e(tr("Command")), e(tr("Short names")), e(tr("What it does"))))
    for name, short, tip in cad_commands(win):
        parts.append("<tr><td><b>%s</b></td><td>%s</td><td>%s</td></tr>"
                     % (e(name), e(short), e(tip)))
    parts.append("</table>")
    for n, (group, rows) in enumerate(commands(win)):
        parts.append('<h3 id="commands-%d">%s</h3>' % (n, e(group)))
        parts.append('<table width="100%" cellspacing="0" cellpadding="4" border="1" '
                     'style="border-style:solid">')
        parts.append("<tr><th align=left>%s</th><th align=left>%s</th>"
                     "<th align=left>%s</th></tr>"
                     % (e(tr("Command")), e(tr("Shortcut")), e(tr("What it does"))))
        for shown, path, keys, tip in sorted(rows, key=lambda r: (r[1], r[0].lower())):
            sub = path.split(" > ", 1)[1] if " > " in path else ""
            parts.append("<tr><td><b>%s</b>%s</td><td>%s</td><td>%s</td></tr>"
                         % (e(shown), ("<br><small>%s</small>" % e(sub)) if sub else "",
                            e(keys), e(tip)))
        parts.append("</table>")
    return "\n".join(parts)
