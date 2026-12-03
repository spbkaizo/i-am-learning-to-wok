"""QA: 1/2/3/4 arithmetic, placeholder scan, page counts. Run: .venv/bin/python recipes/src/qa.py"""
import glob, importlib, os, re, subprocess, sys

sys.path.insert(0, os.path.dirname(__file__))
HERE = os.path.dirname(__file__)
TSP = {"tsp": 1, "tbsp": 3, "kg": 1000}


def num(tok):
    return sum(float(p.split("/")[0]) / float(p.split("/")[1]) if "/" in p else float(p)
               for p in tok.split())


def parse(s, unit):
    """Return midpoint in base units (tsp for spoons)."""
    s = re.sub(r"\(.*?\)", "", s).strip()
    s = re.sub(r"\s+(small|clove|cloves|carton|cartons)\b", "", s)
    if s == "pinch":
        return 0.125
    m = re.match(r"^(.+?)(?: (g|kg|ml|tsp|tbsp))?$", s)
    body, u = m.group(1), m.group(2)
    if body.startswith("pinch-"):
        vals = [0.125, num(body[6:])]
    else:
        vals = [num(x) for x in body.split("-")]
    mid = sum(vals) / len(vals)
    return mid * TSP.get(u, 1)


bad = 0
import card_common
for card in card_common.load_all():
    print(f"== {card.slug}")
    for head, rows in card.sections:
        for r in rows:
            lo, hi = r.base if isinstance(r.base, tuple) else (r.base, r.base)
            mid = (lo + hi) / 2 * TSP.get(r.unit, 1)
            try:
                got = [parse(q, r.unit) for q in r.q]
            except Exception as e:
                print(f"  PARSE FAIL {r.name!r}: {r.q} ({e})"); bad += 1; continue
            exp = [mid * .5, mid, mid * 1.5, mid * 2]
            for who, g, e, q in zip((1, 2, 3, 4), got, exp, r.q):
                tol = max(0.3 * e, 0.2 if r.unit in ("tsp", "tbsp") else 0.55)
                if abs(g - e) > tol:
                    tag = "override" if str(who) in r.overrides else "ERROR"
                    print(f"  {tag}: {r.name!r} {who}p shows {q!r}, expected about {e:.2f}")
                    if tag == "ERROR": bad += 1
            if not (got[0] <= got[1] <= got[2] <= got[3]):
                print(f"  NOT MONOTONIC {r.name!r}: {r.q}"); bad += 1
    pdf = os.path.join(HERE, "..", card.slug + ".pdf")
    txt = subprocess.run(["pdftotext", "-layout", pdf, "-"], capture_output=True, text=True).stdout
    for pat in (r"TODO", r"TBD", r"XXX", r"lorem", r"\[", r"\{", r"\}", r"None", r"nan"):
        if re.search(pat, txt, re.I if pat in ("lorem", "TBD", "TODO") else 0):
            print(f"  PLACEHOLDER/odd text matches {pat!r}"); bad += 1
    pages = int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", pdf], capture_output=True, text=True).stdout).group(1))
    print(f"  pages={pages}")
    if pages > 2: print("  MORE THAN TWO PAGES"); bad += 1

# ---- shopping list checks
import json
from decimal import Decimal
shopping = importlib.import_module("shopping_list")
cards = sorted(os.path.basename(p)[:-4] for p in glob.glob(os.path.join(HERE, "..", "*.pdf"))
               if "shopping-list" not in p and "conversion-chart" not in p and "recipe-binder" not in p and "title-page" not in p)
print("== shopping-list-staged")
if len(cards) != 18:
    print(f"  EXPECTED 18 card (17 meals + 1 prep card) PDFs, found {len(cards)}: {cards}"); bad += 1
data = json.load(open(os.path.join(HERE, "..", "data", "purchases.json"), encoding="utf-8"))
expected_totals = {"A": "27.70", "B": "7.65", "C": "24.40", "D": "4.55"}
nr = []
for trip in data["trips"]:
    tot = sum((Decimal(str(i["price"])) for i in trip["items"] if i["price"] is not None), Decimal(0))
    nr += [i["name"] for i in trip["items"] if i["price"] is None]
    want = expected_totals.get(trip["id"])
    if want is not None:
        ok = tot == Decimal(want) and trip["receipt_total"] == float(want)
        print(f"  trip {trip['id']}: items sum {tot} vs receipt {want} {'ok' if ok else 'MISMATCH'}")
        bad += 0 if ok else 1
    else:
        print(f"  trip {trip['id']}: no receipt total (items listed sum {tot})")
print("  n/r prices:", ", ".join(nr))
if sorted(nr) != ["Fine egg noodles", "Star anise 50 g, FUDCO"]:
    print("  N/R LIST WRONG"); bad += 1
if any(re.search(r"cinnamon|cassia", i["name"], re.I) for t in data["trips"] for i in t["items"]):
    print("  cinnamon/cassia must not be in purchases"); bad += 1
counts = [shopping.cumulative(s["n"]) for s in shopping.STAGES]
print("  cumulative meals:", counts)
if counts != [6, 10, 17]:
    print("  CUMULATIVE COUNTS WRONG"); bad += 1
named = [slug for s in shopping.STAGES for _, slug in s["meals"]]
for slug in named:
    if slug not in cards:
        print(f"  MISSING CARD PDF for {slug}"); bad += 1
prep = [slug for s in shopping.STAGES for _, slug in s.get("prep", [])]
if sorted(named + prep) != cards:
    print("  stage meals/prep and card PDFs differ:", set(named + prep) ^ set(cards)); bad += 1
spdf = os.path.join(HERE, "..", "shopping-list-staged.pdf")
pages = int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", spdf], capture_output=True, text=True).stdout).group(1))
print(f"  pages={pages}")
if pages != 5: print("  SHOPPING LIST MUST BE 5 PAGES"); bad += 1
for n in range(1, pages + 1):
    t = subprocess.run(["pdftotext", "-f", str(n), "-l", str(n), "-layout", spdf, "-"], capture_output=True, text=True).stdout
    if n <= 3:
        for need in (f"Stage {n}:", f"of 17 meals", "Prices are on pages 4-5", "Assumed in your kitchen"):
            if need not in t: print(f"  page {n} missing {need!r}"); bad += 1
    for pat in (r"TODO", r"TBD", r"XXX", r"lorem", r"\{", r"\}", r"None", r"nan\b"):
        if re.search(pat, t, re.I if pat in ("lorem", "TBD", "TODO") else 0):
            print(f"  page {n}: odd text matches {pat!r}"); bad += 1
    if n == 5:
        for need in ("Also bought, late Nov 2026 (no receipt)", "4.55"):
            if need not in t: print(f"  page 5 missing {need!r}"); bad += 1
    if not re.search(r"[\u4e00-\u9fff]", t) and n in (1, 2, 3, 4, 5):
        print(f"  page {n}: no Chinese characters extracted"); bad += 1
print("FAIL" if bad else "OK", bad)
sys.exit(1 if bad else 0)
