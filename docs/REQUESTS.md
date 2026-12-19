# Requests to keep in mind (not planned yet)

Ideas people have asked for that aren't on the roadmap. The owner decides which move into
docs/ROADMAP.md; until then they wait here so none is lost. Each entry says who asked, where,
and what the app already does toward it. Features already in the app that might come out or
be hidden are listed too (Candidates for removal or hiding).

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
- **A Slide 16:9 page size preset** in New PDF and Insert blank page (the owner, 10 Dec 2026:
  dropped from "pages of any size"): slide-making; a Custom size covers it.
- **Presentations, as an alternative to LaTeX Beamer** (a ribbon tab for templates and themes,
  new pages from a template, Xournal++-style style and content layers): making slides is a
  presentation program's job. Asked again on #179 (10 Dec 2026) as a separate slide-making app
  built on KanzonasPDF, to replace PowerPoint, Beamer, Prezi and Sozi: the same answer (the
  owner, 11 Dec 2026).
- **Math in text boxes** (Markdown with LaTeX math, drawn by KaTeX, MathJax or ziamath, kept
  editable; #179, 10 Dec 2026): a new library, and not something a typical user would miss
  (the owner, 11 Dec 2026: "No math, as it doesn't pass the test"; on 9 Dec: "I don't want to
  do math").
- **Plugins or extensions** (for the features above, so the app stays light for others; #179,
  10 Dec 2026): a plugin system is a large piece to build and keep working, and it would bring
  in only features already ruled out (the owner, 11 Dec 2026: "No plugins").
- **Links to an area of a page that zoom in on it** (#179, 10 Dec 2026: a teacher zooms into
  a figure or a part of a poster and goes back to the whole). The owner, 12 Dec 2026: not to be
  done, as it works against how the author made the document. (A PDF link can already say how
  its target is shown, and the link's maker would choose it; the app goes to a link's page and
  place and keeps the reader's zoom.) Zoom in presentation mode (1.20.5) and Back (Alt+Left)
  cover the teacher's case by hand.
- **CMYK tools** (as Acrobat Pro's print production tools: separations, ink coverage; #206,
  11 Dec 2026, asked to help the app as an Acrobat alternative, not needed by him): for
  printers' prepress, not a typical user, and they would need their own panel (the owner,
  11 Dec 2026: "No cmyk tools").
- **A pen, highlighter and fading pen in presentation mode** (#179, 10 Dec 2026): as the
  fading pen above; markups are made in the window. Zoom in presentation mode was taken
  (1.20.5).

Already in the app: Crop pages, Full screen, the laser pointer in presentation mode (L), SVG
through the Image tool, Fill opacity. Fixed: the Pen staying picked (1.18.2); Arabic in headers,
footers and watermarks (1.18.2, copied and searched as typed in 1.18.4); from #179 on 10 Dec
2026, in 1.20.5: links in presentation mode (a click turned the page), right-to-left text
starting on the left in the windows text boxes and sticky notes are typed in, and Edit text's
box growing to the right for right-to-left text. #182 item 9 (the Pen
and Pencil drop back after each stroke) is the Reuse button being off.

## Candidates for removal or hiding (the owner, 10 Dec 2026)
Features already in the app that don't pass the scope test in AGENTS.md well. Nothing here is
being removed: the owner is watching how much each one is worth ("Being overly complicated
means a bigger learning curve. That can turn people away"), and taking out a feature people
already use is the owner's decision only. Hiding (out of the ribbon, kept in a menu) is the
lighter step. The scope answers below are Claude's opinion, for the owner to weigh.

- **The Print tab** (1.8, print production): Print, Page boxes, Fix hairlines, Print check,
  Show boxes, Crop and Remove crop. Scope: (1) yes, producing PDFs for print; (2) no, a
  typical user prints with File > Print and never needs bleed boxes or hairline fixes;
  (3) no, it's a whole tab. Two "no" answers: it fails. What hiding would look like: the tab
  goes, its commands stay in the menus for the engineers and print shops who use them.
  Nothing to download goes with it: it's the app's own code.
- **Toolbar mode** (View > Ribbon unticked: the classic compact toolbars instead of the
  ribbon): (1) no, it's a second way to show the same commands; (2) no, ribbon users never see
  it; (3) it adds no button, but every new tool needs a place in both and both must keep
  working. Two "no" answers: it fails. The cost is in upkeep, not in download size. Taking it
  out would leave people who chose it with the ribbon: the owner's call, best after asking
  whether anyone uses it. MrWorldAr uses it (#217, 18 Dec 2026: he asked for its Tools bar
  to move to the sides and for the menu button there), so at least one person would miss it.
- **The Reading tab's extras**: Read aloud (the system's voices; it brings Qt's speech and
  multimedia libraries, about 3 MB on Linux), Auto scroll, and Presentation (full screen, one
  page at a time, the laser pointer). Each is about reading (1: yes) and none needs a library
  beyond Qt's own, so they pass, but narrowly: a typical user wouldn't miss Auto scroll
  (2: no), and the tab itself is one more for newcomers to look through. Full screen, the page
  layouts and Reading view on the same tab are everyday reading and not candidates.

## From MrWorldAr (issues #217 and #237, 18 Dec 2026)
The owner, 19 Dec 2026: the app is a Bluebeam, Acrobat Pro and PDF-XChange Editor alternative
for technical users (docs/ROADMAP.md, Standing decisions), and these would make it less
intuitive. None is planned. Edit objects was missing from the classic Tools bar: added in
1.23.4 (a gap, not a request).
1. **The Tools bar on the sides** of the window, in toolbar mode. Scope: (1) no, (2) no, (3)
   yes. Fails.
2. **Choosing which buttons the Tools bar shows**, as in Foxit (he uses the Pen and Pencil a
   lot and signatures seldom). Scope: (1) no, (2) no, (3) no, a customization window. Fails.
3. **The menu button (☰) in toolbar mode too**, the menu bar hidden, as with the ribbon.
   Scope: (1) no, (2) no, (3) yes, the button and View > Show menu bar exist. Fails narrowly.
4. **Document tabs, or the menu bar, in the window's title bar**, as in Chrome and Opera
   (#237). Scope: (1) no, (2) no, (3) no: the app would draw its own window frame and title
   bar buttons (Windows' snap layouts, each Linux desktop, macOS). Fails. For the room it
   wants: View > Show menu bar (Ctrl+Shift+M) with the ribbon, Collapse ribbon (Ctrl+F1), Full
   screen (F11).
5. **A color pop-up for highlights and underlines**, as in the MuPDF web viewer and newer
   Foxit: a row of colors next to a text markup just made or clicked. Scope: (1) yes, (2)
   maybe, (3) yes. Passes on paper; the owner isn't sure (19 Dec 2026, after a mock-up), so it
   waits here. Today the color is set in the Properties panel (F6).
6. **"Edit objects is young next to Foxit's"**: no particular case given. Concrete examples
   (a PDF and what went wrong) are welcome; making Edit objects mature is a priority of the
   owner's.
7. **Taken off the roadmap** (the owner, 19 Dec 2026, "drop those roadmap items": they lean
   toward presentations): **a floating toolbar in Full screen** (pen, highlighter, laser,
   eraser, next and previous; "zen mode" or "full screen with tools", MrWorldAr, #182 and
   #217), **Capture area by a freehand shape** (#218) and **a freehand eraser** (#218).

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
