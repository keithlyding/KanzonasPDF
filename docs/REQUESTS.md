# Requests to keep in mind (not planned yet)

Ideas people have asked for that aren't on the roadmap. The owner decides which move into
docs/ROADMAP.md; until then they wait here so none is lost. Each entry says who asked, where,
and what the app already does toward it.

## From MrWorldAr (issues #179 and #182, 9 Dec 2026)
An engineer who works with math and presentations, writing in Persian and Arabic. The owner
went through the list on 9 Dec 2026: Arabic and Persian in Edit text (with the capture that
couldn't be edited), the laser trail and disappearing pen, a custom ribbon tab, auto-hide
ribbon, zoom to content, reading modes, icons from symbol fonts and auto-numbered captions
moved to docs/ROADMAP.md. Still here, with where they stand:

1. **Presentations, as an alternative to LaTeX Beamer:** a ribbon tab for templates and themes,
   new pages from a template, and "better links between pages and areas" (not clear what
   beyond the Links tool: ask him). The owner is open to it without straying from what the app
   does well. Xournal++-style layers (a page style layer and a content layer) are the template
   part of this: a master slide.
2. **Pages of any size for New PDF** (16:9 for slides): New PDF offers a fixed list (Letter to
   A0, portrait or landscape); a Custom size and a Slide 16:9 preset would be small.
3. **Choose the tools shown in Full screen**: the owner likes it, not sure how. A small
   floating toolbar in Full screen (pen, highlighter, laser, eraser, next and previous) that
   fades when the mouse is still, with a list to choose its tools.
4. **Insert a PDF as a drawing on a page:** the Image tool already takes SVG (as lines, shapes
   and text); a PDF goes in only as whole pages (Insert pages from file). A PDF page through
   the Image tool would use SVG's path.
5. **LaTeX math** (and text and math mixed in a text box): may stray from the app; it needs a
   LaTeX renderer. They pointed to their own PySide6 work: https://github.com/MrWorldAr/QTexVG
6. **Clearer split between Select and Edit objects:** Select picks markups (on the page),
   Edit objects the page's own text, lines and pictures (inserted and pasted ones too). A hint
   when something is clicked with the other tool would help.
7. **Finer control in Edit objects** (each character; a letter's outline edited as in Foxit):
   outline editing strays toward Inkscape or Illustrator.
8. **Area highlight:** a rectangle with no border and a see-through fill (its Fill opacity)
   does most of it; Foxit's blends like a marker (multiply), so black text stays black. A
   preset would be small.
9. **Right-to-left interface languages** (Persian, Arabic): menus and panels right to left,
    and the translations.

Already in the app: Crop pages, Full screen, the laser pointer in presentation mode (L), SVG
through the Image tool, Fill opacity. Fixed: the Pen staying picked (1.18.2); Arabic in headers,
footers and watermarks (1.18.2, copied and searched as typed in 1.18.4). #182 item 9 (the Pen
and Pencil drop back after each stroke) is the Reuse button being off.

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
