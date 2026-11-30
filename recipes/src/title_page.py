"""Title page for the binder: recipes/title-page.pdf (A4, one page).
Drawn with reportlab. The wok reuses the paths from docs/banner.svg. Page numbers in the contents are
binder page numbers, so binder.py passes them in. Run via binder.py (or: python recipes/src/title_page.py)."""
import os

from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph, Table, TableStyle

import card_common as cc
import shopping_list as sl

OUT = os.path.join(cc.OUT_DIR, "title-page.pdf")
W, H = cc.PAGE_W, cc.PAGE_H
CJK = sl.CJK

CREAM, ACCENT, DARK, MUTED, RULE = cc.LIGHT, cc.ACCENT, cc.DARK, cc.MUTED, cc.RULE
CHILLI = colors.HexColor("#B5341C")
GREEN = colors.HexColor("#6F7F4F")
FLAME = colors.HexColor("#D98A2B")
WARM = colors.HexColor("#E9C9A6")

PAD = 24 * mm   # left/right text margin
RIGHT = W - 20 * mm


def pill(c, x, y, text, fill=False, size=9):
    w = c.stringWidth(text, "Helvetica-Bold", size) + 18
    c.setLineWidth(1.2)
    c.setStrokeColor(ACCENT)
    c.setFillColor(ACCENT if fill else CREAM)
    c.roundRect(x, y, w, 19, 9.5, stroke=1, fill=1)
    c.setFillColor(colors.white if fill else ACCENT)
    c.setFont("Helvetica-Bold", size)
    c.drawString(x + 9, y + 6, text)
    return x + w + 7


def wok(c, cx, top):
    """The banner wok, scaled, with steam, flames and ingredients mid-toss. (cx, top) = page position of
    the wok's steam top; SVG coordinates are used inside the flipped transform."""
    s = 0.58
    c.saveState()
    c.translate(cx - 1070 * s, top + 46 * s)   # SVG (1070, 46) lands on (cx, top)
    c.scale(s, -s)
    # flames under the bowl
    for fx, fh, col in ((1000, 40, FLAME), (1070, 54, ACCENT), (1140, 40, FLAME), (1035, 28, FLAME), (1105, 30, ACCENT)):
        p = c.beginPath()
        p.moveTo(fx - 17, 304)
        p.curveTo(fx - 17, 304 + fh * .55, fx - 3, 304 + fh * .6, fx, 304 + fh)
        p.curveTo(fx + 3, 304 + fh * .6, fx + 17, 304 + fh * .55, fx + 17, 304)
        p.close()
        c.setFillColor(col)
        c.setStrokeColor(col)
        c.drawPath(p, fill=1, stroke=0)
    # steam
    c.setStrokeColor(ACCENT)
    c.setLineWidth(7)
    c.setLineCap(1)
    c.setStrokeAlpha(.5)
    for x in (1010, 1070, 1130):
        p = c.beginPath()
        p.moveTo(x, 150)
        p.curveTo(x - 26, 124, x - 26, 118, x, 98)
        p.curveTo(x + 26, 78, x + 26, 72, x, 46)
        c.drawPath(p, fill=0, stroke=1)
    c.setStrokeAlpha(1)
    # ingredients mid-toss
    def chilli(x, y, rot):
        c.saveState(); c.translate(x, y); c.rotate(rot)
        c.setFillColor(CHILLI); c.roundRect(-5, -22, 10, 44, 5, stroke=0, fill=1)
        c.setFillColor(GREEN); c.roundRect(-2.5, 20, 5, 9, 2, stroke=0, fill=1)
        c.restoreState()
    def strip(x, y, rot):
        c.saveState(); c.translate(x, y); c.rotate(rot)
        c.setFillColor(colors.HexColor("#7B3F22")); c.roundRect(-20, -6, 40, 12, 4, stroke=0, fill=1)
        c.setFillColor(colors.HexColor("#9A5A38")); c.roundRect(-16, -2, 28, 3, 1.5, stroke=0, fill=1)
        c.restoreState()
    def ring(x, y, r):
        c.setStrokeColor(GREEN); c.setLineWidth(4); c.circle(x, y, r, stroke=1, fill=0)
    chilli(954, 92, 28); chilli(1180, 76, -34)
    strip(1030, 116, -18); strip(1112, 102, 24)
    ring(986, 60, 9); ring(1156, 124, 8); ring(1070, 148 - 0, 0.1)
    c.setFillColor(DARK)
    for px, py in ((1008, 84), (1050, 70), (1092, 54), (1128, 92), (1170, 150), (962, 138), (1075, 128)):
        c.circle(px, py, 3.6, stroke=0, fill=1)
    c.setFillColor(WARM)
    for px, py in ((1020, 46), (1100, 76), (1150, 52), (1000, 120), (1060, 100)):
        c.circle(px, py, 2.6, stroke=0, fill=1)
    # the wok itself
    c.setFillColor(DARK)
    p = c.beginPath()
    p.moveTo(920, 168); p.lineTo(1220, 168)
    p.curveTo(1215, 250, 1170, 302, 1070, 304)
    p.curveTo(970, 302, 925, 250, 920, 168)
    p.close()
    c.drawPath(p, fill=1, stroke=0)
    c.setStrokeColor(MUTED); c.setLineWidth(6)
    c.line(934, 176, 1206, 176)
    c.setStrokeColor(DARK); c.setLineWidth(16)
    c.line(1219, 178, 1272, 150)
    c.setLineWidth(10)
    c.line(921, 178, 894, 168)
    c.restoreState()


def contents(c, starts, titles, y_top):
    """Three stage columns with binder page numbers."""
    gap = 10
    col_w = (RIGHT - PAD - 2 * gap) / 3
    name_st = cc.ParagraphStyle("tpn", parent=cc.ST["cell"], fontSize=9, leading=10.6)
    num_st = cc.ParagraphStyle("tpp", parent=name_st, alignment=2, textColor=ACCENT, fontName="Helvetica-Bold")
    bottom = y_top
    for i, s in enumerate(sl.STAGES):
        x = PAD + i * (col_w + gap)
        label = f"{s['n']}  {s['name']}"
        c.setFillColor(ACCENT)
        c.roundRect(x, y_top - 20, col_w, 20, 10, stroke=0, fill=1)
        c.setFillColor(colors.white)
        c.setFont("Helvetica-Bold", 9.5)
        c.drawString(x + 10, y_top - 14, label)
        rows = [[Paragraph(titles[slug], name_st), Paragraph(str(starts[slug]), num_st)] for _, slug in s["meals"]]
        rows += [[Paragraph(f"<i>{titles[slug]} (prep)</i>", name_st), Paragraph(str(starts[slug]), num_st)]
                 for _, slug in s.get("prep", [])]
        t = Table(rows, colWidths=[col_w - 26, 22])
        t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"),
                               ("LEFTPADDING", (0, 0), (-1, -1), 4), ("RIGHTPADDING", (0, 0), (-1, -1), 2),
                               ("TOPPADDING", (0, 0), (-1, -1), 2.2), ("BOTTOMPADDING", (0, 0), (-1, -1), 2.2),
                               ("LINEBELOW", (0, 0), (-1, -1), 0.4, RULE)]))
        w, h = t.wrapOn(c, col_w, 400)
        t.drawOn(c, x, y_top - 24 - h)
        bottom = min(bottom, y_top - 24 - h)
    return bottom


def rules_strip(c, y):
    c.setFillColor(cc.CALLOUT)
    c.rect(PAD - 8, y, RIGHT - PAD + 16, 54, stroke=0, fill=1)
    c.setFillColor(ACCENT)
    c.setFont("Helvetica-Bold", 10.5)
    c.drawString(PAD + 2, y + 39, "Four wok rules")
    rules = [("1", "Cold, dry rice."), ("2", "Wok smoking before the oil."),
             ("3", "Batches for 3 or 4 people."), ("4", "Rinse, dry over heat, oil.")]
    colw = (RIGHT - PAD) / 4
    for i, (n, t) in enumerate(rules):
        x = PAD + 2 + i * colw
        c.setFillColor(ACCENT); c.circle(x + 6, y + 17, 7, stroke=0, fill=1)
        c.setFillColor(colors.white); c.setFont("Helvetica-Bold", 8.5); c.drawCentredString(x + 6, y + 14, n)
        c.setFillColor(DARK); c.setFont("Helvetica", 8.6)
        words, line, lines = t.split(), "", []
        for wd in words:
            if c.stringWidth((line + " " + wd).strip(), "Helvetica", 8.6) > colw - 30 and line:
                lines.append(line); line = wd
            else:
                line = (line + " " + wd).strip()
        lines.append(line)
        for j, ln in enumerate(lines):
            c.drawString(x + 18, y + 20 - j * 10.5, ln)


def build(starts):
    """starts: slug -> page number in the binder (shopping-list-staged, conversion-chart, every card)."""
    cards = cc.load_all()
    titles = {k.slug: k.title for k in cards}
    n_cards = len(cards)
    n_meals = sl.TOTAL_MEALS

    c = canvas.Canvas(OUT, pagesize=cc.A4)
    c.setTitle("I am learning to wok: title page")
    c.setAuthor("Recipe cards")
    c.setFillColor(CREAM)
    c.rect(0, 0, W, H, stroke=0, fill=1)
    c.setFillColor(ACCENT)
    c.rect(0, 0, 14, H, stroke=0, fill=1)

    # pale 'chao' (stir-fry) behind the wok
    c.saveState()
    c.setFillColor(RULE)
    c.setFillAlpha(.35)
    c.setFont(CJK, 300)
    c.drawCentredString(W * 0.72, 400, "炒")
    c.restoreState()

    c.setFillColor(ACCENT)
    c.setFont("Helvetica-Bold", 9.5)
    c.drawString(PAD, H - 30 * mm + 8, "PRINTABLE CHINESE HOME-COOKING CARDS")
    c.setFillColor(DARK)
    c.setFont("Helvetica-Bold", 46)
    c.drawString(PAD, H - 30 * mm - 40, "I am learning")
    c.setFont("Helvetica-Bold", 112)
    c.drawString(PAD - 4, H - 30 * mm - 138, "to ")
    c.setFillColor(ACCENT)
    c.drawString(PAD - 4 + c.stringWidth("to ", "Helvetica-Bold", 112), H - 30 * mm - 138, "wok")
    c.setFillColor(MUTED)
    c.setFont(CJK, 15)
    c.drawString(PAD + 2, H - 30 * mm - 164, "我在学炒菜")
    c.setFont("Helvetica-Oblique", 12)
    c.drawString(PAD + 2, H - 30 * mm - 186, "One blue steel wok, one cast iron pan, and a pantry that grows one trip at a time.")

    x = pill(c, PAD, 536, f"{n_cards} cards", fill=True)
    for t in ("1 to 4 people", "Metric only", "A4, print one-sided", "No fish dishes"):
        x = pill(c, x, 536, t)

    wok(c, W * 0.62, 516)

    c.setFillColor(DARK)
    c.setFont("Helvetica-Bold", 13)
    c.drawString(PAD, 322, "What is inside")
    c.setFillColor(MUTED)
    c.setFont("Helvetica", 8.8)
    c.drawRightString(RIGHT, 322, f"Page numbers are for this binder  |  shopping list p. {starts['shopping-list-staged']}  |  "
                                   f"conversion chart p. {starts['conversion-chart']}")
    bottom = contents(c, starts, titles, 310)
    rules_strip(c, max(48, bottom - 74))

    cc.page_footer(c, type("D", (), {"page": 1})())
    c.showPage()
    c.save()
    return OUT


if __name__ == "__main__":
    import binder
    binder.build()
    print(OUT)
