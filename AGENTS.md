# KanzonasPDF: rules for every change (all AI agents and people)

This file is read by every coding agent working on this repo (Claude, ChatGPT/Codex, Grok...)
and by people. `CLAUDE.md` just points here. Read all of it before editing.

A free PDF reader/editor in Python (PySide6 + PyMuPDF) for Windows and Linux, built by
`.github/workflows/build-windows.yml` into a Windows .exe (job `build`) and a Linux AppImage
and .deb package (job `linux`, packaging/linux/), each running its own `--selftest`; job
`publish` releases both, and only when both are green.

## Branches and merging (several agents work here at once)
- Start every task from the latest `main`, on a new branch of your own named
  `<agent>/<task>` (for example `chatgpt/fix-print-dialog`, `grok/stamp-sizes`).
  One branch per task.
- Never push to `main`, and never to another agent's branch (`initial-editor` belongs to
  Claude). A push to `main` publishes a release.
- Merge only through a pull request to `main`, and only once the Windows build on your branch
  is green. Never skip, disable or weaken a test to get green.
- **Take the version number at merge time, not at the start.** Just before merging, merge
  the latest `main` into your branch, then set `__version__` to the next number after the one
  on `main` and add your CHANGELOG row above the newest one. Two branches with the same
  version conflict, and the second won't be released.
- **Version numbers (from 0.90 on; 1.0 since 22 Oct 2026):** bump the middle number (1.1, then
  1.1.1 for its fixes) for a significant new capability: a new kind of work, a new panel or
  mode, something that needs its own manual section or would headline a release (e.g. CAD mode
  in 1.5, dimensions, opening DXF). Everything else bumps the last number (1.0 -> 1.0.1 ...
  1.0.10): fixes, speed work however large, and small additions or usability improvements to
  existing features, even when they add a tool (e.g. 1.6.3: click-click drawing, grips, Arc,
  Mask, Trim on clouds). Plain numbers only (1.0, not 1.00). A 1.x release is a normal
  release on GitHub (only 0.x ones were marked pre-release).
- Every push to any branch runs the full Windows, Linux and macOS builds (in parallel; the
  Mac's is the longest). Push when a piece of work is done, not after every small edit.
- On main, the build skips the regression tests for files they already passed on: a pull
  request squash-merged after main was merged into it gives main exactly the files of its
  last commit (the workflow's `tested` job, tools/tested_on_pr.py). So merge the latest main
  into your branch and let its build go green before merging; if main moved on since, main's
  build runs every test again.
- **Outside contributors' pull requests** (the owner, 12 Nov 2026):
  - They don't set `__version__`, CHANGELOG.md or RELEASE_NOTES.md (CONTRIBUTING.md says so):
    the maintainer adds them at merge time, with the next free number and a credit by GitHub
    handle only (never a full name).
  - Their builds run on a copy: push the pull request's exact head commit to a branch of
    ours (`claude/review-<handle>-pr<N>`); its checks then count for the pull request. Fork
    pull requests don't run the workflow (the owner's choice, for security), and their code
    is never run in an agent's own environment before it's merged: the build machines test it.
  - Our own work doesn't wait on theirs: each merges when it's green, at the next free
    number. A trivial conflict in theirs is resolved on a copy of their branch (their
    commits untouched, a merge on top); one in the same logic goes back to them.

## Logos
Every Kanzonas logo comes from the Kanzonas-Site repository's `brand/` folder
(https://github.com/keithlyding/Kanzonas-Site), the single source of truth for logos (the owner's
decision): its `make_logos.py`, artwork, fonts and `SPEC.md`. Never make or edit a logo here.
To change one, change it there, then here run `python tools/update_logo.py <that site commit>`
on a branch (it copies `brand/out/kanzonas-logo-source.png` into `assets/` and
`kanzonas/branding_data.py`, and records the commit and SHA-256 in `assets/LOGO_SOURCE.txt`;
tests/test_logo_source.py fails if the logo here doesn't match that record), as a user-facing
change. (The app icon is still drawn by `tools_make_assets.py` here.)

## Help template
The help window (`kanzonas/help_window.py`: how the user manual is shown, its colors, sizes and
spacing) comes from the Kanzonas-Site repository's `help/` folder, the single source of truth
for every Kanzonas app's help (the owner's decision, 10 Dec 2026): `help/help_window.py`, with
the rules for writing a manual in `help/SPEC.md`. Never edit `kanzonas/help_window.py` here:
change it there first, then here run `python tools/update_help.py <that site commit>` on a
branch (it copies the file in unchanged and records the commit and SHA-256 in
`kanzonas/HELP_SOURCE.txt`; tests/test_help_source.py fails if the copy doesn't match that
record; `.gitattributes` keeps git from giving it Windows line endings), as a user-facing
change. What it shows is this app's own (`kanzonas/help.py`, the
manual, the All commands chapter), written by help/SPEC.md.
When the help window changes in Kanzonas-Site, nothing is done here right away (the owner, 10
Dec 2026): the newest one is copied in the next time this app's help changes, or when the
owner asks.

## Update schedule
When the app checks for updates by itself (the first start of the day, and 8 AM if it's open;
never otherwise, no retries, and a check that can't reach GitHub always says so with Try again)
is the Kanzonas apps' shared standard, kept in the Kanzonas-Site repository's `updates/` folder
(`updates/SPEC.md`; the owner's decision, 10 Dec 2026). Its code, `kanzonas/update_schedule.py`,
is copied in unchanged: never edit it here. Change it there first, then here run
`python tools/update_schedule_source.py <that site commit>` on a branch (it records the commit
and SHA-256 in `kanzonas/UPDATES_SOURCE.txt`; tests/test_update_source.py fails if the copy
doesn't match that record; `.gitattributes` keeps git from giving it Windows line endings), as
a user-facing change checked with the Kanzonas-Site session. Asking GitHub, the update box and
Update now stay this app's own (`kanzonas/updates.py`). When the standard changes there,
nothing is done here right away: it's built in with the next release that fixes or upgrades
something anyway.

## Plans and decisions
The order of work and the owner's decisions are in docs/ROADMAP.md: read it before starting a
feature, and update it when a decision changes or a piece of work lands.

## Scope: what the app is for (the owner, 10 Dec 2026)
KanzonasPDF is a fast, light PDF reader and editor: reading, marking up, editing and producing
PDFs, with tools for engineering drawings (CAD mode, measuring, takeoff). It is not a
presentation program, a word processor or a drawing program, and it must not grow clunky or
heavy to download. Every new feature request goes through three questions before it is
planned, the owner's own requests included:
1. Is it about reading, marking up, editing or producing PDFs, or working with engineering
   drawings?
2. Would a typical user notice it's missing?
3. Can it fit without a new ribbon button or tab and without a new library?

Two "no" answers: it goes to docs/REQUESTS.md (kept, in case more people ask for it), not to
docs/ROADMAP.md. Say so plainly and push back, also when the owner asks for it (the owner: "I
can override if I still want something but I want you to push back if I do"). The download
size comes from the libraries bundled, not from the app's own code: never add a heavy library
for a niche feature. Taking out a feature people already use is the owner's decision only.

## Every user-facing change must update, in the same commit:
1. **The user manual** `kanzonas/manual.py` (Help > User manual, F1). Describe new or changed
   tools, menu commands, shortcuts and behavior, and correct anything the change made untrue
   (including the keyboard shortcut table). Name menu commands exactly as the menu shows them.
   The self-test check "user manual covers every command" fails the Windows build if a menu
   command is missing from the manual, but it cannot catch wording that has become wrong.
   **Every change to the help is checked with the Kanzonas-Site session before it merges**
   (the owner, 10 Dec 2026): the manual's text, the help window, the All commands chapter and
   the CAD command line's list of commands. Send it what changes (with a picture when it
   shows); it checks it against help/SPEC.md and answers, and takes to the owner anything
   that would change the help window itself (AGENTS.md, Help template).
2. **The version**: bump `__version__` in `kanzonas/__init__.py` (see "Take the version
   number at merge time" above).
3. **CHANGELOG.md**: add a row for the new version (and fill in the previous row's commit).
4. **RELEASE_NOTES.md**: a few plain-language lines under `## <version>` (New / Fixed) and their
   Spanish translation under `## <version> (es)`. They go into the GitHub release and the app's
   update box shows them to people updating; the build fails without them.

## Before pushing
Every push runs the whole unit suite and the self-test on Windows, Linux and macOS, so before
pushing run only what the change touches, and let the builds run the rest (the owner, 1 Dec
2026: "conserve usage"). A pull request merges only when those builds are green: check once
they're done, then merge (GitHub's auto-merge doesn't wait for them here, main requires no
checks: it merged 1.17.10 before its builds ended).
- The test files for what changed:
  `QT_QPA_PLATFORM=offscreen python -m unittest discover -s tests -p "test_<area>*.py" -t .`
  (`-t .` loads `tests/__init__.py`, which tears Qt down in order at exit; without it the
  process can crash after reporting OK). The whole suite, `-p "test_*.py"`, when the change
  reaches across the app.
- `QT_QPA_PLATFORM=offscreen python -m kanzonas --selftest selftest.log` (it must exit 0) for
  changes to start-up, menus, the manual or anything with a speed budget.
- For CAD-related changes: `python tests/cad_samples.py DIR` then `python tests/cad_battery.py DIR`.
- For changes to editing, undo/redo or anything `DocumentView.modify` runs (and after a
  PyMuPDF update): `python tests/battery_random.py DIR --ops 2000 --seed S` with one seed (a
  few after a PyMuPDF update; the nightly runs five more on main).
  Thousands of random edits through the app's own steps, with undo, redo and saves mixed in,
  checking after every step that an undo gives back exactly the document from before and a
  redo the one after, that the view draws what the document holds, and that Save and open
  give the same document; it exits 1 and names the seed and step of each failure (rerun with
  that seed to see it again). A short run of it is in the unit suite
  (tests/test_battery_random.py). Never weaken one of its checks to get green: fix the cause.
  It also runs every night on main (`.github/workflows/nightly-battery.yml`, midnight EST,
  new seeds each night on Linux, Windows and macOS); a failure there goes into one open issue
  labeled `battery`: fix it like any known bug.
- New dependencies: add the minimum to `requirements.txt` and the exact version and license
  to `constraints.txt`; heavy ones must be imported lazily (see Performance).
- **No slop** (the owner, 13 Nov 2026): `python tools/slop_check.py`. Its hard rules fail the
  build (tests/test_slop.py): no TODO/FIXME/XXX, placeholder text, "here's the updated code" or
  Markdown fences left in the program, its texts or the installer; no AI model's name in them;
  no print() in the program; nothing named in this file, CONTRIBUTING.md, README.md or
  docs/ROADMAP.md that isn't there (a file, module, function, class or setting made up, or
  renamed without updating the guide). Read its soft report before a release and fix what's
  real: AI-sounding words (seamless, robust, leverage, delve...) or emoji in what users read,
  errors swallowed with no comment saying why, comments narrating a change ("# Updated
  to..."), code left in comments, duplicate functions, unused imports. Write plainly, say what
  a thing does, and never mention a function or file without checking it exists.

## Security updates
- `.github/workflows/security-check.yml` runs every Monday (and by hand): pip-audit on
  `constraints.txt`, and `tools/check_dependencies.py` for newer PyMuPDF and PySide6 releases
  (they read untrusted PDFs and pictures; MuPDF fixes often have no PyPI advisory). It reports
  in one open issue labeled `security`. Act on it promptly: bump the pin in `constraints.txt` on
  a branch, read the release notes, and release when the Windows build is green.

## Conventions
- Windows and Linux: anything platform-specific goes behind `sys.platform` and keeps the other
  platform's behavior identical (Linux desktop integration: `linux_desktop.py`; AppImage
  and .deb updates: `updates.py`). The AppImage builds on Ubuntu 22.04 (glibc 2.35); the build fails if
  a bundled file needs a newer glibc/libstdc++. appimagetool is pinned by SHA-256 in the
  workflow, and the AppImage runtime is cut from it (pinned too): update both together. The
  .deb (`packaging/linux/make_deb.py`) holds the same files as the AppImage, in
  /usr/lib/kanzonaspdf; the build installs, starts and removes it, and installs it on Debian 12,
  Debian 13 and Ubuntu 24.04 (`packaging/linux/check_installed.sh`).
- Windows File Explorer's thumbnails for PDFs are `shell_ext/`
  (KanzonasPDFShell.dll, C++, built by `shell_ext/build.ps1` in the Windows job and tested there
  by `shell_ext/kzshell_test.cpp`). It draws with PyMuPDF's own MuPDF (the wheel's
  `mupdf-devel` headers and import library; it loads `_internal\pymupdf\mupdfcpp64.dll` at first
  use), so a PyMuPDF update updates it: never build or ship a second MuPDF for it. It uses
  MuPDF's C++ `ll_` functions (they throw) and catches with `catch (...)` only (it has the
  static C++ runtime; MuPDF's DLL the shared one). The installer registers its thumbnail
  handler with the PDF entry; keep Windows running it outside Explorer (never
  DisableProcessIsolation): Explorer reads every PDF in a folder it shows. Its Preview pane
  handler is built and tested but not registered (the owner, 16 Nov 2026): Outlook lists only
  previewers registered for the whole computer, so with a just-me install it said "no previewer
  installed" for PDFs; Windows' own PDF previewer shows previews, and the installer removes
  what 1.14.1 to 1.15.6 registered (`RemoveOldPreviewHandler` in `installer/KanzonasPDF.iss`). Its class IDs are in `shell_ext/kzshell.h`, the
  installer and the workflow (tests/test_shell_ext.py checks they match).
- American spelling in all user-visible text.
- Annotations: keep a Page object alive while using an Annot from it ("not bound to page").
- PyMuPDF is not thread-safe: no worker threads touching a document; split long work into
  short slices on the Qt event loop (see Find in `document_view.py`).
- Python's garbage collector runs only on the main thread (`kanzonas/gc_main.py`: the automatic
  collector is off and a timer collects). Never call `gc.collect()` or `gc.enable()` in a worker
  thread: a collection there deletes closed windows off their own thread (a crash). To pause the
  collector, put it back as it was (`if enabled: gc.enable()`), as `page_objects._gc_paused` does.
## Performance (keep it fast and light, like PDF-XChange)
- Start-up must not import heavy libraries (OCR/onnxruntime, pdf2docx, ezdxf, openpyxl,
  python-pptx, python-docx, pyHanko, aiohttp, OpenCV, qtawesome, pyspellchecker): import them inside the function
  that needs them. Toolbar icons are drawn straight from the MDI font file (theme.py), not
  through qtawesome. The self-test check "performance budget" fails the build if one is loaded.
- Budget (checked in the Windows build): start-up < 5 s, open + draw a 60,000-line sheet
  < 5 s, zoom to 400% < 5 s, peak memory < 800 MB. Typical today: ~0.3 s / 0.9 s / 0.6 s / 170 MB.
- Editing budget (checked in the Windows build, self-test "editing speed budget"): on a 20,000-line
  page, 1,000 markups added < 2 s, moved < 2 s, deleted < 1.5 s; a sheet's 400 labels moved
  with its lines < 4 s; the live CAD highlight's longest step < 0.25 s; a repaint not reading
  the selection again. Typical today: 0.4 / 0.5 / 0.3 / 1.0 s, 0.03 s.
- Everyday budget (self-test "everyday speed budget"): a text-selection drag < 10 ms per move,
  hover over 2,000 markups < 10 ms, 2,000 markups picked up in CAD mode following the pointer
  < 50 ms per move (drawn again each move), Edit objects hover < 5 ms, night mode on 8 megapixels
  < 0.5 s, a 15,000-piece command preview < 80 ms, Tab on a form < 20 ms, inserting 100 pages
  into a shown 300-page document < 2.5 s, deleting 10 pages < 2.5 s. Per-move work goes
  through cached per-page indexes (`hit_index.py`, `_hit_cache`), never a Python loop over
  every character, markup or object; many pieces are drawn as one QPainterPath.
- A markup that is only moved is moved where it is (`annotations.shift_in_place`: its box and
  positions shifted, its drawing reused), never deleted and written anew; keep it that way
  for any new markup kind (a key holding positions goes in `_POSITION_KEYS`, a position kept in
  KZProps in its geom list). tests/test_move_in_place.py checks every kind pixel for pixel.
- Edit in bulk: one redaction, one write, one walk of the page's markups for many items, not
  one per item (PyMuPDF's per-call steps read the whole page or all its markups each time).
- Heavy drawing budget (self-test "heavy drawing speed budget"), on a 60,000-shape sheet:
  reading it for CAD < 2.5 s, its outlines < 2 s, a markup added and the page drawn again
  < 0.3 s, that undone < 0.3 s, a wheel zoom shown < 0.15 s. "performance budget" times the
  400% zoom until the page is sharp.
- `kanzonas/pdf_speed.py` replaces two PyMuPDF steps that slow down steeply with many markups
  (naming a new markup; deleting many), and skips PyMuPDF's hidden-text search in scrub
  (Apply redactions, Sanitize) only on pages with no character and no ActualText. The
  self-test check "PyMuPDF speed fixes" fails if a PyMuPDF update renames what they replace
  or the shortcut stops applying: then read the new PyMuPDF code and update them. Redaction
  is a security feature: never skip work there unless it provably can't change the output.
- Undo goes through MuPDF's journal (`kanzonas/undo_journal.py`), not a copy per edit. Every
  change to a document goes through `DocumentView.modify` (a change made outside one folds
  into the latest edit). MuPDF drops every step to redo at the first change of any kind, so
  nothing may change the document between an undo and a redo except a new edit: a step
  that changes and restores (PyMuPDF turning a rotated page upright to read it) runs inside
  `undo_journal.detached`, and Save works on a copy while there are steps to redo (pages
  copied out of the document leave it exactly as it was: undo_journal's insert_pdf). It patches PyMuPDF and finds MuPDF's resource tables with ctypes; the self-test
  check "undo through MuPDF's journal" fails if that stops working (the app would silently
  fall back to a copy per edit). After a PyMuPDF update, run tests/test_undo_journal.py,
  tests/test_battery_17_undo.py and tests/battery_random.py.
- Text is read through `Page.get_textpage`, which `text_guard.py` wraps: MuPDF 1.28 crashes
  on nested ActualText, and such pages are read with TEXT_IGNORE_ACTUALTEXT. Read text through
  PyMuPDF's page methods (or ask `text_guard.flags_for`), never with MuPDF's stext calls
  directly; the self-test check "text reading guard" fails if the guard is off. (Printing a
  TextPage made by `Page.get_textpage` with MuPDF's own outputs is fine: Auto bookmarks'
  heading scan does, `bookmarks_auto._mupdf_lines`, because PyMuPDF's per-character text
  output, get_text("dict"), "words", even plain "text", is 8-13 times slower on macOS than on
  Linux, MuPDF's own outputs as fast on both.)
- Page content is rendered without markups and kept by a content key (`render_layers.py`,
  `DocumentView._content_key`): any content change must go through `modify` with its pages
  (or `_clear_caches()`), or the old content render stays on screen.
- Never redo expensive work on every mouse move or paint: cache per page and clear the cache
  in `DocumentView._clear_caches()` (see display lists, tiles, snap indexes).
- Big pages render in tiles from a cached display list; keep it that way.
