"""Built-in user manual (Help > User manual, F1).

The manual is kept here as HTML so it is always packaged with the app (no data files).
Each <h2 id="..."> is a chapter and each <h3 id="..."> a topic in it; help_window.py shows
them (one chapter at a time, numbered) and says what else a chapter may hold. The Spanish,
Italian and Simplified Chinese translations are manual_es.MANUAL, manual_it.MANUAL and
manual_zh_CN.MANUAL (the same chapters, topics and ids); manual_html() gives the one for the
interface's language.
"""

import re
import sys

from .i18n import language

MANUAL = """
<h1>KanzonasPDF user manual</h1>
<p>A free PDF reader and editor. Pick a chapter below, or in the contents on the left (each chapter's topics are under it). Or search: type in the box at the top; the places found are listed on the left, Enter (or F3) goes to the next one and Shift+Enter (Shift+F3) to the one before. Words in quotes are found as whole words only: "arc" finds Arc but not search or arcs. The arrows at the top, or Alt+Left and Alt+Right, go back and forward through the places you've opened. With a tool picked, F1 opens its topic. A&minus; and A+ (Ctrl+Minus, Ctrl+Plus) change the size of the text. The last chapter, <b>All commands</b>, lists every command with its shortcut and what it does.</p>

<h2 id="start">Getting started</h2>
<p class="intro">Open, start and save PDFs, and find your way around the window: the ribbon at
the top, the panels at the sides and the bar at the bottom.</p>
<h3 id="start-0">Open a PDF</h3>
<p class="shortcut">Ctrl+O</p>
<p class="where">File &gt; Open...; File &gt; Open recent</p>
<ol>
<li>Pick <b>File &gt; Open...</b>, or drag a file onto the window.</li>
<li>Choose the PDF.</li>
</ol>
<p>Each file opens in its own tab, at the page and zoom you left it. The tab in front has a blue
line along its top; the others' names are a little dimmer.</p>
<p>Every tab is the same width: a long name is shortened in the middle (its end stays), and
pointing at a tab shows the whole name and folder.</p>
<p>A tab shows the file's name without its .pdf extension, so more of it fits; the title bar
shows the whole name.</p>
<p>When more tabs are open than fit at that width, they all get narrower together to fit the
window. Only when they're as narrow as they go do two small arrows appear beside them, to
scroll through the tabs.</p>
<p><b>Ctrl+Tab</b> goes to the next tab and <b>Ctrl+Shift+Tab</b> to the previous one, round
from the last to the first, as in web browsers. The arrow at the right end of the tabs lists
every open document: pick one to show it, however many are open.</p>
<p>When KanzonasPDF is already open, a PDF opened from Explorer, an email or a browser opens as
a new tab in it, and the window comes to the front (restored if it was minimized). Opening a
file that's already open switches to its tab; if the file has changed on disk since it was
opened, the tab shows it as it is now (asking first if the tab has unsaved changes).</p>
<h3 id="start-1">Start a new PDF</h3>
<p class="shortcut">Ctrl+N</p>
<p class="where">File &gt; New PDF...; Pages tab</p>
<ol>
<li>Pick <b>File &gt; New PDF...</b>.</li>
<li>Choose the page size (Letter, Legal, Tabloid, ANSI C to E, ARCH A to E, A4 to A0) and
portrait or landscape, or type your own <b>Width</b> and <b>Height</b> (in inches, millimeters or
points: the size becomes <b>Custom</b>).</li>
</ol>
<p>A tab named Untitled 1 opens with one blank page. Add pages with <b>Pages &gt; Insert blank
page after current</b> or <b>Pages &gt; Insert pages from file...</b> (PDFs and pictures), and
draw, type or sign on it as on any PDF. It isn't saved anywhere until you save it: Save asks
where, as Save As does, and closing it after changes asks whether to save.</p>
<p class="tip">Tick <b>Don't ask again</b> to always use the size you chose. Change it, or go back
to being asked, in Preferences &gt; Pages and display &gt; New PDF page size.</p>
<p>With no document open, Insert blank page starts a new PDF the same way, and Insert pages from
file makes a new, unsaved PDF from the files you choose. When the files include pictures, Insert
pages from file offers <b>Make the pictures searchable (recognize text, OCR)</b>, as Create PDF
from images does (the same choice, remembered): the pages made from pictures get their text
recognized once they're in.</p>
<h3 id="start-2">Save</h3>
<p class="shortcut">Ctrl+S</p>
<p class="where">File &gt; Save; File &gt; Save As...</p>
<p><b>Save As...</b> (Ctrl+Shift+S) saves under another name or in another folder. Save is grayed out while there's nothing to save (no changes since the last save). For an
archival copy, see <b>Save as PDF/A</b> in <a href="#document">Document tools</a>.</p>
<p>A file that's open in a tab is never written over: Save As, Save as PDF/A, Extract pages,
Combine files, the copies saved by Compress, Timestamp and digital signing, and a saved
attachment say the file is open and write nothing. Close its tab first, or save under another
name. (Save As with the document's own name saves it.)</p>
<h3 id="start-undo">Undo and redo</h3>
<p class="shortcut">Ctrl+Z</p>
<p class="where">Edit &gt; Undo; Edit &gt; Redo; the arrows left of the ribbon tabs</p>
<p><b>Redo</b> is Ctrl+Y or Ctrl+Shift+Z. What was selected stays selected through an undo or redo (unless the step took it away). Up
to 100 steps are kept. Each step keeps only what the edit changed, so undo and redo are quick
and all 100 steps fit even on very large PDFs. The history still stays within a memory budget
(256 MB per document, 512 MB for all open documents together; the oldest steps go first).</p>
<p>Undo or redo back to where you last saved the document (or opened it) and the * on its tab
goes away: there's nothing to save. One more step either way brings it back.</p>
<p class="tip">When Undo turns gray before you're back to where you started, the steps before it
are past the 100 kept (or the memory budget) and can't be undone. The file as it was opened is
still on disk until you save over it.</p>
<h3 id="start-5">Closing KanzonasPDF</h3>
<p class="shortcut">Alt+F4</p>
<p class="where">File &gt; Exit</p>
<p>With one document open, you're asked to save it if it has unsaved changes. With several
documents open you get one question: it lists the ones with unsaved changes and offers <b>Save
all</b>, <b>Don't save</b> or <b>Cancel</b> (Cancel keeps everything open). When none has
unsaved changes it asks "Close them all and exit?"; turn that off in Preferences &gt; Start-up and opening
&gt; <b>Ask before closing KanzonasPDF with several documents open</b>. Closing a tab
(<b>File &gt; Close tab</b>, Ctrl+W) asks only about that document.</p>
<h3 id="start-6">Ribbon</h3>
<p>Commands are grouped on tabs: Home, Markup, Drawing, Measure, Arrange, Review, Protect, Forms,
Pages, Print, View, Reading and CAD. Open, save, print, undo, redo, Back and Forward sit left of
the tabs, and the Find box (with its match count and up and down arrows) sits right of them.</p>
<p align="center"><img src="kz:ribbon/Home/Tools"><br><span class="cap">The Home tab's Tools
group</span></p>
<p>The <b>Markup</b> tab has only markups: comments, notes, text boxes, callouts, stamps,
legends, shapes and attached-file icons. Markups stay editable in any PDF viewer (Adobe Reader,
browsers) until you flatten them. Everything else you add (pictures, text typed with Edit text,
signatures, initials, dates) is written into the page itself, so in a viewer it looks and acts
flattened; Edit text and Edit objects (Home tab) still change it here, as Acrobat and
PDF-XChange can.</p>
<p>The ribbon is compact: two rows of buttons, and every tab fits a screen 1366 pixels wide, in
English, Spanish and Italian. Commands used less often share a button with an arrow beside it:
click the button for the command it shows, or the arrow for the others (the button then shows
the one used last).</p>
<ul>
<li>Home tab: Highlight's arrow has Area highlight, Underline and Strike; Comment's has Note;
Text box's has Callout; Sign's has Initials. Zoom out and Zoom in are icons under Actual
size.</li>
<li>Markup tab: Highlight's arrow has Area highlight; Comment's has Note; Callout's has Text
box.</li>
<li>Pages tab: Header and footer's arrow has Watermark and Background; Extract's has
Replace.</li>
</ul>
<p>Others are listed under the narrow arrow at the right end of a group: Grid settings beside
the snap switches, Move up and Move down in the Pages tab's Organize group, Attachments and
Sheet callouts in its Document group, Collapse and Group names in the View tab's Ribbon group,
Align in the CAD tab's Modify group. If the window is too narrow for a tab, scroll it sideways
with the mouse wheel or the thin bar under it.</p>
<p><b>Changing the ribbon</b> (View menu):</p>
<ul>
<li><b>View &gt; Show group names on ribbon</b> adds a name under each group of buttons (a
little taller, like Microsoft Office).</li>
<li><b>View &gt; Show menu bar</b> (Ctrl+Shift+M) hides or shows the File, Edit, View... menu
bar. When it's hidden, the &#9776; button at the right of the ribbon tabs has every menu, and
all keyboard shortcuts still work.</li>
<li><b>View &gt; Collapse ribbon</b> (Ctrl+F1, or double-click a tab) shows only the tab names.
Click a tab to open it for a moment: it closes again when you use a command, click elsewhere
in the window or press Escape (that click does nothing else). Double-click a tab to keep the
ribbon open.</li>
<li>Untick <b>View &gt; Ribbon (instead of toolbars)</b> for the classic compact toolbars (zoom,
page number and Find then go back to the top toolbar).</li>
</ul>
<p>The menus always have every command. The <b>Tools</b> menu lists every tool: Select, Hand,
Edit text and Edit objects first, the others in submenus by kind: Markup, Shapes, Measure, Sign,
Form fields, Page tools and Drawing.</p>
<h3 id="start-statusbar">Bottom bar</h3>
<p>At the bottom right: page navigation (first, previous, page number, next, last page), Fit to
page, Fit to width, Actual size, a zoom slider and the zoom box with zoom out and zoom in, like
PDF-XChange Editor. The zoom box's list has Fit to width, Fit to content, Fit to page and Fit to
page and markups after its percentages. Then the page's size and where the pointer is on it ("8.50 &times; 11.00
in&nbsp;&nbsp;(1.25, 3.40)": from the page's top-left corner as it's shown, in the rulers'
units), <b>Reuse</b>, and the current page's drawing scale (in plain gray, "not set", when it has
none; click it to set it).</p>
<p>In a narrow window (snapped to half the screen, say) the bar keeps the page navigation and the
zoom box and hides the rest until it fits: first the pointer's place, then the zoom slider, the
three zoom buttons (Fit to page, Fit to width, Actual size), Reuse and the scale. They come back when the window is wide enough again.</p>
<p><b>Reuse</b> on (the default): after you draw a markup, its tool stays picked for the next
one. Off: the tool goes back to the mouse mode's tool (Select, Hand or Edit objects), as
Bluebeam's Reuse button does. Either way what you drew stays selected, so Properties changes
it.</p>
<p class="tip">A message on the bottom bar too long for the room left of the page controls ends
in "...": hover over it to read all of it.</p>
<h3 id="start-3">Panels</h3>
<p class="where">View menu; the panel strip on the left edge</p>
<p>Keys: F4 Pages, F9 Bookmarks, F6 Properties, F8 Tool chest, F7 Markups list, F10 Split view.</p>
<p>Pages, Bookmarks, Layers, Objects and Sets start on the left, Properties and the Tool chest on
the right, the Markups list at the bottom. <b>View &gt; Layers panel</b>, <b>Objects panel</b>
and <b>Sets panel</b> open and close the other three (View &gt; Keyboard shortcuts... can give
them keys). Each key, menu command and panel strip icon opens its panel, or closes it when it's
showing.</p>
<p><b>Several panels at once:</b> open panels on the same side are stacked one above the other.
Drag the handle between two of them to give one more height, and the handle between the panels
and the page to make that side wider.</p>
<p><b>Moving a panel:</b> drag it by its title to the other side or to another place on its own
(above or below the panels there), or onto another panel to make the two tabs of one panel. Or
right-click its title &gt; <b>Move to the left side</b> or <b>Move to the right side</b>; the
rest of that menu lists the panels and toolbars to show or hide.</p>
<p>The panels you had open when you closed KanzonasPDF (their sides, sizes, and which is in front
where panels are tabs) come back the next time it starts. A window a tab is pulled out into
starts with the panels of the window it came from. The Split view always starts closed.</p>
<h3 id="start-7">Panel strip</h3>
<p class="where">The icons on the left edge</p>
<p>They open the Pages, Bookmarks, Layers, Objects, Sets, Properties, Tool chest and Markups list
panels, as many at once as you like; a lit icon is a panel showing. Click a lit icon again to
close its panel and get more room for the page (a panel that is a tab behind another comes to
the front first). The Attachments icon is there too.</p>
<p class="tip"><b>View &gt; Show panel strip (left edge)</b> hides the strip; the View menu and
each panel's close button still open and close the panels.</p>
<h3 id="start-4">A document in its own window</h3>
<p class="shortcut">Ctrl+Shift+N</p>
<p class="where">View &gt; Move tab to new window; right-click a tab &gt; Move to new window</p>
<p>For a second monitor: drag a tab up or down out of the tab bar and let go, or use one of the
commands above. The document isn't reopened: unsaved changes and undo history come along. Drop a
tab on another KanzonasPDF window's tabs (or right-click it &gt; <b>Move to window</b>) to move
it there.</p>
<p>Each window has its own panels, tools and Find box, with the same settings. View options
(grid, snapping, comment boxes, highlight form fields, show markups, check spelling, theme, mouse
mode) are the same in every window: change one and every window's menu follows.</p>
<p>Closing the last tab of a pulled-out window closes that window. Closing the main window (the
first one) closes all of them, and reopening the last files at start-up brings back the
documents from every window, in the main window. Closing a pulled-out window with several
documents asks only about that window's documents.</p>
<h3 id="start-8">Command palette</h3>
<p class="shortcut">Ctrl+Shift+P</p>
<p class="where">Help &gt; Command palette...; View tab</p>
<ol>
<li>Open the command palette.</li>
<li>Type a few letters of what you want to do.</li>
<li>Pick the command from the list; Enter runs the top one.</li>
</ol>
<p>Every menu command and tool is there with its menu and shortcut, so nothing has to be hunted
for on the ribbon. The letters only have to appear in order ("sv as" finds Save As, "rot l"
finds Rotate page left), and the commands you ran from the palette lately come first.</p>
<h3 id="start-13">Theme</h3>
<p class="where">View &gt; Theme</p>
<p>Match Windows (Match system on Linux and macOS), Light or Dark. Menus, right-click menus
included, follow the theme; the gray around the pages stays gray.</p>
<p><b>View &gt; Show text labels on toolbars</b> adds names under the icons. Hover over any
toolbar or ribbon button or box for a tooltip saying what it does and its keyboard shortcut (the
one you set in Keyboard shortcuts); a button that holds several tools (Shapes, Measure) names
the tool it shows and its key. On the CAD tab the tip gives the letters to type on the command
line (Move: type M and press Enter).</p>
<h3 id="start-9">Night mode (white lines on black)</h3>
<p class="shortcut">F12</p>
<p class="where">View menu; View tab; Preferences &gt; Pages and display</p>
<p>Draws the pages like a CAD screen. Lightness is inverted and colors are kept, so black lines
and text turn white on a black sheet while a red line stays red and a yellow highlight stays
yellow. Pictures and scans are inverted too, like a negative.</p>
<p>Only the screen changes: printing, export, Capture area and the saved file are the same as
always. Your choice is remembered.</p>
<h3 id="start-10">Enhance thin lines</h3>
<p class="where">View menu; Preferences &gt; Pages and display; on by default</p>
<p>Every line is drawn at least one screen pixel wide, like Acrobat's option of the same name.
CAD drawings use very thin lines (a tenth of a point or less); at their true width they cover
only part of a screen pixel when zoomed out and come out pale gray. With this on they stay dark
and legible at any zoom.</p>
<p>Only the screen changes: printing, export, OCR, Compare and the saved file use the true line
widths. Your choice is remembered.</p>
<h3 id="start-11">Show line weights</h3>
<p class="where">View menu; the arrow of the View tab's Display group; Preferences &gt; Pages and
display; on by default</p>
<p>Lines are drawn at the widths the drawing gives them. Turn it off to draw every line of the
page's drawing thin, one screen pixel wide, as CAD programs do with line weights hidden: a heavy
outline and a thin dimension line look alike, and close lines stay apart when zoomed out.
Markups keep their own widths.</p>
<p>Only the screen changes: printing, export, OCR, Compare and the saved file use the true line
widths. Your choice is remembered.</p>
<h3 id="start-12">Markups outside the page</h3>
<p>Put markups, pictures and captured sheets anywhere in the gray around a page: beside a
drawing, or other sheets pasted next to it to put a plan spread over several sheets back
together (Capture area, Shift+P, keeps them sharp). A page with markups beside it gets just the
room they need, on those sides (the same on the left and right, so the pages stay lined up; in
two pages side by side, the next page moves over so nothing is covered). A click or drag in the
gray goes to the page nearest it.</p>
<p>Such markups are saved in the file, but <b>not printed</b> unless you choose so in the Print
window (Markups outside pages), and other PDF programs such as Acrobat don't show them (in
Acrobat you can at most see them by zooming out), so use them for your own notes.</p>
<p class="tip">To give everyone the room, use <b>Pages &gt; Add space around page...</b>
instead: that space is part of the page.</p>
<ul>
<li><b>View &gt; Fit to page and markups</b> (also in the zoom box's list) shows a page with
everything beside it; Fit to page and Fit to width fit the pages as always.</li>
<li><b>Review &gt; Show markups</b> hides or shows all of them; <b>Show markups on the page</b>
and <b>Show markups outside pages</b> hide one kind or the other (with those outside hidden, the
room around the pages closes up).</li>
<li>Sanitize document and Remove hidden information (when applying redactions) remove the
markups wholly outside a page.</li>
</ul>
<p>The first time in a document that something you draw, paste or move reaches outside the page,
KanzonasPDF asks how such markups print: <b>Don't print them</b>, <b>Same sheet</b> or <b>Extra
sheet</b>. Your answer is where the Print window starts (you can still change it there). Tick
<b>Don't ask again</b> to stop the question.</p>


<h2 id="free">Free of charge</h2>
<p class="intro">Official KanzonasPDF releases stay free of charge, for personal and commercial
use.</p>
<ul>
<li>No subscriptions and no trial expiration.</li>
<li>No paid feature tiers: optional donations never unlock features.</li>
<li>No required account and no required paid cloud service.</li>
</ul>
<p>The source code is available under the GNU AGPL-3.0.</p>


<h2 id="navigate">Moving around</h2>
<p class="intro">Turn pages, jump and come back, zoom and pan, follow and make links, find and
replace text, and see two places at once.</p>
<h3 id="navigate-0">Next / previous page</h3>
<p class="where">View &gt; Go to; the &#9664; &#9654; buttons beside the page number on the bottom
bar</p>
<ul><li>Next or previous page: Right or Left arrow, Page Down or Page Up.</li><li>First or last page: Home or End.</li><li>Go to page: Ctrl+Alt+G.</li></ul>
<p>Type a page number in the page box and press Enter to go there. <b>View &gt; Go to &gt; Go to
page...</b> (Ctrl+Alt+G) puts the cursor in the page box, ready for a number. With the classic
toolbars, the buttons and the page box are in the toolbar.</p>
<p>View &gt; Go to also has <b>Next page</b>, <b>Previous page</b>, <b>First page</b> and <b>Last
page</b>, so the command palette and the CAD command line find them too ("next page", "last
page").</p>
<h3 id="navigate-1">Back / Forward</h3>
<p class="shortcut">Alt+Left / Alt+Right</p>
<p class="where">View &gt; Go to &gt; Back and Forward; the arrows beside Undo and Redo, left of
the ribbon tabs; the first two items when you right-click the page</p>
<p><b>Back</b> goes back to where you were before a jump, at the same place and zoom, and
<b>Forward</b> goes forward again after Back. A jump is:</p>
<ul><li>following a link, also a link to another PDF (Back comes back to the document you were
in, opening it again if you closed its tab);</li><li>a bookmark, Go to page, First page or Last
page, or a page clicked in the Pages panel;</li><li>a markup picked in the Markups list or with
Next / Previous comment, or a sheet picked in a set;</li><li>the first match of a search (the
next matches don't add steps).</li></ul>
<p>Scrolling and the next or previous page aren't jumps. Up to 100 steps are kept each way; a
new jump after Back starts again from there. A link to a page shows that page from the place the
link names, also on sheets turned a quarter, and never so far down that the page leaves the
window.</p>
<h3 id="navigate-2">A link's place aside</h3>
<p class="where">Middle-click a link; Preferences &gt; Mouse &gt; Middle-click on a link
opens</p>
<ol><li>Middle-click a link to a page of the same document (with Ctrl held, as a left click
needs, except with the Hand tool).</li><li>The first time, choose where it opens: a <b>new
tab</b> of the document, right of its own tab, or the <b>split view</b>. Tick <b>Remember my
choice</b> to stop the question.</li></ol>
<p>You see where the link goes without leaving where you are. The new tab is view-only, and its
name says so: "(view only)". It follows every edit made in the document's own tab, but you edit,
mark up, save and undo there (Save and Undo in the view-only tab act on it). Closing the view-only
tab leaves the document open, and closing the document closes its view-only tabs. The split view
is view-only too.</p>
<p class="tip">Holding the wheel down and dragging still moves the page: only a click with the
middle button opens the link.</p>
<h3 id="navigate-3">Zoom in / Zoom out</h3>
<p class="shortcut">Ctrl+Plus / Ctrl+Minus</p>
<p class="where">View menu; Home tab &gt; Zoom; the zoom slider and zoom box on the bottom
bar</p>
<p>Ctrl+mouse wheel zooms too, and <b>Ctrl+=</b> zooms in as well (no Shift needed). <b>Fit to width</b> is Ctrl+2, <b>Fit to page</b> Ctrl+0, <b>Fit to content</b> Ctrl+3 and <b>Actual size</b> Ctrl+1. The four fit commands are also at the end of the zoom box's list.</p>
<p><b>View &gt; Fit to content</b> zooms so what is drawn on the page fills the window's width,
leaving out its empty side margins, and keeps your place on the page, as Fit to width does: a
book with wide margins reads larger on a laptop, and a small drawing on a big sheet fills the
window across.</p>
<p>Markups that are shown count as part of the drawing; a blank page uses Fit to page.</p>
<p>In the zoom box, type a percent from 10% to 6400%: 25.5 and 25,5 both work, and so does 1,000
for 1000%. A zoom that isn't a whole percent shows one decimal.</p>
<p>With the mouse wheel the page follows at once, a little blurred, and is drawn sharp as soon
as the wheel stops. Heavy drawings and big scans fill in the same way after any zoom or scroll,
the middle of the window first, so the window never waits for them.</p>
<p><b>Fit to width</b>, <b>Fit to page</b> and <b>Fit to content</b> keep fitting when the window or a side
panel changes size, until you choose a zoom yourself. Documents open at Fit to width, at the page you were on
last time; change both in Preferences &gt; Start-up and opening (<b>Zoom when opening</b> and
<b>Reopen at the page I was on last time</b>).</p>
<p class="tip">A very long document can't zoom quite as high: all its pages, one under the other,
must stay within the largest size a window can draw.</p>
<h3 id="navigate-4">Page thumbnails</h3>
<p class="shortcut">F4</p>
<p class="where">View &gt; Page thumbnails; View tab &gt; Panels; the panel strip</p>
<p>Shows or hides the Pages panel, a small picture of every page. Click one to go to that page
(Back comes back). See <a href="#pages">Pages</a> for moving, adding and deleting pages
there.</p>
<h3 id="navigate-5">Links in the PDF</h3>

<p>Point at a link to see where it goes. With the <b>Hand</b> tool, click it (the pointer becomes
a hand). With any other tool, in every mouse mode, <b>Ctrl+click</b> it (holding Ctrl over a link
shows a hand and where it goes).</p>
<ul><li>A link to a page in the document goes there.</li><li>A web or email address asks first,
then opens in your browser or email program (tick <b>Don't ask again</b> to skip the question
from then on).</li><li>A link to another PDF opens it in a new tab; one to a named spot in it
opens it at that spot.</li><li>A link to another kind of file asks before opening it. Only common
documents, pictures, media and drawings are opened: links that would start a program, a script
or a file with macros are refused.</li><li>A link to a file on another computer (a network share) asks first; on Windows, opening it sends your Windows sign-in to that computer.</li></ul>
<p>Links written by AutoCAD and other CAD programs when plotting a sheet set work this way,
including links to files whose names have spaces.</p>
<p><b>When the linked file isn't where the link says</b> (an index made on another person's
computer points into their own user folder, C:\\Users\\<i>their name</i>\\..., or the folders
were moved or synced somewhere else), KanzonasPDF looks for it from the folder of the document
you're reading: the link's file name in that folder, or its last folders and file name
(Drawings\\14854940.pdf) in that folder or a few folders above it. If it finds the file, it opens
it and the status bar says which file it opened; if not, the message says where the link points
and, on Windows, when that's another person's user folder.</p>
<p class="tip">Why Ctrl: a plain click selects, draws on or edits what the link is on, so working
on linked text, pictures or markups never opens the link by accident.</p>
<h3 id="navigate-6">Make anything a link</h3>
<p class="where">Right-click what's selected &gt; Add link...</p>
<ol><li>Select what should be clickable: <b>words</b> with the Select tool, <b>markups</b>
(stamps, text boxes, shapes, pictures, signatures), or the page's own <b>pictures, shapes and
text</b> with Edit objects.</li><li>Right-click it and choose <b>Add link...</b>.</li><li>Type a
web or email address (www.example.com is fine; https:// is added), or choose a page in this
document.</li><li>Choose its <b>Look</b>.</li></ol>
<p>Only the words selected become clickable; a selection over several lines makes one link. The
looks:</p>
<ul><li><b>Underline</b>: a thin blue line drawn into the page (the default for words).</li>
<li><b>Box around it</b>.</li><li><b>Nothing</b> (the default for pictures, shapes and markups;
the pointer still finds the link).</li></ul>
<p>The words, picture or markup themselves don't change.</p>
<h3 id="navigate-7">Links stay with what they're on</h3>
<p>Move, resize or rotate a linked markup, picture, shape or paragraph, or move a linked line
with Edit text, and the link (and its underline) goes along; delete it and its link goes too.
Editing linked words with Edit text keeps their link, including the links AutoCAD writes on a
sheet set.</p>
<p>A link remembers what it was made on, so only that takes it along: a cloud or a box drawn
around linked words doesn't take the words' link when it's moved or deleted. Where links overlap,
Remove link and Edit link act on the smallest one under the pointer (the words' link, not the
link of a cloud around them).</p>
<h3 id="navigate-8">New link text</h3>
<p class="where">Home tab &gt; Insert &gt; Links; Tools &gt; Page tools &gt; Links</p>
<ol><li>Pick the <b>Links</b> tool.</li><li>Click empty paper, or drag a box over it.</li><li>Type
the address, or choose a page. <b>Write this text on the page</b> is ticked, and the text shows
the address as you type it; type your own words instead if you like ("Our website").</li></ol>
<p>The text is written into the page, in blue and underlined, at Edit text's size for new text
(or to fit the box), and the link covers exactly it.</p>
<p class="tip">Drag a box over what's already on the page (a drawing, a scan) to make that area
clickable without writing anything.</p>
<h3 id="navigate-9">Change or remove a link</h3>
<p class="where">Right-click a link &gt; Edit link... or Remove link; click it with the Links
tool</p>
<p><b>Edit link...</b> changes where it goes, its look and the words it wrote. <b>Remove
link</b> takes away the link and its underline; the words or picture it was on stay, and words
the link wrote itself go with it. Clicking a link with the Links tool also opens it for
changing, with <b>Delete link</b>.</p>
<p>The Links tool shows the page's links as blue dashed boxes. All the parts of one link
(several lines) change and go together. Ctrl+Z undoes any of it.</p>
<p class="tip">For a whole drawing set, <b>Pages &gt; Link sheet callouts...</b> makes the links
for you from the sheet numbers.</p>
<h3 id="navigate-10">Pan</h3>
<p class="shortcut">H</p>
<p class="where">Tools &gt; Hand; the scroll bars</p>
<p>Pick the Hand tool and drag the page, or use the scroll bars. With any tool, <b>hold Space and drag</b> or <b>hold the mouse wheel down and drag</b>: the pointer is a hand while
Space is held, and letting go of Space gives the tool back (a space typed in a text box or a
field stays a space). <b>Shift+wheel</b> (or Shift+Left and Shift+Right) always scrolls left and right, in every mouse mode, and also where one wheel step would otherwise turn the page. KanzonasPDF starts with the Hand tool in
the Hand mouse mode.</p>
<p class="tip">Over a dropdown or a number box with up and down arrows, in a window, a panel or
the ribbon, the wheel scrolls what it's in and leaves its value alone: click it, or use the arrow
keys or its arrows, to change it.</p>
<h3 id="navigate-11">Mouse mode</h3>
<p class="shortcut">F2</p>
<p class="where">Home tab &gt; Mouse (Select, Hand and CAD); the View menu; Preferences &gt;
Mouse</p>
<p>Three ways to work, each with its own options (see <a href="#preferences">Preferences</a>).
Your choice is remembered.</p>
<ul><li><b>Mouse: Standard (arrow, the wheel scrolls)</b>: KanzonasPDF starts with the Select tool
(the arrow) and Escape goes back to it; the wheel scrolls and Ctrl+wheel zooms. Nothing drags the
page in this mode: picking the Hand tool (H) gives Select, so hold the wheel down (or Space) and
drag to move the page, or switch to the Hand mouse mode.</li>
<li><b>Mouse: Hand (drag the page)</b>: starts with the Hand tool, which only views: it drags the
page, follows links and fills in form fields, and never selects text, markups or objects (pick
Select, V, for that). Free page movement is on in this mode, so the Hand drags the page anywhere,
also when it fits in the window. This is how KanzonasPDF starts at first.</li>
<li><b>Mouse: CAD (wheel zooms, hold wheel to pan)</b>: like AutoCAD, the scroll wheel zooms in
and out around the cursor and holding the wheel down moves the sheet, so you can move around a
drawing while any tool is active. Like Bluebeam, hold <b>Ctrl</b> and turn the wheel to scroll up
and down. The pages sit on an open canvas, the pointer is a <b>plus</b> (except with the Hand),
selecting works like CAD and the <b>CAD</b> tab appears, in front, with Move, Copy, Rotate and
the other CAD commands (see <a href="#cad">CAD mode</a>). F2 switches it on, and off again to the
mode you had.</li></ul>
<h3 id="navigate-12">Free page movement (drag the page past its edges)</h3>
<p class="where">View menu; under the arrow of View tab &gt; Display</p>
<p>An open canvas around the pages, so the Hand tool (or the held wheel) drags the page anywhere,
up, down and sideways, even when the whole page fits in the window, for example after Fit
page.</p>
<p>The menu switches it for the mouse mode in use; each mode remembers its own setting (on in
Hand mode, off in Standard mode, on in CAD mode).</p>
<h3 id="navigate-13">Scroll one page per wheel step</h3>
<p class="where">View menu; on by default</p>
<p>When the whole page fits in the window, top to bottom and side to side (for example after
<b>Fit to page</b>), each step of the scroll wheel jumps to the next or previous page, centered,
instead of scrolling a little. As soon as you zoom in so that any edge of the page is outside the
window, the wheel scrolls normally. Turn it off for smooth scrolling. Each mouse mode remembers
its own setting; in CAD mode the wheel zooms instead.</p>
<p class="tip">Hold <b>Shift</b> to scroll left and right instead of turning the page.</p>
<h3 id="navigate-14">Find text</h3>
<p class="shortcut">Ctrl+F</p>
<p class="where">Edit &gt; Find; the Find box right of the ribbon tabs</p>
<ol><li>Press Ctrl+F.</li><li>Type what to find.</li><li>Press Enter (or F3, <b>Find next</b>) for the next match and Shift+Enter (or Shift+F3, <b>Find previous</b>) for the previous one, or use the up and down arrows beside the box.</li></ol>
<p>The count beside the box shows which match you're on and how many there are ("3 of 120"; "No
matches" when there are none). A word split by a hyphen at a line's end counts as one match.</p>
<p>The search starts at the page you're on and shows the first match as soon as it finds it. On
long documents it keeps searching the rest in the background (the count reads "3 of 120+" and the
status bar shows how many pages are done) while you keep working. Changing the text or editing
the document starts a fresh search.</p>
<p>The match you're on is shaded orange with a bold orange frame that stays big enough to spot
even when you're zoomed out and the text is tiny. In <b>Fit to page</b> view, each match brings its
whole page in front, centered.</p>
<h3 id="navigate-15">Replace text...</h3>
<p class="shortcut">Ctrl+H</p>
<p class="where">Edit &gt; Replace text...</p>
<ol><li>Type what to find and what to replace it with.</li><li>Tick <b>Match case</b> or <b>Whole
words only</b> if needed.</li><li>Choose <b>All pages</b> or this page.</li><li>Click <b>Replace
all</b>.</li></ol>
<p>It changes the PDF's own text (not comments). Each line that changes is rewritten as Edit
text does it, in the line's own font when that has the characters, each word kept in its own
style (bold, italic, color...). Pages with redaction marks that aren't applied yet are skipped
(it says which). Ctrl+Z undoes the whole replacement.</p>
<p class="tip">A line is rewritten in place and doesn't rewrap: when the new text runs into other
text or past the edge of the page, Replace text says on which pages. Undo it, or rewrap the
paragraph with Edit text.</p>
<h3 id="navigate-16">Split view</h3>
<p class="shortcut">F10</p>
<p class="where">View &gt; Split view; View tab &gt; Panels</p>
<p>A second view that scrolls on its own, under the documents, or beside them with <b>Side by
side</b> on its bar (remembered). Drag the bar between them to share the room. It's for looking
only: make changes in the main view (they show in both).</p>
<p>Its list shows <b>The document in front</b> (it follows the tabs) or any other open document,
to compare a plan with a detail sheet or one revision with another. If that document is closed,
it shows the one in front.</p>
<p>Tick <b>Sync</b> to pan and zoom both views together, as Bluebeam's Sync does:</p>
<ul><li><b>By page number</b> keeps the same page in both (two revisions of a set).</li><li><b>By
the pages in view</b> keeps the two pages shown when you ticked it paired, at their zooms (a plan
and its detail); moving either view moves the other.</li></ul>
<h3 id="navigate-17">Rulers</h3>
<p class="shortcut">Ctrl+R</p>
<p class="where">View &gt; Rulers; View tab &gt; Display</p>
<p>Rulers along the top and left of the document. They measure the page under the pointer (or
the page in view) from its top-left corner as it's shown, in paper units: the page's own length
is the lighter band, and a line marks where the pointer is.</p>
<p>Right-click a ruler (or the square where they meet) to choose Inches, Millimeters or Points;
the bottom bar's pointer position uses the same units. The first time, they're inches where the
computer measures in inches, millimeters elsewhere. They stay on for every document until you
turn them off.</p>


<h2 id="reading">Reading comfortably</h2>
<p class="intro">Read on the whole screen, one page or two side by side, as large plain text, or
out loud. These are in the View menu and on the ribbon's <b>Reading</b> tab.</p>
<h3 id="reading-0">Full screen</h3>
<p class="shortcut">F11</p>
<p class="where">View &gt; Full screen; Reading tab &gt; Screen</p>
<p>Only the pages, on the whole screen: the toolbars or ribbon, menu bar, panels, tabs and status
bar are hidden. Move the pointer to the very top edge of the screen and a slim bar comes down
with the previous and next page, zoom, the page layouts, Reading view, Read this page and
<b>Exit full screen</b>; it goes away when the pointer moves down again.</p>
<p><b>Escape</b> leaves full screen, and so does F11 again; everything comes back as it
was. When a tool is picked, the first Escape puts it down, as usual, and the next one leaves (in
the Reading view too).</p>
<p class="tip">F11 is full screen, as in most programs; Ctrl+Shift+L works too. The CAD mouse
mode is F2.</p>
<h3 id="reading-1">Presentation</h3>
<p class="shortcut">F5</p>
<p class="where">View &gt; Presentation; Reading tab &gt; Screen</p>
<p>The pages one at a time, each fitted to the whole screen on black, for showing to an
audience.</p>
<ul><li><b>Next page</b>: click, Space, the Right or Down arrow, Page Down, Enter or N (or turn
the wheel).</li><li><b>Previous page</b>: right-click, Backspace, the Left or Up arrow, Page Up
or P.</li><li><b>Home</b> and <b>End</b>: the first and last page; type a page number and press
Enter to go there.</li><li><b>B</b> (or the period key) turns the screen black and <b>W</b> (or
the comma key) white, to take the audience's eyes off the slide; any key brings the page
back.</li><li><b>L</b> shows a <b>laser pointer</b>: a red dot that follows the mouse.</li>
<li><b>Links</b> work: click one to follow it (the pointer turns into a hand over a link).
<b>Alt+Left</b> goes back to the page you came from and <b>Alt+Right</b> forward again. A web
address asks first, then opens in your browser; a link to another file ends the presentation and
opens it in the window.</li><li><b>Zoom</b>: <b>Ctrl+wheel</b> zooms in or out where the pointer
is, <b>Ctrl+Plus</b> and <b>Ctrl+Minus</b> at the middle of the screen, and <b>Ctrl+0</b> fits the
page again (so does turning the page). Zoomed in, drag to move around the page; a click without
dragging still turns the page or follows a link.</li></ul>
<p>The mouse pointer hides itself after two seconds without moving. <b>Escape</b> ends the
presentation, and the window shows the page you ended on. F5 again brings the presentation
forward.</p>
<p>Markups are shown as they are on the page (unless Show markups is off). The presentation only
shows the document: nothing in it changes the file. A change made in the window meanwhile (with
the presentation on a second screen) shows at once, Apply redactions and Undo too.</p>
<h3 id="reading-2">Page layout</h3>
<p class="where">View &gt; Page layout; Reading tab &gt; Page layout</p>
<p>Remembered for each document, like its page and zoom.</p>
<ul><li><b>Single page</b> (Ctrl+5): one page at a time. Scroll to its end (wheel, Page Down or the Down
arrow at the bottom of the page) and the next page takes its place; at the top, Page Up or the Up
arrow goes back to the end of the page before.</li>
<li><b>Continuous</b> (Ctrl+6): the pages one under the other (how KanzonasPDF has always shown
them).</li>
<li><b>Two pages</b> (Ctrl+7): two pages side by side, one spread at a time, turning like Single
page.</li>
<li><b>Two pages continuous</b> (Ctrl+8): two pages side by side, the spreads one under the other.</li>
<li><b>Show cover page separately</b>: with two pages side by side, the first page (a book's
cover) is alone on the right, so the left and right pages of the book line up: 2 and 3, 4 and 5,
and so on. Without it, the pages pair 1 and 2, 3 and 4.</li></ul>
<p>With two pages side by side, the Left and Right arrows, Next page and Previous page move a
whole spread; Fit to width fits the two pages across the window and Fit to page the whole spread.</p>
<p>Every tool works in every layout, and in full screen too (each change is a step Undo takes
back). With two pages side by side, Edit objects' <b>Paste</b> (Ctrl+V) puts what was copied on
the page under the pointer, a selection dragged from one page onto the one beside it moves
there, and CAD mode's <b>Move</b> and <b>Copy</b> take it to the other page when the second point
is clicked there.</p>
<h3 id="reading-3">Reading view</h3>
<p class="shortcut">Ctrl+4</p>
<p class="where">View &gt; Reading view; Reading tab &gt; Read</p>
<p>The page's text in a panel at the side, reflowed as plain paragraphs in large type that wraps
to the panel's width, for a small screen or tired eyes. Headings are larger, as they are on the
page; pictures are left out. Columns are read in order (the left column, then the right one), as
well as the page's text allows.</p>
<p>Make the type larger or smaller with <b>A+</b> and <b>A&minus;</b> or Ctrl+wheel in the panel
(remembered). The panel follows the page you're on, and the PDF isn't changed.</p>
<p class="tip">A scanned page has no text to show until it has been through Recognize text
(OCR).</p>
<h3 id="reading-4">Read aloud</h3>
<p class="where">View &gt; Read aloud; Reading tab &gt; Read aloud; File &gt; Preferences &gt;
Reading</p>
<p>Reads with the computer's own voices: Windows voices on Windows, the system voices on macOS,
Speech Dispatcher on Linux.</p>
<ul><li><b>Read this page</b> (Ctrl+Shift+V) reads the page you're on.</li>
<li><b>Read from selected text</b> reads from the text you selected with the Select tool (or from
the top of the page) to the end of the document.</li>
<li><b>Read the whole document</b> (Ctrl+Shift+B) reads from the first page to the last.</li>
<li><b>Pause or resume reading</b> (Ctrl+Shift+C) and <b>Stop reading</b> (Ctrl+Shift+E).</li></ul>
<p>The text is read a sentence at a time in the order a reader takes it (headings, then columns
one after the other). The sentence being read is shaded light blue on the page and the word being
spoken darker blue (with voices that tell which word they're on), and the page scrolls to follow.
Choose the voice and the speed in File &gt; Preferences &gt; Reading.</p>
<p class="tip">On Linux, install Speech Dispatcher (the speech-dispatcher package, with a voice
such as espeak-ng) if reading says no speech is available.</p>
<h3 id="reading-5">Auto scroll</h3>
<p class="shortcut">Ctrl+Shift+A</p>
<p class="where">View &gt; Auto scroll; Reading tab &gt; Read</p>
<p>The document scrolls slowly by itself. The Up and Down arrow keys make it slower or faster
(the speed is remembered), and Escape or Auto scroll again stops it. In Single page and Two pages
it turns the pages too.</p>


<h2 id="cad">CAD mode: selecting and the CAD tab</h2>
<p class="intro">In CAD mode KanzonasPDF selects and edits like a CAD program: click, move, click
instead of dragging, a command line to type on, and the CAD tab's Move, Copy, Rotate and the
other commands.</p>
<h3 id="cad-mode">Turn on CAD mode</h3>
<p class="shortcut">F2</p>
<p class="where">View &gt; Mouse: CAD; Home tab &gt; Mouse; Preferences &gt; Mouse</p>
<p>CAD mode starts with <b>Edit objects</b>, which selects everything at once: the drawing's own
lines, text and pictures and the markups drawn on it (clouds, lines, notes...), in one
selection. Move, Copy, Rotate, Scale, Mirror, Align, Array and Delete then work on all of it
together, and one Ctrl+Z undoes it. The drawing's text is moved and copied, but not turned,
scaled or mirrored.</p>
<p><b>Select</b> (the CAD tab, or V when letters aren't going to the command line) selects only
your markups, or the characters of the page's text, the same way.</p>
<h3 id="cad-clicks">Clicks only, as in AutoCAD</h3>
<ol>
<li>Click to start: a selection box's first corner, a grip, what's selected, a shape's first
point.</li>
<li>Move the mouse with no button held. What you're doing follows the pointer, so you see it
before it's made.</li>
<li>Click again to finish.</li>
</ol>
<p>In CAD mode you never hold the mouse button down: what other programs do by dragging is
<b>click, move, click</b> here.</p>
<ul>
<li><b>Escape</b> or a <b>right-click</b> stops it and puts everything back as it was.</li>
<li>Pressing, dragging and letting go counts as a click and a move: nothing is made when you let
go, the next click finishes it.</li>
<li>Each click, move, click is one Ctrl+Z.</li>
<li>Holding the <b>wheel</b> down and dragging still pans, also halfway through.</li>
</ul>
<p class="tip">To drag instead, turn off <b>Click, move, click</b> in Preferences &gt; Mouse &gt;
CAD options.</p>
<h3 id="cad-0">Click</h3>
<p>Click something to add it to the selection; <b>Shift+click</b> takes it out. <b>Escape</b>
clears the whole selection, also right after a letter typed for the command line or a click that
started a selection box.</p>
<ul>
<li>Clicking empty paper keeps the selection.</li>
<li>A markup lies on top of the drawing, so a click on it takes the markup. A locked markup isn't
taken.</li>
<li>What's selected is drawn <b>dashed</b> (blue dashes over white, so it shows on a blue line
too) with small blue <b>grips</b> on its ends and corners, as in AutoCAD.</li>
<li>The <b>arrow keys</b> nudge the whole selection, the drawing's objects and the markups
together.</li>
<li>Right-click a markup for its own menu, the drawing's objects for theirs.</li>
<li><b>Double-click</b> on text to edit it: the page's own text opens in Edit text, a markup's
text (a text box, a note, a shape's comment) in its editor.</li>
</ul>
<p><b>Before you click</b>, the pointer shows what a click would take. Over something it can take
(a markup, or with Edit objects the drawing's own line, text or picture) the cross gets a small
<b>pick box</b> in its middle, as in AutoCAD, and that item <b>fades</b> (is drawn lighter) while
the pointer is over it, so you can see what Move, Copy, Mirror, Scale and the other commands will
get. Something already selected doesn't fade (it's drawn dashed), a locked markup gets neither,
and neither shows while a command asks for points.</p>
<p><b>Across pages:</b> what's selected on one page stays selected (outlined in dashed blue) while
you add to the selection on another. Delete deletes all of it as one step (one Undo brings it all
back); the other commands (moving, the arrow keys, Copy, Properties...) work on what's selected
on the page you're on.</p>
<h3 id="cad-3">Click, move, click</h3>
<ol>
<li>Click empty paper.</li>
<li>Move the pointer: the box follows it.</li>
<li>Click again.</li>
</ol>
<ul>
<li>Left to right it's a solid <b>blue window</b>: it takes what lies entirely inside it.</li>
<li>Right to left it's a dashed <b>green crossing box</b>: it takes everything it touches, a line
running through it included.</li>
<li>Hold Shift on the second click to take things out instead.</li>
<li>A window box takes a curve when the curve as drawn lies inside it (its control points may
stick out).</li>
</ul>
<p>The first corner is marked as soon as you click, and the status bar asks for the other corner.
A quick click counts as a click even if the mouse moved a little while you pressed, and clicking
the first corner again keeps the box. Pressing on empty paper, dragging and letting go starts a
box too: its other corner is the next click. Escape drops a box you started.</p>
<p>A box (or a lasso) can also start and end on the <b>gray area around the page</b>, handy when
the sheet is covered. A filled shape or a picture covering the whole sheet (a background, a scan)
counts as empty paper here: a click on it starts a box, and only a window around the whole sheet
takes it (a filled shape also a click right on its edge).</p>
<p>While you draw a box or a lasso, what it would take <b>glows</b> (blue for a window, green for
a crossing box), so you see what you'll get before the second click (or, with a lasso, before you
let go); once taken, it's drawn dashed with grips. On a very big drawing it fills in over a
moment while you move.</p>
<p>With Select, a box or lasso that takes no markups selects text: the characters inside a
window, or the ones a crossing box touches (Ctrl+C copies them).</p>
<h3 id="cad-4">Lasso</h3>
<p class="where">Preferences &gt; Mouse &gt; CAD options</p>
<p>The lasso is the one thing in CAD mode that holds the button, so it's off unless you turn on
<b>Hold the button and drag to draw a lasso</b>. Then holding the button and dragging from empty
paper draws a lasso that follows the pointer.</p>
<ul>
<li>Drawn rightward at first, it's a blue window lasso (what's entirely inside it).</li>
<li>Leftward, it's a green crossing lasso (what it touches).</li>
<li>Shift+lasso takes things out.</li>
</ul>
<h3 id="cad-7">Moving</h3>
<ol>
<li>Click what's selected to pick it up. Over a selected item the pointer is the four-way
arrow.</li>
<li>Move the pointer: the whole selection (markups and the page's own lines, text and pictures
together) follows it, its outline dashed, with no button held.</li>
<li>Click where it goes to put it down (snapping as for drawing; also out on the gray beside the
page).</li>
</ol>
<p>Or, instead of the last click, type a distance on the command line and press Enter: it moves
that far toward the pointer, in the page's measuring unit (12'-6" works too), as AutoCAD's direct
distance entry.</p>
<ul>
<li>It's one undo step; Escape or a right-click puts it back.</li>
<li>A click anywhere else selects, or starts a box, and moves nothing.</li>
<li>Double-clicking a selected markup still edits its text.</li>
</ul>
<p>The CAD tab's <b>Move</b> moves by a base point (see <a href="#cad-17">Move</a>).</p>
<h3 id="cad-8">Grips</h3>
<p>Grips work the same way: click one to make it hot, move, click where it goes. The status bar
says what the next click does. The grips are:</p>
<ul>
<li>the square handles that resize one markup, the drawing's objects or the box around several
items;</li>
<li>a line's two ends, and the diamond in its middle that bends it;</li>
<li>the corners of a polygon, polyline or measurement;</li>
<li>the round handle above a shape that <b>turns</b> it (the angle shows while you move; Shift:
15&deg; steps).</li>
</ul>
<p><b>Resizing:</b> one selected markup shows its own handles (a rectangle's corners and sides, a
line's ends); the drawing's own shapes and pictures show handles around them; several items (or
markups together with the drawing's objects) show one box with handles around them all. Click a
handle and it's <b>hot</b>: it follows the pointer; click again where it goes. The whole change
is one Ctrl+Z. The drawing's own text only moves.</p>
<p>Preferences &gt; Mouse turns each of these on or off (see
<a href="#preferences">Preferences</a>).</p>
<p class="tip">A corner keeps the proportions. Hold Shift while you move it and at the second
click to resize freely (Shift at the first click takes an item out of the selection).</p>
<h3 id="cad-commands">Using the CAD commands</h3>
<p class="where">CAD tab &gt; Modify; CAD menu; the command line</p>
<ol>
<li>Select what to change.</li>
<li>Start the command.</li>
<li>Answer its prompts on the command line: click points on the page, type a value and press
Enter, or click a button there.</li>
</ol>
<p>As in AutoCAD, you can also start the command first: with nothing selected it asks you to
<b>select objects</b> (clicks, boxes, lassos as above), and <b>Enter</b> (or a right-click) goes
on with what you selected.</p>
<ul>
<li>Clicked points snap to line ends and corners like the drawing tools; hold Alt not to
snap.</li>
<li>Hold <b>Shift</b> or <b>Ctrl</b> while clicking a point to keep it straight across or
straight up and down from the point before, as the page is shown (as AutoCAD's Ortho): a level
or upright mirror line, a move or copy along one direction. A point snapped to an object keeps
that object's other coordinate, so it can still be lined up with it.</li>
<li>Escape (or Cancel) stops a command; right-click is Enter.</li>
<li>Each change is one Ctrl+Z.</li>
</ul>
<h3 id="cad-tab">The CAD tab</h3>
<p class="where">Shown only in CAD mode, with the CAD menu</p>
<p>So CAD mode needs no other tab for everyday work, the CAD tab also has the tools used most next
to its commands (they stay on their own tabs too). Similar tools share one button, as on
AutoCAD's ribbon: click the button for the tool it shows, or the arrow beside it to pick another;
the button then shows the one used last (or the tool that's on).</p>
<ul>
<li><b>Select</b>: Select and Edit objects.</li>
<li><b>Modify</b>: Move, Copy, Rotate, Scale, Mirror, Delete, Array and Trim; Align is under the
arrow at the group's right end.</li>
<li><b>Markup</b>: Rectangle (arrow: Cloud, Polygon, Mask), Circle (arrow: Arc), Line (arrow:
Polyline, Curve, Pen), Arrow, Text box (arrow: Callout), Stamp (arrow: Image, Legend). In CAD
mode their one-letter shortcuts type into the command line.</li>
<li><b>Measure</b>: Length (arrow: Dimension, Polylength, Area, Angle, Radius, Perimeter,
Cut-out, Find similar, Volume, Count, Space, Calibrate Tape Measure), and under it Snap to
objects, Snap to grid and Snap to page as icons (as on AutoCAD's status bar; hover over one for
its name).</li>
<li><b>Edit</b>: Erase content; Bring to front (arrow: Bring forward, Send backward, Send to
back); Align left (arrow: the other alignments, Distribute horizontally and Distribute
vertically); Edit text, which changes the words already on the page, and a click on an empty
spot types new text into the page.</li>
</ul>
<p class="tip">Preferences &gt; Mouse &gt; CAD options &gt; <b>Show the CAD tab (Move, Copy,
Rotate...)</b> hides or shows the tab.</p>
<h3 id="cad-line">The command line</h3>
<p class="where">Along the bottom of the window, in CAD mode</p>
<ol>
<li>Start typing over the drawing; you don't have to click in the line first.</li>
<li>Press <b>Enter</b>. Space types a space, as in "fit page".</li>
</ol>
<p>It works like AutoCAD's. Type AutoCAD's short name of a CAD command, or the start of its name
(MOV, COP, ROT, TRI...):</p>
<table border="1" cellpadding="3" cellspacing="0">
<tr><th>Type</th><th>Command</th></tr>
<tr><td>M</td><td>Move</td></tr>
<tr><td>CO or CP</td><td>Copy</td></tr>
<tr><td>RO</td><td>Rotate</td></tr>
<tr><td>SC</td><td>Scale</td></tr>
<tr><td>MI</td><td>Mirror</td></tr>
<tr><td>E, ERASE or DEL</td><td>Delete</td></tr>
<tr><td>AL</td><td>Align</td></tr>
<tr><td>AR</td><td>Array</td></tr>
<tr><td>TR</td><td>Trim</td></tr>
</table>
<p><b>Any other command</b> by its name, as the command palette (Ctrl+Shift+P) finds it: "rect",
"cloud", "fit page", "save as"...</p>
<ul>
<li>From the second letter, a list shows above the line of the commands whose name, or a word of
it, starts with what you typed ("ro" lists Rotate, Rotate page left and Rotate page right), with
the CAD commands' short names and each command's menu and shortcut. It gets shorter with each
letter you type.</li>
<li>The CAD commands come first; then the commands whose name starts with what you typed, before
those where a later word does, the ones you ran lately first. Commands that can't be used now
aren't listed.</li>
<li>Pick one with the mouse, or with Up and Down and Enter.</li>
<li>Enter on an empty line repeats the last command.</li>
</ul>
<p><b>Only a sure match runs</b>: the command's whole name, or at least three letters that start
the name (or one of its words) of that one command and no other. Accents and capitals don't
matter. Anything else runs nothing: the status bar says <b>Unknown command</b> (or that several
commands fit) and the line keeps what you typed, to correct it or to pick a command in the list
with Up and Down and Enter. A setting switched by typing its name says whether it's now on or
off.</p>
<p class="tip">Commands that close the window or take things out of the document (Exit, Close
tab, Delete pages, Remove watermarks...) run only when typed in full, so a stray EX never
quits.</p>
<h3 id="cad-values">Typing values and answers</h3>
<p>While a command runs, the line says what to do next and takes what you type:</p>
<ul>
<li>an angle or a scale factor, then Enter;</li>
<li>a choice: the first letters of a button's name will do (K for Keep them, D for Delete
them);</li>
<li>the answer to a question (Mirror's "delete the originals?", Align's "scale it?"): <b>Yes</b>
or <b>No</b>, or just Y or N, as in AutoCAD; Enter alone is No.</li>
</ul>
<p>Escape clears what you typed; with nothing typed, it cancels the command. With no command
running, Escape also drops a grip or a shape you started, or else a box you started and the
selection.</p>
<p>The line also takes a value with no command running:</p>
<ul>
<li>while a circle is being drawn (its center clicked), type its radius and press Enter;</li>
<li>while the selection follows the pointer (picked up by a click), type how far it goes.</li>
</ul>
<h3 id="cad-letters">One-letter shortcuts in CAD mode</h3>
<p class="where">Preferences &gt; Mouse &gt; CAD options</p>
<p>In CAD mode the one-letter tool shortcuts (V for Select, H for Hand...) type into the command
line instead, and the tools are a name away ("hand", "select").</p>
<ul>
<li>Shift+letter shortcuts (Shift+M Length, Shift+A Area...) still work while nothing is
typed.</li>
<li>Ctrl and Alt shortcuts (Ctrl+S, Ctrl+Z...) work as always.</li>
<li>Enter still finishes a polygon or area being drawn, and Space and Enter still fill the form
field Tab moved to.</li>
</ul>
<p>To keep them as tool shortcuts, turn off <b>Letters typed over the drawing go to the command
line</b>; then click in the command line to type a command.</p>
<h3 id="cad-17">Move</h3>
<p class="where">CAD &gt; Move; CAD tab &gt; Modify; command line: M</p>
<ol>
<li>Click the base point.</li>
<li>Click where it goes, on this page or another one.</li>
</ol>
<p>On another page the selection (the drawing's lines, pictures and text, and the markups with
them) goes there, as far from the point clicked there as it was from the base point, as the pages
are shown (also onto a page turned another way). The outlines follow the pointer onto the other
page, and clicks there snap to that page's lines. One Ctrl+Z puts it back on its page.</p>
<h3 id="cad-18">Copy</h3>
<p class="where">CAD &gt; Copy; CAD tab &gt; Modify; command line: CO or CP</p>
<ol>
<li>Click the base point.</li>
<li>Click where each copy goes, as many as you like, on this page or others (as Move).</li>
<li>Press Enter or Escape, or click <b>Done</b>, to end it.</li>
</ol>
<h3 id="cad-19">Rotate</h3>
<p class="where">CAD &gt; Rotate; CAD tab &gt; Modify; command line: RO</p>
<ol>
<li>Click the base point.</li>
<li>Type the angle in degrees and press Enter, or click a point: the selection turns so that
"east" points there.</li>
</ol>
<p>Angles go counterclockwise; -90 turns clockwise.</p>
<h3 id="cad-20">Scale</h3>
<p class="where">CAD &gt; Scale; CAD tab &gt; Modify; command line: SC</p>
<ol>
<li>Click the base point.</li>
<li>Type the factor and press Enter, or click a point at a length you know, then the point at the
length it becomes.</li>
</ol>
<p>2 is twice as big, 0.5 half; the factor goes from 0.001 to 1000.</p>
<h3 id="cad-21">Mirror</h3>
<p class="where">CAD &gt; Mirror; CAD tab &gt; Modify; command line: MI</p>
<ol>
<li>Click two points on the mirror line.</li>
<li>Choose <b>Keep them</b> (a mirrored copy; type N or No, or press Enter) or <b>Delete
them</b> (the originals are replaced; type Y or Yes).</li>
</ol>
<h3 id="cad-22">Delete</h3>
<p class="where">CAD &gt; Delete; CAD tab &gt; Modify; command line: E, ERASE or DEL</p>
<p>Deletes the selection.</p>
<h3 id="cad-23">Align</h3>
<p class="where">CAD &gt; Align; CAD tab &gt; Modify, under the arrow; command line: AL</p>
<ol>
<li>Click a point on the selection, then where it goes.</li>
<li>Click a second point, then where it goes.</li>
<li>Choose <b>Scale</b> (so the second points meet too; Y or Yes) or <b>Don't scale</b> (N, No or
Enter).</li>
</ol>
<h3 id="cad-24">Array</h3>
<p class="where">CAD &gt; Array; CAD tab &gt; Modify; command line: AR</p>
<ol>
<li>Choose the rows and columns (up to 50 each).</li>
<li>Click the base point.</li>
<li>Click where the next column's copy goes (with more than one column) and where the next row's
copy goes (with more than one row). The direction counts too.</li>
</ol>
<p>An array that would make more than 20,000 objects asks first (a group counts every object it
draws), and so does one that would make more than 1,000 markups.</p>
<p>A big array (more than 20 copies of a large selection) is made as CAD programs make blocks: the
selection goes into the file once, as a drawing group, and each copy places that group, so it's
quick and the file stays small. In Edit objects each such copy is a group; Ungroup takes one
apart. This is done only for plain lines, shapes and pictures that are all under the same
clipping and in the same layer, where it looks exactly like copying each object; anything else
(groups, objects in different layers) is copied object by object, which takes longer.</p>
<p>Copies of such a selection (Copy, Mirror's copy and arrays of any size) are drawn together on
top of the originals, as CAD programs draw new objects; a selection spread over different layers
or clipping keeps each copy right above its own original.</p>
<h3 id="cad-25">Trim</h3>
<p class="where">CAD &gt; Trim; CAD tab &gt; Modify; command line: TR</p>
<ol>
<li>Choose the <b>cutting edges</b>, as in AutoCAD: the lines selected before TR, or the ones you
select when it asks, then Enter (Enter with nothing selected: every line cuts).</li>
<li>Click the part of a line to cut away: it goes up to the nearest cutting edges crossing it on
either side (or to its end, when none crosses on that side).</li>
<li>Click again and again; Enter, Escape or <b>Done</b> ends it.</li>
</ol>
<ul>
<li>With no cutting edges chosen, a line none crosses goes completely; with cutting edges
chosen, a line that crosses none of them stays (it says so).</li>
<li>The click picks the line nearest to it and isn't snapped; a click right where lines cross
says so instead (click a little to one side).</li>
<li>Each trim is one Ctrl+Z.</li>
</ul>
<p><b>What it trims:</b></p>
<ul>
<li>The drawing's own lines and curves: a trimmed curve stays a curve, cut exactly where the
lines cross it.</li>
<li>Lines a drawing paints as thin filled bars (as some CAD programs write every line): the parts
left are bars as thick as before.</li>
<li>Line, arrow, polyline, pen, arc and curve markups: what's left of an arc is an arc of the
same circle, of a curve (a bent line) the same curve, and an arrow keeps its head on the part at
its tip (the other parts become plain lines).</li>
<li>Circles and ellipses, where lines cross them: what's left of a circle is an arc, of an
ellipse a polyline along it. With fewer than two lines crossing it, it goes completely, as in
AutoCAD.</li>
</ul>
<p><b>Rectangles, polygons and clouds</b> are trimmed too, and their own corners cut as well as
the lines crossing them. Clicking a side of a lone rectangle or cloud takes that side away from
corner to corner, and clicking again takes another. What is left is one open markup that starts
and ends at the gap: a rectangle or polygon becomes a polyline (same color, width and opacity;
its corners go on cutting), and a cloud stays a cloud, its remaining sides looking just as they
did (it moves, turns, mirrors, restyles and trims like any markup; other PDF readers show it as
drawn). A cloud ellipse is cut only where lines cross it. A click right on a corner says so
instead (click on the side, a little away from the corner).</p>
<p class="tip">Filled shapes (a Mask too, but not the thin bars above) and pictures aren't
trimmed.</p>
<h3 id="cad-big">Big drawings</h3>
<p>On a big drawing, CAD mode reads the page's line work in the background while you aren't
doing anything, a little at a time so the window never stops answering, so the first box, lasso
or command starts at once. The pointer shows a busy cursor while a command works.</p>
<h3 id="cad-limits">What the commands don't do</h3>
<ul>
<li>The drawing's own text moves (Move) and is copied (Copy, Array: as page text, each word in
its own style, as Edit objects copies it), but turning, scaling or mirroring leaves it where it
is and says so (Edit text changes it).</li>
<li>The page's own text can't go past the edge of the page, nor its pictures and shapes off it
altogether (markups can).</li>
<li>Highlights and other text markups stay on their words, so they only move and copy.</li>
<li>A mirrored picture or stamp keeps reading the right way round.</li>
<li>Text boxes turn in quarter turns.</li>
</ul>


<h2 id="select">Selecting and editing markups</h2>
<p class="intro">Pick markups to move, resize, restyle or delete them, and select text to copy it.
The Hand tool only views.</p>
<h3 id="select-0">Select tool (V)</h3>
<p class="shortcut">V</p>
<p class="where">Tools &gt; Select; CAD tab &gt; Select</p>
<ol>
<li>Pick <b>Select</b>.</li>
<li>Click a markup to select it.</li>
<li>Drag it to move it, drag a square handle to resize it, or change its look in the Properties
panel.</li>
</ol>
<p>Drag across text to select it, also across the gap between pages: it stays highlighted (see
<a href="#clipboard">Copy, cut and paste</a>).</p>
<p>Its pointer is the arrow, and the text cursor over text a drag selects. In the CAD mouse mode
the pointer stays the plus or the arrow: there the text cursor shows only with the tools that
work on text (Edit text, Highlight and the other text markups, Redact) and in the box where you
type.</p>
<p>In the <b>CAD</b> mouse mode, Select works as in AutoCAD instead: blue window and green
crossing boxes, a lasso, clicks that add to the selection, Shift to take out, Escape to clear,
and dragging moves nothing (see <a href="#cad">CAD mode</a>).</p>
<h3 id="select-tools">Selecting with a drawing tool</h3>
<p>With a drawing tool active (rectangle, line, callout...), clicking an existing markup selects
it too, so you don't have to switch back to the arrow. Two exceptions:</p>
<ul>
<li>in CAD mode, where a drawing tool always draws;</li>
<li>with the Pen, which always draws: handwriting crosses its own strokes. Pick a stroke up with
Select.</li>
</ul>
<h3 id="select-hand">The Hand tool</h3>
<p class="shortcut">H</p>
<p class="where">Tools &gt; Hand; the Hand mouse mode's own tool</p>
<p>The <b>Hand tool</b> doesn't select: it only views, like a reader.</p>
<ul>
<li>Its pointer is always a hand: the closed hand while it moves the page, a pointing hand on a
link.</li>
<li>A drag anywhere moves the page. It never selects text, markups or objects.</li>
<li>A double-click edits nothing (a file attached to the page opens).</li>
<li>Its right-click menu has Back, Forward, Copy (what's already selected) and Select.</li>
<li>A click on a link follows it, also on a markup lying on the PDF's own link (a highlight on a
table of contents entry). A click on a form field fills it in.</li>
</ul>
<p>In the Standard mouse mode there's no Hand: picking it gives Select.</p>
<p class="tip">A markup made a link opens its link when Ctrl+clicked with any other tool (a plain
click with Select selects it). A markup on a link the PDF came with is selected by Select: click
the link beside the markup to open it.</p>
<h3 id="select-2">Outlines and fills</h3>
<p>A rectangle, ellipse, cloud, polygon or area measurement without a fill is picked by its
outline (within a few pixels at any zoom, or by an area's label), like in Bluebeam. A filled one
is picked anywhere inside.</p>
<p class="tip">So with a drawing or measuring tool, pressing inside a room outlined with an Area
or a cloud draws there (a Length across the room, a Count, another cloud) instead of moving the
outline.</p>
<h3 id="select-3">Several markups</h3>
<ol>
<li>Ctrl+click each one, or drag a box from empty space with the Select tool (Ctrl+drag always
draws a selection box).</li>
<li>Drag any selected markup to move them all. Delete removes them all, and Properties changes
apply to all of them.</li>
</ol>
<p>Ctrl+click on a markup made a link opens the link: drag a box around that one instead.</p>
<p><b>Across pages:</b> what's selected on one page stays selected (outlined in dashed blue)
while you add to the selection on another.</p>
<ul>
<li>Delete deletes all of it as one step (one Undo brings it all back).</li>
<li>The other commands (moving, the arrow keys, Copy, Properties...) work on what's selected on
the page you're on.</li>
<li>A plain click starts over.</li>
</ul>
<h3 id="select-4">Delete</h3>
<p class="shortcut">Delete, Backspace</p>
<p>Press Delete or Backspace, choose <b>Edit &gt; Delete selected annotation</b>, or right-click
the markup &gt; <b>Delete</b>.</p>
<ul>
<li>Deleting a markup that has replies asks first, and takes its replies and statuses with it
(one Ctrl+Z brings them all back).</li>
<li>If you right-click highlighted text that's selected, the menu offers <b>Delete
highlight</b>.</li>
<li>In the Markups list (F7), right-click a row for <b>Delete</b>, or press Delete.</li>
</ul>
<h3 id="select-text">Editing a comment's text</h3>
<p>Double-click the markup, or right-click it &gt; <b>Edit text...</b>. In the Markups list
(F7), double-click a row to edit its text, or right-click the row &gt; <b>Edit text...</b> (when
its text can be edited).</p>
<p>Measurements, stamps, legends and signature placeholders show text made from what they are,
so they don't offer Edit text: add a note or a text box to comment on them.</p>
<p class="tip">Double-click a fill-in stamp to change its values.</p>
<h3 id="select-5">Move with the arrow keys</h3>
<p>With markups selected (or pictures and shapes selected with Edit objects), each press of an
arrow key moves them:</p>
<table border="1" cellpadding="3" cellspacing="0">
<tr><th>Keys</th><th>Moves the selection</th></tr>
<tr><td>Arrow key</td><td>1 pt</td></tr>
<tr><td>Shift+arrow</td><td>10 pt</td></tr>
<tr><td>Ctrl+arrow</td><td>0.1 pt, for fine adjustments</td></tr>
</table>
<ul>
<li>A series of presses is one Ctrl+Z.</li>
<li>Markups tied to text (highlights, underlines, strikeouts) stay with their text.</li>
<li>With nothing selected, Left and Right turn the page as usual.</li>
</ul>
<h3 id="select-6">Escape</h3>
<p class="shortcut">Esc</p>
<p>Escape clears the selection. With nothing selected, it puts down whatever tool is picked (a
stamp, shape, measurement, Crop...) and goes back to your default tool:</p>
<ul>
<li>the Hand in the Hand mouse mode;</li>
<li>Select in the Standard mode;</li>
<li>Edit objects in the CAD mode.</li>
</ul>
<p>It works even right after a dialog or a toolbar click took the keyboard focus.</p>


<h2 id="clipboard">Copy, cut and paste</h2>
<p class="intro">Copy, cut and paste text, markups, the page's own text, pictures and shapes, and
whole pages, in the same document or into another open one.</p>
<h3 id="clipboard-keys">The keys</h3>
<p class="where">Edit menu; the right-click menu</p>
<table border="1" cellpadding="3" cellspacing="0">
<tr><th>Keys</th><th>Command</th></tr>
<tr><td>Ctrl+C</td><td><b>Edit &gt; Copy</b></td></tr>
<tr><td>Ctrl+X</td><td><b>Edit &gt; Cut</b></td></tr>
<tr><td>Ctrl+V</td><td><b>Edit &gt; Paste</b>, where the mouse is</td></tr>
<tr><td>Ctrl+D</td><td><b>Edit &gt; Duplicate</b></td></tr>
<tr><td>Ctrl+A</td><td><b>Edit &gt; Select all text</b></td></tr>
</table>
<p>They work on what's selected: text, markups, the page's own text and drawing, or pages when
the page list has been clicked.</p>
<h3 id="clipboard-0">Text</h3>
<ol>
<li>With the Select tool, drag across text. The selection stays highlighted. The drag can cross
the gap between pages, and the pages in between are included.</li>
<li>Choose <b>Copy</b> (Ctrl+C) or <b>Cut</b> (Ctrl+X).</li>
</ol>
<ul>
<li><b>Double-click</b> a word to select it, and click a <b>third time</b> to select its whole
line.</li>
<li><b>Select all text</b> (Ctrl+A) selects the whole page's text.</li>
<li>Escape or a click elsewhere clears the selection.</li>
</ul>
<p>Copy puts the text on the clipboard, with a blank line between pages. Cut also removes those
letters from the page (Undo brings them back); the lines above and below keep theirs, even in
tightly set text.</p>
<p class="tip">On a page with redaction marks that aren't applied yet, Cut leaves the text where
it is (cutting would apply the marks): apply or remove them first.</p>
<h3 id="clipboard-1">Right-click menu</h3>
<p>Right-click the page for <b>Cut</b>, <b>Copy</b>, <b>Paste</b>, <b>Delete</b> (for selected
markups) and <b>Select all text</b>. Right-clicking a markup selects it first.</p>
<p>With text selected, it also offers <b>Highlight</b>, <b>Underline</b>, <b>Strike out</b>,
<b>Comment on text...</b> and <b>Mark for redaction</b> for that text.</p>
<h3 id="clipboard-2">Markups</h3>
<ol>
<li>Select one or more markups.</li>
<li>Choose <b>Copy</b> or <b>Cut</b>.</li>
<li>Point where they go, on any page or in another open document, and choose <b>Paste</b>
(Ctrl+V).</li>
</ol>
<ul>
<li>Pasted on a page that's turned another way (a rotated page), they're turned to look as they
did where you copied them; a text box still reads upright.</li>
<li>A markup that is cut and pasted keeps its replies and review statuses (with their authors
and dates); a copy is pasted without them.</li>
</ul>
<h3 id="clipboard-3">Duplicate</h3>
<p class="shortcut">Ctrl+D</p>
<p class="where">Edit &gt; Duplicate</p>
<p>Copies of the selected markups appear slightly offset, selected so you can drag them into
place.</p>
<ul>
<li>In the page list, Ctrl+D duplicates the selected pages.</li>
<li>With the Edit objects tool, it duplicates the selected text, pictures and shapes of the
page.</li>
</ul>
<h3 id="clipboard-4">The page's own text</h3>
<p class="where">Edit objects or Edit text tool</p>
<ol>
<li>Select text (a click).</li>
<li><b>Copy</b> (Ctrl+C), <b>Cut</b> (Ctrl+X) or <b>Duplicate</b> (Ctrl+D) it, from the keys,
the Edit menu or the right-click menu.</li>
<li>Point where it goes, on any page or in another open document, and <b>Paste</b>
(Ctrl+V).</li>
</ol>
<p>Paste writes it into the page as new text typed with Edit text is: with its font (embedded
with it, so it shows the same where the other document doesn't have it), size, color, bold,
italic, underline and strikethrough, the width it wraps to and its line breaks. Each piece
pasted is then one block for Edit text (see
<a href="#edittext-2">Edit text you added</a>).</p>
<ul>
<li>Other programs get the plain words.</li>
<li>Text of the PDF that wasn't added here is copied too: running text keeps wrapping to its
width, other lines keep their line breaks, left-aligned.</li>
<li>Ctrl+Z undoes a paste, a cut or a duplicate in one step.</li>
</ul>
<h3 id="clipboard-5">The page's own pictures and shapes</h3>
<p class="where">Edit objects tool, or the CAD mouse mode's selection</p>
<ol>
<li>Select them, with text too if you like.</li>
<li><b>Copy</b> (Ctrl+C) or <b>Cut</b> (Ctrl+X) them.</li>
<li>Point where they go and <b>Paste</b> (Ctrl+V): their top left corner goes there, on any
page, a page turned another way, or in another open document.</li>
</ol>
<p>They look exactly as they did: colors, line widths and dashes, transparency, pictures with
their transparency masks, patterns, and a clipping outline that belongs to them (a picture strip
in its own window, as "Print to PDF" writes them) or that they were drawn under.</p>
<p>They are the page's own content again, so Edit objects selects, moves, copies and deletes them
as before (a group stays a group).</p>
<ul>
<li>In the same document, a picture is stored once however often it's pasted, and pasted
content stays in its layer.</li>
<li>In another document, each picture is copied in once (pasting again uses it again), and the
content is on no layer there (the other document doesn't have that layer: put it on one with the
Layers panel if you need to).</li>
<li>In CAD mode, the markups selected with them come along too.</li>
<li>Other programs get a picture of what was copied (not for a big drawing, which would take too
long).</li>
<li>Ctrl+Z undoes a paste or a cut in one step.</li>
</ul>
<h3 id="clipboard-6">Pictures and text from other programs</h3>
<p><b>Paste</b> (Ctrl+V) puts a copied picture (a screenshot, say) as an image markup, or copied
text as a text box, where the mouse is.</p>
<p>With the Edit objects tool, copied text goes into the page itself instead, in Edit text's font,
size and color for new text.</p>
<h3 id="clipboard-7">Colors of the page's own drawing and text</h3>
<p class="where">Edit objects tool, or the CAD mouse mode's selection; right-click</p>
<ol>
<li>Select shapes or text.</li>
<li>Right-click and choose <b>Line color...</b> (the outline of the selected shapes), <b>Fill
color...</b> (the inside of filled shapes) or <b>Text color...</b> (the selected text, each word
keeping its font, size, bold and italic).</li>
</ol>
<ul>
<li>Each is one step for everything selected (Ctrl+Z undoes it), and the selection stays.</li>
<li>A command is grayed when nothing selected has it (Fill color for lines without a fill, Text
color without text).</li>
<li>The color picked last for each is offered first.</li>
<li>Pictures and groups keep their colors (Ungroup first to color a group's shapes).</li>
</ul>
<p class="tip">To color only some words of a line, use Edit text and Properties' Text color.</p>
<h3 id="clipboard-8">Pages</h3>
<p class="where">Pages menu; right-click a selected page in the page list</p>
<ol>
<li>Unlock the page list (lock button above the thumbnails).</li>
<li>Select thumbnails: Ctrl+click adds or removes one page, Shift+click selects a run of
pages.</li>
<li>Right-click any of the selected pages (the whole selection stays selected) or use the Pages
menu: <b>Copy pages</b>, <b>Cut pages</b>, <b>Paste pages after selected</b>, <b>Duplicate
pages</b> and <b>Delete pages</b>.</li>
</ol>
<p>With the page list clicked, Ctrl+C, Ctrl+X, Ctrl+V and Ctrl+A work on pages, and Delete (or
Backspace) deletes the selected pages, after asking. Pages can be pasted into another open
document too.</p>
<p>Links on copied pages come along: a link to another copied page goes to its copy, and a link
to a page not copied still works on a duplicate or a paste into the same document (in another
document it's left out).</p>


<h2 id="markup">Text markup and comments</h2>
<p class="intro">Mark the text of a page and leave comments. They're markups: anyone can see,
move or answer them in any PDF viewer, until they're flattened into the page.</p>
<p align="center"><img src="kz:page/markup"><br><span class="cap">Highlight, underline, strike,
a sticky note and a callout</span></p>
<h3 id="markup-highlight">Highlight, Underline and Strike</h3>
<p class="shortcut">Ctrl+Shift+H, Ctrl+Shift+U, Ctrl+Shift+X</p>
<p class="where">Home tab, Mark up text group; Markup tab; Tools &gt; Markup</p>
<ol>
<li>Pick <b>Highlight</b>, <b>Underline</b> or <b>Strike</b>.</li>
<li>Drag across the text. Selection works letter by letter.</li>
</ol>
<p align="center"><img src="kz:ribbon/Home/Mark up text"></p>
<p class="tip">On the Home tab, Highlight, Area highlight, Underline and Strike share one button:
the one you used last shows on it, the others are under its arrow.</p>
<h3 id="markup-area">Area highlight</h3>
<p class="where">Under Highlight's arrow on the Home and Markup tabs; Tools &gt; Markup</p>
<ol>
<li>Pick <b>Area highlight</b>.</li>
<li>Drag a box over what to highlight: a scanned page, a drawing, a table, a picture.</li>
</ol>
<p>Its color is mixed with what's under it the way a marker's ink is, so black text in it stays
black. It's a rectangle with no border: move or resize it, and change its color or opacity in
Properties.</p>
<h3 id="markup-comment">Comment</h3>
<p class="shortcut">C</p>
<ol>
<li>Pick <b>Comment</b>.</li>
<li>Select the text.</li>
<li>Type your comment.</li>
</ol>
<p>The text is marked (highlight, underline, strike or squiggly: choose in Properties) and the
comment shows in a box beside it.</p>
<p class="tip">Hide the boxes with View &gt; Show comment boxes.</p>
<h3 id="markup-note">Sticky note</h3>
<p class="shortcut">N</p>
<ol>
<li>Pick <b>Note</b>.</li>
<li>Click where it goes and type.</li>
</ol>
<p class="tip">Comment and Note share one button on the Home and Markup tabs: the one you used
last shows on it, the other is under its arrow.</p>
<h3 id="markup-textbox">Text box</h3>
<p class="shortcut">T</p>
<ol>
<li>Pick <b>Text box</b>.</li>
<li>Drag a box, or click.</li>
<li>Type. Ctrl+Enter finishes typing.</li>
</ol>
<p>A text box is a comment (a markup): people can move, edit or delete it in any PDF viewer until
it's flattened. Its font can be Helvetica, Times or Courier (Properties &gt; Font): those are the
fonts every PDF viewer has, so the comment looks the same everywhere. Letters those fonts don't
have (Chinese, Japanese, Korean, Arabic, Greek, Russian...) come from fonts built into the app,
every character of them.</p>
<p>Each paragraph takes its direction from its own text: one in Arabic, Persian or Hebrew reads
right to left and lines up on the right, in the window you type it in too.</p>
<p><b>Line spacing</b> in Properties sets the space from one line to the next for a text box or
a callout: 1 is single (the default), 1.5 one and a half, 2 double. A box that follows its text
grows or shrinks with it.</p>
<p class="tip">To write text that's part of the page, click an empty spot with <b>Edit text</b>
(see <a href="#edittext">Editing the PDF's own text</a>).</p>
<h3 id="markup-callout">Callout</h3>
<p class="shortcut">K</p>
<ol>
<li>Pick <b>Callout</b>.</li>
<li>Press on the point you're pointing at.</li>
<li>Drag to where the text goes.</li>
</ol>
<p class="tip">Text box and Callout share one button on the Home and Markup tabs: the one you
used last shows on it, the other is under its arrow.</p>
<h3 id="markup-leaders">More leaders on a callout</h3>
<p class="where">As Bluebeam's Add Leader</p>
<ol>
<li>Select the callout.</li>
<li>Right-click where another leader should point and choose <b>Add leader</b>.</li>
</ol>
<p>Right-clicked on its box, the new leader points away from the box, across from the first one.
Each leader runs to the middle of the box's nearest side and has the first one's arrowhead and
Arrowhead size; drag its end's grip to point it elsewhere. <b>Remove leader</b> takes off the
added leader nearest where you right-clicked (the first one stays).</p>
<p>They're drawn in the callout itself, so other PDF viewers show them; one that draws the
callout anew from its settings shows the first leader only.</p>
<h3 id="markup-fit">Text boxes and callouts fit their text</h3>
<p>The box keeps its width and is as tall as its text, wrapped in it, when it's made, when its
text or font size changes and when you drag its side to make it wider or narrower. Drag its top
or bottom (or a corner) to give it a height of your own: it then keeps that box.</p>
<ul>
<li><b>Fit box to text</b> (right-click) shrinks or grows the box around its text: as tall as its
text and as narrow as its longest line (the lines break where they did), and makes one made
before this version, or by another program, follow its text from then on.</li>
<li><b>Fit text to box</b> (right-click) does the opposite: the box stays as it is and the text
becomes as large as fits in it (its font size, to a tenth of a point).</li>
</ul>
<p>It's the <b>Fit the box to its text</b> box in Properties, part of the tool's style (Set as
Default keeps it), on at first.</p>
<h3 id="markup-edit">Editing a text box's or callout's text</h3>
<p>Double-click it with Select, or click it with the Text box or Callout tool (still picked after
you draw one; a drag moves it): its text opens to change, and a box that fits its text follows
it.</p>
<h3 id="markup-dot">Numbered dot</h3>
<p class="shortcut">B</p>
<ol>
<li>Pick <b>Numbered dot</b>.</li>
<li>Click each point in order: each click places a dot with the next number (1, 2, 3...).</li>
</ol>
<p>Use it to mark points in order, such as elevation points on a floor plan. While you place them,
Properties shows the tool's settings, so a change there applies to the next dots; to change one
dot, select it.</p>
<ul>
<li>In Properties choose <b>Filled</b> or <b>Outline only</b>, its color, size and border width,
and what it <b>Shows</b>: nothing, its number, a text, or the number and a text.</li>
<li><b>Position</b> puts them right of, below, left of or above the dot; with both, the text goes
there and the number on the other side. Or tick <b>Number inside the dot</b> (the dot grows to
hold it; on a filled dot the text color turns white when it was black, and any text color can be
chosen).</li>
<li>Each new dot takes the next number after the highest one in the document, and so do copies
(Duplicate, copy and paste) and the dots on pages copied with Duplicate pages, or Copy pages and
Paste pages after selected (pages cut with Cut pages and pasted back keep their numbers); to
change a dot's number, select it and set <b>Number</b>.</li>
<li>When the dot shows a text, you type it after the click (Cancel places nothing); double-click
a dot to change it. A placed dot switched to show a text in Properties asks for its text when it
has none.</li>
<li>On rotated pages the number and the text stay upright.</li>
</ul>
<p class="tip">To count items by group, with totals, use Count (see
<a href="#measure">Measuring</a>).</p>
<h3 id="markup-author">Author name</h3>
<p class="where">Edit &gt; Author name for markups</p>
<p>It's recorded on your markups and printed on stamps.</p>
<h3 id="markup-spelling">Check spelling</h3>
<p class="where">Edit menu, on at first</p>
<p>While you type a comment, a text box, a form field with several lines, or with Edit text,
misspelled words get a red wavy underline (American English). Right-click one for corrections, or
<b>Add to dictionary</b> to stop flagging it (your words are remembered). If the click lands just
beside the word, the word where the text cursor is gets the corrections.</p>
<p>Abbreviations in capitals (HVAC) and names with capitals inside (KanzonasPDF) aren't flagged.
Click Check spelling again to turn it off.</p>


<h2 id="review">Reviewing comments (Review menu)</h2>
<p class="intro">Go through a document's comments and markups, answer them, give them a status,
and send, summarize, delete or flatten them. The Review menu has every command; the Review tab
has the ones used most.</p>
<h3 id="review-0">Add</h3>
<p class="shortcut">C, N</p>
<p class="where">Review &gt; Comment; Review &gt; Note; Review tab &gt; Add</p>
<p>The <b>Comment</b> tool (C) marks text and adds a comment beside it; the <b>Note</b> tool (N)
adds a sticky note anywhere. See <a href="#markup-comment">Comment</a> and
<a href="#markup-note">Sticky note</a>.</p>
<h3 id="review-1">Next comment</h3>
<p class="shortcut">Alt+Down / Alt+Up</p>
<p class="where">Review menu; Review tab &gt; Navigate</p>
<p><b>Review &gt; Next comment</b> (Alt+Down) and <b>Previous comment</b> (Alt+Up) walk through
every comment and markup in reading order, page by page, selecting each one. It wraps around at
the end.</p>
<p>The status bar shows where you are: "Markup 3 of 12 (page 2)".</p>
<h3 id="review-2">Markups list</h3>
<p class="shortcut">F7</p>
<p class="where">View &gt; Markups list or Review &gt; Markups list; Review tab &gt; Navigate;
View tab &gt; Panels</p>
<p>All markups in a table, page 1 first.</p>
<ul>
<li>Click a column heading to sort by it.</li>
<li>Filter it, and click a row to jump to its markup.</li>
<li>Export it to CSV, in the order shown. If the file can't be written (open in Excel, say), a
message tells you.</li>
</ul>
<p class="tip">Clicking a locked markup jumps to it without selecting it, and the list's Delete
leaves it: unlock it first.</p>
<h3 id="review-3">Show markups</h3>
<p class="where">Review &gt; Show markups; Review tab &gt; Show; View tab &gt; Display</p>
<p>Untick <b>Show markups</b> to hide every comment and markup and see the page as if unmarked.
Nothing is deleted; tick it again to bring them back.</p>
<ul>
<li><b>Show comment boxes</b> (View or Review menu) hides just the yellow boxes beside commented
text.</li>
<li><b>Show markups on the page</b> and <b>Show markups outside pages</b> hide one kind or the
other (see <a href="#start-12">Markups outside the page</a>).</li>
</ul>
<h3 id="review-4">Reply...</h3>
<p class="where">Review menu, a markup's right-click menu, or a row of the Markups list</p>
<p>Answers the selected markup, or a reply, with your name (<b>Edit &gt; Author name for
markups...</b>) and the date.</p>
<ul>
<li>Replies are kept the standard PDF way (a note "in reply to" the markup), so Acrobat,
PDF-XChange and Bluebeam show them as the same conversation, and theirs show here.</li>
<li>A reply is never an icon on the page: it shows in the Markups list, indented under its
markup, and above the text when you open the markup (double-click it, or Edit text...).</li>
<li>Moving the markup moves its replies.</li>
</ul>
<p>To change or remove a reply, right-click it in the Markups list &gt; <b>Edit reply...</b> or
<b>Delete reply</b> (the replies to it go too).</p>
<h3 id="review-5">Set status</h3>
<p class="where">Review &gt; Set status; the right-click menus</p>
<p>Gives the selected markups a status: <b>Accepted</b>, <b>Rejected</b>, <b>Cancelled</b>,
<b>Completed</b> or <b>No status</b>, and a separate <b>Marked</b> tick (a check mark for your
own follow-up).</p>
<ul>
<li>Each change is kept, with who made it and when (shown when you open the markup), and the
latest is the markup's status.</li>
<li>Statuses are stored as Acrobat stores them, so they travel with the file.</li>
</ul>
<h3 id="review-6">Markups list</h3>
<p><b>Threads and statuses</b> in the Markups list:</p>
<ul>
<li>The Replies column shows how many replies a markup has; click it to fold or unfold
them.</li>
<li>The Status column shows its status (a check mark when marked).</li>
<li>The second filter shows only the markups with one status (or no status, or marked, or
unmarked).</li>
<li>The text filter also finds a markup by the words of its replies.</li>
<li>Sorting by any column keeps each thread under its markup.</li>
</ul>
<h3 id="review-7">Export comments...</h3>
<p class="where">Review &gt; Export comments...; the Markups list's Export comments... button</p>
<p>Saves the comments (markups with their replies and statuses) as an XFDF file (the XML format
Acrobat and other programs read; or FDF, its PDF form), to send them without the whole PDF.</p>
<ul>
<li>The Markups list's <b>Export comments...</b> button exports only the markups it shows
(filter first).</li>
<li>Pictures and attached files aren't exported: they stay in the PDF.</li>
</ul>
<h3 id="review-import">Import comments...</h3>
<p class="where">Review &gt; Import comments...</p>
<p><b>Import comments...</b> adds an XFDF or FDF file's comments to another copy of the document,
on the same pages, as one undo step.</p>
<ul>
<li>A comment already in the document (the same name) is updated if it changed and left alone if
not, so comments sent back and forth don't pile up.</li>
<li>Replies attach to the markups they answer.</li>
<li>Comments for pages the document doesn't have are skipped, and a message says how many were
added, updated and skipped and why.</li>
<li>Notes written as rich text (as Acrobat writes them) keep their text and formatting both
ways.</li>
</ul>
<p class="tip">A comment file can't run anything: links, scripts and other actions in it are left
out, and a file that declares XML entities or is larger than 64 MB isn't read. A comment whose
position or size isn't a usable number (NaN, infinity, or beyond 10 million points) is skipped
and listed in the message; the rest are imported. An image stamp in a comment file is drawn only
from your own stamp library, by its name, never from another place on your computer or the
network.</p>
<h3 id="review-8">Summarize comments...</h3>
<p class="where">Review &gt; Summarize comments...</p>
<p>Makes a new PDF listing every comment: its page, type, author, date, status and text, with its
replies indented below it.</p>
<ul>
<li>Sort it by page, author, date or type.</li>
<li>Sorted by page, each page's thumbnail is beside its comments, as Acrobat's summary does;
untick Page thumbnails for a list alone.</li>
</ul>
<p>It opens in a new tab: print it (Ctrl+P) or save it (Ctrl+S).</p>
<h3 id="review-9">Delete comments</h3>
<p class="where">Review &gt; Delete comments...; Review tab &gt; Manage</p>
<p>Deletes everyone's comments, only yours, or only one person's, on all pages or the current
page. Undo brings them back.</p>
<h3 id="review-10">Flatten comments</h3>
<p class="where">Review &gt; Flatten comments...; Review tab &gt; Manage</p>
<p>Makes comments and markups a permanent part of the page while form fields stay fillable.
(<b>Document &gt; Flatten...</b> flattens form fields too, with the markups or without them.) Text in a flattened text box or
callout, in any language, still copies and searches as typed.</p>
<p>Redaction marks that aren't applied yet are never flattened: burned in, they would look like a
redaction with the text still under them. If there are any, it asks first:</p>
<ul>
<li><b>Apply them first</b>: the usual Apply redactions, for every mark in the document;</li>
<li><b>Keep them as marks</b>: they stay markups, the rest is flattened;</li>
<li>Cancel.</li>
</ul>
<p>The markups really become page drawing: no PDF program sees them as markups any more. Programs
that edit page content (Acrobat's Edit PDF, PDF-XChange's Edit Content, KanzonasPDF's Edit
objects) can still move that drawing, as they can the rest of the page, and so can you (Edit
objects selects each flattened markup as a group; Edit text changes its text). Flattening isn't a
lock; that's the same in Acrobat and Bluebeam.</p>
<p class="tip">Flattening is for sending a file whose markups everyone sees and prints exactly as
you made them. To make any later change detectable, digitally sign the PDF with the lock against
changes (certify): PDF readers that check signatures (Acrobat, PDF-XChange, KanzonasPDF) then
flag any later change.</p>


<h2 id="shapes">Shapes, lines and the pen</h2>
<p class="intro">Draw shapes, lines and freehand strokes as markups on top of the page. To draw
into the page itself, use the Drawing tab (see <a href="#drawing">Drawing tab</a>).</p>
<h3 id="shapes-tools">The tools</h3>
<p class="where">Markup tab &gt; Shapes; Tools &gt; Shapes</p>
<table border="1" cellpadding="3" cellspacing="0">
<tr><th>Keys</th><th>Tool</th></tr>
<tr><td>R / E / O</td><td>Rectangle / Ellipse / Circle</td></tr>
<tr><td>D / Y</td><td>Cloud / Polygon</td></tr>
<tr><td>L / A / Shift+L</td><td>Line / Arrow / Polyline</td></tr>
<tr><td>P</td><td>Pen</td></tr>
</table>
<p>Mask, Arc and Curve have no key. With the classic toolbars, the shapes share one toolbar
button: click its arrow to pick another.</p>
<h3 id="shapes-1">Arc</h3>
<p class="where">Markup tab &gt; Shapes; Tools &gt; Shapes &gt; Arc; CAD tab, under Circle's
arrow</p>
<ol>
<li>Pick <b>Arc</b> (as AutoCAD's three-point ARC).</li>
<li>Click the start, then a point the arc passes through, then the end. The arc follows the
pointer before the last click.</li>
</ol>
<p>Drag its three points to reshape it.</p>
<h3 id="shapes-2">Bend a line or arrow</h3>
<ol>
<li>Select the line or arrow.</li>
<li>Drag the diamond in its middle (in CAD mode: click it, move, click).</li>
</ol>
<p>It becomes a smooth curve through that point; the ends stay where they are and an arrowhead
follows the curve. Drag the diamond back onto the straight line to straighten it.</p>
<p class="tip">The <b>Curve</b> tool draws one directly: click the start, the end, then where it
bends to.</p>
<h3 id="shapes-3">Circle</h3>
<p class="shortcut">O</p>
<ol>
<li>Pick <b>Circle</b>.</li>
<li>Drag from the center to a point on the circle.</li>
</ol>
<p>In CAD mode, click the center, then a point on the circle, or type the radius on the command
line and press Enter. The radius is in the page's measuring unit, as <b>Measure &gt; Set
scale...</b> shows it (12'-6" also works, as does a decimal comma, 2,5); in inches on paper when
no scale is set.</p>
<p>It makes an ellipse markup, so Properties, the cloud border, moving and resizing work as for an
ellipse.</p>
<h3 id="shapes-4">Mask</h3>
<p class="where">Markup tab &gt; Shapes; Tools &gt; Shapes &gt; Mask</p>
<ol>
<li>Pick <b>Mask</b>.</li>
<li>Drag a box over what to hide.</li>
</ol>
<p>It's covered by a white box with no outline (like AutoCAD's Wipeout). Properties can change
its fill color or give it an outline (No border takes the outline away again).</p>
<p class="tip">A mask hides what's under it on screen and in print, but that content stays in the
file: use Redact to remove it for good.</p>
<h3 id="shapes-5">In CAD mode</h3>
<p>The tools that draw from one point to another work as in AutoCAD: click where it starts, move
(the shape follows the pointer with no button held), and click where it ends. They are Line,
Arrow, Rectangle, Ellipse, Circle, Cloud, Mask, Text box, Callout, Length, Radius, Calibrate Tape
Measure, the Eraser's box, Erase content, Capture area, Crop pages, Links, signature placeholders
and legends.</p>
<ul>
<li>It snaps, and Shift works, as when dragging.</li>
<li>Pressing, dragging and letting go is a click and a move: the shape goes on following the
pointer until you click where it ends. A click that shakes a little is still a click.</li>
<li>Escape or a right-click cancels the shape being drawn; zooming or scrolling between the two
clicks doesn't move its first point.</li>
<li>A click on a markup with the Eraser still deletes it at once, a click on a link with the
Links tool still opens it, and two clicks on the same spot with Text box make one of the default
size.</li>
<li>Note, Stamp, Count, Numbered dot and Image still place with one click.</li>
<li>The <b>Pen</b> draws from one click to the next: click to start, move to draw (no button
held), click to end; Escape drops the stroke.</li>
<li><b>Highlight</b> and the other text tools (Underline, Strikeout, Redact...) mark from a click
on the first letter to a click on the last.</li>
<li>A <b>Dimension</b>'s points are clicks too (in the other modes a drag gives its first
two).</li>
</ul>
<h3 id="shapes-6">Polygon / polyline</h3>
<p class="shortcut">Y, Shift+L</p>
<ol>
<li>Pick <b>Polygon</b> or <b>Polyline</b>.</li>
<li>Click each point.</li>
<li>Double-click or press Enter to finish.</li>
</ol>
<p>Backspace takes back the last point; Escape cancels.</p>
<h3 id="shapes-select">A drawing tool on a markup</h3>
<p>With a drawing tool (other than the Pen, which always draws), clicking an existing markup
selects it, and dragging moves it or its points, without changing tools.</p>
<ul>
<li><b>Shift+click on a markup</b> starts a new one right there instead (to start a line at the
end of another, say): nothing is selected or moved, and the point snaps to the markup's end or
corner when snapping is on. The pointer shows the drawing cross while Shift is held.</li>
<li><b>In CAD mode</b> a drawing tool always draws, as in AutoCAD, with no Shift needed: a click
on a markup starts the new one there (snapped to its end or corner). Select markups with Edit
objects or Select.</li>
</ul>
<h3 id="shapes-8">Hold Shift</h3>
<p>While drawing:</p>
<ul>
<li>lines, arrows, measurements and polyline segments snap to 45&deg; steps (horizontal,
vertical or diagonal);</li>
<li>rectangles, ellipses and clouds become perfect squares and circles.</li>
</ul>
<h3 id="shapes-9">Hold Shift while resizing</h3>
<ul>
<li>From a corner: squares and circles stay perfect, other markups keep their proportions.</li>
<li>Dragging a line's end: it keeps to 45&deg; steps.</li>
<li>Dragging a corner of a polygon, a polyline or a measurement: its sides stay straight (0, 45
or 90&deg;). Near a spot where both its sides come out straight, it lands there (a square
corner); elsewhere it slides along the nearest straight side, which gets longer or
shorter.</li>
</ul>
<h3 id="shapes-10">Eraser</h3>
<p class="shortcut">X</p>
<p class="where">Markup tab &gt; Erase; Tools &gt; Markup &gt; Eraser</p>
<p>Click a markup to delete it, or drag a box to delete every markup inside.</p>
<h3 id="shapes-11">Erase content</h3>
<p class="shortcut">Shift+E</p>
<p class="where">Home tab &gt; Tools; Tools &gt; Page tools &gt; Erase content; CAD tab &gt;
Edit</p>
<ol>
<li>Pick <b>Erase content</b> (like Bluebeam's).</li>
<li>Drag a box: the page's own content inside it (text, images and lines) is deleted for
good.</li>
</ol>
<ul>
<li>Lines and curves that cross the edge of the box are cut there, so a wall running through the
box keeps its outside parts.</li>
<li>A filled shape that crosses the edge (a solid color, a hatch pattern or a gradient) keeps its
outside part and loses what was inside the box; one entirely inside is removed.</li>
<li>Markups aren't touched (use the Eraser for those, which deletes a markup whole).</li>
<li>Ctrl+Z undoes it.</li>
</ul>
<p class="tip">Unlike redaction it leaves no black box. For confidential information use Redact,
which also cleans hidden copies (Erase content keeps the outline of a cut fill in the file,
hidden).</p>
<h3 id="shapes-12">Capture area</h3>
<p class="shortcut">Shift+P</p>
<p class="where">Home tab &gt; Tools (Capture); Tools &gt; Page tools &gt; Capture area</p>
<ol>
<li>Pick <b>Capture area</b> (like Bluebeam's Snapshot).</li>
<li>Drag a box: that area is copied, markups included.</li>
<li>Press Ctrl+V in KanzonasPDF, on any page or in another document: it's pasted at the same
size, <b>into the page itself</b> (page content, not a markup).</li>
</ol>
<p><b>Edit objects</b> (Shift+O) moves, resizes or deletes it, and <b>Erase content</b> erases in
it, as in the rest of the page. It's made of the original <b>vector</b> content: lines and text
stay sharp at any zoom and in print.</p>
<ul>
<li>A picture in it, such as a scanned sheet, keeps only its pixels inside the box, at its own
resolution: a capture of a scan is as sharp as the scan and only as big as the area.</li>
<li>Only what's inside the box is kept: text, pictures and lines outside it are removed from the
copy; a line crossing the edge is kept whole but only the inside part shows.</li>
<li>Pasted reaching past the page's edge, into the gray beside it, it goes in as an image markup
instead (the page itself shows nothing past its edge); move it like any markup.</li>
<li>A capture takes no time: its pictures are cut down to the area in the background, done
before you paste (a paste right after a capture of a large scan waits a moment for it).</li>
<li>Captures pasted earlier that you capture again stay as they are inside the new one (lines
stay lines). After many captures of captures of one spot, the ones holding the most are kept as
one picture each, at their own resolution, so the page stays quick to draw.</li>
</ul>
<p>The capture also pastes as a picture into Word, Excel, email and other programs.</p>


<h2 id="snap">Grid and snapping</h2>
<p class="intro">A grid over the page, and snapping that makes the points you draw or drag jump to
the grid, to objects or to the page.</p>
<h3 id="snap-where">Where the switches are</h3>
<p class="where">View menu; View tab &gt; Grid &amp; snap; Measure tab &gt; Scale &amp; snap;
Arrange tab &gt; Snap</p>
<p>The snap options are in the View menu and toolbar, in the <b>Grid &amp; snap</b> group of the
ribbon's View tab, the <b>Scale &amp; snap</b> group of the Measure tab and the <b>Snap</b> group
of the Arrange tab, in Grid settings, and in Preferences &gt; Pages and display. The CAD tab's
Measure group has the three snap switches too, as icons.</p>
<h3 id="snap-0">Show grid</h3>
<p class="where">View &gt; Show grid; the Grid button of the ribbon's snap groups</p>
<p><b>View &gt; Show grid</b> draws a grid over the page. It's only on screen: it isn't saved in
or printed with the PDF.</p>
<h3 id="snap-1">Grid settings</h3>
<p class="where">View &gt; Grid settings...; on the ribbon, under the arrow at the right of the
snap switches</p>
<p>Sets the spacing in inches, millimeters or points, measured on the paper, and how often a
darker line is drawn (at first, 0.5 inch and every fourth line). When zoomed far out, only the
darker lines are shown.</p>
<h3 id="snap-2">Snap to grid</h3>
<p class="where">View &gt; Snap to grid</p>
<p>Points you draw or drag jump to the nearest grid intersection.</p>
<h3 id="snap-3">Snap to objects</h3>
<p class="where">View &gt; Snap to objects</p>
<p>Points jump to:</p>
<ul>
<li>nearby markup corners, edge midpoints, centers and line ends;</li>
<li>the drawing's own line ends, midpoints and corners (useful on CAD sheets);</li>
<li>the corners, edge midpoints and center of the page's pictures (also turned ones), so a CAD
command's base point can be a picture's corner.</li>
</ul>
<h3 id="snap-5">Snap to page</h3>
<p class="where">View &gt; Snap to page</p>
<p>Points jump to the page's corners, the middles of its edges and its center, and onto its edges,
so a markup can be lined up exactly with the edge or the middle of the page.</p>
<h3 id="snap-what">What snaps</h3>
<ul>
<li>A pink square shows an object snap, a green circle a page snap, a blue cross a grid
snap.</li>
<li>When several are on, a nearby object wins, then the page, then the grid.</li>
<li>Snapping works for shapes, lines, measurements, polygons, callouts, text boxes, stamps, notes
and counts, and when moving or resizing markups.</li>
<li>The pen and text markup tools don't snap.</li>
</ul>
<h3 id="snap-8">Dragging a markup or a picture</h3>
<p>Dragging a markup or a picture (also a picture or other item of the page itself, moved with
Edit objects) snaps its whole box:</p>
<ul>
<li>With <b>Snap to page</b>, its left edge, center or right edge lines up with the page's left
edge, center or right edge, and its top, middle or bottom with the page's, each way on its own. A
green dashed guide shows what it lined up with (drop a picture near the middle of the sheet and
it settles exactly in the middle).</li>
<li>With <b>Snap to objects</b>, one of its corners, edge middles or center goes onto a nearby
markup's point or a point of the drawing itself (line ends and midpoints, corners; for the page's
own items moved with Edit objects, not their own points where they were). With both on,
whichever is nearer.</li>
<li>With <b>Snap to grid</b>, its top-left corner goes to the grid.</li>
</ul>
<h3 id="snap-9">Hold Alt</h3>
<p>Hold Alt while drawing or dragging to place a point freely, without snapping.</p>


<h2 id="kinds">Markup or page content</h2>
<p class="intro">What you add to a PDF is one of two kinds, and KanzonasPDF says which at every
step.</p>
<h3 id="kinds-0">Markups</h3>
<p>Markups (annotations: highlights, comments, notes, shapes and lines drawn with the Markup tab's
tools, stamps, measurements) sit <b>on top of the page</b>.</p>
<ul>
<li>They can be moved, hidden, deleted, put on layers or flattened.</li>
<li>The page under them stays as it was.</li>
<li>Other PDF readers list them as comments.</li>
</ul>
<h3 id="kinds-1">Page content</h3>
<p>Page content is the page itself: its own text, lines and pictures. These change it:</p>
<ul>
<li><b>Edit text</b> (also new text) and <b>Edit objects</b>;</li>
<li>the <b>Image</b> tool and <b>Erase content</b>;</li>
<li>the <b>Drawing</b> tab's tools.</li>
</ul>
<p>What they write is part of the page: every reader shows and prints it, and it can't be hidden
or taken off as a markup can.</p>
<h3 id="kinds-2">How to tell</h3>
<p>The Properties panel shows a tag above its title, for what's selected and for the tool you're
about to use:</p>
<ul>
<li><b>Markup: on top of the page</b> (violet);</li>
<li><b>Page content: changes the page itself</b> (teal).</li>
</ul>
<p>Each tool's tooltip starts with <b>Markup:</b> or <b>Page content:</b> too.</p>
<h3 id="kinds-3">Highlighting text two ways</h3>
<ul>
<li>The <b>Highlight</b> tool (Markup tab) adds a highlight markup over the words: it can be
removed, and a reviewer sees it as a comment.</li>
<li><b>Text background</b> (Properties, or the <b>ab</b> button above the box while editing text)
colors the words' background in the page itself, as a highlighter pen on paper. It's part of each
word's style, so it moves and rewraps with its words, prints always and isn't a comment.</li>
</ul>
<p>The same goes for <b>Underline</b> and <b>Strikethrough</b>: the Markup tab's are markups; the
ones in Properties while editing text change the text itself.</p>
<h3 id="kinds-4">The page's text in Properties</h3>
<p>Select text with Edit objects (or in CAD mode) and Properties shows its <b>Font</b>, <b>Font
size</b>, <b>Bold</b>, <b>Italic</b>, <b>Underline</b>, <b>Strikethrough</b>, <b>Text color</b>
and <b>Text background</b> (blank, or "several", when the selected text differs).</p>
<p>A change goes to all of it: the text is written again in the page where it is, each word
keeping the rest of its style, in one step Undo takes back, and it stays selected.</p>
<ul>
<li>A new size or font wraps a paragraph of several lines again to its own width, as Edit text
does.</li>
<li>A single line (a label), sideways text and blocks of text you added are written where they
are, their lines spread apart (or drawn together) as much as the size grows (or shrinks).</li>
<li>Text at an angle other than a quarter turn (a diagonal watermark) gets no underline,
strikethrough or background.</li>
</ul>
<p class="tip">To change single words, edit the text (Edit text) and select them in the box.</p>


<h2 id="drawing">Drawing tab</h2>
<p class="intro">The <b>Drawing</b> tab draws lines and shapes into the page itself, as its own
vector drawing, the way a CAD program's lines are part of a plotted sheet. The Markup tab's
shapes stay markups, on top of the page (see <a href="#kinds">Markup or page content</a>).</p>
<h3 id="drawing-0">Tools</h3>
<p class="where">Drawing tab &gt; Draw; Tools &gt; Drawing</p>
<p>Line, Arrow, Polyline, Polygon, Rectangle, Ellipse, Circle, Arc, Cloud and Pen. They're drawn
exactly as the Markup tab's shapes of the same name:</p>
<ul>
<li>a drag (in CAD mode, click, move, click);</li>
<li>Polyline and Polygon: a click at each point, double-click or Enter to finish;</li>
<li>Arc: the start, a point it passes through, then the end.</li>
</ul>
<p>The previews, snapping, Shift (45&deg; steps, squares and circles) and the CAD command line
work the same. A Drawing tool always draws: a click on a markup doesn't pick it.</p>
<p class="tip">On the CAD command line, "rect" is still the Markup tab's Rectangle: type "drawing
rect" for this one.</p>
<h3 id="drawing-1">Style</h3>
<p class="where">Properties panel; Drawing tab &gt; Styles</p>
<p>With a Drawing tool picked, the Properties panel shows that tool's style for the next
shapes:</p>
<ul>
<li>Line color, Fill (and No border, No fill);</li>
<li>Line width and Line style;</li>
<li>the Start and End arrowhead and Middle arrow of lines (none, open or closed);</li>
<li>Opacity and Fill opacity.</li>
</ul>
<p>Black, 1 pt, by default, as a drawing's lines usually are; saved for next time, apart from the
markup tools' styles. A shape with neither a line color nor a fill draws nothing.</p>
<h3 id="drawing-2">Its own layer</h3>
<p>Everything the Drawing tab draws goes on one layer of the PDF, <b>KanzonasPDF drawing</b>,
made the first time you draw.</p>
<ul>
<li>The Layers panel lists it: untick it to hide the drawing, on screen and in print, as other
PDF programs that show layers do.</li>
<li>Drawing on it again while it's hidden shows it.</li>
</ul>
<h3 id="drawing-3">Telling it apart from markups</h3>
<p>Four things show it:</p>
<ul>
<li>its own tab and its own layer;</li>
<li>the Properties tag <b>Page content: changes the page itself</b>, for its tools and for what
they drew;</li>
<li>an <b>orange</b> selection when Edit objects or CAD mode selects it (the page's other lines
and shapes show blue);</li>
<li>Properties also says it's on the layer KanzonasPDF drawing.</li>
</ul>
<h3 id="drawing-4">Changing it afterwards</h3>
<p class="where">Edit objects (Shift+O), also on the Drawing tab &gt; Edit</p>
<p>It's the page's own drawing, so <b>Edit objects</b> works on it as on any of the page's
lines:</p>
<ul>
<li>select, move, resize, rotate, delete and copy it;</li>
<li>change its Line color, Fill color, Line width, Line style and arrowheads in Properties;</li>
<li>put it To front, Forward, Backward or To back;</li>
<li>Group it with the drawing's own lines (each keeps its layer inside the group) and
Ungroup.</li>
</ul>
<p>It isn't in the Markups list and can't be flattened: it's already part of the page.</p>
<h3 id="drawing-5">Convert to drawing</h3>
<p class="where">Drawing tab &gt; Convert; Tools &gt; Drawing &gt; Convert to drawing; a markup's
right-click menu</p>
<ol>
<li>Select shape and line markups (rectangles, ellipses, circles, clouds, polygons, lines, arrows,
polylines, arcs and pen strokes).</li>
<li>Choose <b>Convert to drawing</b>.</li>
</ol>
<p>They become page drawing on the KanzonasPDF drawing layer, looking exactly as they did, and are
no longer markups. Measurements, notes, stamps, text boxes, callouts and highlights stay
markups.</p>
<h3 id="drawing-6">Undo</h3>
<p>Each shape drawn is one step, and so is each Convert to drawing. Save keeps them, and the file
opened again has them on their layer.</p>


<h2 id="properties">Colors, borders and styles</h2>
<p class="intro">The Properties panel sets the color, width, fill, opacity and other settings of
markups: of the one selected, or of the next ones a tool makes. The Tool chest keeps your
favorite styles one click away.</p>
<h3 id="properties-panel">The Properties panel</h3>
<p class="shortcut">F6</p>
<p class="where">View &gt; Properties panel; Tools &gt; Properties panel; Markup tab, Styles
group; View tab, Panels group</p>
<p>What it changes depends on what's picked:</p>
<ul>
<li>With a tool active, it sets that tool's <b>default style</b>, saved for next time. The
panel's title reads <b>Rectangle: default style</b> on an amber band (the next ones you make
with the tool).</li>
<li>With a markup selected, it changes <b>that markup</b>. The title reads <b>Selected:
Rectangle</b> on a blue band (the markup on the page).</li>
</ul>
<p>It sets the line color, the fill (or <b>No fill</b>), <b>No border</b> for boxes and shapes,
the text color, line width, font size, arrowheads, cloud border and opacity.</p>
<p>The <b>Opacity</b> slider applies when you let go of it, click its track, or press the arrow
keys on it. Picture markups, including captures pasted into the gray beside a page, take an
opacity too.</p>
<h3 id="properties-1">What you just drew is selected</h3>
<p>It stays selected with its tool still picked, so you can change its color, width or opacity
in Properties right away. Drag again to draw the next one (that one is then the one
selected).</p>
<p>Click an empty spot or press Esc to deselect it; Properties then sets the tool's style
again.</p>
<p class="tip">In CAD mode, as in AutoCAD, what you draw isn't selected.</p>
<h3 id="properties-2">Set as Default</h3>
<p class="where">Right-click a markup &gt; Set as Default</p>
<p>The markup's style becomes its tool's default style, for the next ones you make with that
tool (as Bluebeam's Set as Default).</p>
<h3 id="properties-4">Fill opacity</h3>
<p class="where">Properties panel, for text boxes, callouts, rectangles, ellipses, circles,
polygons, clouds, Area, Perimeter and Volume</p>
<p>How solid the fill is, from 100 (solid) to 0 (none). The outline and the text keep the
<b>Opacity</b>.</p>
<p>The fill is drawn at both together: a fill opacity of 50 on a markup at an opacity of 50 is a
quarter solid. It's drawn in the markup itself, so other PDF viewers show it too.</p>
<h3 id="properties-lines">Arrowheads and line style</h3>
<p class="where">Properties panel, for Line, Arrow, Polyline, Arc and Curve</p>
<ul>
<li><b>Start arrowhead</b> and <b>End arrowhead</b>: each its own kind (open, closed, reversed,
circle, square, diamond, bar, or none), so a line can point both ways.</li>
<li><b>Middle arrow</b> (open or closed): halfway along the line, pointing the way it was
drawn.</li>
<li><b>Line style</b>: solid, dashed, dotted or dash-dot, its dashes as long as the line is
wide.</li>
</ul>
<p>When one end is closed (filled), a circle, square or diamond at the other end is filled too:
a PDF line has one fill color for its ends.</p>
<p class="tip">PDF has no middle arrowhead, so the middle arrow is drawn into the markup itself.
KanzonasPDF keeps it, but another program that draws the markup again from its settings shows
the line without it.</p>
<h3 id="properties-6">Arrowhead size</h3>
<p class="where">Properties panel, for lines, arrows, polylines, arcs, curves, callouts and
dimensions</p>
<p>Sizes the arrowheads, the other line ends and the middle arrow from 25% to 500% of the size
the line width gives (100%), so a thin line can have big heads.</p>
<p>Other PDF programs know its ends; one that draws the markup anew from its settings draws them
at the usual size.</p>
<h3 id="properties-7">Picking a color</h3>
<p>Every color button and color command opens the same color window: Properties, Edit objects'
<b>Line color...</b>, <b>Fill color...</b> and <b>Text color...</b>, the text editing box,
<b>Bookmark color...</b>, Watermark, Background and Batch processing.</p>
<p>Above the usual color chooser it has two rows of swatches:</p>
<ul>
<li><b>Recent</b>: the last 12 colors you picked anywhere in KanzonasPDF, newest first (still
there after a restart).</li>
<li><b>In this document</b>: the colors the open document's markups use (their line, fill and
text colors), the most used first.</li>
</ul>
<p>Click a swatch to pick its color; point at it to see its value (#rrggbb). Any color you pick,
from a swatch or from the chooser, moves to the front of Recent. A row shows only when it has
colors (no document open: no In this document row).</p>
<h3 id="properties-9">Reset defaults</h3>
<p class="where">Properties panel, with a tool picked</p>
<p>Puts the tool back to its original style.</p>
<h3 id="properties-10">Tool chest</h3>
<p class="shortcut">F8</p>
<p class="where">View &gt; Tool chest; Markup tab, Styles group; View tab, Panels group</p>
<p>Your favorite markup styles, one click away. F8 or the button opens it and, when it's
showing, closes it again (if it's behind the Properties tab, it's brought to the front).</p>
<ol>
<li>Click an entry.</li>
<li>Draw: you get that tool with that color and size. The tool's normal settings stay as they
were.</li>
</ol>
<p>It starts with a few ready-made entries: red revision cloud, yellow and green highlight, red
arrow, blue box, red note text box, yellow callout, APPROVED and REJECTED stamps. Rename or
delete them (right-click).</p>
<ul>
<li>To save your own: draw and style a markup, select it and click <b>Add</b> (with no markup
selected, Add saves the settings of the markup tool picked).</li>
<li><b>More</b> &gt; Add the starter tools brings the ready-made ones back.</li>
<li><b>More</b> &gt; Export tool chest... and Import tool chest... share a chest with
others.</li>
</ul>


<h2 id="rotate">Rotating markups</h2>
<p class="intro">Turn a shape by its round handle, or type an exact angle in the Properties
panel.</p>
<h3 id="rotate-handle">With the round handle</h3>
<ol>
<li>Select a shape.</li>
<li>Drag the <b>round handle</b> above it. In CAD mode: click it, move, click.</li>
</ol>
<p>Hold Shift for 15&deg; steps.</p>
<h3 id="rotate-angle">By an exact angle</h3>
<p class="where">Properties panel &gt; Rotation</p>
<p>Type an angle in <b>Rotation</b> (counterclockwise).</p>
<p class="tip">Text boxes and callouts rotate in 90&deg; steps (a limitation of PDF text
boxes).</p>


<h2 id="arrange">Align, distribute and order</h2>
<p class="intro">Line items up, space them evenly, put them in front of or behind each other,
group them and flip them. They can be markups or the page's own lines, shapes, pictures and
text.</p>
<h3 id="arrange-align">Align</h3>
<p class="where">Arrange menu; Arrange tab, Align group; CAD tab, Edit group; the Arrange toolbar,
with the classic toolbars</p>
<ol>
<li>Select two or more items.</li>
<li>Choose <b>Align left</b>, <b>Align centers (horizontally)</b>, <b>Align right</b>, <b>Align
top</b>, <b>Align middles (vertically)</b> or <b>Align bottom</b>.</li>
</ol>
<p>The items can be of any kind and mixed: markups, and the page's own lines, shapes, pictures and
text selected with Edit objects or a CAD mode selection box. Text of the page only moves (its box
keeps its size). The whole change is one Ctrl+Z.</p>
<h3 id="arrange-1">Align relative to</h3>
<p class="where">Arrange &gt; Align relative to; Arrange tab, Align to group; the dropdown on the
Arrange toolbar</p>
<p>What the items line up with:</p>
<ul>
<li><b>Align to first selected</b> (the default)</li>
<li><b>Align to last selected</b></li>
<li><b>Align to whole selection</b></li>
<li><b>Align to page</b></li>
</ul>
<p>First and last go by the order you selected things in, markups and the page's own objects
alike. The first-selected markup has a bolder outline.</p>
<h3 id="arrange-2">Distribute horizontally</h3>
<p class="where">Arrange menu; Arrange tab, Distribute group; CAD tab, Edit group</p>
<p><b>Distribute horizontally</b> and <b>Distribute vertically</b> work on three or more items:
they make the gaps equal, and the outer two stay put.</p>
<h3 id="arrange-3">Bring to front</h3>
<p class="where">Arrange menu; Arrange tab, Order group; Drawing tab, Order group; CAD tab, Edit
group</p>
<p>Four commands change which item is drawn over which:</p>
<table border="1" cellpadding="3" cellspacing="0">
<tr><th>Keys</th><th>Command</th></tr>
<tr><td>Ctrl+Shift+]</td><td><b>Bring to front</b></td></tr>
<tr><td>Ctrl+]</td><td><b>Bring forward</b></td></tr>
<tr><td>Ctrl+[</td><td><b>Send backward</b></td></tr>
<tr><td>Ctrl+Shift+[</td><td><b>Send to back</b></td></tr>
</table>
<p>With pictures or shapes of the page itself selected (Edit objects tool), they change their
order on the page instead (see <a href="#editobjects-9">Stacking order</a>).</p>
<h3 id="arrange-4">Group</h3>
<p class="shortcut">Ctrl+G</p>
<p class="where">Arrange menu; Arrange tab, Group group; the right-click menu</p>
<p><b>Group</b> makes the selected markups one group: a click on any of them selects them all, so
they move, copy, change style (Properties) and delete together. Copies are a group too.</p>
<ul>
<li><b>Ungroup</b> (Ctrl+Shift+G) makes them separate again.</li>
<li>Grouping groups already grouped among them makes one bigger group.</li>
<li>Align and Distribute move a group as one item, so its markups keep their places in it.</li>
</ul>
<p>It's the PDF standard's group (a markup "in reply to" the first, of the Group kind), so Acrobat
keeps them together too; in other programs they stay separate markups.</p>
<p class="tip">Markups and the page's own objects can't be one group (a PDF keeps the two apart):
with both selected Group stays grayed out, and its tooltip says why.</p>
<h3 id="arrange-drawing">Grouping the page's own drawing</h3>
<p class="where">Edit objects tool or CAD mode; then Arrange &gt; Group, the Drawing tab's Group
group or the right-click menu</p>
<p>With lines, shapes, pictures and text of the page's own drawing selected, <b>Group</b> makes
them one drawing group, the kind CAD programs export blocks as. A click on any of it, its text
too, selects it all, and it moves, copies and deletes as one object. Ungroup takes it apart
again, its pieces left selected.</p>
<ul>
<li>It's drawn where the last of them was, so something drawn between them comes out under
it.</li>
<li>Its text is written again inside it in its own font, size and color, as moving text does; it
can still be found and copied. Edit text still changes it, but a line changed that way comes out
of the group (group it again, or Ungroup first and Group after).</li>
<li>Objects on different layers can be one group: each keeps its own layer inside it, so turning
a layer off in the Layers panel still hides just that layer's objects.</li>
<li>Objects drawn under different clipping (cut to different areas) can't be one group, nor parts
of a tagged page that belong to different tags.</li>
</ul>
<p>A selected group shows as one box, and Properties names it with what it holds, for example
<b>Selected: Group (31 objects)</b> (the objects in groups inside it counted too). On a big
drawing grouping and moving a group are quick: they work from the objects as already read.</p>
<h3 id="arrange-5">Flip horizontally</h3>
<p class="where">Arrange menu; Arrange tab, Group group; the right-click menu</p>
<p><b>Flip horizontally</b> and <b>Flip vertically</b> mirror the selection left for right or top
for bottom across its middle, as the page is shown.</p>
<ul>
<li>A group flips as one (each part to its mirrored place).</li>
<li>The page's own objects selected with Edit objects flip too.</li>
<li>Text keeps reading the right way round.</li>
</ul>
<p class="tip">CAD mode's Mirror does the same across any line you click.</p>


<h2 id="objects">Objects panel and locking</h2>
<p class="intro">List the markups on a page, pick one that's covered by others, change their
order, and lock or hide them one by one.</p>
<h3 id="objects-0">Objects panel</h3>
<p class="where">View &gt; Objects panel; View tab, under the Panels group's arrow; its icon on
the panel strip</p>
<p>Every markup on the current page, from front (top of the list) to back.</p>
<ul>
<li>Click a row to select that markup, even when it's completely covered by others;
Ctrl/Shift+click selects several.</li>
<li><b>Front</b>, <b>Up</b>, <b>Down</b> and <b>Back</b> change the stacking order.</li>
</ul>
<p>The last row, <b>Page content</b>, is the original PDF itself. Its text and drawing aren't
separate objects you can pick (a CAD sheet can contain over 100,000 line pieces).</p>
<p class="tip">Use Edit text for the page's text and the Layers tab for CAD layers.</p>
<h3 id="objects-1">Lock column</h3>
<p class="shortcut">Ctrl+L</p>
<p class="where">Arrange &gt; Lock selected; Arrange tab, Lock group; the Lock column of the
Objects panel</p>
<p>A locked markup behaves as if it were part of the page. It can't be clicked, moved, selected
or erased, and dragging on it starts a selection box or a new markup instead.</p>
<p>Untick Lock (or use <b>Arrange &gt; Unlock all markups</b>) to edit it again.</p>
<p class="tip">The lock is the PDF's standard "locked" flag, so Acrobat and PDF-XChange respect it
too.</p>
<h3 id="objects-2">Show column</h3>
<p>Untick Show to hide a single markup. It stays in the file.</p>
<p class="tip">Unticking Show markups in the Review menu hides them all.</p>


<h2 id="stamps">Stamps</h2>
<p class="intro">Stamp a page with a word such as APPROVED, your own text or picture, or a stamp
you fill in when you place it.</p>
<h3 id="stamps-tool">Stamp tool</h3>
<p class="shortcut">M</p>
<p class="where">Tools &gt; Markup &gt; Stamp; Home tab, Insert group; Markup tab, Callout &amp;
stamps group; CAD tab, Markup group</p>
<ol>
<li>Pick <b>Stamp</b>.</li>
<li>Pick a stamp in Properties (APPROVED, DRAFT, ...), or type your own text.</li>
<li>Click to place it.</li>
</ol>
<p><b>Alt+wheel</b> before you click makes the stamp larger or smaller, as for a signature.</p>
<p>A stamp shows at most 200 characters of its text, and a fill-in stamp at most 20 rows.</p>
<h3 id="stamps-1">Add my name</h3>
<p><b>Add my name</b> and <b>Add the date</b> are separate checkboxes in Properties. Changing them
on a placed stamp redraws it (a re-added date shows today's date).</p>
<h3 id="stamps-2">Add image stamp...</h3>
<p class="where">Properties, with the Stamp tool picked</p>
<p>Adds your own picture (PNG, JPG or BMP) to the stamp list.</p>
<h3 id="stamps-3">Fill-in stamps</h3>
<ol>
<li>Pick <b>Fill-in: PO # / Date ordered</b> or <b>Fill-in: Req # / Date submitted</b> in the
stamp list.</li>
<li>Click to place it.</li>
<li>Type the number and the date in the box that asks for them. The date starts as today, in your
Preferences &gt; You date format.</li>
</ol>
<p>Double-click a placed one to change what it says; it resizes to fit. Its comment text (in the
Markups list, its CSV and other PDF programs) reads like "PO # PO-4471, Date ordered
10/26/2026".</p>


<h2 id="legends">Legends</h2>
<p class="intro">A box that lists the kinds of markups on a page or in the document, with a sample
of each, how many there are and their measured totals. It keeps itself up to date.</p>
<h3 id="legends-0">Legend</h3>
<p class="where">Tools &gt; Markup &gt; Legend; Markup tab, Callout &amp; stamps group; CAD tab,
under Stamp's arrow</p>
<ol>
<li>Pick <b>Legend</b>.</li>
<li>Click where its top-left corner goes, or drag a box to set its width (its text is sized to
fit).</li>
</ol>
<p>As in Bluebeam, it places a box listing the kinds of markups used. Each row has:</p>
<ul>
<li>a small sample drawn in that markup's own style (color, line width, fill, cloud,
arrowhead...);</li>
<li>its label: the tool's name, or the markup's subject when it has one (as markups from Bluebeam
often do), a count's group name, or a stamp's word;</li>
<li>how many there are.</li>
</ul>
<p>Markups of one kind in different styles (red clouds and blue clouds) get a row each.
Measurements also show their total length, area or volume, in the page's units (<b>Measure &gt;
Set scale...</b>).</p>
<h3 id="legends-1">It updates by itself</h3>
<p>When markups are added, changed or deleted, the legend changes as part of the same change:
Ctrl+Z takes the markup and the legend's update back together, and Redo puts both back.</p>
<p>It never counts itself or another legend, nor hidden markups, redaction marks, signature
placeholders, or the replies and review statuses of a comment thread (they're part of the markup
they answer).</p>
<p>Applying redactions draws it again from the markups left (see
<a href="#sign-7">Redaction</a>).</p>
<h3 id="legends-2">Options</h3>
<p class="where">Properties panel: set them before placing, with the Legend tool picked, or on a
selected legend</p>
<ul>
<li><b>Title</b>: Legend to start with; empty for none.</li>
<li><b>Markups from</b>: <b>This page</b> or the <b>Whole document</b> (every page, the totals in
this page's units).</li>
<li><b>Show the count</b> and <b>Show measurement totals</b>.</li>
<li><b>Text size</b>, <b>Border</b> and its color, the fill and the text color.</li>
</ul>
<p>It moves, resizes (its text grows or shrinks with the box), copies, locks and undoes like any
markup. It's a standard stamp markup with its own appearance, so other PDF programs show and print
it as it looks here, and <b>Review &gt; Flatten comments...</b> makes it part of the page.</p>


<h2 id="images">Pictures and attached files</h2>
<p class="intro">Put a picture or an SVG drawing into the page, or attach any file (a video, a
spreadsheet, a photo) so it travels inside the PDF.</p>
<h3 id="images-0">Image tool</h3>
<p class="where">Tools &gt; Markup &gt; Image; Home tab, Insert group; CAD tab, under Stamp's
arrow</p>
<ol>
<li>Pick <b>Image</b>.</li>
<li>Drag a box, or click to place the picture at its natural size.</li>
<li>Pick a picture (PNG, JPEG, BMP, GIF, TIFF) or an SVG drawing.</li>
</ol>
<p>In a box, it's fitted inside keeping its proportions. The picture is embedded in the PDF at
its original quality and file size and becomes part of the page itself, like Acrobat's Add Image:
PDF viewers can't move or delete it.</p>
<p>An SVG goes in as its own lines, shapes and text, sharp at any zoom, as one group in <b>Edit
objects</b> (Ungroup takes it apart into its shapes). A picture an SVG only links to, in another
file, is left out.</p>
<ul>
<li>Move, resize, rotate or delete it with <b>Edit objects</b> (Shift+O), as in Acrobat and
PDF-XChange.</li>
<li>For a picture that stays a movable markup, use <b>Add image stamp...</b> with the Stamp
tool.</li>
<li>Placed signatures, initials and dates are part of the page the same way.</li>
</ul>
<h3 id="images-1">Attach file tool</h3>
<p class="where">Tools &gt; Markup &gt; Attach file; Home tab, Insert group; Markup tab, Callout
&amp; stamps group</p>
<ol>
<li>Pick <b>Attach file</b>.</li>
<li>Click where the paperclip icon should go.</li>
<li>Pick any file, such as a video, spreadsheet or photo.</li>
</ol>
<p>The file is embedded inside the PDF, so it travels with it. <b>Double-click the icon</b> to
open the file in the program your computer uses for it (videos play in your normal video player).
Adobe Acrobat, Bluebeam and PDF-XChange can open these too.</p>
<p>Videos don't play inside the page: that only works in a few PDF readers, so attaching is the
reliable way to send a video with a PDF.</p>
<p class="tip">Large files make the PDF just as much larger (you're warned above 50 MB).</p>
<h3 id="images-3">Attachments</h3>
<p class="where">Document &gt; Attachments...; Pages tab, under the Document group's arrow</p>
<p>Every file attached to this PDF, including ones added by other programs. <b>Open</b>, <b>Save
as...</b>, <b>Go to</b> its page, or <b>Delete</b>.</p>
<p>For your safety, Open asks first and only opens common documents, pictures, sound, video and
drawings (PDF, text, Word/Excel/PowerPoint without macros, images, MP3/MP4, DWG/DXF...). Anything
else, including programs, scripts, web pages and Office files with macros, is not opened.</p>
<p class="tip">To open a file Open refuses, use Save as and open it yourself if you trust it. On
Windows, opened copies are marked as downloaded from the internet, so Windows and Office treat
them with the same care.</p>


<h2 id="editobjects">Editing the PDF's own objects</h2>
<p class="intro">Select, move, resize, turn, restyle, copy and delete the pictures, shapes and
text that are part of the page itself, not markups on it.</p>
<h3 id="editobjects-tool">Edit objects tool</h3>
<p class="shortcut">Shift+O</p>
<p class="where">Tools &gt; Edit objects; Home tab, Tools group; Drawing tab, Edit group; CAD tab,
Select group</p>
<ol>
<li>Pick <b>Edit objects</b>.</li>
<li>Point at an object to see it outlined.</li>
<li>Click to select it.</li>
</ol>
<p>Like Bluebeam's Edit content, it works on the pictures (logos, photos, scans) and vector shapes
(lines, rectangles, circles, curves, filled areas, CAD line work) that are part of the page
itself, not on markups. In the CAD mouse mode it takes the markups drawn on the drawing too (see
<a href="#cad">CAD mode</a>).</p>
<p>Lines are picked up within a few pixels; a filled shape is picked up anywhere inside it.</p>
<p class="tip">Outside CAD mode, clicking the wrong kind of thing says in the status bar which tool
picks it: <b>Select</b> on the page's own lines or pictures, <b>Edit objects</b> on a
markup.</p>
<h3 id="editobjects-1">Text</h3>
<p>The page's own text (text you added, and the text of the PDF) is selected a paragraph at a
time: click a word to select its paragraph. Everything you added in one go comes together.</p>
<ul>
<li>A selection box takes text only when there are no pictures or shapes in it, so a box around
a drawing detail selects its line work, not its labels.</li>
<li>Ctrl+click adds text to a selection.</li>
<li>Press <b>Delete</b> (or Backspace), or right-click &gt; <b>Delete</b>, to remove it.</li>
<li>Drag it to move it (highlights and other markups on it move along).</li>
<li>Where it can, it moves just as the PDF wrote it, in its own fonts, so a formula keeps its symbols.</li>
<li>Moved onto a shaded band or a filled box, it stays in front of it.</li>
<li>Copy, Cut, Paste and Duplicate (Ctrl+C, Ctrl+X, Ctrl+V, Ctrl+D) copy it with its styles as
page text, also to another page or document (see <a href="#clipboard">Copy, cut and
paste</a>).</li>
</ul>
<p>In the <b>CAD</b> mouse mode, selecting works as in AutoCAD instead: a blue window (left to
right) takes the lines, text, pictures and markups entirely inside it, a green crossing box (right
to left) everything it touches, text and line work together. Clicks, boxes and lassos add to the
selection, Shift takes out of it and Escape clears it, and the CAD tab's commands change it (see
<a href="#cad">CAD mode</a>).</p>
<p>Text isn't resized, rotated or re-stacked here: change its words, font and size with Edit
text. Pictures and lines under it stay.</p>
<p class="tip">If other text overlaps it so closely that some of its letters would go too,
KanzonasPDF asks first.</p>
<p><b>Scanned pages:</b> the text recognized on a scan (OCR) is picked here, in CAD mode too, as
the words you see in the scan.</p>
<ul>
<li>The pointer outlines them; a click, box or lasso takes them.</li>
<li>Moved or deleted on their own, the words in the scan move or go too, as with Edit text (see
<a href="#edittext-13">Scanned pages</a>).</li>
<li>Taken with the scan's picture (a box around the whole sheet), they move with it as they
are.</li>
<li>Their color, font and size are changed with Edit text, not here.</li>
</ul>
<p>Other invisible text, such as the searchable copy of a CAD drawing's text, isn't selected: a
click there takes the lines drawn.</p>
<h3 id="editobjects-2">Groups</h3>
<p>A drawing group the page places as one piece (flattened markups and stamps become these, and
some programs export a whole drawing as one) is selected, moved, resized, rotated, deleted and
re-stacked as one object, as in Acrobat and PDF-XChange. A click on text inside a group selects
the group.</p>
<p>A group that fills the whole page isn't picked by a click (that would grab the sheet whenever
you click blank paper): drag a selection box around the page to select it.</p>
<ul>
<li>Right-click &gt; <b>Group</b> (Ctrl+G) makes the selected lines, shapes, pictures, text
and groups one group (see <a href="#arrange-drawing">Grouping the page's own drawing</a>).</li>
<li>Right-click a group &gt; <b>Ungroup</b> to take it apart: it looks the same, but its shapes
and pictures become separate objects you can select one by one, and its text can be changed with
Edit text.</li>
<li>A group holding just one other group (as many programs write them) is taken apart in one go;
a group with groups inside still has those after one Ungroup.</li>
</ul>
<h3 id="editobjects-3">Several at once</h3>
<ul>
<li>Ctrl+click adds or removes an object.</li>
<li>Drag a box from empty space to select everything entirely inside it (Ctrl+drag adds to the
selection). In CAD drawings one "shape" is often many separate lines, so a box is the quickest
way to grab it.</li>
</ul>
<p><b>Across pages:</b> what's selected on one page stays selected (outlined in dashed blue) while
you add to the selection on another. Delete deletes all of it as one step (one Undo brings it all
back), and the other commands (moving, the arrow keys, Copy, Properties...) work on what's
selected on the page you're on. A plain click starts over.</p>
<h3 id="editobjects-move">Move, resize and turn</h3>
<p><b>Move:</b> drag the selection. The shapes follow the pointer (they are not an empty box), and
text moves as itself, leaving its old spot empty, so it doesn't look copied while you drag. The
page itself changes only when you let go, so a large group stays quick to drag. Let go over
another page and it moves there (its outline shows where it lands); markups dragged with Select do
the same.</p>
<p><b>Resize:</b> drag a corner handle to resize it, keeping its proportions (hold Shift to
stretch freely), or a side handle to make it wider or taller. Resizing a shape also scales its
line thickness. In CAD mode a handle is clicked, moved and clicked again (see
<a href="#cad">CAD mode</a>).</p>
<p><b>Turn:</b> drag the <b>round handle</b> above it. It turns about its middle, the angle shows
in the status bar, and Shift turns it in 15&deg; steps. To turn it by an exact angle, right-click
&gt; <b>Rotate by an angle...</b> and type the degrees (counterclockwise, as a markup's Rotation;
-90 turns it a quarter clockwise).</p>
<p>The <b>Properties</b> panel shows the angle too:</p>
<ul>
<li>One picture or group shows its <b>Rotation</b>: type an angle and it turns to it.</li>
<li>Lines and shapes, or several objects, keep no angle of their own, so it shows <b>Rotate
by</b>: how far they've turned since you selected them. Type a number, or step it with the
arrows, 5&deg; at a time, and they turn by the difference; a new selection starts at 0.</li>
</ul>
<p class="tip">Text is moved, not turned, so a selection with text in it has no round handle
(CAD mode's Rotate leaves text where it is the same way).</p>
<h3 id="editobjects-5">Line width</h3>
<p class="where">Properties panel, with lines or shapes that have an outline selected (Edit
objects, or CAD mode)</p>
<p>It shows their width as drawn on the page, in points (blank when they differ). Type a width and
press Enter, or step it with the arrows, and they're drawn that wide. Each change is one step
Undo takes back; the rest of the page stays as it was.</p>
<p>It's the width on the page, whatever scale a line is drawn at in the drawing.</p>
<p class="tip">To see every line thin for a while without changing the file, use <b>View &gt; Show
line weights</b>.</p>
<h3 id="editobjects-style">Colors, line style and arrowheads</h3>
<p class="where">Properties panel, next to Line width, for the same selection</p>
<ul>
<li><b>Line color</b> (lines and outlines) and <b>Fill color</b> (filled shapes), as the drawing
has them.</li>
<li><b>Line style</b>: solid, dashed, dotted, dash-dot.</li>
<li>For lines (straight, polylines and curves, not closed shapes): <b>Start arrowhead</b>, <b>End
arrowhead</b> and <b>Middle arrow</b>: none, open or closed (an outlined triangle).</li>
<li><b>Arrowhead size</b>: from 25% to 500% of the size the line's width gives (100%). It stays
when the line's width, Line style or arrowheads change.</li>
</ul>
<p>The arrowheads become part of the line: they move, turn and change color with it, and they're
as wide as the line. On a dashed or dotted line they're still drawn solid.</p>
<p>Each change is one step Undo takes back; picking none takes the arrowheads off again. The
Drawing tab's Line, Arrow, Polyline and Arc tools have Arrowhead size too.</p>
<h3 id="editobjects-menu">Delete and the right-click menu</h3>
<p>Delete (or Backspace) deletes the selection. Escape deselects. Right-click the selection
for:</p>
<ul>
<li>Cut, Copy, Paste and Duplicate;</li>
<li>Group, and Ungroup (groups);</li>
<li><b>Line color...</b>, <b>Fill color...</b> and <b>Text color...</b>;</li>
<li>Rotate clockwise, Rotate counterclockwise and Rotate by an angle... (not with text
selected);</li>
<li>the stacking order commands, Add link... and Delete;</li>
<li>for one picture, Copy picture (Ctrl+V pastes it as an image markup) and Save picture
as....</li>
</ul>
<h3 id="editobjects-8">Duplicate</h3>
<p class="shortcut">Ctrl+D</p>
<p>Puts copies of the selected text, pictures and shapes slightly down and to the right on the same
page, selected, so you can drag them into place.</p>
<p><b>Copy</b> (Ctrl+C), <b>Cut</b> (Ctrl+X) and <b>Paste</b> (Ctrl+V) take them to another page or
document (see <a href="#clipboard">Copy, cut and paste</a>).</p>
<h3 id="editobjects-9">Stacking order</h3>
<p class="where">Right-click menu; Arrange menu</p>
<p>When the page's own objects cover each other, select one and use <b>Bring to front</b>
(Ctrl+Shift+]), <b>Bring forward</b> (Ctrl+]), <b>Send backward</b> (Ctrl+[) or <b>Send to
back</b> (Ctrl+Shift+[).</p>
<ul>
<li>Front and back mean in front of or behind everything on the page, the page's text
included.</li>
<li>Forward and backward move it past the next object it overlaps.</li>
</ul>
<p>The object keeps its colors, line style and transparency. If it was cut to a clipping outline
where it was, it isn't any more where it lands.</p>
<h3 id="editobjects-notes">Good to know</h3>
<ul>
<li>Only the selected objects change: moving, resizing and rotating keep their place in the
drawing order (text printed over a picture stays on top), their colors and line styles, and
pictures aren't recompressed, so quality doesn't drop. Ctrl+Z undoes each change.</li>
<li>One exception: text, a line or an outline moved onto a shaded or filled area drawn after it
comes in front of it, so it doesn't vanish under it. A filled shape or picture keeps its place (it
would cover what it lands on); use <b>Bring to front</b> to put it on top.</li>
<li>Objects inside a grouped object (a form XObject; use Ungroup first) and clipping outlines
can't be selected with this tool.</li>
<li>On very large drawings, the first click on a page takes a moment while the page is
read.</li>
</ul>


<h2 id="edittext">Editing the PDF's own text</h2>
<p class="intro">Change the page's own words, or add new ones, with one tool: <b>Edit text</b>.
What you type is written into the page itself, not added as a markup.</p>
<h3 id="edittext-0">New text</h3>
<p class="shortcut">Ctrl+E</p>
<p class="where">Tools &gt; Edit text; Home tab &gt; Tools; CAD tab &gt; Edit</p>
<ol>
<li>Pick <b>Tools &gt; Edit text</b>.</li>
<li>Click an empty spot and type. Shift+Enter starts a new line.</li>
<li>Press Enter, or click elsewhere, to finish.</li>
</ol>
<p>One tool both changes the page's text and adds to it, so there's no switching between two. The
text is written into the page itself, like Acrobat's Add Text: PDF viewers can't change it, and
Edit text changes it later. New text is remembered as one block: Edit text opens all of it again
(see <a href="#edittext-2">Edit text you added</a>). Only the letters used are stored in the
file.</p>
<p>When text is selected, a click on an empty spot only clears the selection; click again to type
there.</p>
<p>With Edit text picked and no text open, Properties shows <b>New text</b>: pick its font there
(any installed font, plus Bold and Italic), its size and its color.</p>
<ul>
<li>The <b>Font size</b> and the <b>Font</b> can also be changed while you type: they change the
words selected in the box, or all of them when none are, and show right away.</li>
<li>Your next text starts in the New text font and size again.</li>
<li>The style buttons above the box style single words, as in Edit text (see
<a href="#edittext-6">Bold, italic, underline and color for single words</a>).</li>
</ul>
<p class="tip">Edit text took the place of the Add text tool (Shift+T), which was a tool of its
own.</p>
<h3 id="edittext-box">The box you type in</h3>
<p>For new text and for text being edited:</p>
<ul>
<li>The box is as wide as what you type, growing and shrinking with it. Drag a side handle of the
box to make it narrower, and the words wrap to its width.</li>
<li>It's see-through: the page's lines, text and markups under it show, so you can line the words
up with them. While you edit text, that text is taken off the page under the box.</li>
<li>Text typed enlarged (see <a href="#edittext-small">Small text when zoomed out</a>) is in a
white box, as is Edit text's on a drawing sheet heavy enough to take a moment to draw. There,
text dragged with Edit objects moves as its outline, and stays put until you let go.</li>
</ul>
<h3 id="edittext-small">Small text when zoomed out</h3>
<p>On a drawing sheet seen whole, text that would be too small to read at the zoom, new or edited,
is typed enlarged in a box just below its spot. A preview at its true size, in a thin dashed
outline, shows exactly where it goes.</p>
<p>Drag the box to move the text; the preview follows.</p>
<h3 id="edittext-1">Select, move and copy text with Edit text</h3>
<p class="where">The Edit text tool; right-click selected text</p>
<p>Text works like the text boxes in PowerPoint:</p>
<ul>
<li>A <b>click</b> on text selects it as one piece, its paragraph or everything you added in one
go, with an outline around it. Properties shows its font, size and style; changed there, they
change the selected text.</li>
<li>Ctrl+click adds text to the selection, and a box dragged from empty space selects the text
inside it.</li>
<li><b>Press on it and drag</b> to move it: the text itself follows the pointer and its old spot
is empty.</li>
<li>Escape or a click on empty space clears the selection (with nothing selected, a click there
types new text, see <a href="#edittext-0">New text</a>).</li>
<li>A <b>double-click</b> opens the text to type in it (see below); right-click &gt;
<b>Edit text</b> does the same.</li>
</ul>
<p>These work on it as with Edit objects (see <a href="#clipboard">Copy, cut and paste</a>), also
from the right-click menu:</p>
<table border="1" cellpadding="3" cellspacing="0">
<tr><th>Keys</th><th>Command</th></tr>
<tr><td>Ctrl+C</td><td><b>Copy</b></td></tr>
<tr><td>Ctrl+X</td><td><b>Cut</b></td></tr>
<tr><td>Ctrl+V</td><td><b>Paste</b>, where the mouse is</td></tr>
<tr><td>Ctrl+D</td><td><b>Duplicate</b></td></tr>
<tr><td>Delete</td><td><b>Delete</b></td></tr>
</table>
<h3 id="edittext-2">Edit text you added</h3>
<ol>
<li>With the Edit text tool, double-click any line of text you added (or pasted with Edit
objects). All of it opens, with the cursor on the word you clicked.</li>
<li>Type your changes.</li>
<li>Press Enter.</li>
</ol>
<p>The box is the width its words wrap to (as wide as its lines when they didn't wrap), with its
line breaks (Shift+Enter) and each word in its own style. Enter writes it back as one block from
where it started, wrapped to the same width: editing it again and again, saving and opening the
file again don't move it.</p>
<ul>
<li>Drag a side handle to change the width, or the outline to move it.</li>
<li>Alt+double-click still edits one line.</li>
<li>Moved with Edit objects, it stays one block.</li>
<li>A redaction applied over some of its words makes the rest ordinary text of the page.</li>
</ul>
<p class="tip">Text added with KanzonasPDF 1.9 or before, or by other programs, is edited as
before: a paragraph, or a line.</p>
<h3 id="edittext-3">Change a line's font or size</h3>
<ol>
<li>With the Edit text tool, double-click the line. Properties shows the style of the text at the
cursor.</li>
<li>Change the <b>Font size</b>, <b>Bold</b> or <b>Italic</b> there. It applies to the words
selected in the box (they stay selected), or to all its text when nothing is selected.</li>
<li>Press Enter, with or without changing the text.</li>
</ol>
<p>Or click the line once, and Properties changes all of it. A font picked there applies to the
whole line.</p>
<p>The choice applies to that line only: the next line you open keeps its own font and size again
(<b>Keep the line's font</b> / <b>Keep the line's size</b>).</p>
<p class="tip">Picked before a line is open, a font or size is New text's, for the text you
add.</p>
<h3 id="edittext-4">Delete text</h3>
<p class="shortcut">Delete</p>
<ol>
<li>With the Edit text tool, click the text.</li>
<li>Press Delete (or right-click it &gt; <b>Delete</b>).</li>
</ol>
<p>Or select it with the Edit objects tool and press Delete (see
<a href="#editobjects">Editing the PDF's own objects</a>).</p>
<p>The whole paragraph goes, all the lines you added in one go; pictures and lines under it stay.
Ctrl+Z brings it back.</p>
<h3 id="edittext-5">Edit a paragraph</h3>
<ol>
<li>Pick the Edit text tool (Ctrl+E). The dashed outline under the pointer shows what a
double-click edits: a whole paragraph, or one line (hold Alt for one line).</li>
<li>Double-click anywhere in a paragraph. The whole paragraph opens in a box of its width, with
the cursor on the word you clicked.</li>
<li>Type. The words rewrap as you type, as in Word; Shift+Enter starts a new paragraph.</li>
<li>Press Enter.</li>
</ol>
<p>The paragraph is rewritten in its font, size, color and line spacing. It keeps:</p>
<ul>
<li>its alignment: left, right, centered or justified;</li>
<li>a first line set in (an indent) or set out (a numbered paragraph's hanging indent);</li>
<li>a list item's number or bullet, where it is (its text is rewritten);</li>
<li>each word's own style, through the edit and the rewrapping: its font, size, bold, italic,
color, underline and strikethrough. The box shows them as on the page.</li>
</ul>
<p>A word split by a hyphen at a line's end is joined again when the dictionary knows the whole
word (spe-/cification); a hyphenated word (self-/consolidating) keeps its hyphen.</p>
<p>Drag a side handle to make it wider or narrower, or the outline to move it. Links on it move
along; highlights and underlines drawn into the page stay where they were, since the words have
moved within it.</p>
<p class="tip">A paragraph that gets longer grows downward; it doesn't push what's below it down.
If it now runs into other text or past the bottom of the page, the status bar says so (Ctrl+Z
undoes it).</p>
<h3 id="edittext-6">Bold, italic, underline and color for single words</h3>
<p class="where">The buttons above the box, while editing; Properties</p>
<ol>
<li>While editing (a paragraph, a line, or new text), select words.</li>
<li>Click a button above the box. Press it again to take the style off.</li>
</ol>
<table border="1" cellpadding="3" cellspacing="0">
<tr><th>Keys</th><th>Command</th></tr>
<tr><td>Ctrl+B</td><td><b>Bold</b></td></tr>
<tr><td>Ctrl+I</td><td><b>Italic</b></td></tr>
<tr><td>Ctrl+U</td><td><b>Underline</b></td></tr>
<tr><td>Ctrl+]</td><td><b>Larger text</b>, a point at a time</td></tr>
<tr><td>Ctrl+[</td><td><b>Smaller text</b>, a point at a time</td></tr>
</table>
<p>The other buttons:</p>
<ul>
<li><b>Strikethrough</b>.</li>
<li><b>Text color</b>.</li>
<li><b>Text background</b> (ab): the words highlighted in the page itself (see
<a href="#kinds">Markup or page content</a>).</li>
</ul>
<p>A line with larger words moves down as far as they need, so they don't run into the line above.
A style all the selected words have shows pressed. With nothing selected, a button sets the style
of what you type next. Text typed next to a word takes that word's style; text typed into an empty
box takes the paragraph's main style.</p>
<p>Properties does the same while the box is open: its <b>Bold</b>, <b>Italic</b>,
<b>Underline</b>, <b>Strikethrough</b>, <b>Font size</b>, <b>Text color</b> and <b>Text
background</b> (and, for new text, <b>Font</b>) change the selected words, which stay selected, or
all the text in the box when nothing is selected. Properties shows the style of the selected
words. They don't change the tool's own settings for the next text.</p>
<h3 id="edittext-bold">Bold and italic fonts</h3>
<p>Bold and italic keep the line's font:</p>
<ul>
<li>The same family's real bold or italic is used when it's embedded in the PDF or installed on
this computer (Arial's Arial Bold, Times New Roman's Times New Roman Italic...).</li>
<li>When neither has it, the very same font is drawn thicker (bold) or slanted (italic), as Word
does for a font without a bold or italic.</li>
<li>Only characters the font can't write at all go to another font, a word at a time.</li>
</ul>
<p class="tip">Taking bold off a word written in a bold font needs that font's regular style
(embedded or installed); without it the word stays bold.</p>
<h3 id="edittext-underline">Underline and strikethrough lines</h3>
<p>Underlines and strikethrough lines are drawn into the page in the words' color, one line per
line of text. They move and rewrap with their words when the paragraph is edited again.</p>
<p>A thin line drawn just under (or through) a run of words and as long as they are, as Word's PDF
export writes underlines, is read as their underline. A longer line, a table border or a title
block's rule is left where it is.</p>
<h3 id="edittext-7">What counts as a paragraph</h3>
<p>Lines of one size, one under the other at an even line spacing, lined up on one side (or
centered), that wrap like running text.</p>
<ul>
<li>A paragraph ends at its short last line, so numbered steps and paragraphs with no space
between them are each their own.</li>
<li>A line that starts with a number or bullet ("2.", "(b)", "1.Turn", a symbol bullet) starts a
new one.</li>
</ul>
<p>Anything else is edited a line at a time:</p>
<ul>
<li>single lines;</li>
<li>drawing labels, title blocks and dimension text;</li>
<li>table and schedule cells;</li>
<li>a column next to another column;</li>
<li>a heading (its size differs from the text under it);</li>
<li>list items, each on its own (also a list of one-line items whose bullets are drawn, where
every line is a sentence of its own);</li>
<li>scanned and sideways text, and rotated pages.</li>
</ul>
<h3 id="edittext-8">Edit one line</h3>
<ol>
<li><b>Alt+double-click</b> a line to edit just that line, even inside a paragraph. The cursor
goes where you clicked, and the line gets a dashed outline with handles, like a selected
object.</li>
<li>Type the change. Shift+Enter starts a new line.</li>
<li>Press Enter (or click elsewhere) to finish, or Escape to cancel.</li>
</ol>
<ul>
<li>Drag the outline to move the text; drag a handle to change the width the text wraps to (the
letters keep their size).</li>
<li>Saving, closing the document, Undo or a page change also finish an edit in progress, so typed
text is never lost.</li>
<li>Sideways text (turned on the page, or on a rotated page) opens in an upright box over the
middle of the line so it's easy to type, with the cursor where you clicked along the line; the
text stays turned on the page when you finish.</li>
<li>Highlights, underlines, strikeouts, comments and sticky notes on that line move with it.</li>
<li>Words the page draws invisibly (an OCR layer's words in a line, a hidden word) stay invisible
when their line or paragraph is edited, dragged, changed by <b>Edit &gt; Replace text...</b> or
moved with a drawing; the box shows them faint. See-through words keep their opacity.</li>
</ul>
<p><b>Press on text and drag</b> to move it without opening it: its paragraph moves, as a click
selects it, and its text and font stay as they are, each word's style and underline too.</p>
<p class="tip">A line on a page that still has unapplied redaction marks can't be edited until you
apply or remove them.</p>
<h3 id="edittext-characters">Which font is used</h3>
<p>For the text you type or edit:</p>
<ul>
<li>The original font is used when it's embedded or installed and has every character you
typed.</li>
<li>Otherwise the closest standard font, or, for characters those can't write (Greek such as
&Omega; &Delta;, symbols, Chinese and other scripts), a built-in Unicode font.</li>
<li>If no font has a symbol you typed or that came from the PDF (a minus sign, a diameter sign, an
invisible narrow space...), a broader installed font such as Segoe UI is tried, then a look-alike
is used (- for the minus sign, &Oslash; for the diameter sign, a normal space for an invisible
one).</li>
<li>A Word document's checkboxes and bullets in Wingdings stay what they are: written in Wingdings
when it's installed, else as the same symbol in another font (&#10065; for its box), never as the
letter Word stores them under (a "q").</li>
<li>Characters that can't be written at all, such as emoji, are named in a message, and nothing is
changed.</li>
</ul>
<p>Only the letters used are stored, so files stay small. The status bar tells you which font was
used.</p>
<h3 id="edittext-12">Arabic, Persian, Urdu and Hebrew</h3>
<p>Text written right to left is edited, moved and added like any other text: the letters are
joined as the language joins them, and each paragraph takes its direction from its first letter
that has one.</p>
<ul>
<li>A Persian paragraph reads right to left and lines up on the right. While you type, the box
grows to the left: the line's right end stays where it is, as it will on the page.</li>
<li>An English one with a few Arabic words in it reads left to right, the Arabic words in their
own order.</li>
</ul>
<p>To turn one paragraph the other way, right-click in it while editing and check or clear
<b>Right to left</b> (the menu has it only for text with such letters).</p>
<p>Such text copies and is found by Find as you typed it.</p>
<h3 id="edittext-13">Scanned pages</h3>
<p>A scanned page is a picture of the paper with recognized text over it, from your scanner's OCR
or <b>Tools &gt; Recognize text (OCR)...</b>. Edit text, Find and replace and moving a line change
the picture too:</p>
<ul>
<li>The old words are covered with the paper's color.</li>
<li>The new text is written to match the scan. KanzonasPDF draws the old words in each standard
font and in common installed ones (Arial, Calibri, Times New Roman, Courier New and others),
regular, bold and italic, compares them with the scanned letters, and uses the closest one, at the
size and on the baseline that fit, in the scan's ink color (gray, blue...).</li>
<li>Narrow or wide letters, such as a date stamp's condensed capitals, are written in the font
at their own height, narrowed or widened so the new line is as long as the old one. The editor shows
the text narrowed too, and the status bar says how wide ("Matched the scan: Helvetica Bold,
19 pt, 66% wide...").</li>
<li>The editor opens in that font and size, and the status bar says what was matched ("Matched the
scan: Helvetica Bold, 11 pt"). A font or size picked in Properties still wins.</li>
<li>Form lines under the text and the text of the lines above and below stay as they are. A
checkbox the scan's text starts with stays in the picture as long as the new text still starts
with it.</li>
</ul>
<p>The new line is real text: search, copy and Edit text work on it, and editing it again keeps
its font.</p>
<p class="tip">The scanned typeface can't be named from a picture, so the result is the closest
available font. If the recognized text doesn't match the letters (the OCR misread them),
Helvetica is used at the letters' size, and the status bar says so.</p>


<h2 id="measure">Measuring</h2>
<p class="intro">Measure lengths, areas, angles and volumes at the drawing's scale, count symbols,
name spaces, and total the takeoff in a summary or an Excel workbook.</p>
<h3 id="measure-scale">Set the scale</h3>
<p class="where">Measure &gt; Set scale...; Measure &gt; Calibrate Tape Measure; click the scale in
Measure tab &gt; Page scale, or on the status bar</p>
<p>Set the drawing scale first, one of two ways:</p>
<ul>
<li><b>Measure &gt; Set scale...</b>: pick a preset, such as 1/4" = 1'-0" or 1:100.</li>
<li><b>Measure &gt; Calibrate Tape Measure</b> (Calibrate on the ribbon): drag along a known
dimension and type its real length.</li>
</ul>
<p>KanzonasPDF reads the scale notes written on the sheet (SCALE: 1/4" = 1'-0", 1" = 20', 1:50,
NTS, in the title block or under detail titles). Set scale offers them as <b>Scale written on the
sheet</b>, picked for you when the title block has one, and the status bar mentions what the sheet
says while no scale is set.</p>
<p>A page's scale goes with it: copies made with Duplicate pages, Copy pages and Paste, Extract
pages, Insert pages from file and Combine files keep it.</p>
<h3 id="measure-page-scale">The page's scale</h3>
<p class="where">Measure tab &gt; Page scale; the right of the status bar</p>
<p>The current page's scale is always in sight: in large type under "Set scale" in the Measure
tab's <b>Page scale</b> group (1/4" = 1'-0", 1:100...), and in bold at the right of the status
bar. Click either one to open Set scale. Both follow the page you're on and change as soon as a
scale is set, calibrated or undone.</p>
<p>A page with no scale shows a red <b>Scale not set</b> there, and its measurements are in paper
size (inches on the sheet). The first measurement on such a page (once per page) also shows a
banner above the page saying so, with a <b>Set scale...</b> button; it goes away when the page
gets a scale, or with its close button.</p>
<p class="tip">Count and Angle don't depend on the scale and don't bring up the banner.</p>
<h3 id="measure-2">Show scale bar</h3>
<p class="where">View &gt; Show scale bar; Measure &gt; Show scale bar; the small icon beside "Set
scale" in Measure tab &gt; Page scale; Preferences &gt; Pages and display</p>
<p>Draws a graphic scale at the bottom left of every page that has a scale: alternating black and
white segments with round numbers in the drawing's units (0 5' 10' 15' 20' for feet and inches,
0 1 2 3 4 m for meters; millimeters switch to meters for long runs).</p>
<ul>
<li>It picks a length that suits the zoom, so it stays a useful size as you zoom in and out.</li>
<li>It sits on a plate of its own, so it reads on light and dark drawings (dark in night
mode).</li>
<li>It's on the screen only: it is never printed, exported or saved in the file.</li>
</ul>
<p>Your choice is remembered.</p>
<h3 id="measure-3">Read scales from title blocks</h3>
<p class="where">Measure &gt; Read scales from title blocks; Measure tab &gt; Scale &amp; snap</p>
<p>For a whole set at once: every page gets the scale its own title block says. Pages marked not
to scale or without a note are left as they are and listed.</p>
<p class="tip">Trust but check: a sheet printed at reduced size (a 24x36 on 11x17 paper) still
says its original scale, and nothing on the page tells. Measure one known dimension after reading
the scales, and use Calibrate Tape Measure if it is off.</p>
<h3 id="measure-4">Length</h3>
<p class="shortcut">Shift+M</p>
<p class="where">Measure menu; Measure tab &gt; Measure; Tools &gt; Measure</p>
<p>The main measuring tools:</p>
<ul>
<li><b>Measure &gt; Length</b> (Shift+M): drag from point to point.</li>
<li><b>Measure &gt; Polylength</b>: click points along a path, then double-click or press
Enter.</li>
<li><b>Measure &gt; Area</b> (Shift+A), with its perimeter: click the corners, then double-click
or press Enter.</li>
<li><b>Measure &gt; Count</b> (Shift+C): click each item, in named groups (see
<a href="#measure-7">Count</a>).</li>
</ul>
<p>Values update when you edit the markup or change the scale.</p>
<h3 id="measure-5">Wall area from a length</h3>
<p class="where">Properties &gt; Height, for a Length or Polylength</p>
<ol>
<li>Pick Length or Polylength (for the next lengths), or select a length.</li>
<li>Set its <b>Height</b> in Properties, in the page's scale unit (feet when the scale is in feet
and inches). It's "none" at first.</li>
</ol>
<p>With a height, the measurement shows the wall area as well (length &times; height: "Wall area
120.00 sq ft"), for drywall, paint, insulation or masonry. The Measurement summary and the Excel
takeoff list it as a <b>Wall area</b> of its own next to the length.</p>
<h3 id="measure-6">Drops and rises on runs</h3>
<p class="where">Right-click a selected Polylength near one of its points</p>
<p>For conduit, wire and pipe, a Polylength can count the vertical runs the plan doesn't show.</p>
<ol>
<li>Select the Polylength.</li>
<li>Right-click near one of its points and choose <b>Add drop or rise...</b>.</li>
<li>Type the vertical length (12'-6", or a number in the page's unit).</li>
</ol>
<p>Each one is named at its point ("Drop 10.00 ft"), and the measurement shows its total with them
("27.00 ft, including 2 drops, 12.00 ft"). The Measurement summary, the Excel takeoff and legends
count the total.</p>
<ul>
<li>Right-click near the point again to <b>Change this drop...</b> or <b>Remove this
drop</b>.</li>
<li>They stay at their points when the run is moved, copied or turned.</li>
<li>Set as Default doesn't pass them on to the next Polylengths.</li>
</ul>
<h3 id="measure-7">Count</h3>
<p class="shortcut">Shift+C</p>
<p class="where">Measure &gt; Count; Measure tab &gt; Measure; Tools &gt; Measure</p>
<ol>
<li>Pick <b>Measure &gt; Count</b>.</li>
<li>Set it up in Properties (below).</li>
<li>Click each item. Each click places a marker with the next number of its group.</li>
</ol>
<p>With the Count tool picked, Properties has:</p>
<ul>
<li><b>Group</b>: pick one of the document's groups or type a name, such as Smoke detectors. The
markers of a group are numbered together and totaled together in the Measurement summary and
legends.</li>
<li><b>New count</b>: the next group, Count 2 and on, whose first marker is 1, in a color no group
of the document has yet; change it if you like.</li>
<li><b>Keep the numbers in order</b>, on unless you switch it off: deleting a marker, or moving it
to another group, numbers the rest of its group 1, 2, 3... again, on every page, in one undo step.
Off, the gap stays and the next marker takes the number after the highest.</li>
<li><b>Layer</b>: the layer the markers go on: As the Layers tab says, No layer, one of the
document's layers, or New layer...</li>
</ul>
<p>Picking a group the document already has gives the next markers the layer, color, text size and
opacity of its markers, so a list you go back to looks the same. The markers you place aren't
selected, so Properties keeps showing all this while you click.</p>
<h3 id="measure-renumber">Change and renumber Count markers</h3>
<p>Properties also shows the next marker's group and number. When the group's numbers have gaps or
repeats (a marker deleted with Keep the numbers in order off or in another PDF viewer, a number
typed twice, a file from before 1.15.9), it says which ("Count 1 numbers missing: 4, 9; used more
than once: 3"), with <b>Renumber</b> beside it to number the group 1, 2, 3... again (Ctrl+Z undoes
it).</p>
<p>To change one marker, click it with Select. Then change:</p>
<ul>
<li>its Group (it takes the next number of the new group);</li>
<li>its <b>Number</b> (with Keep the numbers in order on, the others of its group move up or down
to make room);</li>
<li>its Layer, color and size.</li>
</ul>
<p>Right-click a marker &gt; <b>Renumber group</b> numbers its group 1, 2, 3... again with no
gaps.</p>
<p>A Count marker copied with Duplicate (Ctrl+D) or copy and paste takes the next number of its
group, and so do the markers on pages copied with Duplicate pages, or with Copy pages and Paste
pages after selected. Pages cut with Cut pages and pasted back keep their numbers, and so do pages
from another document whose groups this one doesn't have.</p>
<p>A selected marker shows a dashed box around it and its number (blue dashes over white, so it
shows on a blue marker too).</p>
<h3 id="measure-8">Find similar</h3>
<p class="where">Measure &gt; Find similar; Measure tab &gt; More</p>
<p>Counts a symbol for you, like Bluebeam's VisualSearch.</p>
<ol>
<li>Pick <b>Measure &gt; Find similar</b>.</li>
<li>Drag a box tightly around one symbol (a light fixture, an outlet, a sprinkler head).</li>
<li>Choose where to look (<b>This page</b>, or all the pages: <b>All 12 pages</b> in a 12-page
document), the Count group to <b>Count as</b> (a new one is offered, or pick one the document has),
the <b>Sensitivity</b> (50 to 99%, 80% at first; lower finds more, and more that aren't the same)
and whether to find it <b>Also turned by a quarter, a half or three quarters</b>.</li>
<li>Click <b>Find</b>.</li>
</ol>
<p>KanzonasPDF looks at each page as drawn, without its markups, one page at a time. A window shows
how far it is, and <b>Stop</b> stops it: nothing is placed then. It places a Count marker on every
match, numbered on from the group's highest number, as one step.</p>
<ul>
<li>A symbol the group has a marker on already isn't counted twice, so you can search again with
another sensitivity.</li>
<li>It works on scanned drawings too; a box with nothing in it finds nothing.</li>
<li>It compares pictures, so a symbol drawn at another size isn't found.</li>
</ul>
<p class="tip"><b>Check them before keeping them</b>: delete any that aren't the symbol, or press
Ctrl+Z to take them all back.</p>
<h3 id="measure-9">Dimension</h3>
<p class="shortcut">Shift+D</p>
<p class="where">Measure &gt; Dimension; Measure tab &gt; More; CAD tab &gt; Measure</p>
<p>Like Bluebeam's Dimension and AutoCAD's aligned dimension.</p>
<ol>
<li>Pick <b>Measure &gt; Dimension</b>.</li>
<li>Click the two points to measure.</li>
<li>Move the pointer and click where the dimension line goes.</li>
</ol>
<p>In the Standard mouse mode you can also drag from the first point to the second, then click.
Escape cancels.</p>
<p>It draws two extension lines from the points, a dimension line with arrowheads between them and
the length above the line, in the page's scale and unit as Length measures it. The text reads
upright on turned pages too.</p>
<ul>
<li>Drag its grips to change it: the two measured points (measured again) or the grip in the
middle of the dimension line (nearer or farther from the points).</li>
<li>Line color, width, <b>Arrowhead</b> (closed, open, slash, dot or none) and text size are in
Properties.</li>
</ul>
<p>It is a standard PDF dimension line, so other PDF viewers show it as well.</p>
<h3 id="measure-more">Angle, Radius, Perimeter and Volume</h3>
<p class="where">Measure menu; Measure tab &gt; More; Tools &gt; Measure</p>
<ul>
<li><b>Measure &gt; Angle</b>: click one end, the corner, then the other end; it shows the angle
in degrees.</li>
<li><b>Measure &gt; Radius</b>: drag from the center of a circle to its edge; it draws the circle
and shows the radius (R) and diameter (&Oslash;).</li>
<li><b>Measure &gt; Perimeter</b>: click the corners, then double-click or press Enter; it shows
the distance around.</li>
<li><b>Measure &gt; Volume</b>: click the corners of the area, then double-click or press Enter; it
shows area &times; depth. Set the <b>Depth</b> in the Properties panel, in the page's scale unit
(feet when the scale is in feet and inches); changing it updates the selected measurement.</li>
</ul>
<h3 id="measure-11">Cut-out</h3>
<p class="where">Measure &gt; Cut-out; Measure tab &gt; More; right-click a selected Area or Volume
&gt; Add cut-out</p>
<p>Takes an opening out of an Area or Volume, such as a stair shaft from a floor, windows and doors
from a wall, or a column from a slab.</p>
<ol>
<li>Select the Area or Volume.</li>
<li>Pick <b>Measure &gt; Cut-out</b>, or right-click the measurement &gt; <b>Add cut-out</b>.</li>
<li>Click the opening's corners, then double-click or press Enter. Draw as many as you need; each
one goes into that measurement.</li>
</ol>
<p>With nothing selected, a cut-out goes into the Area or Volume it's drawn in.</p>
<p>The measurement then shows its <b>net</b> area (or net volume), with a line saying what was
taken out of what ("2 cut-outs from 1,200 sq ft"), and the Measurement summary and legends total
the net values.</p>
<ul>
<li>Cut-outs drawn over each other or past the measurement's edge are taken out only once, and
only where they overlap it.</li>
<li>An outline that crosses itself (a corner dragged over another side) measures everything it
fills.</li>
<li>A cut-out is part of its measurement: it moves, copies, flips, undoes and saves with it, and
the measurement's fill leaves it empty.</li>
<li>To put one back, right-click inside it &gt; <b>Remove this cut-out</b>, or <b>Remove all
cut-outs</b>.</li>
</ul>
<p>Other PDF viewers show the measurement with its openings and its net value in its comment (one
that draws markups anew from scratch shows it without them).</p>
<h3 id="measure-12">Measurement summary</h3>
<p class="where">Measure &gt; Measurement summary...; Measure tab &gt; Scale &amp; snap</p>
<p>Totals everything: each kind of measurement and each Count group, with the pages it's on, how
many and the total (areas and volumes net of their cut-outs).</p>
<ul>
<li><b>Export CSV...</b> saves that table.</li>
<li><b>Export Excel...</b> saves the whole takeoff as an Excel workbook (.xlsx), the start of a
bill of quantities.</li>
</ul>
<p>The workbook has four worksheets:</p>
<ul>
<li><b>Summary</b>: the same table.</li>
<li><b>By sheet</b>: each page, named by its page label when it has one, with its measurements by
kind and Count group, their quantities and units, and a subtotal of each unit.</li>
<li><b>By space</b>: the same for each Space, across the sheets, and what's in no space.</li>
<li><b>Items</b>: every measurement on its own row (sheet, space, kind, group, subject, quantity
and unit), with filters on, for a pivot table or your own bill of quantities.</li>
</ul>
<p>Subtotals are formulas, so a quantity you change in Excel changes them. Names from the PDF
(spaces, groups, subjects) are written as plain text, never as formulas.</p>
<h3 id="measure-13">A quantity per count, and waste</h3>
<p class="where">Properties &gt; Quantities and waste..., with the Count tool picked or a marker
selected</p>
<ol>
<li>Pick the Count tool, or select a marker.</li>
<li>Click <b>Quantities and waste...</b> in Properties.</li>
<li>List what each counted item of its group stands for: each item with its quantity per count and
its unit (each fixture = 2 Box ea + 1 Whip ea).</li>
<li>Set a <b>Waste / extra</b> percent for the group.</li>
</ol>
<p>Lengths, Polylengths, Areas, Perimeters and Volumes have their own <b>Waste / extra</b> in
Properties.</p>
<p>The Measurement summary and the Excel takeoff then show the counts, a row for each item with its
resulting quantity (8 Box ea for 4 fixtures), and a <b>With waste</b> column with the waste added.
A group's setup is kept in the PDF, and Ctrl+Z undoes a change to it.</p>
<h3 id="measure-14">Slope for roof areas</h3>
<p class="where">Properties &gt; Slope, for an Area</p>
<ol>
<li>Select the Area.</li>
<li>In Properties, type the roof's pitch in <b>Slope</b>, as rise to run (6:12, 6/12) or in
degrees (30&deg;), and press Enter.</li>
</ol>
<p>The area it shows, sums and exports is then the sloped area, worked out from its plan area (net
of its cut-outs). The label says both ("Sloped 1,341.64 sq ft", "Plan 1,200.00 sq ft at
6:12").</p>
<p>Empty it for a flat area.</p>
<h3 id="measure-15">Space</h3>
<p class="where">Measure &gt; Space; Measure tab &gt; More; CAD tab &gt; Measure</p>
<p>A named area of a sheet (a room, a zone, a level), like Bluebeam's Spaces.</p>
<ol>
<li>Pick <b>Measure &gt; Space</b>.</li>
<li>Click each corner, then double-click or press Enter.</li>
<li>Type its name (Space 1, Space 2... is offered).</li>
</ol>
<p>It is a see-through blue polygon with its name written in it on screen. Color, outline and
see-through are in Properties, and its grips move its corners as a polygon's do.</p>
<ul>
<li>Click its outline to select it: a press inside it draws or selects what's in the room.</li>
<li>To rename it, right-click it &gt; <b>Rename space...</b>.</li>
<li>Every markup whose middle is inside a space is in that space (in the smallest one where spaces
overlap). Move a markup in or out and its space follows.</li>
<li>The Markups list shows it in its <b>Space</b> column and, when the document has spaces, has a
list to show one space's markups (with Type set to Count, its count shows at the top, as "12 of
40").</li>
</ul>
<p>Other PDF programs show a space as a polygon with its name as its comment.</p>


<h2 id="pages">Pages</h2>
<p class="intro">Turn, crop, enlarge, move, add, replace and delete pages, combine files into one
PDF, and work with layers and sheet links.</p>
<h3 id="pages-0">Rotate page left / Rotate page right</h3>
<p class="shortcut">Ctrl+Shift+Minus / Ctrl+Shift+Plus</p>
<p class="where">Pages menu; Pages tab &gt; Rotate</p>
<p><b>Pages &gt; Rotate page left</b> turns the current page a quarter turn counter-clockwise, and
<b>Pages &gt; Rotate page right</b> a quarter turn clockwise.</p>
<h3 id="pages-1">Crop pages</h3>
<p class="where">Pages &gt; Crop pages; Pages tab &gt; Crop; Print tab &gt; Crop; Tools &gt; Page
tools &gt; Crop pages</p>
<ol>
<li>Pick <b>Pages &gt; Crop pages</b>.</li>
<li>Drag a box around what to keep. It snaps as shapes do: with <b>Snap to page</b> on, to the
page's corners and edges.</li>
<li>Choose <b>This page</b> or <b>All pages</b>. On other pages the same box is measured from their
top left corner.</li>
</ol>
<p>Only the visible area changes; nothing is deleted. Markups stay where they are on the page, also
when edited afterwards.</p>
<p><b>Pages &gt; Remove crop...</b> (also on the Pages and Print tabs) shows the whole page again,
on this page or all pages. Ctrl+Z undoes either.</p>
<h3 id="pages-2">Add space around page...</h3>
<p class="where">Pages &gt; Add space around page...; Pages tab &gt; Crop &gt; Add space</p>
<ol>
<li>Pick <b>Pages &gt; Add space around page...</b>.</li>
<li>Type how much to add on the <b>Left</b>, <b>Top</b>, <b>Right</b> and <b>Bottom</b>, in
inches, millimeters or points. The sides are the sides of the page as it's shown.</li>
<li>Pick the pages: the current one, all, or a list such as 1-3, 5.</li>
</ol>
<p>The page gets bigger on the sides you chose. The drawing, markups, links and form fields stay
exactly where they are on the page; the new space is white page.</p>
<p>It's real page: what you put there (comments, or other sheets pasted in with Capture area to
make one combined plan) shows in every PDF program and prints.</p>
<p>Ctrl+Z undoes it; <b>Crop pages</b> takes the space off again. A page can be at most 200 inches
on a side (PDF's limit).</p>
<h3 id="page-size">Page size...</h3>
<p class="where">Pages &gt; Page size...; Pages tab &gt; Crop &gt; Page size</p>
<ol>
<li>Pick <b>Pages &gt; Page size...</b>.</li>
<li>Choose a paper size and orientation, or type the <b>Width</b> and <b>Height</b> (in inches,
millimeters or points). It starts at the current page's size.</li>
<li>In <b>Keep the drawing at</b>, choose where the drawing stays: <b>Center</b>, a corner or a
side.</li>
<li>Pick the pages: the current one, all, or a list such as 1-3, 5.</li>
</ol>
<p>Nothing is scaled: the drawing, text, pictures and markups keep their size and stay together.
A bigger page gets empty space around them, as Add space around page gives; a smaller one hides
what falls outside it, as Crop pages does (<b>Pages &gt; Remove crop...</b> shows it again).
What it hides is still in the file: to remove it for good, use <b>Redact</b> and <b>Apply
redactions</b>.</p>
<p class="tip">To give a new page another size, insert it with <b>Insert blank page after
current</b> (it takes the current page's size), then use Page size on it. Ctrl+Z undoes a
change of size.</p>
<h3 id="pages-3">Page list size</h3>
<p>Drag the Pages panel's edge to make it wider or narrower. The thumbnails grow and shrink with
it, drawn sharp at their new size: up to 600 pixels wide, and as narrow as you like, when the lock
button reads Locked / Unlocked.</p>
<p>Tabs that don't fit scroll sideways.</p>
<h3 id="pages-4">Page order lock</h3>
<p class="where">The lock button above the thumbnails; Preferences &gt; Pages and display &gt; Lock
the page order</p>
<p>The lock is on by default and protects the page order. While it's locked, nothing moves, adds
or removes pages, whether by dragging, the Pages menu, the ribbon or a shortcut:</p>
<ul>
<li>Move page up and Move page down;</li>
<li>Delete pages, Insert pages and Insert blank page;</li>
<li>Cut, Paste and Duplicate pages.</li>
</ul>
<p>Using one of those asks whether to unlock first. Copying pages, rotating and extracting work
while locked.</p>
<h3 id="pages-5">Reorder</h3>
<p class="shortcut">Ctrl+Shift+Up / Ctrl+Shift+Down</p>
<p class="where">Drag in the Pages panel; Pages &gt; Move page up and Move page down; Pages tab,
under the Organize group's arrow</p>
<ol>
<li>Unlock the page list.</li>
<li>Drag the thumbnails. Several selected pages move together.</li>
</ol>
<p>Ctrl+Z undoes the whole drag. To take a page to a place you can't see, hold it near the top or
bottom of the list, or just above or below it: the list scrolls, faster the farther you go.</p>
<p><b>Pages &gt; Move page up</b> and <b>Pages &gt; Move page down</b> (the keys above) move the
current page one place.</p>
<p class="tip">To copy, cut, paste or duplicate pages (<b>Copy pages</b>, <b>Cut pages</b>,
<b>Paste pages after selected</b>, <b>Duplicate pages</b>), see
<a href="#clipboard-8">Copy, cut and paste: Pages</a>.</p>
<h3 id="pages-6">Combine files</h3>
<p class="where">File &gt; Combine files...; Pages tab &gt; Create &gt; Combine files</p>
<ol>
<li>Pick <b>File &gt; Combine files...</b>. The open document is already in the list.</li>
<li>Add the PDFs with <b>Add files...</b>, or drop them onto the list from Explorer.</li>
<li>Set the order, top to bottom: drag them, or use <b>Move up</b>, <b>Move down</b> and <b>Sort
by name</b>.</li>
<li>Click <b>Combine...</b> and choose a name. The combined PDF opens.</li>
</ol>
<p>With <b>Add a bookmark for each file</b> ticked, each file gets a bookmark named after it and
keeps its own bookmarks underneath (each still going to its spot on the page, in its own
style).</p>
<p>Password-protected files ask for their password. The original files aren't changed, and the new
PDF can't replace one of them.</p>
<p>Combine files also takes pictures (JPG, PNG, TIFF, BMP, GIF, WebP): each becomes a page, as in
Create PDF from images (below).</p>
<h3 id="pages-images">Create PDF from images...</h3>
<p class="where">File &gt; Create PDF from images...; Pages tab &gt; Create &gt; From images</p>
<ol>
<li>Pick <b>File &gt; Create PDF from images...</b>.</li>
<li>Choose the pictures and put them in order.</li>
<li>Click <b>Create...</b>.</li>
</ol>
<ul>
<li>With <b>Put each picture on a Letter page</b> ticked (the default), each picture is fitted on
a Letter page turned to suit it (landscape for wide pictures); untick it to make each page the
picture's own size.</li>
<li>Phone photos come out upright, and JPEG photos aren't recompressed (no quality loss).</li>
<li>Each page of a multi-page TIFF scan becomes a page.</li>
</ul>
<p>Tick <b>Make the pictures searchable (recognize text, OCR)</b>, here and in Combine files, for
pictures of text, such as scans and phone photos of documents. When the PDF opens, the text on the
pages made from pictures is recognized, as Recognize text (OCR) does, and the PDF is saved with it,
so its words can be found and selected. PDF pages put in are left as they are. The choice is
remembered.</p>
<h3 id="pages-8">Insert pages from file</h3>
<p class="where">Pages &gt; Insert pages from file...; Pages tab &gt; Organize &gt; Insert file</p>
<ol>
<li>Pick <b>Pages &gt; Insert pages from file...</b>.</li>
<li>Choose PDFs and pictures (JPG, PNG, TIFF, BMP, GIF, WebP); pick several at once.</li>
<li>Choose where they go: after the current page, at the end or at the beginning.</li>
</ol>
<p>They go in in the order chosen, as one undo step. Each picture becomes a page the size of the
page before it, turned to suit the picture. With nothing open, it makes a new, unsaved PDF from
them.</p>
<h3 id="pages-9">Replace pages</h3>
<p class="where">Pages &gt; Replace pages...; Pages tab, under the arrow beside Extract</p>
<p>Puts a new revision of sheets in place of the old ones and keeps everything added to them, like
Acrobat's Replace Pages and Bluebeam's slip sheeting.</p>
<ol>
<li>Pick <b>Pages &gt; Replace pages...</b> and choose the PDF of the new revision.</li>
<li>Pair the pages <b>By page numbers</b> (pages 3-5 here replaced by pages 1-3 of the new file,
paired in order), or choose <b>Match sheets by sheet number</b>: the sheet numbers are read from
the title blocks of both files (as Link sheet callouts reads them), and each page here is paired
with the new file's page that has the same number.</li>
<li>Check the list. Correct a pairing by typing the new file's page under <b>Replaced by
page</b>, or empty it to leave that page as it is.</li>
<li>Click <b>Replace</b>.</li>
</ol>
<p>Pages here with no match are left alone, and the new file's sheets that match no page are
listed under the list, so you know.</p>
<p>Only the page's drawing changes (its content, page boxes and rotation). The page itself stays,
so its markups, links, form fields, scale and bookmarks stay, and bookmarks and links from other
pages still go to it.</p>
<p>When a new page has another size, choose what happens to the markups:</p>
<ul>
<li><b>Scale them to the new page</b>: their text and line widths with them; stretched if its
proportions differ. An even scale adjusts the page's measuring scale and its name too:
1/4" = 1'-0" becomes 1/2" = 1'-0" on a sheet twice the size.</li>
<li><b>Keep them at the same place</b>, measured from the top-left corner.</li>
</ul>
<p>Measurements are measured again when what they measure changed (the new page brings its own
scale, or the markups were stretched or scaled on a page with no scale). A bookmark to a spot on
the page goes to the same spot of the new drawing, as the markups are placed.</p>
<ul>
<li>The underlines and text of links made with KanzonasPDF are drawn again on the new drawing. A
link over words that aren't in the same place on the new drawing (a sheet callout that moved)
stays where it was and is reported, so you can check it.</li>
<li>Headers, footers, watermarks, backgrounds and text edits written into the old drawing go with
it.</li>
<li>The new drawings' layers join the document's layers (Layers panel), on or off as in the new
file.</li>
<li>A table of contents page that is replaced is an ordinary page from then on.</li>
<li>The markups of the new file's pages aren't brought along, and the new file isn't changed.</li>
</ul>
<p>Ctrl+Z undoes the whole replacement in one step. A document protected against changes refuses
it.</p>
<h3 id="pages-delete">Blank pages, extracting and deleting</h3>
<p class="where">Pages menu; Pages tab &gt; Organize</p>
<ul>
<li><b>Pages &gt; Insert blank page after current</b> adds a page the same size as the current
page.</li>
<li><b>Pages &gt; Extract pages to new file...</b> saves the pages you give (such as 3-7) as a new
file; it can't write over the document itself.</li>
<li><b>Pages &gt; Delete pages</b> deletes the pages selected in the page list, or the current
page. It asks first, and Ctrl+Z brings them back.</li>
</ul>
<p>A bookmark to a deleted page then goes to the page after it (or the last page).</p>
<h3 id="pages-11">Layers panel</h3>
<p class="where">View &gt; Layers panel; View tab, under the Panels group's arrow</p>
<p>Shows or hides the CAD / optional-content layers.</p>
<p><b>Markups on layers</b>, as in Bluebeam:</p>
<ul>
<li><b>New layer...</b> adds a layer to the document.</li>
<li><b>New markups go on</b> picks the layer the markups you draw go on (No layer: none).</li>
<li>To put markups already drawn on a layer, select them and right-click &gt; <b>Layer</b> &gt; a
layer, No layer, or New layer....</li>
</ul>
<p>A markup on a hidden layer isn't drawn and can't be clicked; it stays in the file. Restyled,
moved and copied markups stay on their layer.</p>
<p>The layers are the PDF's own, so Acrobat and other programs with layers show and hide the
markups with them too. The Markups list has a Layer column and, when the document has layers, a
list to show one layer's markups.</p>
<h3 id="pages-12">Bookmarks panel</h3>
<p class="shortcut">F9</p>
<p class="where">View &gt; Bookmarks; Document &gt; Bookmarks; Pages tab &gt; Document</p>
<p>Add, rename, reorder and indent bookmarks, make them from the headings, and insert a table of
contents: see <a href="#bookmarks">Bookmarks and table of contents</a>.</p>
<h3 id="pages-13">Link sheet callouts</h3>
<p class="where">Pages &gt; Link sheet callouts...; Pages tab, under the Document group's
arrow</p>
<p>For a drawing set plotted without hyperlinks.</p>
<ol>
<li>Pick <b>Pages &gt; Link sheet callouts...</b>. KanzonasPDF reads each page's sheet number and
title from its title block: the value after a SHEET, SHEET NO or DWG NO caption, or the largest
sheet-like number in the title block area.</li>
<li>Correct the numbers and titles it shows, where needed.</li>
<li>Choose the options and go on.</li>
</ol>
<p>Every callout bubble, note or index line that names one of those sheets becomes a link to that
page (3/A-501, SEE A-201; A101 and A-101 count as the same). A number that isn't a page here but
is in the name of a PDF in the same folder (A-501 Details.pdf) links to that file.</p>
<p>Words that already have a link are left alone, so AutoCAD's own hyperlinks stay and running it
twice adds nothing.</p>
<p>The options:</p>
<ul>
<li>a thin blue box around the links (off by default, to keep drawings clean);</li>
<li>bookmarks named by sheet number and title.</li>
</ul>
<p>Ctrl+Z undoes it all.</p>


<h2 id="sets">Sets: several PDFs as one</h2>
<p class="intro">Like Bluebeam's Sets: a drawing set kept as one PDF per sheet (or a project's
drawings and specifications) browsed as one document, without combining the files. Each PDF stays
as it is, and markups are saved in the file they're drawn on.</p>
<h3 id="sets-0">New set...</h3>
<p class="where">File &gt; New set...; Pages tab, under the Create group's arrow; the Set button of
the Sets panel</p>
<ol>
<li>Choose <b>File &gt; New set...</b>.</li>
<li>Pick the PDFs.</li>
<li>Choose where to save the set.</li>
</ol>
<p>A set is a small file of its own (.kzset) listing the PDFs. The ones in its folder or below are
kept by their place next to it, so the folder can be moved or shared with the set in it.</p>
<p><b>File &gt; Open set...</b> opens one; so does dragging a .kzset file onto the window.</p>
<h3 id="sets-panel">The Sets panel</h3>
<p class="where">View &gt; Sets panel; View tab, under the Panels group's arrow; its icon on the
panel strip</p>
<p>It lists each file with its pages under it.</p>
<ul>
<li>On drawing-size pages (11x17 and larger) the sheet number and title are read from the title
block (SHEET NO, SHEET TITLE), so A-101 FLOOR PLAN is listed; other pages by their page label or
number.</li>
<li>A file that can't be found is listed grayed out.</li>
<li>Type in <b>Filter sheets</b> to find a sheet by its number or title.</li>
</ul>
<h3 id="sets-browse">Browsing a set</h3>
<p>Click a sheet to open its file at that page.</p>
<p><b>&#9654;</b> (Next sheet) and <b>&#9664;</b> (Previous sheet) go page by page across the
files: after the last page of one file comes the first of the next.</p>
<p class="tip">A file the set opened is closed again when you go on to another file, unless you
changed it, so browsing a set of 60 sheets doesn't leave 60 tabs.</p>
<h3 id="sets-manage">Changing a set</h3>
<ul>
<li>Right-click a file in the panel to <b>Move up</b>, <b>Move down</b> or <b>Remove from
set</b>.</li>
<li>The Set button has <b>Add files...</b>, <b>Rename set...</b>, <b>Close set</b> and <b>Combine
to one PDF...</b> (Combine files with the set's files, in the set's order).</li>
</ul>
<p>A change to the set is saved in its file at once.</p>


<h2 id="bookmarks">Bookmarks and table of contents</h2>
<p class="intro">Bookmarks (the PDF's outline) take you to places in the document. Add them by
hand or let KanzonasPDF find them, then list them on a table of contents page.</p>
<h3 id="bookmarks-panel">The Bookmarks panel</h3>
<p class="shortcut">F9</p>
<p class="where">View &gt; Bookmarks; Document &gt; Bookmarks; Pages tab &gt; Document</p>
<p>The <b>Bookmarks</b> panel lists the bookmarks; F9 opens and closes it. Click one to go to its
place.</p>
<p>The buttons above the list:</p>
<ul>
<li><b>+</b> adds a bookmark to the current page;</li>
<li><b>Rename</b> renames the selected bookmark, and <b>✕</b> deletes it;</li>
<li><b>↑</b> and <b>↓</b> move it up and down;</li>
<li><b>→</b> indents it (makes it a child of the one above), and <b>←</b> outdents it.</li>
</ul>
<p>The <b>⋯</b> button, a right-click in the list, and <b>Document &gt; Bookmark tools</b> have
the rest. Every change is one undo step (Ctrl+Z), and editing one bookmark keeps the others'
places, zoom and styles.</p>
<h3 id="bookmarks-0">Add bookmark at current view</h3>
<p class="shortcut">Ctrl+B</p>
<p class="where">Document &gt; Bookmark tools &gt; Add bookmark at current view</p>
<p>Adds a bookmark to the place the window shows, after the selected bookmark. With text selected,
the bookmark goes to that text and is named after it.</p>
<p class="tip">Ctrl+B adds a bookmark only when you're not editing text: while you edit text, it
makes the selected words bold.</p>
<h3 id="bookmarks-1">Set bookmark destination to current view</h3>
<p class="where">Document &gt; Bookmark tools &gt; Set bookmark destination to current view</p>
<p>The selected bookmark now goes to the place the window shows. Its name and style stay.</p>
<h3 id="bookmarks-2">Sort bookmarks by page</h3>
<p class="where">Document &gt; Bookmark tools</p>
<ul>
<li><b>Sort bookmarks by page</b>: in page order, then from the top of the page down.</li>
<li><b>Sort bookmarks by name</b>: numbers in number order (A-2 before A-10).</li>
</ul>
<p>Each bookmark's children move with it and are sorted too.</p>
<h3 id="bookmarks-3">Expand all bookmarks</h3>
<p class="where">Document &gt; Bookmark tools</p>
<p><b>Expand all bookmarks</b> and <b>Collapse all bookmarks</b> open or fold the whole list. Only
the panel changes; the document doesn't.</p>
<h3 id="bookmarks-4">Bold bookmark (on/off)</h3>
<p class="where">Document &gt; Bookmark tools</p>
<p><b>Bold bookmark (on/off)</b>, <b>Italic bookmark (on/off)</b> and <b>Bookmark color...</b>
style the selected bookmark. They're saved in the PDF, so Acrobat and other readers show them
too.</p>
<h3 id="bookmarks-make">Making bookmarks from the document</h3>
<p class="where">Document &gt; Bookmark tools; the Bookmarks panel's ⋯ button</p>
<ol>
<li>Pick one of the three commands below. It reads the pages with a progress bar (Cancel stops
it).</li>
<li>Check what it found, shown as a tree. Nothing has changed yet.</li>
<li>Click <b>Make bookmarks</b>. It makes them all as one undo step.</li>
</ol>
<p>In the tree:</p>
<ul>
<li>untick what shouldn't be a bookmark;</li>
<li>double-click a name to change it;</li>
<li>select bookmarks and click <b>Level up</b> or <b>Level down</b>;</li>
<li>choose how many <b>Levels</b> to keep (1 to 3);</li>
<li>tick <b>Names in capitals in Title Case</b> to write FIRST FLOOR PLAN as First Floor
Plan.</li>
</ul>
<p>Clicking a bookmark there shows its place on the page. When the document already has
bookmarks, choose whether the new ones replace them or come after them.</p>
<h3 id="bookmarks-5">Make bookmarks from headings...</h3>
<p class="where">Document &gt; Bookmark tools &gt; Make bookmarks from headings...</p>
<p>Finds the headings by their look:</p>
<ul>
<li>text clearly bigger than the body text;</li>
<li>bold lines alone on their row;</li>
<li>numbered headings (1.2 Scope, SECTION 08 71 00, PART 2 - PRODUCTS, Chapter 3).</li>
</ul>
<p>The levels are the same throughout the document: bigger text is a higher level, then bold,
then the numbering (SECTION over PART over 1.1 over 1.1.1). The window says which look became
which level.</p>
<p>Headers, footers and page numbers repeated on page after page are left out, and so are the
lines of a table of contents page. A single line bigger than everything else at the start (the
document's title) is listed unticked.</p>
<p>It's quick even on long documents: a second or two for 500 pages.</p>
<h3 id="bookmarks-6">Bookmarks from tagged structure...</h3>
<p class="where">Document &gt; Bookmark tools &gt; Bookmarks from tagged structure...</p>
<p>For tagged PDFs (most PDFs saved from Word, and accessible PDFs): their headings are marked H1
to H6, so the bookmarks are exactly the document's headings and levels. On a PDF without tags it
says so.</p>
<h3 id="bookmarks-7">Bookmarks from sheet numbers...</h3>
<p class="where">Document &gt; Bookmark tools &gt; Bookmarks from sheet numbers...</p>
<p>For drawing sets: a bookmark for each sheet, named by its sheet number and title (A-101  FIRST
FLOOR PLAN), read from the title blocks as Link sheet callouts reads them.</p>
<p>Tick <b>Group the sheets by discipline</b> to put them under G - General, A - Architectural,
S - Structural, M - Mechanical and so on (the U.S. National CAD Standard's letters).</p>
<h3 id="bookmarks-toc">Insert table of contents...</h3>
<p class="where">Document &gt; Insert table of contents...; Pages &gt; Insert table of
contents...; the Bookmarks panel's ⋯ button</p>
<ol>
<li>Pick <b>Document &gt; Insert table of contents...</b>.</li>
<li>Choose the title, how many levels to list, where it goes (at the start of the document, or
before the current page) and the page size (the size of the page it goes before, Letter or
A4).</li>
<li>Click <b>Insert</b>.</li>
</ol>
<p>It adds pages listing the bookmarks: a title, each bookmark with dotted leaders and its page
number, levels indented and in smaller type, and each line a link to its page. The page numbers
are the pages' numbers after the new pages are inserted.</p>
<p>The text is written in fonts embedded in the pages, so the table looks the same in every reader
and passes Save as PDF/A's check. Each title is one block of text that <b>Edit text</b> opens
whole (wrapped as it was).</p>
<p>Run it again after changing the bookmarks and choose <b>In place of the table of contents made
before</b>: the old pages are replaced by new ones, instead of adding another table.</p>
<ul>
<li>Bookmarks that go to a web page or another file aren't listed.</li>
<li>The headings on the table's own pages are never made into bookmarks.</li>
<li>Each line's link is described for screen readers ("Results, page 4") and the dotted leaders
are marked as decoration. In a tagged document the table is tagged as one: a table of contents
holding an item per line, each a link with the line's words and page number.</li>
</ul>
<p>It's one undo step, and it asks to unlock the page order when the page list is locked.</p>


<h2 id="scan">Scanning</h2>
<p class="intro">Scan pages from a scanner, or a printer that scans, into a PDF. KanzonasPDF talks
to most network printers without installing their drivers.</p>
<h3 id="scan-start">Scan pages</h3>
<p class="where">File &gt; Scan...; Pages tab &gt; Create &gt; Scan; the command palette</p>
<ol>
<li>Pick <b>File &gt; Scan...</b>.</li>
<li>Pick a scanner in the list. The last scanner used is listed and picked for you.</li>
<li>Choose the <b>Source</b>, <b>Color</b>, <b>Resolution</b> and <b>Page size</b>.</li>
<li>Click <b>Scan</b>. From the document feeder, every page in it is scanned.</li>
<li>Click <b>Scan more pages</b> to add more (put the next page on the glass, or the next stack in
the feeder), then <b>Done</b> to put them all in a PDF.</li>
</ol>
<p>The window lists each printer and scanner it found once, with its address. <b>Refresh</b> looks
again.</p>
<ul>
<li>Beside one found more than one way, a dropdown lists the ways to reach it: Network: AirScan
(eSCL), Network: Windows (WSD), Windows driver (WIA), Linux driver (SANE). A printer found one way
shows that way instead.</li>
<li><b>(recommended)</b> marks the best one: the way its last scan went through, else AirScan, then
WSD, then the driver.</li>
<li>If one way doesn't work, pick another there (an error says so too).</li>
</ul>
<p>The settings are remembered for next time:</p>
<ul>
<li><b>Source</b>: Flatbed (glass), Document feeder, or Document feeder, both sides, when the
scanner has them.</li>
<li><b>Color</b>: Color, Grayscale, Black and white.</li>
<li><b>Resolution</b>: what the scanner offers; 300 dpi suits documents and OCR.</li>
<li><b>Page size</b>: Letter, Legal, A4, or the largest the scanner allows.</li>
</ul>
<p>While it scans, the window shows its progress (after a few seconds on one page, also how long
it has been going: a page at 600 dpi in color can take a few minutes), and <b>Cancel</b> stops
it.</p>
<p>It reaches scanners in any of the ways below. On macOS, eSCL and WSD for now (USB scanners
aren't supported there yet). The first scan on a Mac asks to let KanzonasPDF find devices on your
local network: choose <b>Allow</b> (to change it later: System Settings &gt; Privacy &amp;
Security &gt; Local Network).</p>
<p class="tip">When it doesn't work, the window says why in plain words, and what to try. The
last topics of this chapter cover the usual cases.</p>
<h3 id="scan-0">eSCL (AirScan)</h3>
<p>The driverless scanning of Mopria and Apple AirPrint printers (most printers made in the last
ten years). Found on the network by itself.</p>
<h3 id="scan-1">WSD</h3>
<p>Web Services on Devices: Microsoft's network scanning, which many printers offer (Dell, Brother,
Canon, Epson, HP, Kyocera, Xerox...). Found by itself.</p>
<p class="tip">On many printers WSD must first be turned on in the printer's web page (WSD set to
Enable).</p>
<h3 id="scan-2">WIA</h3>
<p>On Windows: the scanners Windows itself knows, including USB scanners and those whose maker's
driver is installed.</p>
<h3 id="scan-3">SANE</h3>
<p>On Linux: the scanners the scanimage command knows. Install the sane-utils package;
sane-airscan adds driverless network scanners to it.</p>
<h3 id="scan-6">Add by address...</h3>
<p class="where">The Scan window</p>
<p>When your printer isn't found (guest Wi-Fi, some routers and different subnets block
discovery), click <b>Add by address...</b> and type its IP address, shown on its panel or in its
network configuration report (for example 192.168.1.20).</p>
<p>KanzonasPDF tries eSCL first, then WSD.</p>
<h3 id="scan-9">Starting the scan on the printer</h3>
<p>While the window shows a WSD printer, KanzonasPDF asks it to list this computer as a scan
destination ("KanzonasPDF - " and the computer's name).</p>
<ol>
<li>In the Scan window, pick the WSD printer and choose the settings (the source first).</li>
<li>On the printer's panel choose Scan, then Scan to Computer (WSD).</li>
<li>Pick this computer's name and press Start.</li>
</ol>
<p>The pages come into the window, with the window's settings. The printer forgets this computer
when the window closes.</p>
<p class="tip">Windows asks once whether to allow KanzonasPDF on private networks: allow it, or the
printer can't reach the window.</p>
<h3 id="scan-10">Put the pages in</h3>
<ul>
<li><b>A new document</b>: an unsaved tab; Save asks where to save it.</li>
<li><b>This document, after the current page</b>: Ctrl+Z takes them all out again in one
step.</li>
</ul>
<p>Tick <b>Make the pages searchable</b> to run Recognize text (OCR) on the new pages.</p>
<h3 id="scan-11">Watch a folder...</h3>
<p>For a printer that can only scan to a network folder (Scan to Network Folder, SMB) or FTP.</p>
<ol>
<li>In the Scan window, click <b>Watch a folder...</b> and choose the folder the printer scans
into.</li>
<li>Scan from the printer. Each new PDF or picture (JPEG, PNG, TIFF) that arrives there while the
window is open is added as scanned pages.</li>
<li>Click <b>Done</b> when they're all in.</li>
</ol>
<ul>
<li>A file is added once it has stopped growing and looks finished; a file that stays unfinished
for a minute is reported as incomplete.</li>
<li>Links to files elsewhere are left alone.</li>
<li>A PDF (from the folder or the scanner) brings its pages' drawing and text only, without links,
form fields or comments.</li>
</ul>
<h3 id="scan-12">No scanners found</h3>
<p>The computer and the printer must be on the same network (not a guest Wi-Fi); try Add by
address with the printer's IP address.</p>
<p>If Windows asks whether to let KanzonasPDF use private networks, allow it: that's how the
printers' answers get back.</p>
<h3 id="scan-13">WSD scanning is turned off</h3>
<ol>
<li>Open the printer's web page: type http:// and its IP address in a web browser.</li>
<li>Find WSD (often under Network, Protocols or Services) and set it to Enable.</li>
<li>Save, then click <b>Refresh</b> in the Scan window.</li>
</ol>
<h3 id="scan-14">The scanner isn't taking a scan from the computer</h3>
<p>Some printers only scan when the scan is started on their own panel: keep the Scan window open
with the printer picked, then on the printer choose Scan to Computer (WSD) and this computer's
name.</p>
<h3 id="scan-15">A Dell E525w, or a printer like it</h3>
<ol>
<li>Turn WSD on in its web page (above).</li>
<li>Click Scan in KanzonasPDF (started from the computer).</li>
<li>If the printer doesn't take it, start the scan on the printer's panel with Scan to Computer
(WSD) and this computer's name (started from the printer).</li>
</ol>
<p>If neither works, use Copy details.</p>
<h3 id="scan-16">Copy details</h3>
<p>Copies what was found and the scanner's own answers (nothing personal; serial numbers are left
out). If your scanner still doesn't work, paste them into an issue on KanzonasPDF's GitHub page so
it can be supported.</p>
<h3 id="scan-safety">Safety</h3>
<p>KanzonasPDF only talks to the scanner you pick (or the address you type), reads its answers with
strict limits on size and time, and sends nothing anywhere else. Network scanners use their own,
self-signed certificates for HTTPS; one is accepted only for its scanner.</p>
<p>A scanned file (a multi-page TIFF, say) can have at most 6,000 megapixels in all, well above 100
Letter pages in color at 600 dpi: scan fewer pages at a time, or at a lower resolution.</p>


<h2 id="printprod">Print production (Print tab)</h2>
<p class="intro">What a sheet needs before it goes to a plotter or a print shop. The <b>Print</b>
tab has these commands next to Print and Crop; they're also in <b>Pages &gt; Print
production</b>.</p>
<h3 id="printprod-0">Set page boxes</h3>
<p class="where">Pages &gt; Print production &gt; Set page boxes...; Print tab &gt; Prepare &gt;
Page boxes</p>
<ol>
<li>Pick <b>Pages &gt; Print production &gt; Set page boxes...</b>.</li>
<li>For each box, choose <b>Leave as is</b>, <b>Set</b> or <b>Remove</b>.</li>
<li>Set a box by its margins in from the page as shown (positive margins go inward), in points,
inches or millimeters.</li>
<li>Choose the pages: all pages, the current page or a list of pages.</li>
</ol>
<p>Besides the crop box (what's shown), a PDF page can have:</p>
<ul>
<li>a <b>trim box</b>: the finished size, where the sheet is cut;</li>
<li>a <b>bleed box</b>: how far the drawing runs past the trim, so no white edge shows after
cutting;</li>
<li>an <b>art box</b>: the meaningful content.</li>
</ul>
<p>A box has to stay within the page's whole sheet (its media box), and the bleed box has to hold
the trim box: it says so otherwise and changes nothing. Ctrl+Z undoes it.</p>
<h3 id="printprod-1">Show page boxes</h3>
<p class="where">Pages &gt; Print production &gt; Show page boxes; View &gt; Show page boxes;
Print tab &gt; Show</p>
<p>Outlines the boxes a page has, each named in a corner (Trim box, Bleed box, Art box), on screen
only:</p>
<ul>
<li>the trim box in green;</li>
<li>the bleed box in red;</li>
<li>the art box in blue.</li>
</ul>
<h3 id="printprod-2">Fix hairlines</h3>
<p class="where">Pages &gt; Print production &gt; Fix hairlines...; Print tab &gt; Prepare</p>
<ol>
<li>Pick <b>Pages &gt; Print production &gt; Fix hairlines...</b>.</li>
<li>Set <b>Lines thinner than</b> and <b>Draw them at</b> (0.25 pt by default).</li>
<li>Choose the pages: all pages, the current page or a list of pages.</li>
</ol>
<p>Lines drawn thinner than the width you chose are drawn at the width you chose. A width of 0 is
included: it means "the thinnest the device can draw", often too faint on a plotter.</p>
<p>It works on the page's own drawing and on the drawing groups it places (a group other pages
place too gets its lines widened there as well); everything else about each line stays the same.
Markups keep their own widths. Ctrl+Z undoes it.</p>
<h3 id="printprod-3">Check for printing</h3>
<p class="where">Pages &gt; Print production &gt; Check for printing...; Print tab &gt;
Prepare</p>
<p>Lists what often goes wrong at the printer, by kind, each with its page. Double-click a line to
go there.</p>
<ul>
<li>Fonts that aren't embedded (the printer puts in another).</li>
<li>Pictures of less than 150 pixels per inch at their printed size.</li>
<li>Pictures in RGB colors (a four-color press converts them).</li>
<li>Mixed sheet sizes.</li>
<li>Pages without a trim box, or without bleed past it.</li>
<li>Lines thinner than 0.25 pt, with a button for Fix hairlines.</li>
</ul>
<p class="tip">It is a quick check of common problems, not a preflight against a printing standard
such as PDF/X.</p>
<h3 id="printprod-4">Crop marks</h3>
<p class="where">File &gt; Print..., Crop marks</p>
<p>Marks at the corners of each page's trim box, outside it, and the drawing printed out to the
bleed box. A page without a trim box is marked at its edges.</p>
<p>They are on the paper only: the file isn't changed. The trim box with room for the marks is
printed at the size set there (Fit to paper, Actual size or Custom scale).</p>


<h2 id="forms">Forms</h2>
<p class="intro">Fill in forms, and make your own: fields, calculations, formats and checks that
Acrobat and other readers follow too.</p>
<h3 id="forms-0">Fill in</h3>
<ol>
<li>Pick Select or Hand.</li>
<li>Click a field and fill it in.</li>
</ol>
<ul>
<li>Option buttons with the same group name are exclusive: choosing one clears the others in its
group.</li>
<li>A field's maximum length is kept to.</li>
<li>A dropdown that allows it also takes a typed value (<b>Type a value...</b>).</li>
</ul>
<p>KanzonasPDF never runs a form's JavaScript. It recognizes the standard calculations, formats
and checks that Acrobat writes and does them itself (see below). Any other script stays in the file
but isn't run, so what it would work out doesn't update: check it, or fill such a form in Acrobat
Reader.</p>
<h3 id="forms-1">Next form field</h3>
<p class="shortcut">Tab / Shift+Tab</p>
<p class="where">Forms &gt; Next form field; Forms &gt; Previous form field</p>
<p><b>Forms &gt; Next form field</b> (Tab) and <b>Forms &gt; Previous form field</b> (Shift+Tab)
go through the fields in the page's tab order. Unless it was set otherwise with Set tab order...,
that's page by page, top to bottom, left to right as the page is shown, also on a rotated
page.</p>
<ul>
<li>The current field gets an orange outline. Escape clears the outline.</li>
<li>A text field opens for typing: Tab moves on, Shift+Tab goes back.</li>
<li>For a checkbox, option button, dropdown, signature or initials field, press <b>Space</b> or
<b>Enter</b> to fill it in.</li>
</ul>
<p>Tab goes through the fields with Select or the Hand even after a click on a toolbar or ribbon
button.</p>
<h3 id="forms-2">Highlight form fields</h3>
<p class="where">View &gt; Highlight form fields; Forms &gt; Highlight form fields; Forms tab &gt;
Show; Preferences &gt; Pages and display</p>
<p>On by default. It shades every fillable field blue with a blue outline; required fields get a
red outline. The shading is on screen only.</p>
<h3 id="forms-3">Create</h3>
<p class="where">Forms menu; Forms tab &gt; Add fields; Tools &gt; Form fields</p>
<ol>
<li>Pick a field tool: <b>Forms &gt; Text field</b>, <b>Checkbox</b>, <b>Option button</b>,
<b>Dropdown</b>, <b>Signature field</b> or <b>Initials field</b>.</li>
<li><b>Click</b> on what the form has printed for the answer: the field takes its size. Or
<b>drag</b> to make one exactly the size you drag.</li>
</ol>
<p>While you point, a green dashed box shows what a click would make. A click fits:</p>
<ul>
<li>a checkbox or option button on a printed square or box character (also Word's
checkboxes);</li>
<li>a text, dropdown, signature or initials field on a blank line, drawn or typed as underscores
(the field sits on it, its whole length, no taller than the room over it), or in an empty box or
table cell.</li>
</ul>
<p>Where nothing is printed, a click makes a field of the usual size. Double-click a field (with a
form tool), or right-click it, to open its Field properties.</p>
<p class="tip">On the ribbon's Forms tab, the <b>Smart forms</b> group has Detect fields, Field
properties, Tab order and Check required (the commands below).</p>
<h3 id="forms-sign">Signature and initials fields</h3>
<p>An <b>initials field</b> works like a signature field: whoever fills in the form clicks it to
put their saved initials there.</p>
<ul>
<li>With the Select tool, a click selects a signature or initials field (Delete takes it away) and
a double-click signs it.</li>
<li>The Hand signs it with a click.</li>
</ul>
<p>A field is signed once: signing it again asks whether to replace the signature (or initials) in
it. Yes takes the old one out and puts the new one in (one Undo brings the old one back); No leaves
it as it is.</p>
<h3 id="forms-select">Select and delete fields</h3>
<p class="shortcut">Delete</p>
<ul>
<li>A field just placed is selected: <b>Delete</b> takes it away again.</li>
<li>Edit objects and the CAD mouse mode select a field with a click too, before the page's text or
drawing under it: the field lies on top.</li>
<li>A selection box (Select, Edit objects, or a CAD window or crossing box or lasso) takes the
fields in it along with the rest. A CAD box or lasso lights them up as it's drawn, as it does what
else it takes. Delete takes them all away.</li>
<li><b>Ctrl+click</b> another field (with a form tool, Edit objects or the CAD mouse mode) to select
it too, or to take it out of the selection.</li>
</ul>
<p>To <b>delete a field</b>, right-click it &gt; <b>Delete field</b> (with any tool, a signature
field too), or select it with a form tool and press Delete.</p>
<h3 id="forms-arrange">Align, copy and paste fields</h3>
<p class="where">Arrange tab &gt; Align and Distribute; Edit menu</p>
<p>With several fields selected, <b>Align</b> and <b>Distribute</b> (Arrange) line them up.</p>
<p><b>Copy</b> (Ctrl+C) and <b>Paste</b> (Ctrl+V) make new fields of the same kinds and settings
where the mouse is, each with a name of its own (a pasted option button joins its group).
<b>Cut</b> (Ctrl+X) takes the fields away.</p>
<h3 id="forms-4">Detect form fields...</h3>
<p class="where">Forms &gt; Detect form fields...; right-click the page with a form tool; Forms
tab &gt; Smart forms &gt; Detect fields</p>
<p>Finds where fields belong on a flat form: a PDF without fields, or a scanned one after
Recognize text (OCR).</p>
<ol>
<li>Pick <b>Forms &gt; Detect form fields...</b>.</li>
<li>Check the list of what was found; each is also shown on the page as an orange dashed box.
Untick what you don't want (<b>Select all</b> / <b>Select none</b>), and change a name or
kind.</li>
<li>Click <b>Create fields</b>. It makes them in one step (Ctrl+Z undoes it).</li>
</ol>
<p>It looks for:</p>
<ul>
<li>blank lines after a label ("Name: ____", drawn or typed as underscores) or with their label
under them;</li>
<li>empty boxes and table cells next to a label or under a column heading (Qty 1, Qty 2,
...);</li>
<li>boxes with a small label inside;</li>
<li>small squares with a label beside them: checkboxes, also the boxes of a form made in Word,
which are letters of the Wingdings font;</li>
<li>lines with no label of their own right under a line that got a field (an address's second
line, the lines under "Please describe..."), which are named after it.</li>
</ul>
<p>Each field is named after its label. A "Signature" or "Initials" label makes a signature or
initials field, and a "Date" label a date field.</p>
<p class="tip">It's careful rather than eager: a line or box with no label near it, underlined text
(a heading too), the rules between paragraphs and the page's border are left alone, so add any
field it missed with the tools above.</p>
<h3 id="forms-5">Field properties...</h3>
<p class="where">Forms &gt; Field properties...; right-click a field; Forms tab &gt; Smart
forms</p>
<p>Select the field first with a form tool, or Tab to it. Each change is one undo step. The
tabs:</p>
<ul>
<li><b>General</b>: name, tooltip (shown when the pointer rests on the field), Required,
Read-only, a dropdown's choices and its Place in the tab order.</li>
<li><b>Format</b> (text fields): Number, Percent, Date or Special (below). The value is kept plain
(1234.5) and shown formatted ($1,234.50).</li>
<li><b>Validate</b>: a range the value must be in (From / To; for a percent field, of the
fraction kept: 0 to 1 for 0% to 100%, as in Acrobat).</li>
<li><b>Calculate</b>: the field's value is the Sum, Product, Average, Minimum or Maximum of the
fields you tick, or a Formula (below).</li>
</ul>
<p>The formats:</p>
<ul>
<li><b>Number</b>: decimal places, separator style such as 1,234.56 or 1.234,56, a currency
symbol before or after the number, negative numbers with a minus or in parentheses.</li>
<li><b>Percent</b>: a number typed is a percent, so 25 or 25% shows as 25.00%, and 0.5 as 0.50%.
The value is kept as a fraction, 0.25, so Acrobat's percent calculations still work; Acrobat
itself would show a bare 25 as 2500.00%.</li>
<li><b>Date</b>: a format such as mm/dd/yyyy: d day, m month, mmm Jan, mmmm January, yy or yyyy
year.</li>
<li><b>Special</b>: ZIP code, ZIP+4 code, phone number, Social Security number.</li>
</ul>
<p>A formula, such as <b>Price * Qty + Shipping</b>, is made of field names, numbers, + - * / and
parentheses.</p>
<ul>
<li>A name with spaces takes a backslash before each space: Item\\ 1.</li>
<li>Up to 50 parentheses or signs inside each other and 250 terms in a row. A longer formula in a
form from elsewhere is shown as Custom calculation (not run).</li>
</ul>
<h3 id="forms-6">Calculated fields</h3>
<p>They're worked out as soon as a field they use is filled in (Enter, Tab or a click elsewhere),
each after the fields it uses, so a subtotal feeds a total.</p>
<ul>
<li>An empty field counts as 0, and a division by zero leaves the result empty.</li>
<li>When a field (or the page it's on) is deleted, the fields that used it are worked out again
without it.</li>
<li>A calculated field isn't typed in.</li>
</ul>
<p>KanzonasPDF works them out with its own small formula reader, and saves them the way Acrobat
does (its standard AFSimple_Calculate and simplified field notation, with the form's calculation
order), so Acrobat and other readers calculate them too. A form made in Acrobat with those
calculations is calculated here the same way. Any other calculation script is shown in Field
properties as Custom calculation (not run).</p>
<h3 id="forms-7">Checking what's typed</h3>
<p>A number, percent, phone, ZIP or Social Security field takes only the characters that fit while
you type. A value that doesn't fit the field's format (a date that doesn't exist, a phone number
with too few digits) or its range is refused: a message says why, the field keeps its old value
and opens again with what you typed, to correct it.</p>
<p>Formats and checks are saved as Acrobat's standard ones (AFNumber_Format, AFDate_FormatEx,
AFRange_Validate and the like), so other readers apply them too.</p>
<h3 id="forms-8">Required fields</h3>
<p class="where">Forms &gt; Check required fields; Forms tab &gt; Smart forms &gt; Check
required</p>
<p>On Save and Print, required fields that are still empty are flagged in red and named in a
notice at the top of the document (<b>Go to the first</b> takes you there). The file is saved or
printed all the same.</p>
<p><b>Forms &gt; Check required fields</b> does the same at any time. Filling in a flagged field
takes its flag away.</p>
<h3 id="forms-9">Set tab order...</h3>
<p class="where">Forms &gt; Set tab order...; right-click with a form tool; Forms tab &gt; Smart
forms &gt; Tab order</p>
<p>The order Tab goes through a page's fields:</p>
<ul>
<li><b>By rows</b> or <b>By columns</b>, for this page or all pages;</li>
<li><b>Manual</b>: drag the fields in the list, or use Move up and Move down.</li>
</ul>
<p>It's saved in the page, so other readers follow it too. <b>Place in the tab order</b> in Field
properties moves one field.</p>


<h2 id="sign">Signatures, passwords, redaction</h2>
<p class="intro">Sign by hand or with a certificate, date, black out what must not be seen, and set
passwords. Everything here is in the <b>Protect</b> menu and on the Protect tab.</p>
<h3 id="sign-0">Wet signature / initials</h3>
<p class="shortcut">G / I</p>
<p class="where">Protect &gt; Sign; Protect &gt; Initials; Protect tab &gt; Sign; Home tab &gt;
Sign (Initials under its arrow)</p>
<ol>
<li>Pick <b>Sign</b> (G) or <b>Initials</b> (I).</li>
<li>The first time, set it up: draw it or load a picture of it, with an optional PIN.</li>
<li>Click where it goes, or <b>drag a box</b> to choose its size: it's placed as wide as you drag
(the height follows its proportions).</li>
</ol>
<p>Afterwards the mouse mode's own tool (Hand, Select, or Edit objects in CAD mode) is active
again, so you don't place a second one by accident.</p>
<ul>
<li><b>Alt+wheel</b> over the page before you click makes the see-through signature or initials
larger or smaller, 10% a notch (from a quarter to four times the usual size), and the bottom
bar shows how big. Each keeps its own size, in every document, until you close KanzonasPDF.</li>
<li>To replace your signature or initials later, use File &gt; Preferences &gt; You &gt; Set up my signature... or Set up
my initials....</li>
<li>The size used for a click is set in File &gt; Preferences &gt; You (2 in for a signature and
0.75 in for initials to start with).</li>
<li>Like any picture on the page, a placed signature can be moved or deleted with Edit objects
(or Ctrl+Z right after placing it).</li>
</ul>
<p>The first signature in a document asks whether to protect it too:</p>
<ul>
<li><b>Just sign</b> (Enter) leaves it as it is, which most signed documents need.</li>
<li><b>Protect with a password...</b> sets a permissions password when you save, as Protect
&gt; Security properties (passwords &amp; permissions)... does at any time.</li>
<li><b>Don't ask again</b>, ticked, stops the question for good; Security properties still
protects a document whenever you want.</li>
</ul>
<p><b>What a password doesn't prove:</b> a permissions password asks PDF programs not to allow
changes, but doesn't prove that nothing changed. A signature made with Protect &gt; Digitally
sign with certificate... does.</p>
<h3 id="sign-1">Date</h3>
<p class="shortcut">Ctrl+;</p>
<p class="where">Protect &gt; Date; Protect tab &gt; Sign</p>
<ol>
<li>Pick <b>Date</b>.</li>
<li>Click where today's date goes, for example next to a signature or in a document's own date
field.</li>
</ol>
<p>Before you click, today's date shows see-through under the pointer, exactly where the click
writes it: the pointer is where its letters start, on the line they sit on.</p>
<p>It's separate from signing, so a form that already prints a date doesn't get two. The format
(such as 10/08/2026 or October 08, 2026) is set in File &gt; Preferences &gt; You.</p>
<p>Dating a form field (and signing a signature or initials field) works on a protected form that
allows filling in form fields and signing.</p>
<h3 id="sign-2">Multi-place signature or initials</h3>
<p class="where">Protect &gt; Multi-place signature or initials...; Protect tab &gt; Sign</p>
<p>Puts your initials (or signature) on many pages in one step:</p>
<ul>
<li>on all pages, all but the first or last, or pages you list;</li>
<li>in the same spot as the last one you placed, or in a corner (or the bottom center).</li>
</ul>
<h3 id="sign-3">Signing as</h3>
<p class="where">Protect &gt; Signing as; Protect tab &gt; Sign (the button shows the name of the
person signing)</p>
<p>When more than one person signs on this computer (say, you and your spouse), each keeps their
own signature, initials and PIN.</p>
<ul>
<li>Signing as lists everyone: pick who signs now. Sign, Initials, signature fields, Multi-place
and placeholders use that person's.</li>
<li><b>Add a person...</b> asks for a name and signs as them; their signature and initials are set
up the first time they sign.</li>
<li><b>People and their signatures...</b> opens File &gt; Preferences &gt; You.</li>
</ul>
<p>Each person's PIN is asked for once each time the app starts.</p>
<h3 id="sign-4">Add signature placeholder</h3>
<p class="where">Protect &gt; Add signature placeholder; Protect tab &gt; Placeholders</p>
<ol>
<li>Pick <b>Add signature placeholder</b>.</li>
<li>Drag boxes where signatures or initials should go (choose which in Properties).</li>
<li>Choose <b>Protect &gt; Apply all signature placeholders</b>: it fills every one with your saved
signature or initials and the date.</li>
</ol>
<h3 id="sign-5">Digitally sign with certificate</h3>
<p class="where">Protect &gt; Digitally sign with certificate...; Protect tab &gt; Digital
signatures</p>
<p>Signs the document with a certificate, with an optional lock against changes (certify). The
signed copy is saved as a new file and opened. Choose where the certificate comes from:</p>
<ul>
<li><b>Certificate stored in Windows</b> (Windows only; not shown on Linux or macOS): the list
shows the signing certificates in your Windows Personal store, the same ones Adobe Acrobat and
PDF-XChange Editor use (open certmgr.msc &gt; Personal &gt; Certificates to see them). Windows
does the signing, so certificates whose key can't be copied, smart cards and USB tokens work
too; Windows asks for the PIN when the key needs one. To add a .pfx/.p12 there, double-click it.
KanzonasPDF remembers the certificate you used last.</li>
<li><b>My personal certificate</b>: one KanzonasPDF makes for you the first time. It signs
documents only. It is not a certificate authority and cannot issue other certificates.</li>
<li><b>Certificate file</b>: a .pfx/.p12 file from a certificate authority or your company, with
its password.</li>
</ul>
<p>Signed files open read-only so the signature stays valid (a file whose signature fields are
all empty isn't signed and opens normally).</p>
<ul>
<li><b>Protect &gt; Digital signature details...</b> shows who signed and whether it's still
valid.</li>
<li><b>Protect &gt; Clear all digital signatures...</b> removes them (the empty fields stay).</li>
</ul>
<h3 id="sign-6">Timestamp document</h3>
<p class="where">Protect &gt; Timestamp document...; Protect tab &gt; Digital signatures</p>
<ol>
<li>Save your changes first.</li>
<li>Choose <b>Protect &gt; Timestamp document...</b> and pick a time server (free; it needs the
internet).</li>
<li>Choose where to save the timestamped copy.</li>
</ol>
<p>Gets a trusted timestamp from a free internet time server, proving the file existed, unchanged,
at that moment. It's saved as a new copy, which then opens.</p>
<h3 id="sign-7">Redaction</h3>
<p class="shortcut">Shift+R</p>
<p class="where">Protect &gt; Redaction (also Document &gt; Redaction); Protect tab &gt;
Redact</p>
<ol>
<li>Mark areas with the <b>Redact (mark text or area)</b> tool, or find text with <b>Search &amp;
redact...</b>.</li>
<li>Select, move and resize the redaction marks as needed.</li>
<li>Apply them: <b>Apply selected redactions</b> applies only the selected ones, <b>Apply
redactions...</b> applies them all.</li>
</ol>
<p><b>Applying removes, not just covers:</b></p>
<ul>
<li>the text, images and line art under a mark;</li>
<li>any <b>form field or markup</b> a mark overlaps (they keep their own copy of the text). A field
removed leaves nothing of itself in the file, and a calculated field that used it is worked out
again without it (counted as empty), so a total doesn't give away a redacted price; a redacted
calculated field isn't worked out again from the fields left;</li>
<li>a vector path that touches a mark, past the box, including the part outside it;</li>
<li>a redacted page's thumbnail and the private copy of the page some programs (Illustrator) keep
in the file;</li>
<li>in a tagged span (the words kept again as ActualText, for reading and copying) that a mark
covers even part of, that copy of its words.</li>
</ul>
<p>Applying also scrubs metadata, attachments, hidden text, scripts and such programs' private
data unless you turn that off in the confirmation (the checkbox starts ticked).</p>
<p><b>Search &amp; redact</b> marks the text on the pages, also where a layer that is hidden has
it or where the page is cropped away. It also finds it where a box can't go:</p>
<ul>
<li>form fields (values, list options, tooltips and names, also of fields on no page);</li>
<li>links (web and email addresses) and link notes;</li>
<li>markup notes (also their formatted text);</li>
<li>bookmark titles and web addresses;</li>
<li>document properties (also a program's own);</li>
<li>the alternate text of tagged PDFs, page labels, layer names, destination names and the title a
table of contents remembers.</li>
</ul>
<p>When you apply, fields, links, stamps and attached files containing it are deleted (and an XFA
form holding it: its ordinary fields stay). In notes and comments (they stay), bookmarks and
properties (and those other places) it's replaced by [redacted].</p>
<p>If the text is only in those places, Search &amp; redact says where it found it (the fields,
notes, links, bookmarks and properties, and how many other places in the file, such as layer
names, web addresses, form data and alternate text) and offers to remove it right away.</p>
<p>A <b>legend</b> is drawn again from the markups left, in the same step: its rows no longer show
what was redacted, and the text in its title is replaced by [redacted] (a box drawn over a legend
removes it).</p>
<p class="tip">Check the result before sharing; Undo works until you close the file.</p>
<h3 id="sign-8">Sanitize document</h3>
<p class="where">Protect &gt; Sanitize document...; Protect tab &gt; Security</p>
<p>Removes the hidden data you choose:</p>
<ul>
<li>document information (with the private data some programs, like Illustrator, keep in the
file);</li>
<li>scripts, including those in other actions (multimedia), javascript: links and an XFA form's
scripts (the ordinary form fields stay);</li>
<li>attached files, hidden text, links and comments;</li>
<li><b>comments and markups outside the page</b> (kept in the working space: only KanzonasPDF
shows them, so they're ticked to go);</li>
<li>form data (with an XFA form, which keeps the data again; its ordinary fields stay);</li>
<li>thumbnails.</li>
</ul>
<h3 id="sign-9">Security properties (passwords &amp; permissions)</h3>
<p class="where">Protect &gt; Security properties (passwords &amp; permissions)...; Protect tab
&gt; Security</p>
<p>Protects the document with AES-256 encryption. Changes take effect when you save. Clicking OK
with neither box ticked on a protected document asks before taking its protection off.</p>
<ul>
<li><i>Open password:</i> nobody can read the file without it. Real protection; if you forget it,
the file can't be recovered.</li>
<li><i>Permissions password:</i> choose what others may do (print, copy, comment, fill forms,
change content, change pages). Acrobat, PDF-XChange, Bluebeam and this app honor it, but some
free tools ignore it, so don't rely on it for secrets.</li>
<li><i>Filled-in forms:</i> when <b>Filling in form fields and signing</b> isn't allowed, the
form's fields are also made read-only right away (Ctrl+Z undoes it), which every PDF reader
honors, web browsers included, so the answers can't be changed. On a form that's filled in, or
when you protect a document you just signed, this box starts unticked; tick it to hand out a form
for others to fill in. Allowing form filling again, or Remove security, unlocks the fields locked
this way (fields that were read-only before stay so). KanzonasPDF doesn't fill in read-only fields
either.</li>
<li><i>Policies:</i> save your usual settings as a named policy (passwords are never saved).</li>
</ul>
<p><b>Protect &gt; Remove security</b> takes protection off (you need the permissions password).
<b>Protect &gt; Unlock with password...</b> lets you edit a restricted file, and accepts the
permissions password of a file that already lets you edit, so its protection can be changed.
Security properties and Remove security ask for that password first when the file has one.</p>
<p>A file protected against changes opens without a message (the window title says [protected]
and the status bar says why); trying to change it explains and points to Unlock with
password.</p>
<p class="tip">Digital signatures and timestamps can't be added to a password-protected PDF yet:
remove security, sign the final version, and don't add a password afterwards (that would
invalidate the signature).</p>
<h3 id="sign-10">Saving keeps protection</h3>
<p>A password-protected file stays protected when you save your changes, exactly as it was: the
same encryption, open password, permissions password and restrictions, even if you don't know the
permissions password. (Only in the rare case that the protection can't be carried over does
KanzonasPDF ask for the original passwords.)</p>
<p>Use Security properties (new protection uses AES-256) or Remove security to change protection
on purpose.</p>
<h3 id="sign-11">Saving keeps signatures</h3>
<p>A digitally signed file you haven't changed is saved as an exact copy (Save or Save As), so its
signatures stay valid. Only after "Edit anyway" does saving change it, and then the signature no
longer validates.</p>


<h2 id="audit-fixes">Protection and safe editing</h2>
<p class="intro">How redaction, saving, printing and a document's permissions keep private things
private.</p>
<h3 id="audit-fixes-redaction">Redaction and Search &amp; redact</h3>
<p class="where">Protect &gt; Redaction; Document &gt; Redaction</p>
<p>Apply redactions removes any vector path touching a mark, even the part of that path outside
the box. Applying also scrubs metadata, attachments, hidden text, and scripts unless you turn that
off.</p>
<p>Search &amp; redact replaces the text with [redacted] in notes and comments (they're written
anew, so no copy of the text stays in their appearance or private data) and removes stamps,
pictures and attached files containing it completely, including private stamp data and
appearances.</p>
<p>Search &amp; redact only looks at the text of markups people see (comments, stamp labels, names
and dates), not at their colors or shapes, so redacting a word like "fill" doesn't delete
unrelated markups.</p>
<p class="tip">Check the result before sharing.</p>
<h3 id="audit-fixes-saving">Saving a protected PDF</h3>
<p>Saving edits to an already protected PDF keeps its own protection exactly as it was: the same
open password, permissions password and permissions, with no password needed. So a form locked
with a permissions password you don't know can still be filled in and saved, and stays locked.
(Only in the rare case that the protection can't be carried over, KanzonasPDF asks for the
original passwords; a failed or canceled prompt leaves the existing file intact.)</p>
<ul>
<li>Newly protected documents are excluded from automatic backups, and an existing recovery copy
is removed when protection is added.</li>
<li>Each recovery copy has its own unique identity, even for files with the same name.</li>
</ul>
<h3 id="audit-fixes-print">Print</h3>
<p class="shortcut">Ctrl+P</p>
<p class="where">File &gt; Print...; Print tab; the toolbar (the icons left of the ribbon
tabs)</p>
<p><b>Print</b> opens KanzonasPDF's print window with a preview of each sheet as it will print. Use
the arrows under the preview to see each sheet. In it, choose:</p>
<ul>
<li>the printer and copies;</li>
<li>which pages: All, Current page, or a list such as 1-3, 5;</li>
<li>the orientation: Auto turns each sheet to fit its page;</li>
<li>the size: Fit to paper, Actual size (which only shrinks pages that are too big), or Custom
scale;</li>
<li><b>Custom scale</b>: the page prints at exactly the percentage typed beside the size, such as
100% (its true size), 99.5% or 101%, centered and never fitted, so a drawing or template keeps its
scale. What doesn't fit the paper is cut off, as the preview shows;</li>
<li><b>Paper</b>: the printer's paper sizes (without a printer, the office sizes and the ANSI and
Architect drawing sizes); <b>Page setup...</b> sets the margins;</li>
<li>whether markups and form fields print;</li>
<li><b>Dark thin lines</b> (on unless you turn it off): every line prints at least 0.15 pt wide and
solid, so the hairlines of drawings don't come out faint or broken; off, lines print exactly as
thin as they are;</li>
<li><b>Crop marks</b> (see <a href="#printprod">Print production</a>);</li>
<li><b>Markups outside pages</b> (only offered when a page has markups beside it, in the gray):
<b>Leave them out</b> (only the page prints, as in every PDF program), <b>On the same sheet</b>
(the sheet takes in the page and what's beside it, so the page prints smaller; at Custom scale it keeps its scale and what doesn't fit is cut off), or <b>On an extra
sheet after the page</b> (the page prints at its size, so a drawing stays at scale, and the next
sheet shows it faint with what's beside it in place).</li>
</ul>
<p>Each document remembers what it was last printed with (printer, paper, copies, pages and the
rest) and opens the Print window with it.</p>
<p class="tip"><b>A printer that prints a little small or large</b>: print a ruler or a known length
at Custom scale 100%, measure it, and change the scale to make up the difference (1% short: print
at 101%).</p>
<p>Pages print at the printer's resolution up to 600 dpi, rendered a strip at a time so even large
drawings print sharp without using much memory. Markups and form fields follow their own print
setting, as in Acrobat: one made to show on screen only doesn't print, and one made to print but
not show on screen does.</p>
<p>While it prints, a small window shows which page it's on; <b>Cancel</b> there stops the
job.</p>
<h3 id="audit-fixes-permissions">What permissions allow</h3>
<ul>
<li>Copying, extracting and exporting require copying permission, and so do Combine files and
Insert pages from file for each PDF they take pages from: a PDF that doesn't allow copying is
refused unless you type its permissions (owner) password when asked.</li>
<li>Print requires printing permission and uses at most 150 dpi when high-quality printing is
forbidden.</li>
<li>Form filling and adding markups honor their separate permissions: signing or dating a form
field needs only <b>Filling in form fields and signing</b>, while placing a signature or the date
anywhere else on the page changes the page.</li>
<li>A form with only empty signature fields isn't signed, so it opens for filling in even when
it's protected.</li>
</ul>
<h3 id="audit-fixes-other">Flatten, Excel export and OCR</h3>
<ul>
<li>Flattening selected pages preserves page labels, outgoing links (and what ties a link to its
underline and words) and drawing calibration.</li>
<li>Flatten leaves redaction marks that aren't applied yet as marks.</li>
<li>Excel export writes PDF text as literal cell text, including text starting with an equals
sign.</li>
<li>OCR disables ONNX Runtime telemetry before creating recognition sessions.</li>
</ul>


<h2 id="document">Document tools</h2>
<p class="intro">Recognize the text of scans, put headers, watermarks and backgrounds on pages,
save smaller or archival copies, compare revisions and export.</p>
<h3 id="document-0">Recognize text (OCR)</h3>
<p class="where">Tools &gt; Recognize text (OCR)...; Pages tab &gt; Convert</p>
<ol>
<li>Choose the <b>pages</b>: All, the current page, or a list such as 1-3, 7.</li>
<li>Choose whether to <b>skip pages that already contain text</b> (on by default, so text isn't
duplicated).</li>
<li>Choose the <b>accuracy</b> (below).</li>
</ol>
<p>Makes scanned pages searchable and selectable. Every letter it reads goes into the page, so Find finds it.</p>
<p>The accuracies:</p>
<ul>
<li><b>Fast</b> (150 dpi): clean scans with normal-size text.</li>
<li><b>Normal</b> (300 dpi).</li>
<li><b>High</b> (400 dpi, and it checks every orientation): small print, poor scans and sideways
or upside-down pages; the slowest.</li>
<li><b>Auto</b> (the default): reads each page fast and redoes it at High resolution only when the
text came out small or unclear.</li>
</ul>
<p>Higher accuracy takes longer, and it never renders a scan sharper than it was scanned (that
only adds blur), so on a 200 dpi scan Normal and High read at 200 dpi. Your choice is
remembered.</p>
<p><b>Languages:</b> it reads the languages written in Latin letters, with their accents (English, Spanish, French, German, Italian, Portuguese, Dutch, the Nordic languages, Polish, Czech, Hungarian...), Chinese and Japanese kana; Greek and Turkish only partly, and not Cyrillic, Korean or Arabic.</p>
<p>A page is read a tile at a time, each drawn only when it's read, so even a 42 x 30 inch sheet
at High needs about as much memory as a letter page. The memory OCR used goes back to the system
when it's done, and the OCR engine's own (about 65 MB) two minutes after the last page it
read.</p>
<p>At every accuracy, a page scanned upside down is noticed and read turned upright, and lines
that are upside down or standing up on the page get their text where their letters are, so Find
and Search &amp; redact cover the right words.</p>
<p>Words the engine runs together (it often reads a line of capitals as GENERALNOTES) get their
spaces back from the gaps between them on the scan, so Find, copying and Export to Word see
separate words. Spaces the engine did read are always kept.</p>
<p class="tip">Edit text then changes the scan's words in a matching font (see
<a href="#edittext">Editing the PDF's own text</a>), and Export to Word makes paragraphs and
tables of them (see <a href="#document-8">Export</a>).</p>
<h3 id="document-1">Redaction</h3>
<p class="shortcut">Shift+R</p>
<p class="where">Document &gt; Redaction; Protect &gt; Redaction</p>
<p>The Redact (mark text or area) tool or Search &amp; redact marks areas; Apply redactions
permanently removes what's underneath. A vector path that touches a mark is removed past the box.
Applying scrubs metadata, attachments, hidden text, and scripts unless you turn that off. The
details are in <a href="#sign-7">Redaction</a>.</p>
<p class="tip">Check the result before sharing.</p>
<h3 id="document-2">Header &amp; footer, page numbers, Bates</h3>
<p class="where">Document &gt; Header &amp; footer, page numbers, Bates...; Document &gt;
Watermark...; Pages tab &gt; Document (Watermark under the arrow of Header and footer)</p>
<p>A header, footer or <b>Watermark</b> can be in any language: Arabic, Persian or Hebrew (written
right to left, letters joined), Chinese, Greek, Russian... Its fonts are embedded in the PDF, and
its text copies and searches as typed.</p>
<p>So can the names and notes Compare documents writes on its pages and its summary.</p>
<h3 id="document-compress">Compress (save a smaller copy)</h3>
<p class="where">Document &gt; Compress (save a smaller copy)...; Pages tab &gt; Document</p>
<p><b>Compress (save a smaller copy)</b> asks for the image quality:</p>
<ul>
<li><b>Same quality (pictures not reduced)</b> keeps every picture's pixels as they are.</li>
<li>The other three (150, 100 and 72 dpi) bring pictures sharper than that down to that
resolution.</li>
</ul>
<p>Every choice cuts a picture down to the part of it that shows: a picture shown only in part (a
scanned sheet pasted into a box, as captures pasted by earlier versions of KanzonasPDF could be)
keeps only the pixels in the box, copied exactly, so the copy is smaller and draws faster. A
picture also used by a markup or a pattern is left whole.</p>
<p>The smaller copy keeps the document's password protection (open password, permissions), or the
protection set in Security properties and not saved yet.</p>
<p>When it's done, the message shows the sizes before and after and what the copy's bytes are
spent on: pictures (the largest, with their size in pixels and their resolution), fonts, the page
drawing and text, attachments, and everything else, and asks whether to open the smaller copy
now.</p>
<h3 id="document-flatten">Flatten</h3>
<p class="where">Document &gt; Flatten...; Tools &gt; Flatten...; Pages tab &gt; Convert</p>
<p><b>Flatten</b> makes markups, form fields or both a permanent part of the page. They look the
same, but no PDF program sees them as markups or fields any more.</p>
<ul>
<li><b>Markups and form fields</b>: every comment and markup, and what was typed, ticked or picked
in the form.</li>
<li><b>Form fields only (markups stay markups)</b>: the form's answers become part of the page, and
comments and markups stay editable. Use it to send a filled-in form whose answers can no longer
be changed in the form.</li>
<li><b>Pages</b>: all pages, or the current page only. With the current page only, the fields on
the other pages stay fillable.</li>
</ul>
<p><b>Redaction marks</b> that aren't applied yet are never flattened: it asks whether to apply
them first or keep them as marks.</p>
<p><b>Undo</b> works until you close the file. If you might fill in the form again, keep a copy
first (File &gt; Save As...).</p>
<p><b>Comments and markups only</b>, with the form still fillable: <a href="#review-10">Flatten
comments</a>. That section also says why flattening isn't a lock.</p>
<p><b>Many files</b>: Tools &gt; Batch processing..., step Flatten form fields (see
<a href="#batch-1">Steps</a>).</p>
<h3 id="document-3">Save as PDF/A</h3>
<p class="where">File &gt; Save as PDF/A...</p>
<p>Saves an archival copy that follows PDF/A-2b (ISO 19005-2, level B), the standard for keeping a
document readable and looking the same for decades, which courts, government offices and archives
often ask for. In the copy:</p>
<ul>
<li>every font is embedded (a standard font that isn't, such as Helvetica, Times, Courier, Symbol
and ZapfDingbats, or Arial, Times New Roman and Courier New, which are shown with them, is
embedded from KanzonasPDF's own copies, the very fonts it shows them with, so the text looks and
measures exactly as before);</li>
<li>colors are defined by a color profile (an sRGB output intent, and a CMYK profile for CMYK
colors);</li>
<li>the metadata says it's PDF/A, with the title, author, subject and keywords the same in the
document properties and the XMP metadata;</li>
<li>there is no JavaScript and no action that launches a program, plays media or runs on its own
(links to pages and web addresses stay);</li>
<li>every comment and markup has its own appearance and is set to print, and hidden ones are
removed (PDF/A shows every annotation, so a hidden one would appear);</li>
<li>form fields are drawn (rather than left to the viewer) and lose their actions;</li>
<li>layer settings get a name;</li>
<li>transfer functions, unknown blend modes, smoothing of enlarged pictures, LZW compression (also
of pictures written into a page's content) and PDF versions above 1.7 are replaced by what PDF/A
allows, without changing how the pages look.</li>
</ul>
<p><b>Attached files</b> stay: when they are all PDF/A files themselves, the copy is PDF/A-2b;
otherwise it's PDF/A-3b, the part of the standard that allows any attached file (each is then
listed as a file associated with the document, with its kind).</p>
<p><b>Digital signatures</b> are removed (the fields stay, empty): the copy is a new file, in which
they couldn't be valid; sign the copy if it needs a signature.</p>
<p>A <b>password-protected</b> document can't be saved as PDF/A (an archive must open without a
password): remove its security first (Protect &gt; Remove security).</p>
<p>The name offered is the document's with _PDFA added. As after Save As, the tab then shows the
copy (unsaved changes are in it; the original file stays as it was), and a window says what was
changed and lists what couldn't be fixed, each with its page.</p>
<h3 id="document-4">Check PDF/A</h3>
<p class="where">File &gt; Check PDF/A...</p>
<p>Lists what keeps the document, as it is now, from being PDF/A, by kind, each with its page
(double-click a line to go there) and whether Save as PDF/A fixes it; a button there saves it as
PDF/A. What can't be fixed:</p>
<ul>
<li>a font that isn't embedded and isn't one of the standard fonts (make the PDF again with its
fonts embedded);</li>
<li>a standard font whose character widths in the file differ from the standard font's;</li>
<li>a page larger than 200 inches or smaller than 3 points;</li>
<li>PostScript, parts kept in other files, or an unusual compression;</li>
<li>a text longer than 32,767 bytes (a very long comment);</li>
<li>drawing instructions nested more than 28 levels deep.</li>
</ul>
<p class="tip">It checks the common requirements of PDF/A-2b (and of PDF/A-3b for a file that says
it is one), not every one: for a formal validation, use <b>veraPDF</b>, free, from the PDF
Association (verapdf.org).</p>
<h3 id="document-props">Document properties...</h3>
<p class="where">File &gt; Document properties...</p>
<p>Shows the document's title, author, subject and keywords, which you can change, and what the
file is.</p>
<p><b>Title</b>, <b>Author</b>, <b>Subject</b> and <b>Keywords</b> are what document libraries,
file managers and search engines show for the file and search in. Separate keywords with
commas.</p>
<p><b>OK</b> changes them in one step, which Undo takes back. Save writes them into the file, with
the date they were changed.</p>
<p><b>Fill in</b> suggests a title from the first page's heading (or the file's name), your
name as author (the one in Edit &gt; Author name for markups) and what kind of document it is
as a keyword. Nothing is saved until you click OK.</p>
<p><b>What it changes</b>:</p>
<ul>
<li><b>An empty box</b>, or one with junk a program put there (Untitled, "Microsoft Word -
Document1.docx", Administrator), gets the suggestion, marked Suggested.</li>
<li><b>A box with a value of its own</b> keeps it, with the suggestion under it: click it to use
it.</li>
<li><b>Keywords</b>: the kind of document is added to the keywords already there.</li>
</ul>
<p><b>Kinds of document</b>: invoice, receipt, purchase order, quote, statement, contract, letter,
business card, drawing and form, told from the words on the first pages and the page size (a
business card by its size, a till receipt by its narrow page, a drawing by its large sheet).
When it isn't clear, none is suggested. A scan needs its text first (Tools &gt; Recognize text
(OCR)...).</p>
<p>A file can hold its properties twice: in its document information and in its XMP metadata (a
PDF/A file has to). Both are changed, so they always say the same.</p>
<p>Below them: the file's name, folder and size, its pages and the first page's size, its PDF
version, the program it was made with (<b>Application</b>) and the one that wrote the PDF
(<b>PDF producer</b>), when it was created and last changed, its protection, whether it says it
is PDF/A and whether it is tagged for screen readers.</p>
<p>To change them in many files at once, use the Set document properties step of
<a href="#batch-properties">Batch processing</a>.</p>
<p class="tip">A PDF protected against changes shows its properties but can't change them.</p>
<h3 id="document-5">Compare documents...</h3>
<p class="where">File &gt; Compare documents...; Document &gt; Compare documents...; Pages tab
&gt; Document</p>
<ol>
<li>Pick the earlier revision (if it's password-protected, KanzonasPDF asks for its
password).</li>
<li>Pick how to compare. The way that fits is picked for you (text when both documents have a text
layer on most pages); either can be chosen.</li>
</ol>
<p><b>Text, word by word</b> is for anything that reflows (letters, specifications, permits,
reports): the words of both documents are compared in reading order, so text that only moved down
a line or a page is not a change.</p>
<ul>
<li>The result is a copy of this document with the words added in it highlighted blue, a red mark
where words of the earlier one were removed (the mark's comment says which words), and a box
around every picture that was added, removed or changed size.</li>
<li>Every change is a markup whose comment says what changed ("Was: July 13  |  Now: draft"),
listed in the Markups list.</li>
<li>A summary page at the end lists them all, a change repeated on every page (a header) once with
its pages.</li>
<li>A moved paragraph counts as removed in one place and added in the other.</li>
<li>A scanned page without a text layer is compared only as a picture (run OCR on both documents
first to compare its words).</li>
</ul>
<p><b>Drawings, laid over each other</b> is for plans and sheets: a new document overlays the two
on each page: red = only in the earlier one, blue = only in this one, gray = unchanged, with each
changed area clouded and listed in the Markups list.</p>
<ul>
<li>If the drawing moved on the sheet between revisions (re-plotted with a different margin, say),
the pages are lined up first, so only real changes show; the top of the page says how far it
moved.</li>
<li>A revision plotted at another paper size (a 24x36 sheet and its 11x17 print) is scaled to the
earlier one's size first, with some tolerance for the thicker lines a reduced print has, and the
top of the page says so.</li>
</ul>
<p class="tip">Two prints of the same drawing should then show no changes; if a result has changes
everywhere, the two files are not the same drawing at the same scale.</p>
<h3 id="document-6">Remove watermarks...</h3>
<p class="where">Document &gt; Remove watermarks...</p>
<p>Takes watermarks off the current page, all pages or pages such as 1-3, 7. Ctrl+Z undoes it. It
finds:</p>
<ul>
<li>watermarks added with Document &gt; Watermark;</li>
<li>those added by apps that mark them as watermarks (Adobe Acrobat, PDF-XChange and others);</li>
<li>watermark annotations.</li>
</ul>
<p class="tip">A "watermark" that is just ordinary text or a picture in the page can't be told
apart from the rest of the page; remove it with Erase content or Edit objects.</p>
<h3 id="document-7">Background...</h3>
<p class="where">Document &gt; Background...; Pages tab &gt; Document, under the arrow of Header
and footer</p>
<p>Puts one of these behind everything on the page, at the opacity you choose:</p>
<ul>
<li>a <b>solid color</b>;</li>
<li>a <b>gradient</b>: two colors, top to bottom, bottom to top, left to right or diagonal;</li>
<li>a <b>picture</b>: Fit, Fill, Stretch to the page, or Center at its own size.</li>
</ul>
<p>Apply it to the current page, all pages, or pages such as 1-3, 7. It's saved in the file, so
everyone sees it, and it isn't picked up as text. Adding a background to a page that has one
replaces it.</p>
<p><b>Document &gt; Remove background...</b> takes it off the current page, all pages or the pages
you list; Ctrl+Z undoes either.</p>
<p class="tip">A background can't show through a scanned page, because the scan is a picture
covering the whole page; use a Watermark for those.</p>
<h3 id="document-8">Export</h3>
<p class="where">File &gt; Export to</p>
<ul>
<li>Microsoft Word (.docx), Microsoft Excel (.xlsx), Microsoft PowerPoint (.pptx);</li>
<li>AutoCAD drawing (.dxf);</li>
<li>Images (PNG), Images (JPEG);</li>
<li>Plain text (.txt).</li>
</ul>
<p>Word makes paragraphs, tables and pictures of the page, for editing in Word. A page turned
with Rotate pages comes out as it's shown.</p>
<p><b>Drawings</b> on a page (a part, a wiring diagram, a logo) come in as pictures, with
their labels written on them.</p>
<p><b>Signs</b> from a font of signs (a circled number, a Wingdings symbol) come in as small
pictures of them, since Word would show them in another font, as letters or boxes.</p>
<p><b>Tables with shaded rows</b> (every other row gray, no lines) become Word tables, their
columns in line.</p>
<p><b>Scanned pages</b> need their text recognized first (Tools &gt; Recognize text (OCR)..., or
your scanner's OCR). Then:</p>
<ul>
<li>each line is written as text, in the font, size and color matched to the scan; bold and
italic words stay bold and italic, word by word, and an underlined heading stays
underlined;</li>
<li>the lines of a table or form become a Word table;</li>
<li>a form's lines to write on (beside a label, or over it as for a signature) become
underscores (______) where they are, and its check boxes become box characters (&#9744;,
&#9746; when ticked), so you can fill in the form in Word;</li>
<li>what else is printed (a logo, a signature, a stamp) comes in as pictures.</li>
</ul>
<p>Check the text against the scan: recognition can misread letters. A scanned page without
recognized text comes in as one picture. The message after exporting lists the scanned pages of
each kind.</p>
<p>PowerPoint makes one slide per page:</p>
<ul>
<li>the page's text in text boxes you can edit (one per line), in its font, size and color,
where it is on the page;</li>
<li>over a picture of the rest of the page: its drawings, pictures and markups, which can't be
edited as PowerPoint shapes;</li>
<li>the page's text again in the slide's speaker notes.</li>
</ul>
<p>Text that isn't level (turned, or written along a drawing) stays in the picture. Scanned pages
with recognized text are read as for Word, so their text comes out as text too. A font the
computer doesn't have is shown by PowerPoint in a similar one.</p>
<p>Images make one picture per page, named after the name you choose plus the page number
(plan_p1.png, plan_p2.png...); if any of them exist already, you're asked once before they're
replaced.</p>


<h2 id="accessibility">Accessibility</h2>
<p class="intro">People who are blind or have low vision read PDFs with screen readers, which
follow the document's <b>tags</b>: its structure (headings, paragraphs, lists, tables, figures),
the order to read them in, and descriptions of the pictures.</p>
<p>Laws ask for accessible PDFs more and more (in the US, ADA Title II for state and local
governments and Section 508 for federal agencies; the European Accessibility Act in the EU); the
standards they point to are WCAG 2.1 and, for PDF, <b>PDF/UA</b> (ISO 14289-1).</p>
<p>The commands are in <b>Document &gt; Accessibility</b>; Check accessibility, Auto-tag and Alt
text are also on the Pages tab, under the Document group's arrow, and the command palette
(Ctrl+Shift+P) finds all of these by name. Each change is one step Ctrl+Z undoes, and the pages
look exactly as before.</p>
<h3 id="accessibility-0">Check accessibility...</h3>
<p class="where">Document &gt; Accessibility &gt; Check accessibility...; Pages tab &gt; Document,
under the group's arrow</p>
<ol>
<li>Select a line in the list and click <b>Fix...</b>.</li>
<li>The check runs again.</li>
</ol>
<p>It lists what keeps the document, as it is now, from being accessible, by kind (the document,
page content and tags, headings, lists, tables and figures, links and comments, form fields,
fonts), each with its page (double-click a line to go there), the rule it breaks (the clause of
PDF/UA and the failure condition of the <b>Matterhorn Protocol</b>, the PDF Association's
checklist of PDF/UA), and the fix here that deals with it.</p>
<p>It checks what a program can:</p>
<ul>
<li>tagged, with every piece of content tagged or marked as an artifact (decoration);</li>
<li>title and language;</li>
<li>figures and formulas with alternate text;</li>
<li>tables with header cells that say what they head;</li>
<li>headings that start at H1 and skip no level;</li>
<li>lists and tables built the way PDF says;</li>
<li>links, form fields and comments tagged and described;</li>
<li>tab order;</li>
<li>fonts embedded and text that reads as letters (Unicode);</li>
<li>security that lets screen readers read;</li>
<li>bookmarks in documents longer than 20 pages (its fix, <b>Make bookmarks</b>, makes them from
the tags' headings in a tagged document, else from the headings' look, through the same preview
as Document &gt; Bookmark tools).</li>
</ul>
<p>The last group lists what only a person can judge: the reading order makes sense, the alternate
text says what each picture shows, the colors contrast enough (WCAG asks 4.5:1, 3:1 for large
text), headers and footers are artifacts, recognized text is accurate.</p>
<p class="tip">For a formal validation, use <b>PAC 2024</b> (free, for Windows,
pac.pdf-accessibility.org) or <b>veraPDF</b>'s PDF/UA profile (verapdf.org).</p>
<h3 id="accessibility-1">Auto-tag...</h3>
<p class="where">Document &gt; Accessibility &gt; Auto-tag...; Pages tab &gt; Document, under the
group's arrow</p>
<p>Gives an untagged document its tags, made from what the pages draw:</p>
<ul>
<li><b>headings</b> (larger or bold short lines; their levels ranked by size across the document,
starting at H1 and never skipping one);</li>
<li><b>paragraphs</b>;</li>
<li><b>lists</b> (lines that start with a bullet or a number such as 1., a) or (iv): the bullet or
number as the item's label);</li>
<li><b>tables</b> drawn with ruling lines around every cell (their first row as column headers
when it stands out: bold, larger, or words over numbers);</li>
<li><b>figures</b> (pictures; a scan with recognized text over it is decoration, its text is
read);</li>
<li><b>links</b> (with the words they cover), <b>form fields</b> and <b>comments</b>;</li>
<li><b>artifacts</b> that screen readers skip: page <b>headers, footers and page numbers</b> (the
same words at the top or bottom of many pages) and drawn lines, boxes and other drawings.</li>
</ul>
<p>The <b>reading order</b> is top to bottom, with columns read one after the other, left to
right. It asks for the document's title and language (set together).</p>
<p>It suits simple layouts, and is careful: what it can't recognize for sure is tagged as a
paragraph. It doesn't recognize nested lists (they're read as one), tables without ruling lines or
with merged cells (read as paragraphs), captions, footnotes, formulas, or charts drawn with lines
(artifacts: describe them in the text or a figure's alternate text).</p>
<ul>
<li>A document that is tagged already is left as it is.</li>
<li>A page whose characters can't be matched with its drawing instructions (an unusual font) is
tagged as one paragraph, and the window at the end says so.</li>
<li>A page that has marked content already (a program tagged it, and its tags were taken out
since, as some tools do) is tagged by that marking: each marked piece an element of the type its
marking names (a paragraph when that isn't a standard one), the rest as any content added to a
tagged page; the window says which pages.</li>
</ul>
<p class="tip">Then describe the figures (Alt text) and run Check accessibility.</p>
<h3 id="accessibility-2">Alt text...</h3>
<p class="where">Document &gt; Accessibility &gt; Alt text...; Pages tab &gt; Document, under the
group's arrow</p>
<p>Lists the document's figures, each with its picture: type a description (what it shows, or
what it's for, in a sentence or two), or tick <b>Decorative</b> for a picture that only decorates:
it becomes an artifact and leaves the tags.</p>
<p>A document without tags is offered Auto-tag first (the descriptions are kept in the tags).</p>
<h3 id="accessibility-3">Reading order...</h3>
<p class="where">Document &gt; Accessibility &gt; Reading order...</p>
<ol>
<li>Drag a tag in the list (or use Move up and Move down) to change the order.</li>
<li>Click OK.</li>
</ol>
<p>It shows the current page's tags numbered in the order screen readers read them, each drawn as
a box over a picture of the page. Tags in different sections of the document stay in their
sections.</p>
<h3 id="accessibility-4">Title and language...</h3>
<p class="where">Document &gt; Accessibility &gt; Title and language...</p>
<p>The title screen readers announce, written in the document properties and the XMP metadata,
and shown in the window's title bar instead of the file name.</p>
<p>The document's language (English (United States), Español (España)... or any language tag typed
in) sets the voice and pronunciation. The language offered is KanzonasPDF's own.</p>
<h3 id="accessibility-5">Form field tooltips...</h3>
<p class="where">Document &gt; Accessibility &gt; Form field tooltips...</p>
<p>The name screen readers say for each field, offered from the words just left of or above it
(else its field name made readable): check and correct them in the list, then OK.</p>
<h3 id="accessibility-6">Link descriptions...</h3>
<p class="where">Document &gt; Accessibility &gt; Link descriptions...</p>
<p>What screen readers say for each link, offered from the words it covers, else its web address
or the page it goes to.</p>
<h3 id="accessibility-7">Tab order follows the tags</h3>
<p class="where">Document &gt; Accessibility &gt; Tab order follows the tags</p>
<p>On every page, Tab moves through links and fields in the order of the tags.</p>
<h3 id="accessibility-8">Mark as decorative</h3>
<p class="where">Document &gt; Accessibility &gt; Mark as decorative</p>
<p>The pictures and shapes selected with Edit objects become artifacts (a picture tagged alone as a
figure leaves the tags). A picture tagged together with text can't be separated from it
here.</p>
<h3 id="accessibility-9">Embed fonts</h3>
<p class="where">Document &gt; Accessibility &gt; Embed fonts</p>
<p>Embeds the standard fonts that aren't (Helvetica, Times, Courier, Symbol, ZapfDingbats, and
Arial, Times New Roman and Courier New, which are shown with them) from KanzonasPDF's own copies,
as Save as PDF/A does, so the text looks and measures the same.</p>
<p class="tip">Other fonts can't be embedded afterwards: make the PDF again with its fonts
embedded.</p>
<h3 id="accessibility-10">Identify as PDF/UA...</h3>
<p class="where">Document &gt; Accessibility &gt; Identify as PDF/UA...</p>
<p>Says in the file's XMP metadata that it meets PDF/UA-1; do it once Check accessibility finds
nothing (it warns otherwise).</p>
<h3 id="accessibility-editing">Editing a tagged document</h3>
<p>Every edit keeps the tags in step with the pages, in the same Ctrl+Z step:</p>
<ul>
<li>text added, pasted or rewritten by Edit text is tagged (a paragraph, in the reading order
where the page shows it; a heading, list item or table cell rewritten stays what it was);</li>
<li>a picture moved with Edit objects or CAD mode, also onto another page, keeps its figure and
its alternate text, and a picture pasted is a new figure (Check accessibility asks for its
description);</li>
<li>lines and shapes added are artifacts;</li>
<li>markups, links and fields added are tagged (a note's pop-up together with its note, described
by the note's text, as veraPDF's PDF/UA check wants), and leave the tags when deleted;</li>
<li>pages duplicated, inserted, replaced (Replace pages: the new drawing is tagged anew) or deleted
take their tags along;</li>
<li>Header &amp; footer and Bates numbers are pagination artifacts.</li>
</ul>
<p>Apply redactions (and Sanitize document's hidden text) also takes out the alternate text,
ActualText and expansion of the tagged content a mark touches, and the tags of content wholly
removed, so nothing in the tags still says what was redacted.</p>
<p>When a file another program changed has tags out of step with its pages (content no tag holds,
tags of content that isn't there, a parent tree pointing wrong), Check accessibility says so and
its <b>Repair tags</b> fix puts them right.</p>


<h2 id="batch">Batch processing</h2>
<p class="intro">Do the same steps to many PDFs at once. You don't need a document open, and the
window stays open while you keep working.</p>
<h3 id="batch-0">Files</h3>
<p class="where">File &gt; Batch processing...; Tools &gt; Batch processing...</p>
<ol>
<li>Open <b>Tools &gt; Batch processing...</b>.</li>
<li>Add the PDFs: <b>Add files...</b>, <b>Add folder...</b>, or drop files and folders on the
list.</li>
<li>Add the steps, or choose a recipe (see <a href="#batch-1">Steps</a> and
<a href="#batch-2">Recipes</a>).</li>
<li>Choose where the results go (see <a href="#batch-3">Output</a>), then click <b>Run</b>.</li>
</ol>
<p>Some jobs it does:</p>
<ul>
<li>an office makes 200 scanned invoices searchable and archives them as PDF/A;</li>
<li>a law office Bates-numbers a set of discovery documents;</li>
<li>CONFIDENTIAL goes on every file in a folder;</li>
<li>the markups on 40 sheets are flattened;</li>
<li>a folder is made small enough to email.</li>
</ul>
<p><b>The list of files:</b></p>
<ul>
<li><b>Add folder...</b> adds the folder's PDFs; tick <b>Include subfolders</b> for those of its
subfolders too.</li>
<li>The list shows each file's page count, or "protected" for a file that needs a password to
open.</li>
<li>Files are processed in the order of the list. <b>Move up</b>, <b>Move down</b> and <b>Sort by
name</b> (by folder, then name) set it, and Bates numbers and Combine follow it.</li>
<li><b>Remove</b> takes the selected files off the list; <b>Clear</b> empties it.</li>
<li>A file open in a tab is read as it was last saved.</li>
</ul>
<h3 id="batch-passwords">Password-protected files</h3>
<p>Under <b>Password-protected files:</b>, choose what happens to a file that needs a password to
open:</p>
<ul>
<li><b>Ask for the password</b>: it's asked once. The password is then tried first on the next
protected files, so a set that shares one password is asked for it only once. <b>Skip this
file</b> or <b>Skip all protected files</b> leave them out.</li>
<li><b>Skip them</b>: protected files are left out.</li>
</ul>
<p>A file that opens but doesn't allow changes needs its permissions password, asked for the same
way.</p>
<p class="tip">A digitally signed file is skipped when a step would change it: the signature would
no longer be valid.</p>
<h3 id="batch-1">Steps</h3>
<ol>
<li>Click <b>Add step</b> and choose one.</li>
<li>Click a step to see its options, and set them.</li>
<li>Put the steps in order with <b>Move up</b> and <b>Move down</b>; <b>Remove</b> takes one
out.</li>
</ol>
<p>The steps run in the order listed. Each does exactly what the command of the same name does on
an open document:</p>
<ul>
<li><b>Recognize text (OCR)</b>: skips pages that already have text, unless you untick it.
Accuracy as in the OCR window. The pages are read by the same OCR as Recognize text, in the same
small pieces and with the same memory.</li>
<li><b>Save as PDF/A</b>: after the steps that change the document; only Export and Combine can
follow it. A password-protected file needs Remove password first.</li>
<li><b>Watermark</b>: text or a picture.</li>
<li><b>Header and footer</b>: with the tokens {page} {pages} {date} {file} {bates}.</li>
<li><b>Page numbers</b>.</li>
<li><b>Bates numbering</b>: prefix, first number, digits, position. The numbers continue from one
file to the next in the order of the list: the first file starts at the first number, and each
next one where the last left off. A file that fails or is skipped uses no numbers. The report
gives each file's first and last number.</li>
<li><b>Flatten comments</b>: redaction marks not applied yet stay marks, unless you choose Apply
them first.</li>
<li><b>Flatten form fields</b>: and, if ticked, comments and markups too.</li>
<li><b>Apply redactions</b> and <b>Search &amp; redact</b>: see
<a href="#batch-redact">Redacting many files</a>.</li>
<li><b>Sanitize document</b>: the same choices as <b>Protect &gt; Sanitize document</b>.</li>
<li><b>Reduce file size</b>: as Compress. A file that wouldn't get smaller is kept as it
is.</li>
<li><b>Rotate pages</b>: all, odd, even, landscape or portrait pages, or a list.</li>
<li><b>Delete blank pages</b>: pages with no text and almost no ink, such as the blank backs of a
two-sided scan. A page with markups, form fields, a page number or a few written words is kept,
and a file is never left without pages. The report lists the pages deleted: check them.</li>
<li><b>Add password</b> and <b>Remove password</b>: as Security properties. To remove a
permissions password, type it.</li>
<li><b>Set document properties</b>: title, author, subject, keywords; {name} is the file's
name. See <a href="#batch-properties">Document properties in many files</a>.</li>
<li><b>Export</b>: Word, Excel, PowerPoint, PNG or JPEG pictures, or text, made from the document
as the steps before it left it, and saved next to the PDF. It must come after Search &amp; redact
and Apply redactions, or the copy would still hold the words.</li>
<li><b>Combine all into one PDF</b>: the last step. The processed files in list order, with a
bookmark for each; tick Also save each file to keep them as well. A file skipped or failed isn't
in it and uses no Bates numbers. With Search &amp; redact only marking, it's named
Combined-marked.</li>
</ul>
<p>The PDF of each file is written when the steps change documents. With only Export steps, only
the exported files are written.</p>
<h3 id="batch-redact">Redacting many files</h3>
<p><b>Apply redactions</b> applies the marks already in each file, exactly as Apply redactions
does. The words Search &amp; redact marked are taken out of the file's other places too, and
nothing of what was under a mark is left in the file: not in a tagged span's ActualText, the
page's thumbnail or a program's private copy of the page.</p>
<p><b>Search &amp; redact</b> takes a list of words or phrases, one per line:</p>
<ul>
<li>Every occurrence is marked, in hidden layers and where a page is cropped too, and the marks
are applied.</li>
<li>The words are taken out of fields, notes, links, bookmarks, properties and the file's other
places, such as layer names, web addresses, form data and alternate text, as Search &amp; redact
and Apply redactions do. A word found only in those places is removed from there.</li>
<li><b>Apply the redactions</b> is ticked to begin with: the originals stay as they were, and the
redacted copies go to the output folder. The report says for each file what was removed and
where: the pages, and how many of the other places.</li>
<li>Untick it to only mark them for review. Nothing is removed yet, and the report says so
("nothing was removed yet: open the file and use Apply redactions"). Each file left with marks is
named with -marked at the end, such as report-marked.pdf, unless you chose a file name pattern of
your own.</li>
</ul>
<p>With <b>Remove hidden information</b> ticked (in both steps, and ticked to begin with), each
file's metadata, attached files, hidden text, scripts and the markups kept wholly outside its
pages (see <a href="#start-12">Markups outside the page</a>) are removed, even when nothing was
found to redact. Unticked, attached files stay and aren't searched, and the report warns of
them.</p>
<h3 id="batch-properties">Document properties in many files</h3>
<p>The <b>Set document properties</b> step has three options:</p>
<ul>
<li><b>When a file has one</b>: keep it and fill in only what's missing (junk such as Untitled
counts as missing), or replace it.</li>
<li><b>Suggest...</b>: ticked, empty boxes get the suggestions of Document properties'
<a href="#document-props">Fill in</a>.</li>
<li><b>Show the changes before saving</b>: a list of every change comes first. The ticked ones are
saved, and a new value can be changed with a double-click.</li>
</ul>
<p><b>Recipes</b> saved before version 1.24 keep replacing what's there, with no suggestions and no
list.</p>
<h3 id="batch-2">Recipes</h3>
<p>A recipe keeps a list of steps with their options under a name.</p>
<ul>
<li>Choose one in <b>Recipe</b>.</li>
<li><b>Save recipe...</b> keeps the current steps; <b>Delete recipe</b> removes one of
yours.</li>
<li>Ready-made ones: <b>Make searchable (OCR)</b>, <b>Archive (OCR + PDF/A)</b>, <b>Confidential
(watermark + flatten)</b>, <b>Bates number for production</b> and <b>Shrink for email</b>.</li>
</ul>
<p>The last steps and output choices are remembered for the next time.</p>
<p class="tip">Passwords typed in steps are never saved in a recipe.</p>
<h3 id="batch-3">Output</h3>
<p>Where the results go:</p>
<ul>
<li><b>A "Processed" folder next to each file</b> (the default).</li>
<li><b>This folder</b>: one folder for all. <b>Keep the folder structure</b> puts the files of a
folder's subfolders in the same subfolders there.</li>
</ul>
<p><b>File name</b>: {name} (the file's own name), {n} (its number in the list: 001, 002...),
{date} (today) and {bates} (its first Bates number), such as {name}_ocr. A name is always a file
in the output folder: slashes, colons, .. and drive letters become part of the name, Windows'
device names (CON, NUL, LPT1...) get a _ in front, and a name too long is shortened.</p>
<p><b>If the file is already there:</b> Ask (Replace, Replace all, Skip, Skip all), Add a number
(name (2).pdf), Replace it, or Skip the file.</p>
<p>What's never overwritten:</p>
<ul>
<li>Results never replace the files they were made from, unless you tick <b>Allow replacing the
original files</b> (off every time the window opens).</li>
<li>Two files with the same name never overwrite each other.</li>
<li>Nothing is ever written outside the output folder: a file already there that is a link is
replaced, not written through, and a folder there that is a link to another place is
skipped.</li>
<li>A result whose file is open in a tab is skipped (close the tab to replace it).</li>
</ul>
<p class="tip">A "Processed" folder is left out when a folder is added again, and so are the files
in the output folder when it's inside the folder added (the results of an earlier run).</p>
<h3 id="batch-4">Run</h3>
<p>Click <b>Run</b>. The window shows the progress of the file being processed and of all
files.</p>
<ul>
<li><b>Cancel</b> finishes the file being processed, then stops. Click it again (<b>Stop
now</b>) to stop at once, leaving that file out.</li>
<li>A file's results appear all together or not at all: nothing half-written is ever left.</li>
<li>One document is open at a time and its memory is freed before the next, so a long run
doesn't use more memory as it goes.</li>
</ul>
<h3 id="batch-report">The report</h3>
<p>At the end, the <b>report</b> lists each file as Done, Skipped, Failed or Canceled (not
processed because the run was stopped), with the reason (a wrong password, a file that isn't a
PDF, a step that couldn't be done) and what it wrote.</p>
<ul>
<li><b>Save report...</b> saves it as a CSV file (opens in Excel) or as text.</li>
<li><b>Open the output folder</b> opens the folder the results were written to.</li>
<li><b>Report...</b> in the batch window shows it again.</li>
</ul>
<p class="tip">After redacting, a word still found in the file is reported as a warning: check that
file.</p>


<h2 id="preferences">Preferences</h2>
<p class="intro">The options KanzonasPDF remembers, gathered in one window, with its sections listed
on the left.</p>
<h3 id="preferences-0">File &gt; Preferences...</h3>
<p class="shortcut">Ctrl+K</p>
<p class="where">File &gt; Preferences...; on a Mac, the KanzonasPDF menu</p>
<p><b>File &gt; Preferences...</b> opens the window. An option that also has a menu command does
exactly the same as that command, so you can change it in either place.</p>
<ul>
<li><b>OK</b> uses your changes and closes the window.</li>
<li><b>Apply</b> uses them right away and leaves the window open, so you can see the effect and
keep adjusting.</li>
<li><b>Cancel</b> closes it without the changes made since the last Apply.</li>
</ul>
<h3 id="preferences-1">General</h3>
<ul>
<li><b>Theme</b>: Match Windows (Match system on Linux and macOS), Light or Dark.</li>
<li><b>Language</b>: Automatic (the language of Windows, or of the system on Linux and macOS),
English, Español, Italiano, 简体中文 (Simplified Chinese), Deutsch or Français: the menus,
messages and this manual. Automatic picks Chinese on a Chinese system in simplified characters.
A change shows the next time KanzonasPDF starts.</li>
<li><b>Ribbon (instead of toolbars)</b>, <b>Show group names on ribbon</b>, <b>Show menu
bar</b> (not on a Mac, where the menu bar is always at the top of the screen), <b>Show text
labels on toolbars</b> and <b>Check for updates automatically</b>.</li>
<li>On Linux, <b>Add KanzonasPDF to the applications menu and open PDFs with it</b> (see
<a href="#linux">KanzonasPDF on Linux</a>).</li>
</ul>
<p>It also tells you where your settings are saved: your Windows user profile; on Linux and macOS,
the settings file and the folder of your signatures, stamps and other files; or the data folder
in portable mode.</p>
<p class="tip">A saved setting that can't be used (one edited by hand, say) is replaced by its
default. Should one still stop KanzonasPDF from starting, it starts with the default settings,
says so, and lists the old ones in settings-before-reset.txt in the data folder.</p>
<h3 id="preferences-2">You</h3>
<ul>
<li><b>Author name for markups</b>: recorded on new markups and shown on stamps (the same as
Edit &gt; Author name for markups...).</li>
<li><b>Signing as</b>: the person whose signature and initials the rows below show. <b>Add...</b>
another person, <b>Rename...</b> the one chosen, or <b>Remove...</b> them with their saved
signature and initials, after their PIN if they have one. The first person can be renamed but
not removed; until renamed, they show the Author name.</li>
<li><b>Your signature</b> and <b>Your initials</b>: whether each is saved yet, with <b>Set up my
signature...</b> and <b>Set up my initials...</b>.</li>
<li><b>Signature width</b> and <b>Initials width</b>: how wide they're placed when you click (in
inches). Drag a box when placing one to make it exactly that wide.</li>
<li><b>Date format</b>: how the Date tool writes today's date.</li>
<li><b>Signature PIN</b>: <b>Change PIN...</b> sets, changes or removes the PIN that protects
your signature and initials. Leave the new PIN empty to remove it.</li>
</ul>
<p>Your signature and initials are kept on this computer only (in the data folder in portable
mode).</p>
<h3 id="preferences-3">Markup styles</h3>
<p>Pick a tool on the left to set its default colors, line width, font size, fill, opacity and so
on: the same settings the Properties panel shows when that tool is active. <b>Reset
defaults</b> puts a tool back to how KanzonasPDF came.</p>
<h3 id="preferences-4">Start-up and opening</h3>
<ul>
<li><b>Reopen the documents that were open when I closed KanzonasPDF</b> (off by default). This
also works when a setup closes KanzonasPDF to update it, or Windows closes it to shut down or
sign out.</li>
<li><b>Ask before closing KanzonasPDF with several documents open</b> (on by default). With
unsaved changes in any of them, KanzonasPDF always asks.</li>
<li><b>Zoom when opening</b>: Fit to width (the default), Fit to page (the whole page in the window),
Actual size (100%), or The zoom it had when I closed it.</li>
<li><b>Reopen at the page I was on last time</b> (on by default).</li>
</ul>
<h3 id="preferences-5">Saving</h3>
<ul>
<li><b>Back up unsaved changes every</b>: 5 minutes by default, up to 60; Off turns it off.</li>
<li><b>Backup folder</b>: <b>Change...</b> picks another folder (if KanzonasPDF can't write
there, it says so); <b>Use default</b> goes back to the standard one (in the data folder when
portable); <b>Open backup folder</b> shows it.</li>
</ul>
<p>A copy of each document with unsaved changes is kept in the backups folder and deleted when you
save or close it. If KanzonasPDF or the computer stops unexpectedly, the next start offers to
open the copies.</p>
<p>When a setup or Windows shutting down (on Linux, signing out or shutting down) closes
KanzonasPDF, nothing can be asked. So each document's latest unsaved changes are first written to
its copy, and the next start offers them the same way.</p>
<p>Each copy opens in a tab named after its original file with "(recovered)" added, marked as
unsaved. Save asks where to keep it, offering the original file (or Untitled for a PDF that was
never saved). Offered copies stay in the backups folder for 30 days.</p>
<p>Backups of open documents move to a new backup folder; recovered copies from earlier stay in
the old one. Password-protected documents aren't backed up, because the copy wouldn't have the
password.</p>
<p class="tip">Choose a backup folder on this computer. A network or cloud-synced folder works too,
but your unsaved changes are then copied there.</p>
<h3 id="preferences-6">Measuring</h3>
<ul>
<li><b>Default units for a new scale</b>: the units offered for a page that has no scale yet
(Feet and inches by default).</li>
<li><b>Feet and inches round to</b>: 1/2" to 1/64" (1/16" by default).</li>
<li><b>Decimal places</b> for the other units: Automatic (2, whole millimeters), the default, or
0 to 4.</li>
</ul>
<p>Existing measurement labels update when you next move or edit them.</p>
<h3 id="preferences-7">Mouse</h3>
<p>Choose the mouse mode: <b>Standard</b>, <b>Hand</b> or <b>CAD</b>. The mode's tool is the one
KanzonasPDF starts with and Escape goes back to. Each mode has its own options (on or off to
begin with):</p>
<ul>
<li>Standard: Scroll one page per wheel step (on), Free page movement (off).</li>
<li>Hand: Free page movement (on), Scroll one page per wheel step (on).</li>
<li>CAD: The wheel zooms at the cursor (Ctrl+wheel scrolls), Plus cursor, Open canvas around the
pages, Window (blue) and crossing (green) selection, Click, move, click, never holding the button
(selection boxes, grips, moving the selection, drawing; off: drag them), Hold the button and drag
to draw a lasso, Show the CAD tab, Letters typed over the drawing go to the command line. All are
on but the lasso: CAD mode holds no button unless you ask for it.</li>
<li><b>Middle-click on a link opens</b>: Ask each time, A new tab, or The split view (see
<a href="#navigate-2">A link's place aside</a>).</li>
</ul>
<p>With Click, move, click off, CAD mode drags as the other modes do: a press, drag and release
draws a selection box (or a lasso), moves the selection, a grip or a shape.</p>
<p>The note under Scroll one page per wheel step says when it applies: only while the whole page
fits in the window, as after Fit to page.</p>
<p class="tip">Whoever had the CAD-style mouse before version 1.5 has Letters typed over the
drawing go to the command line off, so the one-letter tool shortcuts they used keep working.</p>
<h3 id="preferences-8">Pages and display</h3>
<ul>
<li><b>Lock the page order</b> (Pages panel).</li>
<li><b>Show comment boxes</b>, <b>Highlight form fields</b>, <b>Night mode (white lines on
black)</b>, <b>Enhance thin lines</b>, <b>Show line weights</b> and <b>Show scale bar</b>.</li>
<li><b>New PDF page size</b>: the size and orientation (Portrait or Landscape) File &gt; New PDF
uses, or Ask every time. A custom size is typed in File &gt; New PDF itself; the last one
typed is offered here too.</li>
</ul>
<p><b>Grid and snapping</b>, all in one place (the same settings as View &gt; Grid settings...;
see <a href="#snap">Grid and snapping</a>):</p>
<ul>
<li><b>Grid spacing (on paper)</b> and its units, and <b>Darker line every</b>: the darker line
interval.</li>
<li><b>Show grid</b>, <b>Snap to grid</b>, <b>Snap to objects</b> and <b>Snap to page</b>.</li>
</ul>
<p class="tip">Hold Alt while drawing or dragging to place a point without snapping.</p>
<h3 id="preferences-9">Reading</h3>
<ul>
<li><b>Read aloud voice</b>: the voice Read aloud reads with, among the voices installed on the
computer (the list is filled when you open it).</li>
<li><b>Reading speed</b>: slower to the left, faster to the right; the middle is the voice's
normal speed. <b>Test</b> lets you hear the voice and speed.</li>
<li><b>Auto scroll speed</b>: in pixels a second. While Auto scroll runs, the Up and Down arrow
keys change it.</li>
</ul>
<p>The Reading view's text size is set with its A+ and A&minus; buttons or Ctrl+wheel.</p>
<h3 id="preferences-10">OCR</h3>
<p><b>Default accuracy</b>: the accuracy the Recognize text dialog starts with. Auto (fast, redo
sharper if needed), the default; Fast (150 dpi: clean scans, normal-size text); Normal (300 dpi);
or High (400 dpi, checks every orientation: small print, poor scans).</p>


<h2 id="install">Installing, updating and uninstalling</h2>
<p class="intro">Install KanzonasPDF on Windows or run it without installing, keep it up to date,
and remove it. For other systems, see <a href="#linux">KanzonasPDF on Linux</a> and
<a href="#macos">KanzonasPDF on macOS</a>.</p>
<h3 id="install-setup">Install on Windows</h3>
<p class="where"><b>KanzonasPDF-v&lt;version&gt;-setup.exe</b></p>
<ol>
<li>Run the setup. It has a blue icon; the program itself is red.</li>
<li>On the first page, keep the install for your Windows account, or choose "all users" if
you're an administrator and want that.</li>
<li>Choose whether to add a desktop shortcut (off at first) and to offer KanzonasPDF as an app
for opening PDFs.</li>
</ol>
<p>No administrator rights are needed: it installs for your Windows account unless you choose
all users. It adds a Start-menu shortcut.</p>
<h3 id="install-1">Make it your default PDF app</h3>
<ol>
<li>Right-click any PDF &gt; Open with &gt; Choose another app.</li>
<li>Pick KanzonasPDF and tick "Always use this app".</li>
</ol>
<p>Windows doesn't let installers do this silently.</p>
<p>Opening another PDF while KanzonasPDF is running opens it as a new tab in the same
window.</p>
<h3 id="install-2">Thumbnails in File Explorer</h3>
<p>Once KanzonasPDF is your default PDF app, Explorer's folders show each PDF's first page
instead of the KanzonasPDF icon (in the Medium icons view or larger).</p>
<ul>
<li>They're drawn with the same PDF engine as KanzonasPDF, by Windows outside Explorer
itself.</li>
<li>A PDF with a password shows the icon.</li>
<li>The portable versions don't add them (they change nothing in Windows).</li>
</ul>
<p>Previews (Explorer's Preview pane, Alt+P, and Outlook's attachment preview) come from
Windows' own PDF previewer. Outlook only uses previewers installed for the whole computer, so
KanzonasPDF doesn't put in one of its own (with one, Outlook said "no previewer installed" for
PDFs).</p>
<p class="tip">If a folder still shows icons, Windows is showing the pictures it kept from
before: they're redrawn as files change, or at once after clearing "Thumbnails" in Disk
Cleanup.</p>
<h3 id="install-4">Update</h3>
<p class="where">Update now, in the update notice or in Help &gt; Check for updates...</p>
<ol>
<li>Click <b>Update now</b>.</li>
<li>Save your open documents when asked.</li>
</ol>
<p>KanzonasPDF downloads the new setup only from GitHub, and runs it only when the file's sha256
matches the digest published with that release. It closes, installs the new version over this
one (for you, or for all users with Windows' administrator prompt if that's how it was
installed) and starts again.</p>
<p>Or run the newer setup over the old one yourself; there's no need to uninstall first. Either
way it installs in the same place and keeps your settings, signatures, stamps and tool
chest.</p>
<p><b>COM Surrogate:</b> once Explorer has shown a PDF's thumbnail, Windows keeps the thumbnail
part loaded in a COM Surrogate. The setup closes it (Windows starts it again when it's next
needed). Run by hand, the setup lists it under "Preparing to Install", with <b>Automatically
close the applications</b> chosen.</p>
<p class="tip">If an update doesn't finish, KanzonasPDF says so the next time it starts, with the
setup's log, and offers to run that setup with its windows, which show what's in the way.</p>
<h3 id="install-uninstall">Uninstall</h3>
<p class="where">Windows Settings &gt; Apps</p>
<p>Uninstall KanzonasPDF there, or with the uninstaller in the install folder.</p>
<h3 id="install-5">Portable version</h3>
<p class="where"><b>KanzonasPDF-portable.zip</b></p>
<ol>
<li>Unzip the KanzonasPDF folder anywhere: a USB stick, a network drive, your Documents.</li>
<li>Run KanzonasPDF.exe.</li>
</ol>
<p>No installation. Because of the portable.txt file inside, your settings, signatures, stamp
images and certificate are kept in a <b>data</b> folder next to the program instead of the
computer's registry and user folders, so they travel with the folder. Keep the whole folder
together. The window title and Help &gt; About say <b>(portable)</b> when this copy is running in
portable mode.</p>
<p>The download has the same name for every version (KanzonasPDF-portable.zip, with a
KanzonasPDF folder inside), so the program's path never has to change.</p>
<p><b>To update</b>, use <b>Update now</b> in the update notice or in Help &gt; Check for
updates...: KanzonasPDF downloads the new portable zip only from GitHub, and only installs it
when the file's sha256 matches the digest published with that release. It asks to save open
documents, closes, replaces its program files in the same folder and starts again.</p>
<p>Or update by hand: close KanzonasPDF and unzip the new download over the same folder,
replacing the files.</p>
<p>Either way your data folder is kept, and if you made KanzonasPDF.exe your default PDF app
(Windows Settings &gt; Apps &gt; Default apps), it stays the default. Opening an attached file
still uses Windows' temporary folder.</p>
<p>The <b>KanzonasPDF-windows.zip</b> download is the same program without the portable.txt
file: it runs from any folder but stores settings on the computer like the installed
version.</p>
<p class="tip">If Windows' Extract All suggests a new folder name, change it to the folder you
already use.</p>
<h3 id="install-6">PortableApps.com version</h3>
<p class="where">KanzonasPDF Portable, for the PortableApps.com Platform</p>
<p>Your settings and files are kept in the package's <b>Data</b> folder. The PortableApps.com
Platform updates it, so KanzonasPDF doesn't check for updates or offer Update now unless you turn
Help &gt; Check for updates automatically back on.</p>
<p>Both portable versions follow your USB stick to a new drive letter: if Open recent lists
E:\\Docs\\plan.pdf and the stick is now F:, it opens F:\\Docs\\plan.pdf.</p>
<h3 id="install-7">Help &gt; Check for updates</h3>
<p class="where">Help &gt; Check for updates...; Help &gt; Check for updates automatically</p>
<p><b>Help &gt; Check for updates...</b> asks GitHub whether a newer KanzonasPDF has been
released, and a box tells you the answer. If there's a newer version, it lists <b>what's new
since your version</b>: the short notes of every version newer than yours, newest first (in
Spanish or Italian when KanzonasPDF is in that language and the notes have it, else in
English).</p>
<ul>
<li><b>Download</b> opens the release page in your browser.</li>
<li><b>Update now</b> updates this copy in place (see <a href="#install-4">Update</a>; not in the
PortableApps.com version, which its platform updates).</li>
</ul>
<p><b>Help &gt; Check for updates automatically</b>, ticked (the default), checks quietly:</p>
<ul>
<li>the first time you open KanzonasPDF each day, a few seconds after it starts (opening it
again that day doesn't check);</li>
<li>at 8 AM, your computer's time, if KanzonasPDF is open then (asleep at 8 AM: when the
computer wakes).</li>
</ul>
<p>It never checks at other times. When there's a newer version, a notice at the bottom of the
window offers <b>What's new</b> (the same notes), <b>Update now</b>, <b>Download</b>, <b>Skip
this version</b> and <b>Later</b>. When there's nothing newer, the status bar says so for a few
seconds ("Checked for updates: You have the latest version").</p>
<p>When the check can't reach GitHub (no connection, GitHub didn't answer, or GitHub's limit
for your network was reached), a notice at the bottom of the window says so, with <b>Try
again</b> and <b>Close</b>. You can keep working; it doesn't try again by itself.</p>
<p>Nothing is downloaded or installed until you click a button. Untick the automatic check and
KanzonasPDF never contacts GitHub by itself; Help &gt; Check for updates still asks when you
choose it.</p>
<h3 id="install-8">Help &gt; Report a problem or suggest an idea...</h3>
<p><b>Help &gt; Report a problem or suggest an idea...</b> opens KanzonasPDF's page on GitHub in
your browser, with forms for a bug report or an idea (a free GitHub account is needed to send
one). Describe what you did and what happened.</p>
<p class="tip">Please don't attach confidential PDFs. Security problems (redaction, passwords,
signatures) have their own private form there.</p>


<h2 id="linux">KanzonasPDF on Linux</h2>
<p class="intro">On Linux, KanzonasPDF comes in two forms with the same program: a <b>.deb package</b> for Debian, Ubuntu and Linux Mint, which adds it to the applications menu, and an <b>AppImage</b>, one file that runs on most distributions without being installed. This chapter covers what is different from Windows.</p>
<h3 id="linux-0">Install</h3>
<p><b>The .deb package</b> is for Debian 12, Ubuntu 22.04, Linux Mint 21 or newer, and systems built on them:</p>
<ol>
<li>Download <b>kanzonaspdf_&lt;version&gt;_amd64.deb</b> from the Releases page.</li>
<li>In a terminal, in the folder you downloaded it to, run <code>sudo apt install ./kanzonaspdf_*_amd64.deb</code>. apt also installs the system libraries it needs.</li>
<li>Start KanzonasPDF from the applications menu, or with <code>kanzonaspdf</code>.</li>
</ol>
<p><b>The AppImage</b> runs on any distribution as new as Ubuntu 22.04 (glibc 2.35 or newer), without installation or administrator rights:</p>
<ol>
<li>Download <b>KanzonasPDF-x86_64.AppImage</b> from the Releases page.</li>
<li>Make it executable: right-click &gt; Properties &gt; Permissions &gt; Allow executing file
as program, or <code>chmod +x KanzonasPDF-x86_64.AppImage</code>.</li>
<li>Double-click it.</li>
</ol>
<p><b>A FUSE error:</b> if the AppImage doesn't start and says it can't mount itself, install FUSE 3 (<code>sudo apt install fuse3</code> on Debian and Ubuntu, <code>sudo dnf install fuse3</code> on Fedora), or start it with <code>--appimage-extract-and-run</code>. It doesn't need libfuse2.</p>
<h3 id="linux-1">Applications menu and default PDF app</h3>
<p class="where">File &gt; Preferences... &gt; General</p>
<p><b>The .deb package:</b> KanzonasPDF is already in the applications menu, and the option reads <b>Open PDFs with KanzonasPDF</b>. Tick it to make KanzonasPDF the app that opens PDF files for you; untick it to give them back to the app your desktop picks.</p>
<p><b>Moving from the AppImage to the .deb:</b> untick the AppImage's option first, or the applications menu shows KanzonasPDF twice.</p>
<p><b>The AppImage:</b> tick <b>Add KanzonasPDF to the applications menu and open PDFs with it</b>. It adds a menu
entry and icon for your user only (in ~/.local/share) and makes KanzonasPDF the app that opens
PDF files.</p>
<ul>
<li>Untick it to take them away again; the app that opened PDFs before is the default
again.</li>
<li>If you had made a menu entry named kanzonaspdf.desktop yourself, it is put aside while
KanzonasPDF's own is there, and comes back when you untick the option.</li>
<li>If you move the AppImage, start it once from its new place and the menu entry follows
it.</li>
</ul>
<p class="tip">Some desktops show the new entry only after you sign out and in.</p>
<p><b>The hidden entry:</b> while it's unticked, the AppImage keeps a hidden entry of that name, with the icon: no menu
shows it and it opens no files. On Wayland the taskbar, the dock and the window switcher take a
window's icon only from such an entry, and without it they show a blank one. Ticking the
option replaces it.</p>
<h3 id="linux-2">Update</h3>
<p class="where">Update now, in the update notice or in Help &gt; Check for updates...</p>
<p><b>The .deb package:</b> Update now downloads the new .deb only from GitHub and checks that its sha256 matches the digest published with the release. Then it asks to save open documents, closes, installs it (your computer asks for your password) and starts the new version.</p>
<ul>
<li>If the install doesn't finish (the password wasn't given, or another program was installing software), KanzonasPDF says so the next time it starts, with the command to install it yourself.</li>
<li>If you keep a document open, nothing is installed.</li>
<li>If your computer lacks pkexec or apt-get, there's no Update now: the notice only tells you, and Download opens the release page.</li>
</ul>
<p><b>The AppImage:</b> Update now downloads the new AppImage only from GitHub, checks that its sha256 matches
the digest published with the release, and puts it in place of the old file: same name and
place, so the menu entry and default app keep working. Then it asks to save open documents,
closes and starts the new version.</p>
<ul>
<li>If you keep a document open, the new version starts the next time you open
KanzonasPDF.</li>
<li>If the AppImage is in a folder you can't change, the release page opens instead: download
the new file and replace the old one yourself.</li>
<li>If you start the AppImage with --appimage-extract-and-run, the new version is started the
same way.</li>
</ul>
<p class="tip">Run from the source code, KanzonasPDF only tells you about new versions.</p>
<h3 id="linux-3">Your files</h3>
<ul>
<li>Settings: ~/.config/KanzonasPDF/KanzonasPDF.conf</li>
<li>Signatures, stamp pictures, your certificate and backups:
~/.local/share/KanzonasPDF/KanzonasPDF</li>
</ul>
<p>File &gt; Preferences... &gt; General shows both.</p>
<p>Signing out or shutting down (or Ctrl+C, or closing the terminal KanzonasPDF was started
from) with unsaved changes keeps backup copies, which are offered at the next start, as on
Windows.</p>
<h3 id="linux-4">Fonts</h3>
<p>Edit text uses the fonts installed for fontconfig (/usr/share/fonts, ~/.local/share/fonts,
~/.fonts...).</p>
<ul>
<li>TrueType and OpenType fonts are embedded, also TrueType collections (.ttc, such as most
Chinese, Japanese and Korean fonts: the first font in the file).</li>
<li>A Type 1 font isn't, and Helvetica is used instead.</li>
<li>Sans Serif, Serif and Monospace use the font your system shows for them.</li>
</ul>
<h3 id="linux-5">Differences from Windows</h3>
<ul>
<li>View &gt; Theme's first choice is <b>Match system</b> (the desktop's light or dark
setting).</li>
<li>Digital signing uses your personal certificate or a .pfx/.p12 file (there's no Windows
certificate store).</li>
<li>Printing needs a printer set up in the system (CUPS).</li>
<li>The Open and Save windows are the desktop's own or Qt's.</li>
</ul>
<h3 id="linux-6">Remove</h3>
<p><b>The .deb package:</b> run <code>sudo apt remove kanzonaspdf</code>.</p>
<p><b>The AppImage</b> you remove in two steps:</p>
<ol>
<li>Untick the option in File &gt; Preferences... &gt; General (see
<a href="#linux-1">Applications menu and default PDF app</a>).</li>
<li>Delete the AppImage.</li>
</ol>
<p>To remove your settings and files too, delete ~/.config/KanzonasPDF and
~/.local/share/KanzonasPDF.</p>
<p><b>The hidden entry</b> the AppImage keeps (~/.local/share/applications/kanzonaspdf.desktop, with
its icon in ~/.local/share/icons/hicolor/256x256/apps) does nothing once the AppImage is gone:
delete it too if you like.</p>


<h2 id="macos">KanzonasPDF on macOS</h2>
<p class="intro">KanzonasPDF for Macs with Apple silicon, as a disk image. This chapter covers
what is different from Windows.</p>
<h3 id="macos-0">Install</h3>
<ol>
<li>From the Releases page, download <b>KanzonasPDF-macos-arm64.dmg</b>.</li>
<li>Open the disk image and drag KanzonasPDF onto the Applications folder beside it.</li>
<li>Eject the disk image.</li>
</ol>
<p>It is for Macs with Apple silicon (M1 or newer: Apple menu &gt; About This Mac says Chip Apple
M...) and macOS 14.4 (Sonoma) or later. There's no version for Macs with an Intel processor yet;
one may come later if people ask for it.</p>
<p class="tip">Start KanzonasPDF from Applications, not from the disk image.</p>
<h3 id="macos-1">The first time you open it (Open Anyway)</h3>
<ol>
<li>Open KanzonasPDF. macOS stops it and says Apple could not verify it is free of malware:
click <b>Done</b> (not Move to Trash).</li>
<li>Open System Settings &gt; <b>Privacy &amp; Security</b> and scroll down to Security, where it
says KanzonasPDF was blocked.</li>
<li>Click <b>Open Anyway</b> and confirm with your password or Touch ID.</li>
<li>Click <b>Open Anyway</b> once more.</li>
</ol>
<p>macOS stops it because KanzonasPDF isn't signed and notarized by Apple yet. After that it
opens like any other app. macOS asks again after you install a new version.</p>
<p class="tip">Only do this with a disk image from this project's Releases page. You can check it
first in Terminal with <code>shasum -a 256 KanzonasPDF-macos-arm64.dmg</code>: the result must
match the file's line in SHA256SUMS.txt on the release.</p>
<h3 id="macos-2">Opening PDFs</h3>
<p>Double-click a PDF, use Open With in Finder, drag PDFs onto KanzonasPDF in the Dock, or use
<b>File &gt; Open...</b>. A PDF opened while KanzonasPDF runs opens as a new tab in the same
window.</p>
<h3 id="macos-default">Open every PDF with it</h3>
<ol>
<li>Select a PDF in Finder and choose File &gt; Get Info.</li>
<li>Pick KanzonasPDF under Open with.</li>
<li>Click <b>Change All...</b>.</li>
</ol>
<h3 id="macos-3">Keys</h3>
<p>Where this manual says Ctrl, press Command (&#8984;), and where it says Alt, press Option
(&#8997;):</p>
<ul>
<li>Ctrl+S is Command-S, and Ctrl+wheel is Command with the mouse wheel.</li>
<li>Ctrl+click is Command-click, and Alt+click is Option-click.</li>
</ul>
<p>The menus, the tool tips and the <a href="#shortcuts">Keyboard shortcuts</a> table of this
manual show the Mac's keys. About, Preferences and <b>Quit</b> are in the KanzonasPDF menu, left
of File.</p>
<table border="1" cellpadding="3" cellspacing="0">
<tr><th>Keys</th><th>Command</th></tr>
<tr><td>Command-K</td><td>Preferences</td></tr>
<tr><td>Command-Q</td><td>Quit: closes every window, asking about unsaved changes</td></tr>
<tr><td>Command-Option-F</td><td>Replace text (Command-H hides the app on a Mac)</td></tr>
</table>
<p>For the function keys (F1 this manual, F2 CAD mode, F11 full screen, F12 night mode...) hold fn on most Mac
keyboards. If macOS uses a key for itself, change it in <b>View &gt; Keyboard shortcuts...</b>
or in System Settings &gt; Keyboard.</p>
<p>The Delete key (&#9003;) deletes what's selected.</p>
<h3 id="macos-4">Update</h3>
<p class="where">Help &gt; Check for updates...</p>
<ol>
<li>When KanzonasPDF tells you there's a new version, click <b>Download</b>: it opens the release
page.</li>
<li>Download the new disk image.</li>
<li>Drag KanzonasPDF onto Applications and choose Replace.</li>
</ol>
<p>On a Mac, KanzonasPDF doesn't replace itself. Your settings are kept. If macOS stops the new
version, allow it again with Open Anyway (see <a href="#macos-1">The first time you open
it</a>).</p>
<p class="tip">Now and then a release has no Mac download (GitHub had no Mac free to build it on).
KanzonasPDF on a Mac tells you only about releases that have one, so it waits for the next.</p>
<h3 id="macos-5">Your files</h3>
<ul>
<li>Settings: ~/Library/Preferences/com.kanzonaspdf.KanzonasPDF.plist</li>
<li>Signatures, stamp pictures, your certificate and backups: ~/Library/Application
Support/KanzonasPDF/KanzonasPDF</li>
</ul>
<p>Preferences &gt; General shows both.</p>
<h3 id="macos-6">Fonts</h3>
<p>Edit text uses the fonts in /System/Library/Fonts, /Library/Fonts and your own
~/Library/Fonts.</p>
<ul>
<li>TrueType and OpenType fonts and TrueType collections (.ttc: the first font in the file) are
embedded.</li>
<li>Other kinds (.dfont, Type 1) aren't, and Helvetica is used instead.</li>
</ul>
<h3 id="macos-7">Differences from Windows</h3>
<ul>
<li>View &gt; Theme's first choice is <b>Match system</b> (the Mac's Light or Dark
appearance).</li>
<li>Digital signing uses your personal certificate or a .pfx/.p12 file (there's no Windows
certificate store, and the macOS keychain isn't used).</li>
<li>The menu bar is always at the top of the screen, so View &gt; Show menu bar isn't
offered.</li>
<li>There's no portable version.</li>
</ul>
<h3 id="macos-8">Remove</h3>
<p>Drag KanzonasPDF from Applications to the Trash. To remove your settings and files too,
delete the two places in <a href="#macos-5">Your files</a>.</p>


<h2 id="shortcuts">Keyboard shortcuts</h2>
<p class="intro">The keys of the main commands and tools, and what the mouse does with a key held. On
a Mac, the table shows the Mac's keys.</p>
<table border="1" cellpadding="3" cellspacing="0">
<tr><th>Keys</th><th>Command</th></tr>
<tr><td>V / H</td><td>Select / Hand</td></tr>
<tr><td>Space (hold) and drag</td><td>Move the page, with any tool</td></tr>
<tr><td>Ctrl+E</td><td>Edit text (click: select the paragraph; double-click: edit it; Alt+double-click: one line; click an empty spot: new text)</td></tr>
<tr><td>Ctrl+B / Ctrl+I / Ctrl+U (editing text)</td><td>Bold / Italic / Underline the selected words</td></tr>
<tr><td>Ctrl+] / Ctrl+[ (editing text)</td><td>Larger / smaller text (the selected words, a point at a time)</td></tr>
<tr><td>Ctrl+B (not editing text)</td><td>Add bookmark at current view</td></tr>
<tr><td>Ctrl+P</td><td>Print (with preview)</td></tr>
<tr><td>Ctrl+N</td><td>New PDF (blank page)</td></tr>
<tr><td>Ctrl+O / Ctrl+S / Ctrl+Shift+S</td><td>Open / Save / Save As</td></tr>
<tr><td>Ctrl+W (or Ctrl+F4)</td><td>Close tab (asks first if it has unsaved changes)</td></tr>
<tr><td>Ctrl+K</td><td>Preferences</td></tr>
<tr><td>Ctrl+;</td><td>Date (today's date where you click)</td></tr>
<tr><td>Shift+O</td><td>Edit objects (the page's own pictures and shapes)</td></tr>
<tr><td>Ctrl+Shift+H / U / X</td><td>Highlight / Underline / Strike</td></tr>
<tr><td>C / N / T / K</td><td>Comment / Note / Text box / Callout</td></tr>
<tr><td>B</td><td>Numbered dot</td></tr>
<tr><td>R / E / O / D / Y</td><td>Rectangle / Ellipse / Circle / Cloud / Polygon</td></tr>
<tr><td>L / A / Shift+L / P</td><td>Line / Arrow / Polyline / Pen</td></tr>
<tr><td>M / X</td><td>Stamp / Eraser</td></tr>
<tr><td>G / I</td><td>Sign / Initials</td></tr>
<tr><td>Shift+M / Shift+A / Shift+C</td><td>Length / Area / Count</td></tr>
<tr><td>Shift+D</td><td>Dimension</td></tr>
<tr><td>Shift+R</td><td>Redact</td></tr>
<tr><td>Shift+E</td><td>Erase content</td></tr>
<tr><td>Shift+P</td><td>Capture area</td></tr>
<tr><td>Ctrl+wheel</td><td>Zoom around the pointer (scroll up and down in the CAD mouse mode)</td></tr>
<tr><td>Shift+wheel</td><td>Scroll left and right</td></tr>
<tr><td>Alt+wheel</td><td>Make a signature, initials or stamp larger or smaller before placing it</td></tr>
<tr><td>Shift (while drawing)</td><td>45&deg; lines, squares and circles</td></tr>
<tr><td>Shift+click (drawing tool)</td><td>Start a new markup on top of an existing one</td></tr>
<tr><td>Ctrl+click, Ctrl+drag</td><td>Select several markups</td></tr>
<tr><td>Ctrl+click a link (any tool, any mouse mode)</td><td>Open the link, also on a markup made a link (a plain click with the Hand tool)</td></tr>
<tr><td>Ctrl+middle-click a link</td><td>Its place in a new tab (view only) or the split view (a plain middle-click with the Hand tool)</td></tr>
<tr><td>Escape</td><td>Clear selection / put the tool down (back to the mouse mode's tool: Hand, Select, or Edit objects in CAD mode) / cancel a CAD command or a started selection box</td></tr>
<tr><td>Delete</td><td>Delete what's selected: markups, and in CAD mode the drawing's objects too</td></tr>
<tr><td>Ctrl+Z / Ctrl+Shift+Z</td><td>Undo / Redo</td></tr>
<tr><td>Ctrl+C / Ctrl+X / Ctrl+V</td><td>Copy / cut / paste (text, markups, pictures, pages; with Edit objects, the page's own pictures, shapes and text, to any page or document)</td></tr>
<tr><td>Ctrl+A</td><td>Select all text on the page (all pages in the page list)</td></tr>
<tr><td>Ctrl+D</td><td>Duplicate selected markups (with Edit objects, the selected text, pictures and shapes; pages, in the page list)</td></tr>
<tr><td>Delete (in the page list)</td><td>Delete the selected pages</td></tr>
<tr><td>Ctrl+L</td><td>Lock selected (the selected markups)</td></tr>
<tr><td>Ctrl+G / Ctrl+Shift+G</td><td>Group / Ungroup the selected markups, or the page's selected lines, shapes and pictures</td></tr>
<tr><td>Ctrl+Shift+] / Ctrl+] / Ctrl+[ / Ctrl+Shift+[</td><td>Bring to front / Bring forward / Send backward / Send to back</td></tr>
<tr><td>Left / Right, Page Up / Page Down</td><td>Previous / next page</td></tr>
<tr><td>Home / End</td><td>First / last page</td></tr>
<tr><td>Ctrl+Alt+G</td><td>Go to page (the page box)</td></tr>
<tr><td>Tab / Shift+Tab</td><td>Next / previous form field (Space or Enter fills it)</td></tr>
<tr><td>Arrow keys (something selected)</td><td>Move it 1 pt; with Shift 10 pt; with Ctrl 0.1 pt</td></tr>
<tr><td>Ctrl+Shift+Plus / Minus</td><td>Rotate page right / left</td></tr>
<tr><td>Ctrl+Shift+Up / Down</td><td>Move page up / down</td></tr>
<tr><td>Ctrl+Plus (or Ctrl+=) / Ctrl+Minus</td><td>Zoom in / Zoom out</td></tr>
<tr><td>Ctrl+2 / Ctrl+0 / Ctrl+3 / Ctrl+1</td><td>Fit to width / fit to page / fit to content / actual size</td></tr>
<tr><td>Ctrl+F, Enter / F3, Shift+Enter / Shift+F3</td><td>Find, next match, previous match</td></tr>
<tr><td>Ctrl+H</td><td>Replace text</td></tr>
<tr><td>Ctrl+Shift+N</td><td>Move tab to new window</td></tr>
<tr><td>Ctrl+Tab / Ctrl+Shift+Tab</td><td>Next tab / previous tab</td></tr>
<tr><td>Alt+Down / Alt+Up</td><td>Next / previous comment</td></tr>
<tr><td>Alt+Left / Alt+Right</td><td>Back / Forward (where you were before a jump)</td></tr>
<tr><td>F1</td><td>This manual</td></tr>
<tr><td>Ctrl+Shift+P</td><td>Command palette</td></tr>
<tr><td>Ctrl+F1</td><td>Collapse ribbon / expand it again</td></tr>
<tr><td>Ctrl+Shift+M</td><td>Show menu bar on / off (ribbon layout)</td></tr>
<tr><td>F2</td><td>Mouse: CAD on / off (off goes back to Standard or Hand, whichever you had)</td></tr>
<tr><td>Letters, Enter (CAD mode)</td><td>Type a command on the command line (M Move, CO Copy, RO Rotate...); Enter runs it, and on an empty line repeats the last one. One-letter tool shortcuts don't apply in CAD mode (Shift+letter ones do), unless Preferences &gt; Mouse turns typing to the command line off.</td></tr>
<tr><td>F12</td><td>Night mode (white lines on black) on / off</td></tr>
<tr><td>Ctrl+R</td><td>Rulers on / off</td></tr>
<tr><td>F11 (or Ctrl+Shift+L) / F5</td><td>Full screen (Escape leaves it) / Presentation</td></tr>
<tr><td>B / W / L (presentation)</td><td>Black screen / white screen / laser pointer</td></tr>
<tr><td>Ctrl+wheel / Ctrl+Plus / Ctrl+Minus / Ctrl+0 (presentation)</td><td>Zoom where the pointer is / zoom in / zoom out / fit the page</td></tr>
<tr><td>Alt+Left / Alt+Right (presentation)</td><td>Back to the page a link left / forward again</td></tr>
<tr><td>Ctrl+5 / Ctrl+6 / Ctrl+7 / Ctrl+8</td><td>Single page / Continuous / Two pages / Two pages continuous</td></tr>
<tr><td>Ctrl+4</td><td>Reading view (the page's text reflowed)</td></tr>
<tr><td>Ctrl+Shift+V / Ctrl+Shift+B</td><td>Read this page / the whole document aloud</td></tr>
<tr><td>Ctrl+Shift+C / Ctrl+Shift+E</td><td>Pause or resume / stop reading aloud</td></tr>
<tr><td>Ctrl+Shift+A</td><td>Auto scroll (Up / Down: slower / faster)</td></tr>
<tr><td>Hold wheel + drag</td><td>Pan (any tool)</td></tr>
<tr><td>Alt (while drawing or dragging)</td><td>Don't snap</td></tr>
<tr><td>Shift or Ctrl (clicking a CAD command's point)</td><td>Straight across or up and down from the point before</td></tr>
<tr><td>F4 / F6 / F7 / F8 / F9 / F10</td><td>Page thumbnails / Properties panel / Markups list / Tool chest / Bookmarks / Split view</td></tr>
</table>
<p>On Windows and Linux, Redo is also Ctrl+Y, and Alt+F4 is <b>File &gt; Exit</b>.</p>
<h3 id="shortcuts-change">Changing shortcuts</h3>
<p class="where">View &gt; Keyboard shortcuts...; View tab &gt; Help &gt; Shortcuts</p>
<ol>
<li>Open <b>View &gt; Keyboard shortcuts...</b>. Type in <b>Filter</b> to find a command.</li>
<li>Click the command's shortcut and press the new key combination. Backspace clears it.</li>
<li>Click <b>OK</b>. Changes apply in every window.</li>
</ol>
<ul>
<li>A key can be used by only one command: if two commands share one, nothing is changed until
you fix it.</li>
<li>A key you gave a command yourself stays yours: a new default that a later version gives
another command doesn't take it. That command then shows no shortcut; Reset all to defaults
gives it back.</li>
<li><b>Reset all to defaults</b> puts the built-in shortcuts back straight away.</li>
</ul>
<p class="tip">Ctrl+Shift+Plus and Ctrl+Shift+Minus always rotate the page, whatever is set
here.</p>
"""


# the languages with a manual of their own (kanzonas/manual_<lang>.py)
TRANSLATED = ("es", "it", "zh_CN", "de", "fr")


def manual_language():
    """The language of the manual manual_html() gives: the interface's, where it has its own
    manual; else English."""
    lang = language()
    return lang if lang in TRANSLATED else "en"


def manual_html():
    """The manual in the interface's language (Spanish, Italian, Simplified Chinese, German or
    French), else English; on a Mac, its keyboard shortcuts table with the Mac's keys."""
    lang = manual_language()
    html = translated_manual(lang) if lang != "en" else MANUAL
    if sys.platform == "darwin":
        html = for_mac(html, lang)
    return html


def translated_manual(lang):
    """A translated manual's text. Each imported by its own name: PyInstaller bundles only the
    modules it sees imported, so a name made at run time (1.23's importlib) left every
    translated manual out of the built app, and F1 showed nothing (R. Frisch, 18 Dec 2026).
    The self-test check "every language's manual in the build" reads them all there."""
    if lang == "es":
        from . import manual_es as m
    elif lang == "it":
        from . import manual_it as m
    elif lang == "zh_CN":
        from . import manual_zh_CN as m
    elif lang == "de":
        from . import manual_de as m
    elif lang == "fr":
        from . import manual_fr as m
    else:
        raise ValueError("no manual in " + lang)
    return m.MANUAL


# the Option key's name and the Quit row of the Mac's shortcut table, in each manual's language
MAC_WORDS = {
    "en": ("Option", "Quit (KanzonasPDF menu)"),
    "es": ("Opci\u00f3n", "Salir (men\u00fa KanzonasPDF)"),
    "it": ("Opzione", "Esci (menu KanzonasPDF)"),
    "zh_CN": ("Option", "\u9000\u51fa\uff08KanzonasPDF \u83dc\u5355\uff09"),
    "de": ("Wahltaste", "Beenden (Men\u00fc KanzonasPDF)"),
    "fr": ("Option", "Quitter (menu KanzonasPDF)"),
}

# the German and French manuals write Ctrl and Shift as their keyboards (and Qt) do: read as
# Ctrl and Shift to make the Mac's table, then Shift written back in the manual's language
KEY_WORDS = {"de": (("Strg+", "Ctrl+"), ("Umschalt+", "Shift+")),
             "fr": (("Maj+", "Shift+"),)}


def for_mac(html, lang="en"):
    """The manual with its keyboard shortcuts table as a Mac's keyboard has them: Cmd where
    it says Ctrl, Option where it says Alt, Quit (Cmd+Q) added, Replace text on
    Cmd+Option+F (Cmd+H hides the program on a Mac), and no menu bar row (the Mac's menu bar
    is always there). lang: the manual's language ('en', 'es', 'it', 'zh_CN', 'de', 'fr')."""
    from .macos import mac_keys
    start = html.find('<h2 id="shortcuts">')
    end = html.find("</table>", start)
    if start < 0 or end < 0:
        return html
    option, quit_name = MAC_WORDS.get(lang, MAC_WORDS["en"])
    table = html[start:end]
    for local, english in KEY_WORDS.get(lang, ()):
        table = table.replace(local, english)
    table = table.replace("<td>Ctrl+H</td>", "<td>Ctrl+Alt+F</td>")
    table = re.sub(r"<tr><td>Ctrl\+Shift\+M</td>.*?</tr>\n", "", table)
    table = table.replace("<td>Alt (", "<td>%s (" % option)
    table = mac_keys(table, symbols=False, option=option)
    quit_row = "<tr><td>Cmd+Q</td><td>%s</td></tr>\n" % quit_name
    head = table.find("</tr>\n") + len("</tr>\n")
    table = table[:head] + quit_row + table[head:]
    for local, english in KEY_WORDS.get(lang, ()):
        if english == "Shift+":
            table = table.replace(english, local)
    return html[:start] + table + html[end:]


def sections():
    """[(anchor id, title)] of the manual's chapters, in order."""
    return re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', manual_html())


# ---- keeping the manual complete -------------------------------------------------
# Menu commands that need no explanation, or are covered under another name (their English
# names, also when the interface is in another language).
NOT_DOCUMENTED = {"exit", "about", "user manual", "close tab"}


def _norm(text):
    # (a Chinese menu shows its access key after the name, "页面大小(&Z)...": not in the manual)
    text = re.sub(r"\(&[^&)]\)", "", text.split("\t")[0])
    text = text.replace("&&", "\0").replace("&", "").replace("\0", "&")
    return " ".join(text.replace("...", "").replace("…", "").split()).strip().lower()


def _plain_manual():
    from PySide6.QtGui import QTextDocument
    d = QTextDocument()
    d.setHtml(manual_html())
    return " ".join(d.toPlainText().split()).lower()


def missing_from_manual(window):
    """Names of menu commands (every menu, every tool) that the manual never mentions.
    Used by the self-test so a new feature can't ship without being documented. The names
    are checked in the interface's language against the manual in that language;
    NOT_DOCUMENTED and the recent-files list are recognized by their English names."""
    from .main_window import action_english
    text = _plain_manual()
    missing = []

    def english(a):
        return _norm(action_english(a).split("\t")[0])

    def walk(menu):
        for a in menu.actions():
            if a.menu():
                # (lists, not commands: the recent files; the people who sign, whose
                # commands Add a person and People and their signatures the manual describes)
                if english(a) not in ("open recent", "signing as"):
                    walk(a.menu())
                continue
            if a.isSeparator() or not a.isEnabled() and not a.text():
                continue
            name = _norm(a.text())
            if not name or english(a) in NOT_DOCUMENTED or not a.isVisible():
                continue
            if a.isEnabled() is False and a.toolTip() == a.text():
                continue
            if name not in text and name not in missing:
                missing.append(name)
    for top in window.menuBar().actions():
        if top.menu():
            walk(top.menu())
    return missing
