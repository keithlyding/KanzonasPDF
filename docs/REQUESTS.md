# Requests to keep in mind (not planned yet)

Ideas people have asked for that aren't on the roadmap. The owner decides which move into
docs/ROADMAP.md; until then they wait here so none is lost. Each entry says who asked, where,
and what the app already does toward it.

## From MrWorldAr (issues #179 and #182, 9 Dec 2026)
An engineer who works with math and presentations, writing in Persian and Arabic. The owner
went through the list on 9 Dec 2026: Arabic and Persian in Edit text (with the capture that
couldn't be edited), auto-hide ribbon and zoom to content moved to docs/ROADMAP.md, and on a
second pass the same day pages of any size, the PDF as a drawing, the floating toolbar in Full
screen, the Select/Edit objects hint and area highlight. The laser trail and disappearing pen,
a custom ribbon tab, reading modes, icons from symbol fonts and auto-numbered captions went to
the roadmap too, and came back here on 10 Dec 2026 (below: outside the app's scope). Not to be done
(the owner, 9 Dec 2026): LaTeX math ("I don't want to do math. I think that's getting outside
the bounds") and editing a letter's outline (it strays toward Inkscape or Illustrator). Still
here, with where they stand:

1. **Right-to-left interface languages** (Persian, Arabic): menus and panels right to left,
    and the translations. MrWorldAr (#179, 9 Dec 2026): "its good but its not much usefull (at
    least for me)": what he asked for was right-to-left text in Edit text (done in 1.19).

### Not planned: outside the app's scope (the owner, 10 Dec 2026)
Each failed the scope test in AGENTS.md (two or more "no" answers): it would add weight and
clutter for everyone for a feature few would use. Kept here in case more people ask for one.
- **Laser pointer with a trail, and a pen whose strokes fade after a few seconds**, for
  teaching: presentation software (PowerPoint). The laser pointer in presentation mode (L)
  stays.
- **A custom ribbon tab** ("My tools", filled with commands from a list): a customization
  screen to build and keep working for few users.
- **Reading modes** (Sepia, a green "eye comfort" mode, a dark gray one): Night mode covers
  reading in the dark; each mode is another command to keep.
- **Icons from symbol fonts** (Material Symbols, SF Symbols): the font files would add to the
  download; Stamps and the Image tool (SVG) place symbols today.
- **Auto-numbered captions under pictures** (Figure 1, 2..., renumbered as in Word): a word
  processor's feature.
- **Presentations, as an alternative to LaTeX Beamer** (a ribbon tab for templates and themes,
  new pages from a template, Xournal++-style style and content layers): making slides is a
  presentation program's job. "Better links between pages and areas": asked what they mean
  beyond the Links tool (9 Dec 2026, on #179); no answer yet.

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
   whose strokes disappear after a few seconds (configurable), for teaching. Not planned
   (above).
4. **Arabic and Persian in Edit text** (adding or changing page text right to left).
5. **Finer control in Edit objects**, as in Foxit: pick each character, and a double-click on
   a character edits its outline.
6. **Clearer split between Select and Edit objects:** some things are picked with one, some
   with the other.
7. **A capture of Persian or Arabic text pastes as a picture**, not as text that can be edited
   (they think it comes from item 4).
8. **More reading colors,** as in Foxit: Sepia, a green "eye comfort" mode, and a dark mode that
   isn't black (View has Night mode today). Not planned (above).

Item 9 (the Pen and Pencil drop back after each stroke) is the Reuse button in the status bar
being off: with it on, a tool stays picked. Their 1.18.2 fix was for the Pen with Reuse on.
Items 4 and 7 may be bugs rather than requests: not looked into yet.

## Checked after #179 (fixed in 1.18.4)
The places that wrote text with the built-in Helvetica: Chinese in text boxes, callouts and
placeholders, Compare's report, the OCR text layer, and copying Arabic and Persian written by
headers, footers, watermarks and flattened text boxes. Dates were fine.
