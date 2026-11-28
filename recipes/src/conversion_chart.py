"""One-page conversion chart: cups/spoons to ml, and weight <-> volume for the pantry.
Output: recipes/conversion-chart.pdf. Densities (g per ml) are the single source for the table."""
import os
from xml.sax.saxutils import escape

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.platypus import (BaseDocTemplate, Frame, PageTemplate, Paragraph,
                                Spacer, Table, TableStyle)

from card_common import (FRAME_W, MARGIN_B, MARGIN_L, MARGIN_R, MARGIN_T, OUT_DIR,
                         PAGE_H, RULE, ST, callout_box, page_footer, rule)

US_CUP, METRIC_CUP = 240, 250

# (ingredient, density g/ml). Approximate: brands and packing vary by about 10%.
LIQUIDS = [("Water, stock", 1.0), ("Light soy sauce", 1.2), ("Dark soy sauce", 1.2),
           ("Oyster sauce", 1.3), ("Shaoxing wine", 0.98), ("Chinkiang black vinegar", 1.02),
           ("Neutral oil", 0.92), ("Toasted sesame oil", 0.92),
           ("Doubanjiang (chilli bean paste)", 1.2), ("Sweet bean sauce", 1.25)]
DRY = [("Potato starch", 0.63), ("Plain flour", 0.53), ("Granulated sugar", 0.85),
       ("Fine salt", 1.2), ("MSG", 0.95), ("White pepper, ground", 0.47),
       ("Five spice powder", 0.4), ("Dried chilli flakes", 0.4),
       ("Sichuan peppercorns, whole", 0.25), ("Long-grain rice, uncooked", 0.77)]


def r(v, step):
    return round(v / step) * step


def g(v, step=0.5):
    v = r(v, step)
    return f"{v:g} g"


def vol_row(name, d):
    return [name, g(5 * d), g(15 * d), g(US_CUP * d, 5), g(100 * d, 5), f"{r(100 / d, 5):g} ml"]


def table(head, rows, widths, first_left=True):
    data = [[Paragraph(h, ST["hdr"] if i == 0 else ST["hdrc"]) for i, h in enumerate(head)]]
    for row in rows:
        data.append([Paragraph(escape(str(c)), ST["cell"] if i == 0 else ST["cellc"])
                     for i, c in enumerate(row)])
    t = Table(data, colWidths=widths, hAlign="LEFT", repeatRows=1)
    cmds = [("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ("TOPPADDING", (0, 0), (-1, -1), 1.6), ("BOTTOMPADDING", (0, 0), (-1, -1), 1.6),
            ("LEFTPADDING", (0, 0), (-1, -1), 3), ("RIGHTPADDING", (0, 0), (-1, -1), 3),
            ("LINEBELOW", (0, 0), (-1, 0), 0.8, RULE)]
    cmds += [("LINEBELOW", (0, i), (-1, i), 0.4, RULE) for i in range(1, len(data))]
    t.setStyle(TableStyle(cmds))
    return t


def build():
    story = [Paragraph("Conversion chart", ST["title"]),
             Paragraph("Cups and spoons to ml, and grams to ml for the pantry. Approximate: weigh dry goods when you can", ST["subtitle"]),
             rule()]

    story += [Paragraph("Cups and spoons to ml", ST["h"])]
    cups = [("1/4 tsp", 1.25), ("1/2 tsp", 2.5), ("1 tsp", 5), ("1 tbsp", 15), ("2 tbsp", 30)]
    rows = [[n, f"{v:g} ml", f"{v:g} ml"] for n, v in cups]
    for n, f in (("1/4 cup", .25), ("1/3 cup", 1 / 3), ("1/2 cup", .5), ("2/3 cup", 2 / 3),
                 ("3/4 cup", .75), ("1 cup", 1)):
        rows.append([n, f"{r(US_CUP * f, 5):g} ml", f"{r(METRIC_CUP * f, 5):g} ml"])
    story += [table(["Measure", "US (1 cup = 240 ml)", "UK / metric (1 cup = 250 ml)"], rows,
                    [60 * mm, 55 * mm, 55 * mm])]

    head = ["Ingredient", "1 tsp", "1 tbsp", "1 cup (240 ml)", "100 ml =", "100 g ="]
    w = [50 * mm] + [24 * mm] * 5
    story += [Paragraph("Liquids and sauces: grams and ml", ST["h"]),
              table(head, [vol_row(*x) for x in LIQUIDS], w),
              Paragraph("Dry goods and spices: grams and ml", ST["h"]),
              table(head, [vol_row(*x) for x in DRY], w), Spacer(1, 6),
              callout_box("Rules of thumb", [
                  "Water, stock and thin liquids: 1 ml is about 1 g. Oils are lighter (100 ml is about 90 g). Soy and oyster sauce are heavier.",
                  "Spoons are level. A 15 ml tablespoon is used here (Australian tablespoons are 20 ml).",
                  "Dry goods vary by about 10% with brand and packing. Spoon flour or starch into the measure, do not scoop it.",
                  "The cards give weights in g and volumes in ml. This chart is for recipes that use cups.",
              ])]

    path = os.path.join(OUT_DIR, "conversion-chart.pdf")
    doc = BaseDocTemplate(path, pagesize=A4, leftMargin=MARGIN_L, rightMargin=MARGIN_R,
                          topMargin=MARGIN_T, bottomMargin=MARGIN_B,
                          title="Conversion chart", author="Recipe cards")
    frame = Frame(MARGIN_L, MARGIN_B, FRAME_W, PAGE_H - MARGIN_T - MARGIN_B,
                  leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
    doc.addPageTemplates([PageTemplate(id="chart", frames=[frame], onPage=page_footer)])
    doc.build(story)
    return path


if __name__ == "__main__":
    print(build())
