"""Sample pages for the manual's pictures (<img src="kz:page/NAME">, help_window.picture):
made-up text with markups on it, drawn by MuPDF as the app draws pages."""

from PySide6.QtGui import QImage


def _markup(page):
    """Highlight, underline, strike, a sticky note and a callout."""
    import pymupdf
    lines = ["Section 3.2  Pump room ventilation",
             "Exhaust fans run whenever the pump room is occupied.",
             "Supply air comes from the corridor through a door grille.",
             "Fan EF-2 is replaced with a 1,200 cfm unit.",
             "Duct sizes on sheet M-201 are to be confirmed."]
    y = 32
    for i, t in enumerate(lines):
        page.insert_text((20, y), t, fontsize=12 if i == 0 else 10.5,
                         fontname="hebo" if i == 0 else "helv")
        y += 24 if i == 0 else 19

    def where(text):
        return page.search_for(text)[0]
    page.add_highlight_annot(where("Exhaust fans run whenever")).update()
    u = page.add_underline_annot(where("door grille"))
    u.set_colors(stroke=(0, 0.45, 0.85))
    u.update()
    s = page.add_strikeout_annot(where("1,200 cfm"))
    s.set_colors(stroke=(0.85, 0.1, 0.1))
    s.update()
    page.add_text_annot((330, 92), "Check with the owner").update()
    r = where("M-201")
    c = page.add_freetext_annot(
        pymupdf.Rect(300, 140, 410, 158), "Sheet M-201 rev C", fontsize=9,
        text_color=(0.8, 0, 0), fill_color=(1, 1, 0.85),
        callout=[pymupdf.Point(r.x0 + 10, r.y1), pymupdf.Point(280, 149),
                 pymupdf.Point(300, 149)], line_end=pymupdf.PDF_ANNOT_LE_OPEN_ARROW)
    c.set_border(width=0.8)
    c.update()


SAMPLES = {"markup": ((420, 168), _markup)}


def page(name, dark=False):
    """The sample page called name as a picture (None if there's no such sample)."""
    import pymupdf
    if name not in SAMPLES:
        return None
    (w, h), draw = SAMPLES[name]
    doc = pymupdf.open()
    pg = doc.new_page(width=w, height=h)
    draw(pg)
    # the page's edge, all of it inside the page: on the edge, half of it fell outside and each
    # side was 1 pixel wide, and a screen at 100% (the picture shown at half size) lost the
    # right and bottom sides
    pg.draw_rect(pg.rect + (0.5, 0.5, -0.5, -0.5), color=(0.7, 0.7, 0.7), width=1)
    pix = pg.get_pixmap(dpi=144, annots=True)
    img = QImage(pix.samples, pix.width, pix.height, pix.stride,
                 QImage.Format_RGB888).copy()
    img.setDevicePixelRatio(2.0)
    return img
