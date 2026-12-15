"""Staged shopping list: 3 stage checklists + 2 pages of real purchases.
Output: recipes/shopping-list-staged.pdf. Run: .venv/bin/python recipes/src/shopping_list.py"""
import json
import os
from xml.sax.saxutils import escape

from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, Flowable, Frame, PageBreak,
                                PageTemplate, Paragraph, Spacer, Table, TableStyle)
from reportlab.lib.pagesizes import A4

import card_common as cc
from card_common import (ACCENT, CALLOUT, DARK, FRAME_W, MARGIN_B, MARGIN_L,
                         MARGIN_R, MARGIN_T, MUTED, PAGE_H, RULE, ST)

REPO_URL = "https://github.com/spbkaizo/i-am-learning-to-wok"
OUT = os.path.join(cc.OUT_DIR, "shopping-list-staged.pdf")
DATA = os.path.join(cc.OUT_DIR, "data", "purchases.json")
ASSUMED = "Assumed in your kitchen: sugar, salt, neutral oil, long-grain rice."

# Chinese characters: Noto Sans SC (SIL OFL, recipes/fonts/); reportlab embeds a subset.
CJK = "NotoSansSC"
pdfmetrics.registerFont(TTFont(CJK, os.path.join(cc.OUT_DIR, "fonts", "NotoSansSC-Regular.ttf")))


import re
from reportlab.lib.styles import ParagraphStyle

BIG = ParagraphStyle("big", parent=ST["cell"], fontSize=10, leading=13)


def rich(text):
    """Escape text and put any Chinese characters into the CJK font."""
    return re.sub(r"([\u4e00-\u9fff]+)", lambda m: zh(m.group(1)), escape(text))


def zh(s):
    return f'<font name="{CJK}">{escape(s)}</font>' if s else ""


# (english, chinese, tip, optional)
STAGES = [
    dict(n=1, name="Starter pantry",
         items=[
             ("Light soy sauce", "生抽", "Label says light soy or 生抽. Thin, salty, reddish-brown. We use Kimlan.", False),
             ("Dark soy sauce", "老抽", "Label says dark soy or 老抽. Thick and near-black, for colour. We use Kimlan.", False),
             ("Shaoxing wine", "绍兴酒", "Amber rice wine in the cooking-wine aisle. We use Yutaka.", False),
             ("Potato starch", "薯淀粉", "Use instead of cornflour. Fine white powder in a bag. We use CY.", False),
             ("White pepper powder", "白胡椒粉", "Ground white pepper, not black. We use Easia.", False),
             ("Oyster sauce", "蚝油", "Thick, dark brown bottle. We use HBOY.", False),
             ("Sesame oil", "芝麻油", "Pure toasted sesame oil, small dark bottle. We use LKK.", False),
             ("MSG", "味精", "Small bag or tub; a pinch lifts sauces. We use Lotus.", True),
             ("Five spice powder", "五香粉", "Small packet; one is enough. We use Easia.", False),
         ],
         home=[],
         fresh=[("Chicken fried rice", ["chicken thigh", "eggs", "spring onions", "garlic", "frozen peas"]),
                ("Oyster sauce beef and greens", ["beef (sirloin, rump or flank)", "pak choi or broccoli", "garlic", "ginger", "spring onions"]),
                ("Salt and pepper chicken", ["chicken thigh", "eggs", "garlic", "red chilli", "spring onions"]),
                ("Salt and pepper beef", ["rump or sirloin steak", "eggs", "garlic", "red chilli", "spring onions"]),
                ("Salt and pepper chips", ["frozen thin fries", "garlic", "ginger", "red chilli", "spring onions"]),
                ("Simple fried noodles", ["fine egg noodles (dried)", "bean sprouts", "spring onions", "garlic"])],
         meals=[("Chicken fried rice", "chicken-fried-rice"),
                ("Oyster sauce beef and greens", "oyster-sauce-beef-greens"),
                ("Salt and pepper chicken", "salt-and-pepper-chicken"),
                ("Salt and pepper beef", "salt-and-pepper-beef"),
                ("Salt and pepper chips", "salt-and-pepper-chips"),
                ("Simple fried noodles", "simple-fried-noodles")],
         next=None),
    dict(n=2, name="The Sichuan kit",
         items=[
             ("Dried red chillies", "辣椒干", "Whole, dry, bright red chillies, not flakes. We use Easia.", False),
             ("Sichuan peppercorns", "花椒", "Whole red-brown husks that smell citrusy. We use Easia.", False),
             ("Chinkiang black vinegar", "镇江香醋", "Dark, malty rice vinegar, not white rice vinegar. We use H/Shun.", False),
             ("Wet rice vermicelli", "米粉", "Chilled section, soft and hydrated. Dried also works; see the card. We use HDL.", False),
         ],
         home=["Madras curry powder (home stock)"],
         fresh=[("Kung pao chicken", ["chicken thigh", "roasted unsalted peanuts", "spring onions", "garlic", "ginger"]),
                ("Singapore noodles", ["chicken thigh", "eggs", "red or green pepper", "bean sprouts", "spring onions", "garlic"]),
                ("Chilli oil noodles", ["fine egg noodles (dried)", "eggs", "garlic", "spring onions"]),
                ("Hot and sour soup", ["silken tofu (Yutaka 308 g carton)", "chicken or vegetable stock", "mushrooms", "ginger", "eggs"])],
         meals=[("Kung pao chicken", "kung-pao-chicken"),
                ("Singapore noodles", "singapore-noodles"),
                ("Chilli oil noodles", "chilli-oil-noodles"),
                ("Hot and sour soup", "hot-and-sour-soup")],
         next=None),
    dict(n=3, name="Sauces and braises",
         items=[
             ("Ma Po sauce, ready-made", "麻婆酱", "Jar of mapo tofu sauce. We use LKK Spicy Bean, 340 g.", False),
             ("Pixian doubanjiang", "郫县豆瓣", "Stir first; salty. We use Chuan Lao Hui.", False),
             ("Sweet bean sauce", "甜面酱", "Dark, sweet, thick paste. Refrigerate after opening. We use Master.", False),
             ("Yellow rock sugar", "黄冰糖", "Amber lumps, crush before using. We use New South.", False),
             ("Star anise, cassia or cinnamon stick", "八角, 桂皮", "Curled bark is cassia. We use FUDCO.", False),
             ("Glutinous rice", "糯米", "Sticky rice, also toasted for rice powder. We use CY, 2 kg.", False),
             ("Fish sauce", "鱼露", "Light soy plus a pinch of MSG works instead.", True),
             ("Lao Gan Ma chilli crisp", "老干妈", "Crunchy chilli in oil. Table condiment.", True),
         ],
         extra_optional=("Larger bottle of Shaoxing wine", "绍兴酒", "For braising; handy for the red-braise.", True),
         home=[],
         fresh=[("Mapo tofu", ["silken tofu (Yutaka 308 g carton)", "beef steak mince 15% fat"]),
                ("Red-braised chicken thighs", ["bone-in chicken thighs", "ginger"]),
                ("Twice-cooked pork", ["pork belly", "leek", "green pepper"]),
                ("Chow mein", ["chicken or beef", "bean sprouts", "spring onion", "fine egg noodles (dried)"]),
                ("Weeping tiger", ["sirloin or rump steak", "limes", "shallot", "coriander"]),
                ("Crispy chilli beef", ["rump or sirloin steak", "sweet chilli sauce", "eggs", "red pepper and carrot"]),
                ("Sichuan dry-fried beef", ["flank or skirt steak", "celery"])],
         meals=[("Mapo tofu", "mapo-tofu"),
                ("Red-braised chicken thighs", "red-braised-chicken-thighs"),
                ("Chow mein", "chow-mein"),
                ("Twice-cooked pork", "twice-cooked-pork"),
                ("Weeping tiger", "weeping-tiger"),
                ("Crispy chilli beef", "crispy-chilli-beef"),
                ("Sichuan dry-fried beef", "sichuan-dry-fried-beef"),
                ("Steamed sticky rice", "steamed-sticky-rice")],
         prep=[("Crispy beef mince", "crispy-beef-mince")],
         next=("Next", "Fresh ho fun (河粉), chilled; buy it the day you cook. For beef chow fun: parked, no card yet.")),
]
TOTAL_MEALS = sum(len(s["meals"]) for s in STAGES)


def cumulative(stage_n):
    return sum(len(s["meals"]) for s in STAGES if s["n"] <= stage_n)


# ---------------------------------------------------------------- flowables
class Box(Flowable):
    """Empty checkbox, drawn as a square (not a font glyph)."""
    def __init__(self, size=8.5):
        super().__init__()
        self.size = size
        self.width = self.height = size

    def draw(self):
        self.canv.setStrokeColor(DARK)
        self.canv.setLineWidth(0.8)
        self.canv.rect(0, 1, self.size, self.size)


def check_table(lines):
    rows = [[Box(), Paragraph(t, BIG)] for t in lines]
    t = Table(rows, colWidths=[8 * mm, FRAME_W - 8 * mm])
    t.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), 1.2),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 1.2),
        ("LEFTPADDING", (0, 0), (-1, -1), 2),
        ("LINEBELOW", (0, 0), (-1, -1), 0.4, RULE),
    ]))
    return t


def fresh_table(groups):
    data, cmds = [], []
    half = (FRAME_W - 16 * mm) / 2
    pad = 1 if len(groups) > 5 else 3   # a long list of meals needs tighter rows to stay on one page
    for meal, items in groups:
        r = len(data)
        data.append([Paragraph(f'<font color="#9C4A1A"><b>{escape(meal)}</b></font>', BIG), "", "", ""])
        cmds += [("SPAN", (0, r), (-1, r)), ("TEXTCOLOR", (0, r), (-1, r), ACCENT),
                 ("TOPPADDING", (0, r), (-1, r), 2 if pad > 1 else 1)]
        for i in range(0, len(items), 2):
            pair = items[i:i + 2]
            row = []
            for it in pair:
                row += [Box(), Paragraph(escape(it), BIG)]
            while len(row) < 4:
                row += ["", ""]
            data.append(row)
    t = Table(data, colWidths=[8 * mm, half, 8 * mm, half])
    t.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), pad),
        ("BOTTOMPADDING", (0, 0), (-1, -1), pad),
        ("LEFTPADDING", (0, 0), (-1, -1), 2),
    ] + cmds))
    return t


def stage_page(s):
    story = [Paragraph(f"Stage {s['n']}: {escape(s['name'])}", ST["title"])]
    n_items = len(s["items"])
    n_meals = len(s["meals"])
    story += [Paragraph(f"Adds {n_items} items, unlocks {n_meals} meals", ST["subtitle"]),
              cc.rule()]
    lines = []
    for name, zhs, tip, opt in s["items"] + ([s["extra_optional"]] if s.get("extra_optional") else []):
        tag = " (optional)" if opt else ""
        lines.append(f"<b>{escape(name)}</b> {zh(zhs)}{tag} — {rich(tip)}".replace("  ", " "))
    story += [Paragraph("At the Chinese supermarket", ST["h"]), check_table(lines)]
    if s["home"]:
        story += [Paragraph("From home stock", ST["h"]), check_table([escape(h) for h in s["home"]])]
    story += [Paragraph("Fresh, from any supermarket", ST["h"]), fresh_table(s["fresh"])]
    cum = cumulative(s["n"])
    story.append(Paragraph(f"You can now cook ({cum} of {TOTAL_MEALS} meals)", ST["h"]))
    prev = cum - n_meals
    if n_meals > 5:   # two columns keep a long meal list on the page
        names = [Paragraph(escape(m), BIG, bulletText="•") for m, _ in s["meals"]]
        half = (len(names) + 1) // 2
        rows = [[names[i], names[i + half] if i + half < len(names) else ""] for i in range(half)]
        mt = Table(rows, colWidths=[FRAME_W / 2, FRAME_W / 2])
        mt.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"),
                                ("LEFTPADDING", (0, 0), (-1, -1), 0),
                                ("TOPPADDING", (0, 0), (-1, -1), 0),
                                ("BOTTOMPADDING", (0, 0), (-1, -1), 0)]))
        story.append(mt)
    else:
        for m, _ in s["meals"]:
            story.append(Paragraph(escape(m), BIG, bulletText="•", ))
    if prev:
        story.append(Paragraph(f"Plus the {prev} meals from the earlier stages.", ST["note"]))
    if s.get("prep"):
        names = ", ".join(escape(n) for n, _ in s["prep"])
        story.append(Paragraph(f"<b>Batch prep</b> (not a meal): the {names} card. Makes mapo tofu faster.", ST["cell"]))
    if s["next"]:
        box = Table([[Paragraph(f"<b>{s['next'][0]}</b>", ST["ctitle"])],
                     [Paragraph(f"Fresh ho fun {zh('河粉')}, chilled; buy it the day you cook. "
                                "For beef chow fun: parked, no card yet.", ST["cbullet"])]],
                    colWidths=[FRAME_W])
        box.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), CALLOUT),
                                 ("LEFTPADDING", (0, 0), (-1, -1), 10),
                                 ("TOPPADDING", (0, 0), (-1, -1), 1),
                                 ("BOTTOMPADDING", (0, 0), (-1, -1), 1)]))
        story += [Spacer(1, 2), box]
    story += [Spacer(1, 3), Paragraph(ASSUMED, ST["note"])]
    return story


# ---------------------------------------------------------------- purchases
def money(v):
    return "n/r" if v is None else f"£{v:.2f}"


def trip_table(trip):
    hdr = trip.get("title") or f"Trip {trip['id']}: {trip['date']}, {trip['shop']}"
    total = (f"receipt total {money(trip['receipt_total'])}" if trip["receipt_total"] is not None
             else trip.get("note", "").rstrip("."))
    data = [[Paragraph(f"{escape(hdr)}" + (f" — {escape(total)}" if total else ""), ST["sec"]), "", "", ""],
            [Paragraph(h, ST["hdr"]) for h in
             ("Item", "What it is and what we use it for", "Price", "Stage")]]
    for it in trip["items"]:
        nm = f"<b>{escape(it['name'])}</b>"
        if it.get("url"):
            nm = f'<a href="{escape(it["url"])}" color="#9C4A1A">{nm}</a>'
        item = nm + (f"<br/>{zh(it['zh'])}" if it["zh"] else "")
        data.append([Paragraph(item, ST["cell"]), Paragraph(rich(it["desc"]), ST["cell"]),
                     Paragraph(money(it["price"]), ST["cell"]), Paragraph(escape(it["stage"]), ST["cell"])])
    t = Table(data, colWidths=[62 * mm, 66 * mm, 18 * mm, 24 * mm], repeatRows=2)
    t.setStyle(TableStyle([
        ("SPAN", (0, 0), (-1, 0)),
        ("FONTSIZE", (0, 0), (-1, 0), 10),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), 2.5), ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5),
        ("LEFTPADDING", (0, 0), (-1, -1), 3), ("RIGHTPADDING", (0, 0), (-1, -1), 3),
        ("LINEBELOW", (0, 0), (-1, 1), 0.8, RULE),
        ("LINEBELOW", (0, 2), (-1, -1), 0.4, RULE),
    ]))
    return t


def purchase_pages(data):
    trips = {t["id"]: t for t in data["trips"]}
    sec = ST["sec"]
    story = [Paragraph("What we bought", ST["title"]),
             Paragraph("Real purchases, grouped by trip", ST["subtitle"]), cc.rule(),
             Paragraph(escape(data["intro"]), ST["note"]), Spacer(1, 8)]
    for tid in "ABF":
        story += [trip_table(trips[tid]), Spacer(1, 14)]
    story.append(PageBreak())
    story += [Paragraph("What we bought, continued", ST["title"]),
              Paragraph("Stage column: the shopping stage the item belongs to", ST["subtitle"]),
              cc.rule(), Spacer(1, 4)]
    for tid in "CDE":
        story += [trip_table(trips[tid]), Spacer(1, 14)]
    story.append(Paragraph("n/r = not recorded. The late-Nov items have no receipt.", ST["note"]))
    return story


def footer(canv, doc):
    canv.saveState()
    canv.setFont("Helvetica", 9)
    canv.setFillColor(MUTED)
    txt = "CC BY 4.0   |   " + REPO_URL + ("   |   Prices are on pages 4-5." if doc.page <= 3 else f"   |   Page {doc.page} of 5")
    canv.drawString(MARGIN_L, 9 * mm, txt)
    canv.restoreState()


def build():
    with open(DATA, encoding="utf-8") as f:
        data = json.load(f)
    story = []
    for s in STAGES:
        story += stage_page(s) + [PageBreak()]
    story += purchase_pages(data)
    doc = BaseDocTemplate(OUT, pagesize=A4, leftMargin=MARGIN_L, rightMargin=MARGIN_R,
                          topMargin=MARGIN_T, bottomMargin=MARGIN_B,
                          title="Staged shopping list", author="Recipe cards")
    frame = Frame(MARGIN_L, MARGIN_B, FRAME_W, PAGE_H - MARGIN_T - MARGIN_B,
                  leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
    doc.addPageTemplates([PageTemplate(id="p", frames=[frame], onPage=footer)])
    doc.build(story)
    return OUT


if __name__ == "__main__":
    print(build())
