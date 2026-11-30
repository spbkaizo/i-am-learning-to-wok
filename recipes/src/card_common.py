"""Shared helpers for the A4 recipe cards (reportlab, Helvetica, metric only)."""
import os
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (BaseDocTemplate, Frame, HRFlowable, KeepTogether,
                                PageTemplate, Paragraph, Spacer, Table, TableStyle)

DARK = colors.HexColor("#2E2A26")
ACCENT = colors.HexColor("#9C4A1A")
LIGHT = colors.HexColor("#F3EDE5")
RULE = colors.HexColor("#C9BCA9")
CALLOUT = colors.HexColor("#EFE6D6")
MUTED = colors.HexColor("#5A5248")

PAGE_W, PAGE_H = A4
MARGIN_L = MARGIN_R = 20 * mm
MARGIN_T = 18 * mm
MARGIN_B = 16 * mm
FRAME_W = PAGE_W - MARGIN_L - MARGIN_R
COL_W = [54 * mm, 29 * mm, 29 * mm, 29 * mm, 29 * mm]

OUT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def _ps(name, **kw):
    kw.setdefault("fontName", "Helvetica")
    kw.setdefault("textColor", DARK)
    return ParagraphStyle(name, **kw)


ST = {
    "title": _ps("title", fontName="Helvetica-Bold", fontSize=26, leading=30),
    "subtitle": _ps("subtitle", fontName="Helvetica-Oblique", fontSize=10.5,
                    leading=13, textColor=ACCENT, spaceBefore=1, spaceAfter=2),
    "h": _ps("h", fontName="Helvetica-Bold", fontSize=13, leading=15,
             textColor=ACCENT, spaceBefore=6, spaceAfter=2, keepWithNext=1),
    "cell": _ps("cell", fontSize=8.8, leading=10.3),
    "cellc": _ps("cellc", fontSize=8.8, leading=10.3, alignment=1),
    "hdr": _ps("hdr", fontName="Helvetica-Bold", fontSize=8.5, leading=10,
               textColor=ACCENT),
    "hdrc": _ps("hdrc", fontName="Helvetica-Bold", fontSize=8.5, leading=10,
                textColor=ACCENT, alignment=1),
    "sec": _ps("sec", fontName="Helvetica-Bold", fontSize=13, leading=15,
               textColor=ACCENT),
    "note": _ps("note", fontName="Helvetica-Oblique", fontSize=8.5, leading=11,
                textColor=MUTED, spaceBefore=2),
    "step": _ps("step", fontSize=9, leading=11.1, leftIndent=14, spaceAfter=2.6),
    "info": _ps("info", fontSize=9, leading=11),
    "ctitle": _ps("ctitle", fontName="Helvetica-Bold", fontSize=10.5, leading=13,
                  textColor=ACCENT),
    "cbullet": _ps("cbullet", fontSize=9, leading=11, leftIndent=9),
    "foot": _ps("foot", fontSize=9, leading=11, textColor=MUTED),
}


# ---------------------------------------------------------------- quantities
def _frac(v):
    whole = int(v)
    f = round((v - whole) * 4) / 4
    if f >= 1:
        whole, f = whole + 1, 0
    s = {0: "", 0.25: "1/4", 0.5: "1/2", 0.75: "3/4"}[f]
    if whole and s:
        return f"{whole} {s}"
    return s or str(whole)


def _norm(lo, hi, unit):
    if unit == "tbsp" and lo < 1:
        return lo * 3, hi * 3, "tsp"
    if unit == "tsp" and lo >= 3 and (lo * 2) % 3 == 0 and (hi * 2) % 3 == 0:
        return lo / 3, hi / 3, "tbsp"
    return lo, hi, unit


def _rnd(v, unit):
    if unit in ("g", "ml"):
        return float(round(v / 5) * 5) if v >= 20 else float(round(v))
    if unit == "tsp":
        return round(v * 4) / 4 if v < 1 else round(v * 2) / 2
    return round(v * 2) / 2  # tbsp, x (count)


def fmt_qty(lo, hi, unit):
    lo, hi, unit = _norm(lo, hi, unit)
    lo, hi = _rnd(lo, unit), _rnd(hi, unit)
    if unit == "tsp" and hi < 0.25:
        return "pinch"
    suffix = "" if unit == "x" else f" {unit}"
    if unit in ("g", "ml"):
        a, b = str(int(lo)), str(int(hi))
    else:
        a, b = _frac(lo), _frac(hi)
    if unit == "tsp" and lo < 0.25:
        a = "pinch"
        return f"pinch-{b}{suffix}" if hi != lo else "pinch"
    return f"{a}{suffix}" if lo == hi else f"{a}-{b}{suffix}"


class R:
    """Ingredient row. `base` is the amount for 2 people: number or (lo, hi).
    unit: g, ml, tsp, tbsp or x (count). q1/q2/q3/q4 override the computed text."""

    def __init__(self, name, base, unit, q1=None, q2=None, q3=None, q4=None,
                 note=None):
        self.name, self.base, self.unit, self.note = name, base, unit, note
        lo, hi = base if isinstance(base, tuple) else (base, base)
        given = (("1", q1), ("2", q2), ("3", q3), ("4", q4))
        self.overrides = {k: v for k, v in given if v}
        self.q = [q1 or fmt_qty(lo * .5, hi * .5, unit),
                  q2 or fmt_qty(lo, hi, unit),
                  q3 or fmt_qty(lo * 1.5, hi * 1.5, unit),
                  q4 or fmt_qty(lo * 2, hi * 2, unit)]

    def cells(self):
        name = escape(self.name)
        if self.note:
            name += f' <font color="#5A5248" size="7.5">({escape(self.note)})</font>'
        return [name] + [escape(x) for x in self.q]


# ---------------------------------------------------------------- flowables
def rule():
    return HRFlowable(width="100%", thickness=1.2, color=RULE, spaceBefore=1,
                      spaceAfter=4)


def ingredient_table(sections, columns=None):
    """One table for the whole card: a header row, then a 13 pt section row
    followed by that section's ingredient rows."""
    labels = columns or ["Ingredient"] + [f"{n} {'person' if n == 1 else 'people'}" for n in (1, 2, 3, 4)]
    data = [[Paragraph(escape(labels[0]), ST["hdr"])] +
            [Paragraph(escape(x), ST["hdrc"]) for x in labels[1:]]]
    cmds = [("LINEBELOW", (0, 0), (-1, 0), 0.8, RULE)]
    for heading, rows in sections:
        r = len(data)
        data.append([Paragraph(escape(heading), ST["sec"])] + [""] * 4)
        cmds += [("SPAN", (0, r), (-1, r)),
                 ("TOPPADDING", (0, r), (-1, r), 4),
                 ("LINEBELOW", (0, r), (-1, r), 0.8, RULE)]
        for row in rows:
            c = row.cells()
            data.append([Paragraph(c[0], ST["cell"])] +
                        [Paragraph(x, ST["cellc"]) for x in c[1:]])
            cmds.append(("LINEBELOW", (0, len(data) - 1), (-1, len(data) - 1),
                         0.4, RULE))
    t = Table(data, colWidths=COL_W, hAlign="LEFT", repeatRows=1)
    t.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("TOPPADDING", (0, 0), (-1, -1), 1.3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 1.3),
        ("LEFTPADDING", (0, 0), (-1, -1), 3),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3),
    ] + cmds))
    return t


def info_strip(prep, cook, pan):
    def cell(label, val):
        return Paragraph(f'<font color="#9C4A1A"><b>{label}</b></font>&nbsp; '
                         f'{escape(val)}', ST["info"])
    t = Table([[cell("Prep", prep), cell("Cook", cook), cell("Pan", pan)]],
              colWidths=[FRAME_W * .36, FRAME_W * .34, FRAME_W * .30])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), LIGHT),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
    ]))
    return t


def callout_box(title, bullets):
    rows = [[Paragraph(escape(title), ST["ctitle"])]]
    for b in bullets:
        rows.append([Paragraph(b, ST["cbullet"], bulletText="\u2022")])
    t = Table(rows, colWidths=[FRAME_W])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), CALLOUT),
        ("LEFTPADDING", (0, 0), (-1, -1), 10),
        ("RIGHTPADDING", (0, 0), (-1, -1), 10),
        ("TOPPADDING", (0, 0), (-1, -1), 1),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 1),
        ("TOPPADDING", (0, 0), (-1, 0), 5),
        ("BOTTOMPADDING", (0, -1), (-1, -1), 5),
    ]))
    return t


def shopping_block(chi, tesco):
    def col(title, items):
        return Paragraph(f"<b>{title}</b> \u2014 " + ", ".join(items), ST["foot"])
    t = Table([[col("Chi Yip Market", chi), col("Tesco", tesco)]],
              colWidths=[FRAME_W * .52, FRAME_W * .48])
    t.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (-1, -1), 0),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
    ]))
    return KeepTogether([
        Spacer(1, 5),
        HRFlowable(width="100%", thickness=0.6, color=RULE, spaceAfter=3),
        Paragraph("<b>Shopping and pantry</b>", ST["foot"]),
        Spacer(1, 2), t])


REPO_URL = "https://github.com/spbkaizo/i-am-learning-to-wok"
LICENCE_LINE = "CC BY 4.0"


def page_footer(canv, doc, left=None, total=None):
    """Attribution footer: licence and repo URL on every PDF page; 'Page n of m' on multi-page cards."""
    canv.saveState()
    canv.setFont("Helvetica", 8)
    canv.setFillColor(MUTED)
    canv.drawString(MARGIN_L, 9 * mm, left or f"{LICENCE_LINE}  |  {REPO_URL.replace('https://', '')}")
    if total and total > 1:
        canv.drawRightString(PAGE_W - MARGIN_R, 9 * mm, f"Page {doc.page} of {total}")
    canv.restoreState()


# ---------------------------------------------------------------- card
class Card:
    def __init__(self, slug, title, subtitle, prep, cook, pan, columns=None):
        self.slug, self.title = slug, title
        self.columns = columns
        self.head = [Paragraph(escape(title), ST["title"]),
                     Paragraph(escape(subtitle), ST["subtitle"]),
                     rule(), info_strip(prep, cook, pan)]
        self.sections = []  # (heading, rows), one ingredient table at build time
        self.tail = []
        # plain data, read by lint.py
        self.meta = dict(columns=columns, title=title, subtitle=subtitle, prep=prep, cook=cook, pan=pan,
                         steps=[], callouts=[], chi=[], tesco=[])

    def section(self, heading, rows, note=None):
        # `note` is accepted for compatibility but put in the section heading
        self.sections.append((heading + (f" ({note})" if note else ""), rows))

    def method(self, steps, heading="Method"):
        self.meta["steps"] += list(steps)
        paras = [Paragraph(f"<b>{escape(h)}</b> \u2014 {t}", ST["step"],
                           bulletText=f"{i}.")
                 for i, (h, t) in enumerate(steps, 1)]
        self.tail.append(KeepTogether([Paragraph(heading, ST["h"])] + paras[:2]))
        self.tail += paras[2:]

    def callout(self, title, bullets):
        self.meta["callouts"].append((title, list(bullets)))
        self.tail += [Spacer(1, 4), KeepTogether([callout_box(title, bullets)])]

    def shopping(self, chi, tesco):
        self.meta["chi"], self.meta["tesco"] = list(chi), list(tesco)
        self.tail.append(shopping_block(chi, tesco))

    def build(self):
        path = os.path.join(OUT_DIR, f"{self.slug}.pdf")
        def run(total):
            doc = BaseDocTemplate(path, pagesize=A4, leftMargin=MARGIN_L,
                                  rightMargin=MARGIN_R, topMargin=MARGIN_T,
                                  bottomMargin=MARGIN_B, title=self.title,
                                  author="Recipe cards")
            frame = Frame(MARGIN_L, MARGIN_B, FRAME_W, PAGE_H - MARGIN_T - MARGIN_B,
                          leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
            doc.addPageTemplates([PageTemplate(id="card", frames=[frame],
                                               onPage=lambda c, d: page_footer(c, d, total=total))])
            doc.build(self.head + [ingredient_table(self.sections, self.columns)] + self.tail)
            return doc.page
        pages = run(None)
        if pages > 1:
            run(pages)   # second pass so the footer can say 'Page n of m'
        return path


# ---------------------------------------------------------------- data files
CARDS_DIR = os.path.join(OUT_DIR, "cards")


def load_card(path):
    """Build a Card from a recipes/cards/<slug>.yml data file."""
    import yaml
    with open(path, encoding="utf-8") as f:
        d = yaml.safe_load(f)
    c = Card(d["slug"], d["title"], d["subtitle"], d["prep"], d["cook"], d["pan"], d.get("columns"))
    for sec in d["sections"]:
        rows = []
        for r in sec["rows"]:
            base = tuple(r["base"]) if isinstance(r["base"], list) else r["base"]
            rows.append(R(r["name"], base, r["unit"], r.get("q1"), r.get("q2"),
                          r.get("q3"), r.get("q4"), r.get("note")))
        c.section(sec["heading"], rows)
    c.method([(m["title"], m["text"]) for m in d["method"]])
    for co in d["callouts"]:
        c.callout(co["title"], co["bullets"])
    c.shopping(d["shopping"]["chi"], d["shopping"]["tesco"])
    return c


def load_all():
    """All cards, sorted by file name."""
    import glob
    return [load_card(p) for p in sorted(glob.glob(os.path.join(CARDS_DIR, "*.yml")))]
