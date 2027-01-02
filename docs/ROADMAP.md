# KanzonasPDF roadmap

The order of work and the owner's decisions. Read it before starting a feature; update it when
a decision changes or a piece of work lands. Details of each version are in
[CHANGELOG.md](../CHANGELOG.md); plain-language notes in [RELEASE_NOTES.md](../RELEASE_NOTES.md).

## Done
- 0.44-0.60: OCR (PDF-XChange-style dialog), Edit objects (move, resize, delete a page's own
  pictures and shapes), backgrounds.
- 0.70-0.80: the Markup tab, measuring with snapping (to objects, the page, the grid).
- 0.90-0.95: Edit text in place; KanzonasPDF's own Print window; a document in its own window;
  command palette and night mode; Compare documents (text, word by word, or drawing overlay);
  editing text on scanned pages.
- 1.0 (Oct 2026): the first full release.
- 1.1-1.4: Enhance thin lines; File > New PDF; links on anything; paragraph editing.
- 1.5: Spanish (the whole app and manual); Update now installs for installed copies.
- 1.6: mouse modes (Select, Hand, CAD) and CAD mode's AutoCAD-style commands.
- 1.7: Linux (AppImage), with desktop integration and self-update.
- 1.8: print production (Print tab: page boxes, hairlines, preflight check, crop marks); the
  PDF tag on the icon. 1.8.2: the logo set in real fonts, matching KanzonasCAD's.
- 1.8.3: the random editing battery (thousands of edits with undo, redo and saves, checked after
  every step; a short run on every build).
- 1.9 (Nov 2026): File > Scan (eSCL, WSD, WIA, SANE, the printer's panel, a watched folder; the
  owner's priority, for the owner's Dell E525w); styled words in Edit text; Dimension and Legend markups;
  Replace pages; Save as PDF/A and Check PDF/A; the page scale shown, with a scale bar; macOS
  (Apple silicon, unsigned); then a break-it battery (text, markups, scanning and redaction).
- 1.9.1: text editing, from the owner's use (8 Nov: "Editing text is a pain... I can't copy a
  text box and move it elsewhere"): Properties' Bold, Italic and size change the selected words
  while editing; what Add text writes is remembered as one block (a /KZText marked-content
  marker holding numbers only, never the words, so redaction can take them all) and Edit text
  opens all of it; Edit objects copies, cuts, pastes and duplicates the page's text with its
  styles, also into another document. Then (owner, 8 Nov) the page's own pictures and shapes
  copied, cut and pasted to another page or document, and CAD mode's Move and Copy (and a
  selection dragged) across pages: pasted into another document, content drops its layer
  membership (that document doesn't have the layer). Also from the owner's use: the editing
  box no bigger than its text (small text typed enlarged with a true-size preview), and printed
  lines no longer faint (Dark thin lines in the Print window).
- 1.10 (chosen by the owner on 6 Nov 2026; each feature on its own branch, brought up to 1.9.1
  and merged together, then the full checks, long batteries and a break-it battery): smart
  forms (calculations, formats and validation from Acrobat's standard calls, never running
  JavaScript; a percent field reads a bare 25 as 25%, owner, 6 Nov); comments review (replies,
  statuses, XFDF/FDF checked against Apache PDFBox's reader and Acrobat's files, as Adobe's
  copy of the specification couldn't be fetched); accessibility (Check against PDF/UA,
  Auto-tag, alt text, reading order; tags kept in step with every edit; redaction takes out
  alt text); batch processing (Search & redact applies by default, owner, 6 Nov; mark only
  says nothing was removed and names files -marked; the single-file commands' own redaction
  and OCR); bookmarks from headings, tags or sheet numbers and Insert table of contents;
  reading comfort (Full screen, Presentation, page layouts, Reading view, Read aloud with the
  system's voices, Auto scroll; the builds leave out Qt's multimedia backends and FFmpeg).
- 1.10.1: links to other files found again when an index was made on another computer or its
  folders moved (the owner's drawing index, 9 Nov).
- 1.11 (owner, 11 Nov, from the first outside tester's issue #82 and the owner's own use):
  markups anywhere in the gray around a page (the gray works as it always has; a page with
  markups beside it gets just the room they need; Review > Show markups on the page / outside
  pages; Fit page and markups; printed only when asked, on the same sheet or on an extra
  sheet at scale; other PDF programs don't show them, so Sanitize and Remove hidden
  information take them out); Pages > Add space around page (real page, everything staying in
  place); what's drawn stays selected and Set as Default; opacity on pictures and captures
  fixed; the front document tab marked; PyMuPDF 2.1 (MuPDF 1.28.6; issue #80; the owner chose
  to take it with this release, not 1.10.1). Bluebeam's own manual and forum were read for
  how it does these (support.bluebeam.com and community.bluebeam.com are allowed in the
  environment).

- 1.11.1 (owner, 11 Nov, from the owner's use): dragging a page in the Pages panel scrolls the
  list near and past its top or bottom, so a page can go anywhere in a long document; Create
  PDF from images and Combine files can recognize the text on the pictures (OCR) and save it.
- 1.12 (owner, 11 Nov, after a Bluebeam Revu screenshot from a colleague: "add all of the
  features except Studio", "all in one release"; grouping and layers also asked for in issue
  #82): View > Rulers and the pointer's position and page size on the status bar, with a Reuse
  switch; Split view side by side or top and bottom, any open document, Sync by page number or
  by the pages in view; Arrange > Group / Ungroup (the standard PDF group) and Flip; markups on
  layers (the PDF's own optional content: a layer new markups go on, moved between layers,
  the Markups list's Layer column and filter); Spaces (named areas; the Markups list's Space
  column and filter); Sets (several PDFs browsed as one in the Sets panel, by sheet number
  and title, Next / Previous sheet across files, Combine to one PDF). The random battery now
  groups, flips, moves markups between layers, hides layers and draws spaces; it found that
  Duplicate pages gave a page with nothing tagged and its copy the same StructParents key
  (in 1.11.1 too), fixed.
- 1.12.1 (owner, 12 Nov): in CAD mode a drag from the selection moves it (with the four-way
  arrow over it); the Select tool's pointer is the arrow (the text cursor only with text tools
  and where text is typed); Pages > Insert pages from file can recognize the text of the
  pictures inserted (OCR), as an option.
- 1.15.8 (owner, 18 Nov: "When I'm selecting text (not in cad mouse), the cursor is a hand
  instead of the text cursor"; "The cursor should be the pointer arrow until it browses over
  text"): the 12 Nov "no text cursor" holds in CAD mode only. In the Standard and Hand modes,
  Select and the Hand are the arrow, the text cursor over text, and the Hand selects text by a
  drag from it, as Acrobat's does (a drag elsewhere moves the page, with the closed hand;
  Preferences > Mouse, Hand can switch that off, and the Hand is the open hand again). In the
  Standard (Select) mode nothing drags the page ("When in select mode, the hand should not
  drag the page"): the Hand picked there is Select; the held wheel moves the page.
- 1.15.9 (@cloydcc-dev's issue #107, the owner's choices of 19 Nov): Count set up in
  Properties (Group, New count, Layer, the next number); Keep the numbers in order, on by
  default (a delete or a move to another group renumbers the group); a marker's group and
  number changed in Properties (the Markups list stays read-only); placed Count markers
  aren't selected, so Properties keeps the tool's settings while clicking. Then (the same
  day): each New count its own color, a group picked again its markers' look, and a group's
  gaps or repeats said in Properties with Renumber beside it.
- 1.15.10 (owner, 19 Nov): **the Hand only views** ("I want the hand to always show no matter
  what. Selecting text or objects while in hand should not be doable. Hand is like a view only
  type thing"), replacing 1.15.8's Hand that selected text and 1.12's that selected markups:
  always a hand (the pointing hand on a link), never selects or edits, follows links (also
  under a markup) and fills forms, a view-only right-click menu; Space held drags the page with
  any tool. Back / Forward across documents (Alt+Left / Alt+Right, beside Undo and Redo, View >
  Go to, the right-click menu); Ctrl+middle-click a link: a new tab (view only) or the split
  view, asked once; links to turned pages and through named destinations land where they say.
- 1.15.11 (owner, 19 Nov: "Can ctrl+w close the tab (and ask to save if needed)?"): Ctrl+W
  closes the tab, Ctrl+F4 still does; unsaved changes are asked about first.
- 1.15.12 (owner, 20 Nov: "I was in the middle of drawing a polygon and had to zoom. The whole
  shape moved on me"): a zoom while drawing keeps the points clicked so far on the page.
  And Shift while dragging a polygon's corner keeps both its sides straight ("to make them
  connect straight and at right angles").
- 1.15.13 (@cloydcc-dev, issue #107, 21 Nov): a selected Count marker shows a box (its outline
  was a box of no size under its dot). Shipped before the Scan window fix (then 1.15.14), by the
  owner's rule: an outside issue's fix ships first.
- 1.15.14 (owner, 21 Nov: the old Windows test crash, "let's try to identify that bug and fix
  it"): the Scan window's worker threads only queue their answers (no Qt signal from a
  worker thread: one sent while the window was deleted crashed).
- 1.15.15 (owner, 21 Nov): numbered dots: a dot just placed isn't selected (Properties keeps the
  tool's settings, as for Count); the number inside a filled dot takes the text color chosen; Dot
  is named Numbered dot, its tooltip pointing to Count for counting.
- 1.15.16 (owner, 21 Nov: "raise it to 100"): undo keeps the last 100 steps (30 before); the
  manual says when Undo runs out, no message ("It's a normal thing for undo to run out").
- 1.15.17 (owner, 22 Nov: "If we know about a bug, we need to fix it"): Python's garbage
  collector runs only on the main thread (gc_main.py): a collection on a worker thread deleted
  closed windows off their own thread (a crash).
- 1.15.18: only documents open in a tab count in the page list's thumbnail cap (1.15.17's
  build on main failed on it and wasn't published; its notes come with 1.15.18).
- 1.15.19 (@cloydcc-dev, issue #120; the owner, 22 Nov: yes, on the View tab): View > Show
  line weights; off, every line drawn thin on screen (line_weights.py). And (the owner: "let's
  add that too") Properties > Line width for the page's own lines. The owner replies on #120
  once it's out and checks it's what he asked for.
- 1.15.20 (the random battery, seed 13): text written again (Text color, moved, Edit text)
  uses a copy of its font that draws its letters, not one Save cut down to other letters.
- 1.15.21 (owner, 22 Nov: "Almost how Microsoft does it"; "all of them but as one release"):
  lines' Start / End arrowhead, Middle arrow and Line style in Properties, for markups and the
  drawing's own lines (with their Line color and Fill color there too). Its fixes (the
  owner, 22 Nov): Line width's arrows and typed values, and Rotate by showing how far it
  turned instead of going back to 0.
- 1.16 (the owner, 22 Nov: "All non-markup edits need to be in the properties panel ... there
  needs to be a way of differentiating whether what's being edited and added is a markup vs a
  document change"; on the proposal: "Do what you think is best"): Properties and every
  tool's tooltip say Markup or Page content; the page's text selected in Edit objects has
  Font, Font size, Bold, Italic, Underline, Strikethrough, Text color and Text background in
  Properties, and so does the open Edit text / Add text box; Text background is the words
  highlighted in the page itself (each word's own style), as against the Highlight markup.
  Decided against a separate Edit ribbon tab: the Markup tab already holds only markups,
  and the tags and tooltips say which is which.
- 1.16.4 (the owner, 23 Nov): **Fill opacity** apart from the outline's and text's (the fill
  drawn in its own graphics state in the markup's appearance, so other viewers show it);
  **Arrowhead size** (25% to 500% of the size the line's width gives; MuPDF's ends scaled in the
  appearance, the PDF's line endings kept); **grouping the drawing's own objects on big CAD
  sheets**: across layers (each object keeps its layer inside the group), shown as one group,
  and fast (the owner's 174,000-object sheet: 4.6 s to under half a second). The arrowheads of
  the drawing's own lines (Edit objects) kept their size until 1.17.
- 1.16.4 (the owner, 23 Nov: "when making custom colors, a recent or currently used colors
  section"): one color picker for every color in the app (`kanzonas/color_picker.py`): Qt's own
  color dialog inside a small dialog, with a Recent row (the last 12 colors picked anywhere,
  kept in the settings) and an In this document row (the colors of the open document's
  markups, read from the markups only, when the picker opens, without loading pages). A
  small dialog around Qt's rather than Qt's dialog with a strip added: the system's dialog
  (macOS's color panel, GTK's) can't hold the rows, and Qt's own custom color slots are the
  user's to keep.
- 1.17 (the owner, 23 Nov: "the side panels must be able to show several at once, on the
  right and on the left, stacked, with handles to resize"): every panel (Pages, Bookmarks,
  Layers, Objects, Sets, Properties, Tool chest, Markups list) is a Qt dock widget of its own
  (`kanzonas/side_panels.py`), no longer Bookmarks, Layers, Objects and Sets as tabs inside
  Pages: stacked on either side with QMainWindow's handles, dragged by the title (or moved
  from the title's right-click menu) to the other side, kept with saveState (LAYOUT_VERSION 2;
  a layout 1.16 saved is still read). Dock widgets rather than our own splitters: Properties,
  Tool chest and the Markups list were dock widgets already, and Qt gives the handles,
  dragging, tabs and the saved layout. Panels don't float (one left on a monitor that's gone
  would be lost). The panel strip has an icon for each panel; a pulled-out window starts with
  the panels of the window it came from.
- 1.17 (the owner, 23 Nov: the markup shapes stay markups; drawing that isn't a markup gets a
  tab of its own): the **Drawing tab** (`kanzonas/drawing.py`): line, arrow, polyline,
  polygon, rectangle, ellipse, circle, arc, cloud and pen drawn into the page's content stream
  (with the markup tools' clicks, previews, snapping and CAD click-click; each tool's own
  style in Properties), on one layer, the optional content group "KanzonasPDF drawing", so the
  Layers panel hides it and Edit objects selects, restyles, groups and reorders it as the
  drawing's own lines (the stacking order commands now keep an object's layer; a frame clip
  holding all of them no longer stops grouping them). Told apart from markups by its tab, its
  layer, an orange selection and Properties' Page content tag. **Convert to drawing** (the
  Drawing tab, a markup's right-click menu) draws shape and line markups into the page as
  their appearance draws them, one undo step; measurements, notes, stamps, text and
  highlights stay markups.
- 1.17 (the owner, 23 Nov: "in cad mouse mode, the mouse clicks need to function like a cad
  mouse. No clicking and holding for anything"): CAD mode works by click, move, click
  (`kanzonas/cad_grips.py`), replacing 1.12.1's drag of the selection: a click on what's
  selected picks it up and the next click puts it down; a click on a grip (a markup's
  handles and line ends, the box around several items, the drawing's objects' handles and
  round turning handle) makes it hot until the next click; the Pen draws from one click to
  the next, and Highlight and the other text tools mark from one click to the next; a press, drag and release is a click and a move everywhere (selection box,
  shapes, a Dimension's points). Escape or a right-click puts it back; one undo step each;
  the middle button still pans; a distance typed on the command line moves the picked-up
  selection that far toward the pointer (AutoCAD's direct distance entry). The lasso, which can only be held, is off by default; the
  Click, move, click option (Preferences > Mouse) off gives the drags back. The Standard and
  Hand modes are unchanged. Not changed in CAD mode: Edit text's drag of a line, the form
  field tools and a signature's box (a click does what's needed there without holding).

- 1.17 (the owner, 23 Nov: "add leaders to callouts"): a callout's **leaders** (right-click >
  Add leader, Remove leader): PDF gives a callout one leader (/CL), so the others are drawn in
  its appearance, each to the middle of the box's nearest side with a copy of the first one's
  arrowhead, and kept in KZProps; other viewers show them, and a program drawing the callout
  anew from its settings shows the first only. **Arrowhead size** for the drawing's own lines
  and the Drawing tab's lines too, kept in the line's /KZHeads marker.

- 1.19 (issue #182 items 4 and 7, #179 item 5, MrWorldAr; the owner, 9 Dec 2026: "Let's fix
  those two bugs"): **Arabic, Persian, Urdu and Hebrew** in Edit text (changed and new text), text boxes
  and callouts, laid out by MuPDF's own layout (joined letters, mixed text in order) and read
  back through each font's own shaping rules, so it copies, searches and opens in Edit text as
  typed (right_to_left.py). **Direction is automatic and out of sight** (the owner: "I don't
  want to make this clunky for traditional users. I kind of want it to not really even be
  known about by people who would never use it"): each paragraph takes its direction from its
  first letter that has one, so Western text behaves exactly as before; no button or setting
  in the ribbon. The only override is Right to left in Edit text's right-click menu, shown
  only for a paragraph with such letters.

- 1.19.1 (MrWorldAr, #179; the owner, 9 Dec 2026: "Yes on area highlight"): **Area highlight**,
  a box highlighted as with a marker (a rectangle with no outline, its color multiplied with
  the page), so black text in it stays black.

- 1.19.3 (the owner, 10 Dec 2026: "Help file needs to have clear headings, sections,
  numbering, etc. it should also have some pictures... it needs to stay easy to read"; the
  owner chose template A, blue numbered headings and a pale yellow tip box, with a colored
  "Tip:" label): the **help window** (help_window.py) shows one chapter at a time, its topics
  numbered (12.1, 12.2...) with their shortcut in keys and where to find them; a contents tree;
  search listing every place found, Enter and Shift+Enter going through them; Back and Forward;
  a remembered text size; pictures drawn by the app itself (the live ribbon's groups, its icons,
  sample pages made with MuPDF in help_pictures.py, never a screenshot of a real document).
  An **All commands** chapter is made from the menus and CAD mode's command list
  (command_help.py; the owner: "all the commands for cad mode and the command palette need to
  be listed together with a description"), so it can't fall behind. The chapters are being
  rewritten in the new style one at a time (the owner: "one chapter at a time"); Text markup
  and comments was first, Getting started and Moving around next (1.19.5), and every other
  chapter in 1.19.6 (the owner: "Just knock the whole thing out"). The window itself is Kanzonas-Site's (the owner, 10 Dec
  2026: "Template lives here. Contents stay in the respective chat sessions and their repos";
  then one shared window file for every app), copied in unchanged by tools/update_help.py,
  with wider line spacing than the first draft (the owner: "the lines are spaced way too
  tightly"); the manual and what the window shows are this app's own, and every change to
  the help is checked with the Kanzonas-Site session before it merges (AGENTS.md).
- **Scanned pages in Edit objects and CAD mode** (1.19.9; the owner, 10 Dec 2026: on a scanned
  and OCR'd document "it doesn't highlight like it used to. I can't click on things either. I
  can only double click. And my lasso select doesn't work at all"). The recognized text (OCR:
  invisible text lying on a picture) is the page's text there: hover, click, box and lasso take
  it. Moved or deleted without the scan's picture it goes through Edit text's scanned-line path
  (the words in the picture covered, written again to match); with the picture it goes along
  as it is; its look isn't restyled there. Other invisible text (a CAD line font's searchable
  copy) is still left out.
  Edit text on scanned lines (same release, the owner: "it doesn't do a great job of matching
  size of text"): the size comes out right also when the OCR lost the spaces between words,
  and grain on the paper no longer makes regular letters bold; a click on recognized words
  with Edit text selects them.
- **Export to Word of scanned pages** (1.19.10; the owner, 10 Dec 2026: "export to word only
  exports it as pictures of each page"). A scanned page with recognized text is rebuilt before
  pdf2docx reads it: its lines written to show in the font matched to the scan, its ruled
  tables as lines (a Word table), its logo and signature as pictures. Turned pages keep their
  text in Word (they lost it, printed ones too). With it: OCR puts back the spaces between
  words the engine drops; condensed scanned letters (a date stamp) are written narrowed at
  their own height; stretched text keeps its stretch when written again. Still rough: pdf2docx
  lays out a header's lines its own way, and short lines of digits can come out the wrong
  weight.

- 1.20 (the owner, 10 Dec 2026: "If we can make this bullet proof, we can headline this
  feature"): **Export to Word of scanned pages** holds up on real forms and letters: bold and
  italic word by word, underlined headings, a form's lines to write on as underscores (beside
  a label, a signature's line over its label, a date's __/__/__) and its check boxes as box
  characters. On a scanned state citation: pictures 57 to 6, recognized words kept 98.4% to
  99.9%. With it, **updates follow the shared standard 2.0** from Kanzonas-Site (first start
  of the day and 8 AM; a check that can't reach GitHub says so, with Try again). Next:
  **Export to PowerPoint with editable text** (the owner: "can you also do export to
  PowerPoint?"): each slide the page without its text as a picture, its text as text boxes
  matched the same way.
- 1.19.8 (MrWorldAr, #179; on the roadmap since 9 Dec 2026): **auto-hide ribbon** as in
  Office. With the ribbon collapsed, a click on a tab opens it, pushing the page down (not
  over it), until a command is used, the window is clicked elsewhere (that click goes no
  further, so it can't land where the page was a moment before) or Escape is pressed; a
  double-click keeps it open. Double-clicking a tab to collapse the ribbon never worked (the
  press Qt sends after a double-click opened it again at once), fixed with it.

- 1.20.8 (MrWorldAr, #179; on the roadmap since 9 Dec 2026): **Fit content** (View menu, the
  zoom box's list, Ctrl+3 as Acrobat's Fit Visible): the zoom fits what is drawn on the page in
  view, leaving out its empty margins, and keeps fitting as Fit page does. What is drawn is
  found in the page's own render (a white background and blank paper are left out; shown
  markups count): 0.06 s on a 60,000-line sheet already drawn, 1 s when it must render it.
  No ribbon button (the scope test).
- 1.20.9 (the owner, 12 Dec 2026, a valve's manual made with InDesign): **Export to Word of
  pages made by a program**: drawings come in as pictures with their labels on them (one was
  lost before), signs from a font of signs (circled numbers, Wingdings) as small pictures of
  them, and tables told apart only by shaded rows as Word tables. Still rough (pdf2docx): a
  page in two columns comes out as a borderless grid, and a page number placed by a large
  gap above it can spill onto a page of its own when the text comes out longer in Word's
  fonts.
- 1.20.11 (faded-indigo, #212, 13 Dec 2026; the owner, 13 Dec 2026: "Do the document
  properties please also"): **Document properties** (File menu, no ribbon button: the scope
  test passes it on all three questions). The title, author, subject and keywords to change,
  one undo step, written into the document information and into the XMP metadata when the
  file has some (a PDF/A file has to keep both the same); below them what the file is (size,
  pages, page size, PDF version, the programs that made it, its dates, its protection, PDF/A,
  tagged). Batch processing's Set document properties still does many files at once.
- 1.20.13 (MrWorldAr, #179, #217, #218; the owner, 15 Dec 2026: "Fix the bugs, add ctrl+tab
  and ctrl + shift + tab, equalize tab sizes, add a fit to width and a fit to content ... Change
  cad mode to something different. In most apps, f11 is full screen ... Add the line-height
  setting"):
  - **Fit to width, Fit to page, Fit to content, Fit to page and markups**: the fit commands'
    names (the owner: "they need to be called fit to width, fit to content, fit to page,
    etc"), all four at the end of the zoom box's list on the bottom bar, no new buttons (the
    owner, 15 Dec 2026: "No don't add buttons. Use the same format as what's already in the
    bottom right"). **Fit to content** now fits the content's width (the side margins left
    out, the place on the page kept), as ReadEra's and Acrobat's Fit Visible: "The contents'
    width" (the owner). Spanish keeps Ajustar página (Ajustar a página is Snap to page).
  - **F11 is Full screen** (Ctrl+Shift+L still works), **F2 the CAD mouse** (the owner:
    "Don't take up a hot key that is commonly used in adobe or a web browser for something
    else that is regularly used by people"). Saved shortcuts follow the renamed commands.
  - **Ctrl+Tab and Ctrl+Shift+Tab** go to the next and previous tab; every tab is the same
    width, a long name shortened in the middle. **Ctrl+=** zooms in too.
  - **Half-screen**: the bottom bar hides its least needed parts in a narrow window (the
    window's narrowest went from 951 to under 500 pixels), so Windows can snap it to half a
    laptop's screen.
  - **The * clears** when undo or redo goes back to where the document was saved or opened.
  - **Right-to-left text written by the app is one block again** in Edit text (each line
    opened as a box of its own: its rows are drawn as forms, which the block's marker didn't
    count as letters, and they end on the right).
  - **Line spacing** for text boxes and callouts (Properties): single as before; other
    spacings are laid out from rich text, as right-to-left text already was.
- 1.20.14 (MrWorldAr, #182; the owner, 9 Dec 2026: "I like the hint idea as a first step for
  edit vs select"): **a hint between Select and Edit objects**. Outside CAD mode, a click with
  Select on the page's own lines or pictures (not its text, which Select selects), or with
  Edit objects on a markup, says in the status bar which tool picks it
  (DocumentView.hint_other_tool, through the cached hit indexes: one lookup per click).
- 1.20.15 (MrWorldAr, #179; the owner, 9 Dec 2026: "I do think we should allow for changing
  the page size", "Resize should be able to change pages that already exist"): **Pages > Page
  size...** gives the pages chosen a paper size or a custom width and height, the drawing kept
  where chosen (Keep the drawing at: center, a corner or a side), with nothing scaled, as the
  dialog says: a bigger page gets space as Add space around page gives (page_space.add_space),
  a smaller one is cropped (Remove crop shows the rest again). **File > New PDF** takes a
  custom width and height (in, mm or pt), remembered and offered in Preferences. Insert blank
  page stays one click with the current page's size, then Page size changes it (a size
  question on every Insert blank page would slow the usual case); no Slide 16:9 preset (the
  owner dropped it on 10 Dec 2026, as slide-making). In the random battery (op_page_size).
- 1.24 (the owner, 28 Dec 2026: "automatically add certain properties if they don't exist.
  And even offer to overwrite them", "determine like, oh, this is a receipt ... or this is a
  business card because look at the size"; a middle-number release, his call): **Fill in
  document properties**. File > Document properties... > Fill in (a button in that window,
  not on the ribbon) suggests a title from the first page, the author from Edit > Author name
  for markups, and the kind of document as a keyword; junk is replaced, real values are kept
  and offered. Batch's Set document properties: fill in only what's missing or replace, the
  same suggestions, and a review list before saving. The kind is told by rules (page size and
  words), never a model or a new library; it suggests nothing when unsure. Showing the
  properties in File Explorer (a property handler next to the thumbnail one) is not built: it
  waits on checking whether Windows reads property handlers registered for one user only
  (the just-me install), as the Preview pane handler found it doesn't for Outlook.
- 1.24.1 (the owner, 30 Dec 2026: "Once I use form fields, can I flatten what I wrote in
  them?", then "Yes, fix the manual and add the fields-only choice"): **Document > Flatten...**
  offers Form fields only (markups stay markups) beside Markups and form fields, for all pages
  or the current page (the other pages' fields stay fillable). A choice in the existing window,
  no new button. The manual's Flatten section now says it flattens form fields too.
- 1.24.2 (#253, @Stab-Rabbit-coding; the owner asked for it on 30 Dec 2026): **Print** gets
  Custom scale beside Fit to paper and Actual size, with a percent box (two decimals): the page
  prints at exactly that size, centered and never fitted, cut where it doesn't fit. A choice in
  the existing Size list, no new button.
- 1.25 (the owner, 1 Jan 2027: "Apparently there's a Deb distro out there. I think we need to
  make one"): a **.deb package** for Debian, Ubuntu and Linux Mint beside the AppImage, with the
  same program files; in the applications menu, updated by Update now through apt-get (pkexec
  asks for the password). Also fixed: the AppImage doesn't need libfuse2 (FUSE 3 only). Later,
  if asked: an apt repository (system updates would include KanzonasPDF), which needs a signing
  key kept as a repository secret.
- 1.25.1 (#250): security update, Pillow pinned to 13.1.0 (it was unpinned, so builds took the
  newest; 1.25 had 13.0.0 with CVE-2026-137940).

## Next
The owner sets this list; nothing below is promised until it's here.
- **From MrWorldAr's ideas** (issues #179 and #182; the owner, 9 Dec 2026, moved here from
  docs/REQUESTS.md; not scheduled). On 10 Dec 2026 the owner moved five back to
  docs/REQUESTS.md, as failing the scope test in AGENTS.md: the laser trail and disappearing
  pen, a custom ribbon tab, reading modes, icons from symbol fonts and auto-numbered captions.
  - Done in 1.20.8: **Fit content** (Ctrl+3), a zoom leaving out the empty margins (the
    owner, 11 Dec 2026: "I'm good with adding zoom to content").
  - Done in 1.20.5 (#179, 10 Dec 2026): links work in presentation mode, with Alt+Left and
    Alt+Right; zoom in presentation mode (the owner, 11 Dec 2026: "If they show a pdf in
    fullscreen, it would be nice if they could control minor things"); right-to-left text
    starts on the right in the text windows, and Edit text's box grows to the left for it.
  - **Auto-hide ribbon** as in Office: Collapse ribbon (Ctrl+F1) opens a tab on a click, and
    it closes again on a click on the page or Escape.
  - **Paste or insert a PDF as a drawing on a page** (the owner: "Let's add the pdf paste"): a
    PDF page placed through the Image tool or pasted, as SVG is today (lines, shapes and text
    of the page, not a picture of it).
- **Takeoff and quantity surveying** (the owner, 23 Nov 2026: estimators and quantity surveyors
  are a key audience, pdf.kanzonas.com/pdf-takeoff-software). Seven pieces, in this order, each
  its own release following AGENTS.md, each measured at scale (thousands of markups) against
  the speed budgets and put in the random battery where it changes markups. When one is
  released the owner is told, so the website session can update that page (its "What it
  doesn't do" list says counting is by clicking and that it doesn't price). Already there
  before them: the scale tools, Length, Polylength, Area, Perimeter, Volume (area x depth),
  named Count groups, Spaces, Legends and the Measurement summary with CSV export (one row a
  kind and Count group; none of the seven below was there, in part or whole).
  1. **Cut-outs in areas** (1.16.1): openings taken out of an Area or Volume (a stair shaft, a
     window, a column); it shows the net value, the summary and legends total net. Kept in
     the markup itself (KZProps geom "holes"), drawn as holes in its appearance (even-odd
     fill), so they move, copy, undo and save with it and other viewers show them.
  2. **Excel export of the takeoff, grouped** (1.16.2): the Measurement summary to .xlsx (openpyxl,
     lazily), grouped by sheet, by Space and by Count group or kind, with quantities, units
     and subtotals; CSV stays. The start of a bill of quantities.
  3. **Wall area from a length** (1.16.3): a Height on Length and Polylength (as Volume's Depth),
     showing length x height as well (drywall, paint, insulation, masonry).
  4. **Drops on runs** (1.16.3): vertical lengths (drops, rises) at chosen points of a Polylength,
     counted in its total, shown on the markup and in the summary (conduit, wire, pipe).
  5. **A quantity per count, and waste** (1.16.3): items per counted item with their own units ("each
     fixture = 2 boxes + 1 whip"), and a waste or extra percentage for a group or
     measurement; the summary and the Excel export show counts and resulting quantities.
  6. **Slope for roof areas** (1.16.3): a pitch on an Area (6:12, or degrees) turning the plan area into
     the sloped area.
  7. **Find similar symbols** (1.17, as Bluebeam's VisualSearch): one symbol picked, its matches
     found on the page or the whole set and placed as Count markers in a group, for the
     user to check before keeping. Last, the hardest: fast on big sheets, with no worker
     thread touching the document.
- **1.14.1: thumbnails and the Preview pane in Windows File Explorer** (owner, 13 Nov:
  "when I look in a folder, it doesn't just show a bunch of KanzonasPDF icons"; "Yes, do both
  thumbnails and preview pane"). KanzonasPDFShell.dll (shell_ext/): a C++ thumbnail handler
  and preview handler drawing with PyMuPDF's own MuPDF (its mupdfcpp64.dll, so PyMuPDF's
  security updates cover it), registered by the installer with the PDF entry (KanzonasPDF's
  ProgID only: thumbnails show when KanzonasPDF is the default PDF app; not the portable
  versions), run by Windows outside Explorer, tested on the Windows build machine.
  **Preview pane changed in 1.15.7** (owner, 16 Nov: Outlook classic said "This file cannot be
  previewed because there is no previewer installed for it"; "I want whatever option makes it
  just simplistic for people who don't know computers very well"): Outlook lists only
  previewers registered for the whole computer, and installs are for one user by default, so
  KanzonasPDF's own Preview pane handler is no longer registered; Windows' own PDF previewer
  shows previews in Explorer and Outlook, as before 1.14.1. Thumbnails stay KanzonasPDF's.
- **Releases** (owner, 12 Nov): a day's notes go into as few releases as practical, but a
  release isn't held for the evening ("I don't want to wait until tonight"); a critical fix
  goes out at once. Outside contributors (@hamishpoole-hill-ctrl's suggestions, issue #82;
  @fexxdev's PRs) come in before our own work of the same day (owner: "Let's get that in
  there before our stuff"), and are credited by GitHub handle only (README, release notes).
  **Merge when green** (owner, 19 Nov, after issue #107's fix took all day: "I agree with both
  of your suggestions. Please do this going forward"): an agent's own pull request is merged,
  and so released, as soon as its checks are green on GitHub and it merges cleanly, unless the
  owner has said to hold it; the owner is told each time. **An outside issue's fix ships
  first**: the fix for what was asked goes out on its own as soon as it's ready, and further
  ideas (the owner's or an agent's) follow in a later release the same day, not in the same one.
- **1.15: colors of the page's own content** (owner, 12 Nov: "Need a way of changing text's
  color and changing the fill color of an object", "Both"; on hold, then asked for on 14 Nov):
  Edit objects / CAD mode > right-click > Line color..., Fill color..., Text color... (Edit
  text already colored single words through Properties). With it, a version never published
  has its notes carried into the next release (owner, 12 Nov; tools/release_notes.py).
0. (Done in 1.19.4: **Redo lost after undoing Auto bookmarks**, found by the random battery,
   seed 31, in 1.10, and again as issue #185, seed 2026120902. The state MuPDF kept in memory
   was its "dirty" flag on a form field whose value it had set: an undo brought the field back
   with the flag, and loading its page drew the field's appearance again, which dropped every
   step to redo. `undo_journal.settle_fields` clears the flag after every undo and redo.)
0. **From the first outside tester (issue #82, @hamishpoole-hill-ctrl, 11 Nov; owner: "good ideas"):**
   - (Done in 1.12: grouping markups and markups on layers.)
   - (Done in 1.11: markups anywhere in the gray, for his use: "plans that are spread across
     multiple sheets back together for review".)
   - **The Mac download not installing** for a colleague of his: asked for the Mac's model,
     macOS version and the message shown (Apple silicon and macOS 14.4 or newer only; not
     signed by Apple yet, so Privacy & Security > Open Anyway the first time).
1. **French, German and Portuguese** (the app and the manual), next now that 1.12 is out
   (owner, 11 Nov: the Bluebeam features first, so their words are translated once; set as
   next on 6 Nov).
2. **Export to Markdown** (owner, 12 Nov: "let's just add it to the roadmap"; not scheduled):
   File > Export to > Markdown, next to Word, Excel and PowerPoint: a document's text with its
   headings, lists, tables, bold and italics as a plain .md file, the way people feed documents
   to AI tools or paste them into notes and wikis. PyMuPDF's companion `pymupdf4llm` does the
   conversion (AGPL, as PyMuPDF; imported only when used, as the other exports). For text
   documents; drawings have little to give, scanned pages need OCR first.
3. **Code signing** for the Windows downloads: done in 1.17.16 (Azure Artifact Signing; see
   CODE_SIGNING_POLICY.md). A macOS signature waits for an Apple Developer account.

## Standing decisions
- **Who it's for, and what comes first** (the owner, 19 Dec 2026): "This is a Bluebeam/Adobe
  pro/pdf xchange editor alternative. Its audience is technical users, not art design or
  presentation." Art, design and presentation work belongs elsewhere: export to Word or
  PowerPoint and work there, or use Inkscape. The app must stay easy for someone new: "I like
  Inkscape, but there are so many buttons, to the new use it feels intimidating. I don't want
  that." What comes first: "I want edit objects to be mature, and I want the app to be smooth,
  fast, and bug free", and "I also want export to word and ppt to be so amazing because then
  people can export, manipulate, and then save back as a pdf." Requests that would bend the app
  toward one person's way of working go to docs/REQUESTS.md, however small, and the scope test
  in AGENTS.md is applied strictly to them.
  Edit objects, first pass (1.23.5): a checker kept outside the repository moved and deleted
  sampled items on real PDFs (a CAD sheet, a scanned notice, a device manual, a valve
  datasheet, a math book) and compared the page before and after; four bugs it found are fixed
  (level lines, a running head with its page number, text moved under shading, a formula's
  sign between moved letters). Still open from that pass: on math pages the paragraph a click
  selects can mix an equation's pieces with the text under it.
  Moved lines in front of fills (owner, 21 Dec, building what was proposed): a line or outline
  moved onto a fill or picture drawn after it, which didn't cover it where it was, is drawn last
  (its clip, layer and Properties wrapper kept; page_objects.lift_covered), as moved text is. A
  filled shape or picture keeps its place in the drawing order, as in Acrobat and PowerPoint (it
  would cover what it lands on); Bring to front puts it on top.
- **Edit text selects like PowerPoint** (owner, 1 Dec: "If I click on text box. Just the text
  box is selected. I can move it or copy it with a single click or a single click and hold. I
  have to double click the selected text box to edit it"). With the Edit text tool a click
  selects the page's text as one piece (its paragraph, or all Add text wrote in one go), a press
  and drag moves it, Copy, Cut, Paste, Duplicate and Delete work on it as with Edit objects,
  and a double-click (Alt+double-click: one line) opens it to type in (1.17.8).
- **Main doesn't run the tests again for files its pull request already tested** (owner,
  23 Nov: "do your efficiency changes"). A pull request squash-merged after main was merged
  into it gives main exactly the files of its last commit, whose build ran every regression
  test; the workflow's `tested` job (tools/tested_on_pr.py) checks that with GitHub, and the
  Windows, Linux and macOS jobs skip their tests then, each only if its own passed there.
  The apps are still built from main and self-tested, installed and updated. Main moved on
  since, no pull request, a test that didn't pass, a tag or a run by hand: every test runs.
  This saved about an hour and a half per release (the Mac's tests).
- **A release can go out without the Mac version** (owner, 23 Nov: "We update this so often,
  we can skip a build for Mac with no issues"). GitHub's Mac machines are sometimes all taken:
  a macOS job that never got one is cancelled after 15 minutes without running a step, and the
  release then goes out with Windows and Linux only (the publish job's "Did the Mac build
  run?" asks GitHub, from the job itself: GitHub has called such a job failure and, on 15 Dec
  for 1.20.13, "abandoned", so the publish job doesn't go by that name). A Mac build that
  failed, or started and was cancelled, still publishes nothing. On a Mac, the update check offers only releases that have the disk image
  (`updates.up_to_one_with`).
- **The battery runs every night** (owner, 23 Nov: "add a nightly battery test that runs at
  12am"). .github/workflows/nightly-battery.yml runs tests/battery_random.py on main at 05:00
  UTC (midnight EST), 2,000 steps per run with seeds new each night from the date: three runs
  on Linux (one tagged), one on Windows, one on macOS. A failure goes into one open issue
  labeled "battery", with the seed and step: a known bug, fixed like any other.
- **No slop** (owner, 13 Nov: "please add a search for slop in future testing"; what AI tools
  leave behind): `tools/slop_check.py`, its hard rules in every build (tests/test_slop.py), its
  soft report read before each release (see AGENTS.md).
- **Outside contributions are welcome, and speed is a condition for taking them** (owner, 12
  Nov, on @fexxdev's PRs #86 Italian and #87 Dot markers: "I want to make sure the
  program stays fast"). Each must pass `--selftest`'s speed budgets on the current `main`, and
  add no loop over every markup or object on the way to an edit (per-page cached indexes, as
  AGENTS.md's Performance section says). Their code runs in this repository's builds (copied to
  a `claude/review-...` branch: the builds run for branches here only) before it's merged.
  Accepted on those terms: the six fixes of #87 (as their own PR first), Italian (#86), then the
  Dot as its own tool (not folded into Count).
- **No live shared markup sessions like Bluebeam Studio** (owner, 11 Nov): they need a server
  everyone's copy connects to, cloud storage and accounts, against "Free, for good" and
  "Private" below. If shared review is wanted, it would go through files (markups exported to
  a file and several reviewers' files merged into one PDF), never a service.
- **A PDF viewer and editor first**: KanzonasPDF is presented as a free, general PDF viewer and
  editor and an alternative to Acrobat Pro and PDF-XChange Editor (README, store listings,
  screenshots). Measuring for drawings is a feature for one audience; CAD mode is a fun extra,
  not the headline (owner, 6 Nov 2026).
- **Free, for good**: official releases stay free for personal and commercial use: no
  subscriptions, trials, paid tiers, required account or paid cloud service; donations never
  unlock features (README, "Free, for good").
- **AGPL-3.0**, because the PDF engine, PyMuPDF / MuPDF, is AGPL.
- **Windows, Linux and macOS**, the same features on all three; Windows as an installer (this
  user or all users), a portable zip and a PortableApps.com package; Linux as an AppImage; macOS
  (since 1.9) as a disk image for Apple silicon only, no Intel build (owner, 6 Nov 2026), unsigned
  until there's an Apple Developer account.
- **English, Spanish and Italian**: every user-facing text and the user manual in all three;
  the release notes in English and Spanish, and in Italian from 1.13.
- **Simplified Chinese** (1.18, issue #175): every user-facing text (kanzonas/locale/zh_CN.po)
  and the release notes; the user manual too since 1.21 (kanzonas/manual_zh_CN.py, a preview;
  the owner, 17 Dec 2026: "Yes, write the Chinese manual"), so every manual change is made in
  all four languages. A first version translated with AI, the owner's choice with the person
  who asked (9 Dec 2026: "release our best version and ask for her corrections"); they report
  what reads wrong as they use it, the manual a chapter at a time (#175). Automatic picks it on
  a Chinese system in simplified characters only (traditional ones stay English).
- **German and French** (1.22; the owner, 17 Dec 2026: "we need to add German and French. Those
  are two top countries of visits to the website and downloads"): every user-facing text
  (kanzonas/locale/de.po, fr.po) and the release notes, translated with AI, a first version
  corrected as people report what reads wrong. The user manuals followed in 1.23
  (kanzonas/manual_de.py, manual_fr.py; the owner, 18 Dec 2026: "I want the manual too in both
  German and French"), translated with AI the same way. Automatic picks them for any German or
  French system (de_AT, fr_CA...).
- **Standard PDF**: markups are standard PDF annotations, so Acrobat, Bluebeam and others see
  them; nothing locks a file to KanzonasPDF.
- **Private**: no account, no telemetry; the only call home is the optional update check.
- **Fast and light, like PDF-XChange**: the speed and memory budgets in AGENTS.md are checked
  by every build; heavy libraries load only when used. What the libraries bring along and the
  app never uses leaves every build (packaging/trim_build.py, kanzonas/build_contents.py;
  1.20.6, after the owner noticed the app had passed 500 MB: PyMuPDF 2.1's layout models had
  added 55 MB in 1.11), and the self-test fails if it comes back.
- **Undo goes through MuPDF's journal** (undo_journal.py), not a copy per edit.
- **Releases**: every change goes through a pull request; the Windows and Linux builds must pass
  (a rule on `main` enforces it); merging a new version publishes it, with SHA-256 checksums.
- **Signing**, when it comes, happens only in the automated build (CODE_SIGNING_POLICY.md).
- **Branding shared with KanzonasCAD**: the same cactus and sunflower, the icon's PDF tag
  matching KanzonasCAD's CAD tag.
- **Logos come from the website repo** (owner, Nov 2026): every Kanzonas logo is made in
  Kanzonas-Site's `brand/` folder, the single source of truth ("Kanzonas" in Roboto Condensed
  Medium, "PDF" in Saira Condensed, red as the icon; brand/SPEC.md). Changed there, never
  here; its files are copied in.
