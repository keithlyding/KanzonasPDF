# Requests to keep in mind (not planned yet)

Ideas people have asked for that aren't on the roadmap. The owner decides which move into
docs/ROADMAP.md; until then they wait here so none is lost. Each entry says who asked, where,
and what the app already does toward it.

## From MrWorldAr (issue #179, 9 Dec 2026)
An engineer who works with math and presentations, writing in Persian and Arabic.

1. **Choose the tools shown in the toolbar/ribbon** (a customizable toolbar).
2. **Right-to-left interface languages** (Persian, Arabic): menus and panels laid out right to
   left, and the translations.
3. **Area highlight:** a box of color over an area that draws attention while the text and
   lines under it stay visible (Foxit has one). Mask covers what's under it.
4. **LaTeX math:** type a formula in LaTeX and insert it into the PDF, plus a character map as
   in TeXstudio. They pointed to their own PySide6 work: https://github.com/MrWorldAr/QTexVG
5. **Dynamic right-to-left in text boxes and comments:** each line or paragraph takes its
   direction from its own text while typing.
6. **Text and math mixed** in the same text box.
7. **Choose the tools shown in Full screen** (today Full screen, Ctrl+Shift+L, hides them all).
8. **Presentations, as an alternative to LaTeX Beamer:** a ribbon tab for templates and themes
   (make one, use one, pick a theme), new pages from a template, and better links between pages
   and areas.
9. **Pages of any size**, for example 16:9 for slides. New PDF offers a fixed list (Letter,
   Legal, Tabloid, ANSI, ARCH, A4 to A0).
10. **Insert icons from symbol fonts** (Material Symbols, SF Symbols).
11. **Numbered captions under pictures** (Figure 1, Figure 2...).
12. **Auto-hide ribbon as in Microsoft Office:** Collapse ribbon (Ctrl+F1, or double-click a
    tab) already shows only the tab names and a click on a tab opens it, but it stays open
    until collapsed again; Office closes it again on a click on the page or Escape.
13. **Layers for presentations**, as in Xournal++: a layer for the page style and one for the
    content. The Layers panel already has New layer... and New markups go on; what's missing is
    making that a way to build slides.

Already in the app (told them in the reply): Crop pages (Pages tab), Full screen, the laser
pointer in presentation mode (L). Fixed in 1.18.2: the Pen staying picked after drawing over an
earlier stroke, and Arabic and other non-Latin text in headers, footers and watermarks.

## From Jlin-7 (issue #175, Dec 2026)
1. **The user manual in Simplified Chinese** (the menus are in Chinese since 1.18; the manual
   is still English for Chinese).
2. **Traditional Chinese** (zh_TW): a Taiwan or Hong Kong system gets English today.

## From MrWorldAr (issue #182, 9 Dec 2026)
1. **Insert an SVG or PDF drawing into the page** (a shape made in Inkscape, for example), for
   slides as an alternative to Beamer or PowerPoint.
2. **Zoom to content:** a zoom that leaves out the empty margins (ReadEra on Android has one).
   Fit width and Fit page fit the whole page today.
3. **For presentations:** a laser pointer that leaves a trail (as PowerPoint's does), and a pen
   whose strokes disappear after a few seconds (configurable), for teaching.
4. **Arabic and Persian in Edit text** (adding or changing page text right to left).
5. **Finer control in Edit objects**, as in Foxit: pick each character, and a double-click on
   a character edits its outline.
6. **Clearer split between Select and Edit objects:** some things are picked with one, some
   with the other.
7. **A capture of Persian or Arabic text pastes as a picture**, not as text that can be edited
   (they think it comes from item 4).
8. **More reading colors,** as in Foxit: Sepia, a green "eye comfort" mode, and a dark mode that
   isn't black (View has Night mode today).

Item 9 (the Pen and Pencil drop back after each stroke) is the Reuse button in the status bar
being off: with it on, a tool stays picked. Their 1.18.2 fix was for the Pen with Reuse on.
Items 4 and 7 may be bugs rather than requests: not looked into yet.

## Checked after #179 (fixed in 1.18.4)
The places that wrote text with the built-in Helvetica: Chinese in text boxes, callouts and
placeholders, Compare's report, the OCR text layer, and copying Arabic and Persian written by
headers, footers, watermarks and flattened text boxes. Dates were fine.
