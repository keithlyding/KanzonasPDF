"""File > Preferences (Ctrl+K): the remembered options in one place.

Every checkbox is tied to the menu command that already does the job, so changing an option
here or in its menu does the same thing and both always agree."""

import sys

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QWidget,
                               QCheckBox, QComboBox, QFormLayout, QLabel, QPushButton,
                               QDialogButtonBox, QLineEdit, QListWidget, QListWidgetItem,
                               QSpinBox, QDoubleSpinBox, QMessageBox, QButtonGroup,
                               QRadioButton, QGroupBox, QScrollArea, QFrame, QSlider)

from . import paths
from .i18n import tr


def _plain(text):
    return text.replace("&&", "\0").replace("&", "").replace("\0", "&")


class _Sections(QWidget):
    """Categories listed on the left, the chosen one shown on the right (fits many sections
    without the scroll arrows a row of tabs would need)."""

    def __init__(self):
        super().__init__()
        from PySide6.QtWidgets import QStackedWidget
        row = QHBoxLayout(self)
        row.setContentsMargins(0, 0, 0, 0)
        self.list = QListWidget()
        self.list.setMaximumWidth(190)
        self.stack = QStackedWidget()
        row.addWidget(self.list)
        row.addWidget(self.stack, 1)
        self.list.currentRowChanged.connect(self.stack.setCurrentIndex)

    def addTab(self, widget, title):
        self.stack.addWidget(widget)
        self.list.addItem(title)
        # wide enough for the longest name (longer in some languages), not squeezed by the page
        need = min(240, self.list.sizeHintForColumn(0) + 2 * self.list.frameWidth() + 8)
        self.list.setMinimumWidth(need)
        self.list.setMaximumWidth(max(190, need))
        if self.list.count() == 1:
            self.list.setCurrentRow(0)

    def count(self):
        return self.list.count()

    def tabText(self, i):
        return self.list.item(i).text()

    def setCurrentIndex(self, i):
        self.list.setCurrentRow(i)


class PreferencesDialog(QDialog):
    def __init__(self, win):
        super().__init__(win)
        self.win = win
        self.setWindowTitle(tr("Preferences"))
        self.resize(760, 560)
        self._boxes = []            # (QCheckBox, QAction)
        lay = QVBoxLayout(self)
        tabs = _Sections()
        self.sections = tabs
        lay.addWidget(tabs)

        # General
        page, form = self._tab(tabs, tr("General"))
        self.theme = QComboBox()
        unix = sys.platform != "win32"        # (Linux and macOS say the same)
        for key, label in (("system", tr("Match system") if unix else tr("Match Windows")),
                           ("light", tr("Light")), ("dark", tr("Dark"))):
            self.theme.addItem(label, key)
        current = next((k for k, a in win.theme_actions.items() if a.isChecked()), "system")
        self.theme.setCurrentIndex(max(0, self.theme.findData(current)))
        form.addRow(tr("Theme:"), self.theme)
        from . import i18n
        self.language = QComboBox()
        self.language.addItem(tr("Automatic (the language of the system)") if unix else
                              tr("Automatic (the language of Windows)"), "auto")
        for code, name in i18n.LANGUAGES.items():
            self.language.addItem(name, code)
        self.language.setCurrentIndex(max(0, self.language.findData(
            paths.stored_str(win.settings, "language", "auto"))))
        form.addRow(tr("Language:"), self.language)
        for a in (win.a_ribbon, win.a_group_names, win.a_menu_bar, win.a_labels,
                  win.a_auto_updates):
            if a is win.a_menu_bar and sys.platform == "darwin":
                continue                # (the Mac's menu bar is always at the top of the screen)
            self._box(form, a)
        if paths.is_portable():
            note = QLabel(tr("Settings are saved in the data folder next to KanzonasPDF.exe "
                             "(portable)."))
        elif unix:
            import os
            home = os.path.expanduser("~").rstrip("/")

            def short(path):        # (~/.config/... as people write it)
                return "~" + path[len(home):] if path.startswith(home + "/") else path
            note = QLabel(tr("Settings are saved in {file}; your signatures, stamps and other "
                             "files in {folder}.").format(file=short(win.settings.fileName()),
                                                          folder=short(paths.data_dir())))
            note.setTextInteractionFlags(Qt.TextSelectableByMouse)
        else:
            note = QLabel(tr("Settings are saved in your Windows user profile."))
        note.setWordWrap(True)
        form.addRow(note)
        self.desktop = None
        from . import linux_desktop
        self._deb = linux_desktop.installed_package()
        if self._deb:
            # installed from the .deb: in everyone's menu already; only the default PDF app
            self.desktop = QCheckBox(tr("Open PDFs with KanzonasPDF"))
            self.desktop.setChecked(linux_desktop.is_default_pdf_app())
            form.addRow(self.desktop)
            lab = QLabel(tr("KanzonasPDF was installed from its .deb package, so it is in the "
                            "applications menu. Tick this to make it the app that opens PDF "
                            "files for you; untick it to give them back to the app your "
                            "desktop picks."))
            lab.setWordWrap(True)
            lab.setIndent(22)
            form.addRow(lab)
        elif linux_desktop.available():
            # Linux: the menu entry and default PDF app (Windows: the setup does it)
            self.desktop = QCheckBox(tr("Add KanzonasPDF to the applications menu and open "
                                        "PDFs with it"))
            self.desktop.setChecked(linux_desktop.is_added())
            form.addRow(self.desktop)
            lab = QLabel(tr("For your user only: a menu entry and icon in ~/.local/share and "
                            "KanzonasPDF as the default app for PDF files. Untick it to take "
                            "them away again."))
            lab.setWordWrap(True)
            lab.setIndent(22)
            form.addRow(lab)

        # You: name on markups, signature and initials
        from . import annotations
        page, form = self._tab(tabs, tr("You"))
        self.you_index = tabs.list.count() - 1
        self.author = QLineEdit(annotations.author())
        self.author.setToolTip(tr("Recorded on new markups and shown on stamps (Edit > Author "
                                  "name for markups)"))
        form.addRow(tr("Author name for markups:"), self.author)
        # the people who sign here: the rows below are the chosen one's (Protect > Signing as)
        self.signer = QComboBox()
        self.signer.setToolTip(tr("Who signs: each person has their own signature, initials "
                                  "and PIN (Protect > Signing as)"))
        self.signer.activated.connect(self._pick_signer)
        row = QHBoxLayout()
        row.addWidget(self.signer, 1)
        for label, slot in ((tr("Add..."), self._add_signer), (tr("Rename..."), self._rename_signer),
                            (tr("Remove..."), self._remove_signer)):
            b = QPushButton(label)
            b.clicked.connect(slot)
            row.addWidget(b)
            if slot == self._remove_signer:
                self.remove_signer_btn = b
        form.addRow(tr("Signing as:"), row)
        self._sig_rows = {}
        for kind, action in (("signature", win.a_setup_sig), ("initials", win.a_setup_init)):
            row = QHBoxLayout()
            status = QLabel()
            btn = QPushButton(_plain(action.text()))
            btn.clicked.connect(lambda _=False, k=kind: self._setup_sig(k))
            row.addWidget(status, 1)
            row.addWidget(btn)
            form.addRow(tr("Your signature:") if kind == "signature" else tr("Your initials:"), row)
            self._sig_rows[kind] = status
        self._sig_status()
        from .document_view import DocumentView
        self.sig_size = {}
        for kind, label in (("signature", tr("Signature width:")),
                            ("initials", tr("Initials width:"))):
            sb = QDoubleSpinBox()
            sb.setRange(0.2, 8.0)
            sb.setSingleStep(0.25)
            sb.setDecimals(2)
            sb.setSuffix(" in")
            sb.setValue(DocumentView.SIG_WIDTH[kind] / 72.0)
            sb.setToolTip(tr("How wide it's placed when you click. You can also drag a box when "
                             "placing it to make it exactly that wide."))
            form.addRow(label, sb)
            self.sig_size[kind] = sb
        from . import signatures as sigmod
        from datetime import date as _date
        self.datefmt = QComboBox()
        for fmt in sigmod.DATE_FORMATS:
            self.datefmt.addItem(_date.today().strftime(fmt), fmt)
        self.datefmt.setCurrentIndex(max(0, self.datefmt.findData(sigmod.date_format())))
        self.datefmt.setToolTip(tr("How the Date tool (Ctrl+;) writes today's date"))
        form.addRow(tr("Date format:"), self.datefmt)
        pin = QPushButton(tr("Change PIN..."))
        pin.setToolTip(tr("Set, change or remove the PIN that protects your saved signature "
                          "and initials"))
        pin.clicked.connect(self._change_pin)
        form.addRow(tr("Signature PIN:"), pin)
        hint = QLabel(tr("Your signature and initials are kept on this computer only (in the "
                         "data folder in portable mode), protected by your PIN if you set one."))
        hint.setWordWrap(True)
        form.addRow(hint)

        # Markup styles: each tool's default colors and formats
        page = QWidget()
        tabs.addTab(page, tr("Markup styles"))
        row = QHBoxLayout(page)
        self.kinds = QListWidget()
        self.kinds.setMaximumWidth(170)
        for kind in annotations.DEFAULTS:
            if kind in ("redact", "image", "placeholder", "opencloud"):
                continue                # (opencloud: what CAD Trim leaves of a cloud, no tool)
            it = QListWidgetItem(annotations.LABELS.get(kind, kind))
            it.setData(Qt.UserRole, kind)
            self.kinds.addItem(it)
        row.addWidget(self.kinds)
        from .properties import PropertiesPanel
        self.styles = PropertiesPanel()
        row.addWidget(self.styles, 1)
        self._pending = {}
        self.kinds.currentItemChanged.connect(lambda *_: self._show_kind())
        self.styles.propsChanged.connect(self._style_changed)
        self.styles.resetRequested.connect(self._style_reset)
        self.kinds.setCurrentRow(0)

        # Opening documents
        from .document_view import DocumentView
        page, form = self._tab(tabs, tr("Start-up and opening"))
        self.restore = QCheckBox(tr("Reopen the documents that were open when I closed KanzonasPDF"))
        self.restore.setChecked(win.settings.value("restore_session", "false") == "true")
        form.addRow(self.restore)
        self.confirm_exit = QCheckBox(tr("Ask before closing KanzonasPDF with several documents open"))
        self.confirm_exit.setToolTip(tr("With unsaved changes in any of them, KanzonasPDF always asks."))
        self.confirm_exit.setChecked(win.settings.value("confirm_exit", "true") != "false")
        form.addRow(self.confirm_exit)
        self.open_view = QComboBox()
        for key, label in (("width", tr("Fit to width")),
                           ("page", tr("Fit to page (whole page in the window)")),
                           ("actual", tr("Actual size (100%)")),
                           ("last", tr("The zoom it had when I closed it"))):
            self.open_view.addItem(label, key)
        self.open_view.setCurrentIndex(max(0, self.open_view.findData(DocumentView.open_view)))
        form.addRow(tr("Zoom when opening:"), self.open_view)
        self.reopen = QCheckBox(tr("Reopen at the page I was on last time"))
        self.reopen.setChecked(DocumentView.reopen_page)
        form.addRow(self.reopen)

        # Saving: automatic backup copies
        page, form = self._tab(tabs, tr("Saving"))
        self.autosave = QSpinBox()
        self.autosave.setRange(0, 60)
        self.autosave.setSuffix(" min")
        self.autosave.setSpecialValueText(tr("Off"))
        self.autosave.setValue(win.autosave.minutes)
        form.addRow(tr("Back up unsaved changes every:"), self.autosave)
        note = QLabel(tr("A copy of each document with unsaved changes is kept in the backups "
                      "folder and deleted when you save or close the document. If KanzonasPDF "
                      "or Windows stops unexpectedly, you're offered the copies the next time "
                      "it starts. Password-protected documents aren't backed up (the copy "
                      "wouldn't have the password).") if not unix else
                   tr("A copy of each document with unsaved changes is kept in the backups "
                      "folder and deleted when you save or close the document. If KanzonasPDF "
                      "or the computer stops unexpectedly, you're offered the copies the next "
                      "time it starts. Password-protected documents aren't backed up (the copy "
                      "wouldn't have the password)."))
        note.setWordWrap(True)
        form.addRow(note)
        self.backup_dir = paths.stored_str(win.settings, "backup_dir")
        self.backup_label = QLabel()
        self.backup_label.setWordWrap(True)
        self.backup_label.setTextInteractionFlags(Qt.TextSelectableByMouse)
        self._show_backup_dir()
        form.addRow(tr("Backup folder:"), self.backup_label)
        row = QHBoxLayout()
        for text, slot in ((tr("Change..."), self._pick_backup_dir),
                           (tr("Use default"), self._default_backup_dir),
                           (tr("Open backup folder"), self._open_backups)):
            b = QPushButton(text)
            b.clicked.connect(slot)
            row.addWidget(b)
        form.addRow(row)
        note = QLabel(tr("Tip: choose a folder on this computer. A network or cloud-synced "
                      "folder works too, but your unsaved changes are then copied there. "
                      "Backups of open documents move to the new folder; recovered copies "
                      "from earlier stay in the old one."))
        note.setWordWrap(True)
        form.addRow(note)

        # Measuring
        from . import measure
        page, form = self._tab(tabs, tr("Measuring"))
        self.m_unit = QComboBox()
        for u, lab in measure.UNIT_LABELS.items():
            self.m_unit.addItem(lab, u)
        self.m_unit.setCurrentIndex(max(0, self.m_unit.findData(measure.DEFAULT_UNIT)))
        form.addRow(tr("Default units for a new scale:"), self.m_unit)
        self.m_frac = QComboBox()
        for f in measure.FRACTIONS:
            self.m_frac.addItem(f'1/{f}"', f)
        self.m_frac.setCurrentIndex(max(0, self.m_frac.findData(measure.FRACTION)))
        form.addRow(tr("Feet and inches round to:"), self.m_frac)
        self.m_dec = QComboBox()
        self.m_dec.addItem(tr("Automatic (2, whole millimeters)"), "auto")
        for d in range(0, 5):
            self.m_dec.addItem(str(d), str(d))
        self.m_dec.setCurrentIndex(max(0, self.m_dec.findData(
            "auto" if measure.DECIMALS is None else str(measure.DECIMALS))))
        form.addRow(tr("Decimal places:"), self.m_dec)
        note = QLabel(tr("Existing measurement labels update when you next move or edit them."))
        note.setWordWrap(True)
        form.addRow(note)

        # Mouse: the mode (Standard, Hand or CAD) and each mode's own options
        from . import mouse_modes
        page = QWidget()
        form = QFormLayout(page)
        scroll = QScrollArea()          # three modes' options: taller than the other pages
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.NoFrame)
        scroll.setWidget(page)
        tabs.addTab(scroll, tr("Mouse"))
        self.mouse_mode = {}
        current = mouse_modes.mode(win.settings)
        group = QButtonGroup(page)
        for m in mouse_modes.MODES:
            b = QRadioButton(mouse_modes.labels()[m])
            b.setChecked(m == current)
            group.addButton(b)
            form.addRow(b)
            lab = QLabel(mouse_modes.descriptions()[m])
            lab.setWordWrap(True)
            lab.setIndent(22)
            form.addRow(lab)
            self.mouse_mode[m] = b
        self.mouse_options = {}
        for m in mouse_modes.MODES:
            box = QGroupBox(tr("{mode} options").format(mode=mouse_modes.labels()[m]))
            inner = QFormLayout(box)
            for key, label, _default in mouse_modes.options(m):
                b = QCheckBox(label)
                b.setChecked(mouse_modes.option(win.settings, m, key))
                inner.addRow(b)
                self.mouse_options[(m, key)] = b
                if key == "page_wheel":     # a visible explanation under the box
                    note = QLabel(tr("Only when the whole page fits in the window, top to "
                                     "bottom and side to side (for example after View > Fit "
                                     "page). Zoomed in so that any edge of the page is outside "
                                     "the window, the wheel scrolls normally."))
                    note.setWordWrap(True)
                    note.setIndent(22)
                    inner.addRow(note)
            form.addRow(box)
        # Ctrl+middle-click on a link to a page of the document: where its place shows
        self.link_aside = QComboBox()
        self.link_aside.addItem(tr("Ask each time"), "")
        self.link_aside.addItem(tr("A new tab"), "tab")
        self.link_aside.addItem(tr("The split view"), "split")
        self.link_aside.setCurrentIndex(max(0, self.link_aside.findData(
            win.settings.value(win.LINK_ASIDE, "") or "")))
        self.link_aside.setToolTip(tr("Middle-clicking a link (with Ctrl held, as for a left "
                                      "click, except with the Hand) shows its place without "
                                      "leaving the one you're at"))
        form.addRow(tr("Middle-click on a link opens:"), self.link_aside)

        # Pages and display
        page, form = self._tab(tabs, tr("Pages and display"))
        self.lock = QCheckBox(tr("Lock the page order (Pages panel)"))
        self.lock.setToolTip(win.lock_btn.toolTip())
        self.lock.setChecked(win.lock_btn.isChecked())
        form.addRow(self.lock)
        for a in (win.a_cards, win.a_hl_fields, win.a_night, win.a_thin_lines, win.a_line_weights,
                  win.a_scale_bar):
            self._box(form, a)
        # File > New PDF: the page size, or ask each time
        from . import new_pdf
        name, landscape = new_pdf.remembered(win.settings)
        self.new_size = new_pdf.size_combo(with_ask=True,
                                           custom=new_pdf.custom_size(win.settings))
        ask = win.settings.value("new_pdf_ask", "true") != "false"
        self.new_size.setCurrentIndex(max(0, self.new_size.findData(new_pdf.ASK if ask
                                                                     else name)))
        self.new_size.setToolTip(tr("File > New PDF uses this size, or asks every time (the "
                                    "size you choose then is the one it suggests next time; a "
                                    "custom size is typed in there)"))
        self.new_orient = new_pdf.orientation_combo()
        self.new_orient.setCurrentIndex(1 if landscape else 0)
        # (a custom size is used as it was typed: no orientation)
        self.new_size.currentIndexChanged.connect(lambda _i: self.new_orient.setEnabled(
            self.new_size.currentData() != new_pdf.CUSTOM))
        self.new_orient.setEnabled(self.new_size.currentData() != new_pdf.CUSTOM)
        row = QHBoxLayout()
        row.addWidget(self.new_size, 1)
        row.addWidget(self.new_orient)
        form.addRow(tr("New PDF page size:"), row)
        # grid and snapping: all of it here, in one place (same settings as View > Grid
        # settings...)
        from . import snapping
        box = QGroupBox(tr("Grid and snapping"))
        gform = QFormLayout(box)
        self.grid_value = QDoubleSpinBox()
        self.grid_value.setDecimals(3)
        self.grid_value.setRange(0.001, 10000)
        self.grid_value.setValue(paths.stored_float(win.settings, "grid_value", 0.5, 0.001, 10000))
        self.grid_unit = QComboBox()
        for k, name in snapping.unit_names().items():
            self.grid_unit.addItem(name, k)
        self.grid_unit.setCurrentIndex(max(0, self.grid_unit.findData(
            paths.stored_str(win.settings, "grid_unit", "in"))))
        row = QHBoxLayout()
        row.addWidget(self.grid_value)
        row.addWidget(self.grid_unit)
        gform.addRow(tr("Grid spacing (on paper):"), row)
        self.grid_major = QSpinBox()
        self.grid_major.setRange(1, 100)
        self.grid_major.setValue(paths.stored_int(win.settings, "grid_major", 4, 1, 100))
        gform.addRow(tr("Darker line every:"), self.grid_major)
        for a in (win.a_grid, win.a_snap_grid, win.a_snap_objects, win.a_snap_page):
            self._box(gform, a)
        gform.addRow(QLabel(tr("Hold Alt while drawing or dragging to place a point without "
                               "snapping.")))
        form.addRow(box)

        # Reading: Read aloud's voice and speed, Auto scroll's speed
        page, form = self._tab(tabs, tr("Reading"))
        from . import read_aloud
        self.voice = _VoiceBox(win)
        self.voice.setToolTip(tr("The voice View > Read aloud reads with (the voices installed "
                                 "on this computer)"))
        form.addRow(tr("Read aloud voice:"), self.voice)
        self.rate = QSlider(Qt.Horizontal)
        self.rate.setRange(-10, 10)
        self.rate.setPageStep(2)
        self.rate.setValue(read_aloud.rate_from(win.settings))
        self.rate.setToolTip(tr("Slower to the left, faster to the right; the middle is the "
                                "voice's normal speed"))
        test = QPushButton(tr("Test"))
        test.clicked.connect(self._test_voice)
        row = QHBoxLayout()
        row.addWidget(QLabel(tr("Slower")))
        row.addWidget(self.rate, 1)
        row.addWidget(QLabel(tr("Faster")))
        row.addWidget(test)
        form.addRow(tr("Reading speed:"), row)
        self.scroll_speed = QSpinBox()
        self.scroll_speed.setRange(5, 2000)
        self.scroll_speed.setSuffix(tr(" pixels a second"))
        self.scroll_speed.setValue(paths.stored_int(win.settings, "autoscroll_speed", 40, 5,
                                                    2000))
        form.addRow(tr("Auto scroll speed:"), self.scroll_speed)
        note = QLabel(tr("While Auto scroll runs, the Up and Down arrow keys change its speed. "
                         "The Reading view's text size is set with its A+ and A\u2212 buttons "
                         "or Ctrl+wheel."))
        note.setWordWrap(True)
        form.addRow(note)

        # OCR
        page, form = self._tab(tabs, tr("OCR"))
        from . import ocr as ocrmod
        self.ocr = QComboBox()
        for key in ("auto", "fast", "normal", "high"):
            self.ocr.addItem(ocrmod.ACCURACY_LABELS[key], key)
        self.ocr.setCurrentIndex(max(0, self.ocr.findData(
            paths.stored_str(win.settings, "ocr_accuracy", "auto"))))
        form.addRow(tr("Default accuracy:"), self.ocr)

        btns = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel |
                                QDialogButtonBox.Apply)
        btns.accepted.connect(self._ok)
        btns.rejected.connect(self.reject)
        # Apply: use the changes now and keep the window open (Cancel then closes without
        # undoing what was applied, as in Windows)
        btns.button(QDialogButtonBox.Apply).clicked.connect(self._apply)
        lay.addWidget(btns)

    def _sig_status(self):
        from . import signatures
        self.signer.clear()
        for person in signatures.people():
            self.signer.addItem(signatures.name(person), person)
        who = signatures.current()
        self.signer.setCurrentIndex(max(0, self.signer.findData(who)))
        # (the first person's files are the folder's own: they stay, renamed if need be)
        self.remove_signer_btn.setEnabled(who != signatures.FIRST)
        self.remove_signer_btn.setToolTip(
            tr("The first person can be renamed but not removed") if who == signatures.FIRST
            else tr("Forget this person and delete their signature and initials"))
        for kind, label in self._sig_rows.items():
            if not signatures.exists(kind):
                label.setText(tr("Not set up yet"))
            elif signatures.has_pin():
                label.setText(tr("Saved (protected with your PIN)"))
            else:
                label.setText(tr("Saved"))

    def _pick_signer(self, i):
        self.win.set_signer(self.signer.itemData(i))
        self._sig_status()

    def _add_signer(self):
        self.win.add_signer()
        self._sig_status()

    def _rename_signer(self):
        from PySide6.QtWidgets import QInputDialog
        from . import signatures
        who = signatures.current()
        new, ok = QInputDialog.getText(self, tr("Rename"), tr("Name of the person who will sign:"),
                                       QLineEdit.Normal, signatures.name(who))
        new = new.strip()
        if not ok or not new:
            return
        signatures.rename_person(who, new)
        from .main_window import windows
        for w in windows():
            w._show_signer()
        self._sig_status()

    def _remove_signer(self):
        from . import signatures
        who = signatures.current()
        if who == signatures.FIRST:
            return
        person = signatures.name(who)
        if QMessageBox.question(self, tr("Remove"),
                                tr("Forget {name} and delete their saved signature and initials "
                                   "from this computer?").format(name=person),
                                QMessageBox.Yes | QMessageBox.No,
                                QMessageBox.No) != QMessageBox.Yes:
            return
        if signatures.has_pin(who):     # (only the person themselves)
            pin = signatures.ask_pin(self, tr("Current PIN:"), who)
            if pin is None:
                return
            if not signatures._pin_ok(pin, who):
                QMessageBox.warning(self, tr("Signature PIN"), tr("Wrong PIN."))
                return
        signatures.remove_person(who)
        self.win.set_signer(signatures.FIRST)
        self._sig_status()

    def _setup_sig(self, kind):
        self.win.setup_signature(kind)
        self._sig_status()

    def _change_pin(self):
        from . import signatures
        who = signatures.current()
        old = None
        if signatures.has_pin(who):
            old = signatures.ask_pin(self, tr("Current PIN:"), who)
            if old is None:
                return
            if not signatures._pin_ok(old, who):
                QMessageBox.warning(self, tr("Signature PIN"), tr("Wrong PIN."))
                return
        from PySide6.QtWidgets import QInputDialog
        new, ok = QInputDialog.getText(self, tr("Signature PIN"),
                                       tr("New PIN (leave empty for no PIN):"), QLineEdit.Password)
        if not ok:
            return
        again, ok = QInputDialog.getText(self, tr("Signature PIN"), tr("Type the new PIN again:"),
                                         QLineEdit.Password)
        if not ok:
            return
        if new != again:
            QMessageBox.warning(self, tr("Signature PIN"), tr("The two PINs don't match. Nothing "
                                                             "was changed."))
            return
        try:
            signatures.set_pin(new, old, who)
        except Exception as e:
            QMessageBox.warning(self, tr("Signature PIN"),
                                tr("Couldn't change the PIN:\n{error}").format(error=e))
            return
        if new:
            signatures.Session.pins[who] = new
        else:
            signatures.Session.pins.pop(who, None)
        self._sig_status()
        QMessageBox.information(self, tr("Signature PIN"),
                                tr("PIN changed.") if new else tr("PIN removed."))

    def _show_backup_dir(self):
        from . import autosave
        if self.backup_dir:
            self.backup_label.setText(self.backup_dir)
        else:
            self.backup_label.setText(autosave.default_folder() + "  " + tr("(default)"))

    def _pick_backup_dir(self):
        from PySide6.QtWidgets import QFileDialog
        from . import autosave
        start = self.backup_dir or autosave.default_folder()
        d = QFileDialog.getExistingDirectory(self, tr("Backup folder"), start)
        if not d:
            return
        if not autosave.usable(d):
            QMessageBox.warning(self, tr("Backup folder"), tr("KanzonasPDF can't write to that "
                                                             "folder. Choose another one."))
            return
        self.backup_dir = d
        self._show_backup_dir()

    def _default_backup_dir(self):
        self.backup_dir = ""
        self._show_backup_dir()

    def _open_backups(self):
        import os
        from PySide6.QtCore import QUrl
        from PySide6.QtGui import QDesktopServices
        from . import autosave
        d = self.backup_dir or autosave.default_folder()
        os.makedirs(d, exist_ok=True)
        QDesktopServices.openUrl(QUrl.fromLocalFile(d))

    def _kind(self):
        it = self.kinds.currentItem()
        return it.data(Qt.UserRole) if it is not None else None

    def _show_kind(self):
        from . import annotations
        kind = self._kind()
        if kind is None:
            return
        props = self._pending.get(kind) or annotations.saved_tool_props(kind)
        self.styles.show_target(kind, dict(props))

    def _style_changed(self, props):
        kind = self._kind()
        if kind is not None:
            self._pending[kind] = dict(props)

    def _style_reset(self):
        from . import annotations
        kind = self._kind()
        if kind is not None:
            self._pending[kind] = dict(annotations.DEFAULTS[kind])
            self._show_kind()

    def _tab(self, tabs, title):
        page = QWidget()
        form = QFormLayout(page)
        tabs.addTab(page, title)
        return page, form

    def _box(self, form, action, note=None):
        b = QCheckBox(_plain(action.text()))
        b.setToolTip(action.toolTip() if action.toolTip() != _plain(action.text()) else "")
        b.setChecked(action.isChecked())
        form.addRow(b)
        if note:                        # a visible explanation under the box, not just a tooltip
            lab = QLabel(note)
            lab.setWordWrap(True)
            lab.setIndent(22)
            form.addRow(lab)
        self._boxes.append((b, action))

    def _ok(self):
        self._apply()
        self.accept()

    def _apply_desktop(self):
        """Linux: add or take away the menu entry and default PDF app, as ticked."""
        from . import linux_desktop, __version__
        want = self.desktop.isChecked()
        if self._deb:
            if want == linux_desktop.is_default_pdf_app():
                return
            try:
                linux_desktop.set_default_pdf_app(want)
            except OSError as e:
                QMessageBox.warning(self, tr("Preferences"), tr(
                    "Couldn't change the app that opens PDF files:\n{error}").format(error=e))
                self.desktop.setChecked(linux_desktop.is_default_pdf_app())
            return
        if want == linux_desktop.is_added():
            return
        try:
            if want:
                notes = linux_desktop.add(__version__)
            else:
                linux_desktop.remove()
                notes = []
        except OSError as e:
            QMessageBox.warning(self, tr("Preferences"), (tr(
                "Couldn't add KanzonasPDF to the applications menu:\n{error}") if want else tr(
                "Couldn't take KanzonasPDF out of the applications menu:\n{error}")).format(
                    error=e))
            self.desktop.setChecked(linux_desktop.is_added())
            return
        if want:
            QMessageBox.information(self, tr("Preferences"), "\n\n".join([tr(
                "KanzonasPDF is in the applications menu and opens PDF files. Some desktops "
                "show the new menu entry only after you sign out and in again.")] + notes))

    def _apply(self):
        win = self.win
        if self.desktop is not None:
            self._apply_desktop()
        lang = self.language.currentData()
        if lang != paths.stored_str(win.settings, "language", "auto"):
            win.settings.setValue("language", lang)
            QMessageBox.information(win, tr("Language"), tr("The new language shows the next time "
                                                               "KanzonasPDF starts."))
        key = self.theme.currentData()
        if not win.theme_actions[key].isChecked():
            win.theme_actions[key].setChecked(True)
            win.set_theme(key)
        for b, a in self._boxes:
            if b.isChecked() != a.isChecked():
                a.trigger()             # toggles it and runs its command, as the menu does
        if self.lock.isChecked() != win.lock_btn.isChecked():
            win.lock_btn.setChecked(self.lock.isChecked())
        win.settings.setValue("ocr_accuracy", self.ocr.currentData())
        from . import new_pdf
        size = self.new_size.currentData()
        win.settings.setValue("new_pdf_ask", "true" if size == new_pdf.ASK else "false")
        if size != new_pdf.ASK:
            win.settings.setValue("new_pdf_size", size)
        win.settings.setValue("new_pdf_landscape",
                              "true" if self.new_orient.currentData() else "false")
        from . import signatures as sigmod
        if self.datefmt.currentData() != sigmod.date_format():
            sigmod.set_date_format(self.datefmt.currentData())
        win.settings.setValue("grid_value", self.grid_value.value())
        win.settings.setValue("grid_unit", self.grid_unit.currentData())
        win.settings.setValue("grid_major", self.grid_major.value())
        win._apply_grid_settings()
        from .document_view import DocumentView
        for kind, sb in self.sig_size.items():
            DocumentView.SIG_WIDTH[kind] = sb.value() * 72.0
            win.settings.setValue("sig_width_" + kind, sb.value() * 72.0)
        win.settings.setValue("restore_session", "true" if self.restore.isChecked() else "false")
        win.settings.setValue("confirm_exit", "true" if self.confirm_exit.isChecked() else "false")
        from . import mouse_modes
        for (m, key), b in self.mouse_options.items():
            mouse_modes.set_option(win.settings, m, key, b.isChecked())
        if self.link_aside.currentData():
            win.settings.setValue(win.LINK_ASIDE, self.link_aside.currentData())
        else:
            win.settings.remove(win.LINK_ASIDE)
        chosen = next(m for m, b in self.mouse_mode.items() if b.isChecked())
        if chosen != mouse_modes.mode(win.settings):
            win.set_mouse_mode(chosen)
        else:
            win.apply_mouse_mode()
        win.settings.setValue("autosave_minutes", self.autosave.value())
        if self.backup_dir != paths.stored_str(win.settings, "backup_dir"):
            win.autosave.discard_all()      # move the current copies to the new folder
            win.settings.setValue("backup_dir", self.backup_dir)
            if win.autosave.minutes:
                win.autosave.tick()
        win.autosave.set_minutes(self.autosave.value())
        from . import measure
        win.settings.setValue("measure_unit", self.m_unit.currentData())
        win.settings.setValue("measure_fraction", self.m_frac.currentData())
        win.settings.setValue("measure_decimals", self.m_dec.currentData())
        measure.configure(win.settings)
        from .document_view import DocumentView
        DocumentView.open_view = self.open_view.currentData()
        DocumentView.reopen_page = self.reopen.isChecked()
        win.settings.setValue("open_view", DocumentView.open_view)
        win.settings.setValue("reopen_page", "true" if self.reopen.isChecked() else "false")
        from . import annotations
        name = self.author.text().strip()
        if name != annotations.author():
            annotations.set_author(name)
        for kind, props in self._pending.items():
            annotations.set_tool_props(kind, props)
        if self._pending:
            win._refresh_props()
        self._pending = {}
        self._apply_reading()

    def _apply_reading(self):
        win = self.win
        win.settings.setValue("read_rate", self.rate.value())
        win.settings.setValue("read_voice", self.voice.currentData() or "")
        win.settings.setValue("autoscroll_speed", self.scroll_speed.value())
        auto = getattr(win, "_autoscroll", None)
        if auto is not None:
            auto.speed = self.scroll_speed.value()
        r = getattr(win, "_reader", None)
        if r is not None:
            r.apply_settings()

    def _test_voice(self):
        self._apply_reading()
        from . import reading
        reading.reader(self.win).say_sample()


class _VoiceBox(QComboBox):
    """The voices to read with, listed only when the list is opened (asking the system
    for its voices starts its speech engine)."""

    def __init__(self, win):
        super().__init__()
        from . import read_aloud
        self.win = win
        self.filled = False
        self.addItem(tr("The system's default voice"), "")
        name = read_aloud.voice_name(win.settings)
        if name:
            self.addItem(name, name)
            self.setCurrentIndex(1)

    def showPopup(self):
        if not self.filled:
            self.filled = True
            from . import reading
            r = reading.reader(self.win)
            keep = self.currentData()
            if r._ready():
                try:
                    names = [v.name() for v in r.engine.availableVoices()]
                except Exception:
                    names = []
                self.clear()
                self.addItem(tr("The system's default voice"), "")
                for n in names:
                    self.addItem(n, n)
                self.setCurrentIndex(max(0, self.findData(keep)))
        super().showPopup()
