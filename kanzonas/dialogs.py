"""Small reusable dialogs."""

from PySide6.QtCore import Qt, QEvent
from PySide6.QtWidgets import (QDialog, QVBoxLayout, QLabel, QTextEdit,
                               QDialogButtonBox)

from .i18n import tr


def plain_text_box(text="", parent=None):
    """A box to type lines of plain text in, each paragraph starting on the side its letters
    are written from: Persian, Arabic or Hebrew from the right, English from the left (Qt's
    QPlainTextEdit keeps every paragraph on the left: MrWorldAr, #179, 10 Dec 2026, "in rtl
    languages we start to type from right side ... but in this boxes text starts to type form
    left side of the box"). Pasted text comes in plain."""
    box = QTextEdit(parent)
    box.setAcceptRichText(False)
    box.setPlainText(text)
    return box


class TextDialog(QDialog):
    """Multi-line text entry. Ctrl+Enter = OK, Esc = Cancel, Enter = new line."""

    def __init__(self, parent, title, label, text=""):
        super().__init__(parent)
        self.setWindowTitle(title)
        lay = QVBoxLayout(self)
        lay.addWidget(QLabel(label))
        self.edit = plain_text_box(text)
        from . import spelling
        spelling.install(self.edit)
        self.edit.installEventFilter(self)
        self.edit.selectAll()
        lay.addWidget(self.edit)
        hint = QLabel(tr("Ctrl+Enter to finish"))
        hint.setStyleSheet("color: gray;")
        lay.addWidget(hint)
        buttons = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        buttons.accepted.connect(self.accept)
        buttons.rejected.connect(self.reject)
        lay.addWidget(buttons)
        self.resize(420, 220)

    def eventFilter(self, obj, event):
        if (obj is self.edit and event.type() == QEvent.KeyPress
                and event.key() in (Qt.Key_Return, Qt.Key_Enter)
                and event.modifiers() & Qt.ControlModifier):
            self.accept()
            return True
        return super().eventFilter(obj, event)


def get_text(parent, title, label, text=""):
    """Returns (text, ok) like QInputDialog.getMultiLineText."""
    dlg = TextDialog(parent, title, label, text)
    ok = dlg.exec() == QDialog.Accepted
    return dlg.edit.toPlainText(), ok


def open_file(parent, title, file_filter="", folder=""):
    """File picker (a function so tests can replace it), starting in folder. Returns a path
    or ''."""
    from PySide6.QtWidgets import QFileDialog
    path, _ = QFileDialog.getOpenFileName(parent, title, folder, file_filter)
    return path


def save_file(parent, title, name, file_filter=""):
    from PySide6.QtWidgets import QFileDialog
    path, _ = QFileDialog.getSaveFileName(parent, title, name, file_filter)
    return path
