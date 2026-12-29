"""KanzonasPDF's adapter for PDF Editor Arena (https://github.com/pdf-editor-arena/PDF_Editor_Arena):
the arena starts it with one task's JSON file, and it does the task through the app's own
steps (DocumentView: Search & redact, a redaction mark drawn as the Redact tool draws one,
Apply redactions with its clean-up, Save), as a person would in the app.

    QT_QPA_PLATFORM=offscreen python tools/arena_adapter.py TASK.json

It exits 0 when the task is done, 3 when the app has no step for that kind of task (the
arena shows N/A), and 1 on an error. The arena's card for it runs this file from a
KanzonasPDF checkout named by the environment variable KANZONASPDF_DIR."""
import json
import os
import sys

NOT_SUPPORTED = 3


def main(task_path):
    os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    import pymupdf
    from PySide6.QtWidgets import QApplication
    from kanzonas.document_view import DocumentView

    with open(task_path, encoding="utf-8") as f:
        task = json.load(f)
    action = task["action"]
    if action not in ("open_save", "redact_text", "redact_area"):
        return NOT_SUPPORTED
    app = QApplication.instance() or QApplication([])
    view = DocumentView(task["input"])
    try:
        if action == "redact_text":
            view.search_redact(task["params"]["text"])
            view.apply_redactions(True)
        elif action == "redact_area":
            index = task["params"]["page"]
            page = view.doc[index]
            # (the task's box is in PDF points from the page's bottom left; the app's page
            # space starts at the top left of the visible page)
            rect = pymupdf.Rect(task["params"]["rect"]) * page.transformation_matrix
            view.modify(lambda: view.doc[index].add_redact_annot(rect, fill=(0, 0, 0)),
                        [index])
            view.apply_redactions(True)
        view.save(task["output"])
        view.dirty = False
    finally:
        view.close_doc()
    del app
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
