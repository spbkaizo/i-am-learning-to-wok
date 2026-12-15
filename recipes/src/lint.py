"""Consistency guardrails across all cards, the shopping list and the README.
Run: python recipes/src/lint.py   (CI runs it after qa.py; exits 1 on any failure)"""
import glob, importlib, os, re, subprocess, sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
RECIPES = os.path.join(HERE, "..")
ROOT = os.path.join(RECIPES, "..")
sys.path.insert(0, HERE)
bad = 0


def fail(msg):
    global bad
    print("  FAIL", msg)
    bad += 1


def run(*cmd):
    return subprocess.run(cmd, capture_output=True, text=True).stdout


# ---- load everything
import card_common
cards = {}
for path in sorted(glob.glob(os.path.join(card_common.CARDS_DIR, "*.yml"))):
    c = card_common.load_card(path)
    cards[os.path.basename(path)[:-4]] = c
shopping = importlib.import_module("shopping_list")

# ---- 1. registry: script <-> pdf <-> stage list <-> README
print("== registry")
pdfs = {os.path.basename(p)[:-4] for p in glob.glob(os.path.join(RECIPES, "*.pdf"))} - {"shopping-list-staged", "conversion-chart", "recipe-binder", "title-page"}
slugs = {c.slug for c in cards.values()}
staged = {slug: s["n"] for s in shopping.STAGES for _, slug in s["meals"]}
prep_cards = {slug: s["n"] for s in shopping.STAGES for _, slug in s.get("prep", [])}
staged.update(prep_cards)
readme = open(os.path.join(ROOT, "README.md"), encoding="utf-8").read()
readme_rows = {m.group(4): (int(m.group(1)), m.group(3), bool(m.group(2))) for m in
               re.finditer(r"^\| (\d)( \(prep\))? \| ([^|]+?) \| \[([\w-]+)\.pdf\]\(recipes/\4\.pdf\) \|$", readme, re.M)}
for mod, c in cards.items():
    if mod != c.slug:
        fail(f"data file {mod}.yml does not match slug {c.slug!r}")
    if c.slug not in pdfs: fail(f"{c.slug}: no PDF built")
    if c.slug not in staged: fail(f"{c.slug}: not in any shopping-list stage")
    if c.slug not in readme_rows: fail(f"{c.slug}: no README card-table row")
    elif readme_rows[c.slug][0] != staged.get(c.slug):
        fail(f"{c.slug}: README stage {readme_rows[c.slug][0]} != shopping list stage {staged.get(c.slug)}")
    elif readme_rows[c.slug][2] != (c.slug in prep_cards):
        fail(f"{c.slug}: README '(prep)' marker does not match the shopping list")
    elif readme_rows[c.slug][1] != c.title:
        fail(f"{c.slug}: README name {readme_rows[c.slug][1]!r} != card title {c.title!r}")
for extra in (pdfs - slugs): fail(f"PDF without a card data file: {extra}")
n = len(cards) - len(prep_cards)   # meals; prep cards are not counted
for m in re.findall(r"\((\d+) of (\d+)\)", readme):
    if int(m[1]) != n: fail(f"README says '{m[0]} of {m[1]}' but there are {n} cards")
if f"{n} meals" not in readme and f"{n} of {n}" not in readme: fail("README stage table total is stale")
for link in re.findall(r"\]\(((?:recipes/)[^)#]+)\)", readme) + re.findall(r'(?:href|src)="((?:recipes|docs)/[^"]+)', readme):
    if link.startswith("docs/previews/") and not os.environ.get("CI"): continue   # CI builds thumbnails
    if not os.path.exists(os.path.join(ROOT, link)): fail(f"README link to missing file {link}")
titles = [c.title for c in cards.values()]
if len(set(titles)) != len(titles): fail("duplicate card titles")

if "conversion-chart.pdf" not in readme: fail("README does not link conversion-chart.pdf")
if not re.search(r"Pages:\s+1\b", run("pdfinfo", os.path.join(RECIPES, "conversion-chart.pdf"))): fail("conversion chart must be 1 page")

if "recipe-binder.pdf" not in readme: fail("README does not link recipe-binder.pdf")
bp = int(re.search(r"Pages:\s+(\d+)", run("pdfinfo", os.path.join(RECIPES, "recipe-binder.pdf"))).group(1))
card_pages = sum(int(re.search(r"Pages:\s+(\d+)", run("pdfinfo", os.path.join(RECIPES, c + ".pdf"))).group(1)) for c in cards)
if bp != 7 + card_pages: fail(f"binder has {bp} pages, expected {7 + card_pages} (1 title + 5 shopping + 1 chart + {card_pages} card pages)")

# ---- 2. structure of every card
print("== structure")
PAN_NOTE = re.compile(r"blue steel", re.I)
for c in cards.values():
    m = c.meta
    if len(c.sections) < 2: fail(f"{c.slug}: fewer than 2 ingredient sections")
    for head, rows in c.sections:
        for r in rows:
            if len(r.q) != 4 or not all(r.q): fail(f"{c.slug}: {r.name!r} lacks four quantities")
            if r.unit not in ("g", "ml", "tsp", "tbsp", "x"): fail(f"{c.slug}: {r.name!r} unit {r.unit!r}")
    if len(m["steps"]) < 3: fail(f"{c.slug}: fewer than 3 method steps")
    if not m["callouts"]: fail(f"{c.slug}: no callout box")
    if not any(PAN_NOTE.search(t) or any(PAN_NOTE.search(b) for b in bs) for t, bs in m["callouts"]):
        fail(f"{c.slug}: no blue steel care note in a callout")
    if not m["chi"] or not m["tesco"]: fail(f"{c.slug}: shopping footer needs Chi Yip and Tesco items")
    if m["columns"]:
        if "Batch sizes" not in m["subtitle"]: fail(f"{c.slug}: batch card subtitle must say 'Batch sizes ...'")
    elif not m["subtitle"].endswith("Scaled for 1, 2, 3 or 4"): fail(f"{c.slug}: subtitle must end 'Scaled for 1, 2, 3 or 4'")
    for k in ("prep", "cook", "pan"):
        if not m[k].strip(): fail(f"{c.slug}: empty {k}")
    if c.slug != c.title.lower().replace(" ", "-").replace(",", "") and c.slug not in (
            "oyster-sauce-beef-greens",):
        print(f"  note: slug {c.slug!r} differs from title {c.title!r}")

# ---- 3. house style in the rendered text: metric, no fish, no bare 'C'
print("== house style")
BANNED = [(r"\b(oz|ounces?|lbs?|pounds?|cups?|inch(es)?|fahrenheit|quarts?|pints?)\b", "imperial unit"),
          (r"°\s?F\b", "Fahrenheit"),
          (r"\b(tablespoons?|teaspoons?)\b", "spell as tbsp/tsp"),
          (r"\b\d+\s?C\b", "write temperatures as '160 °C'"),
          (r"\bfish\b(?! sauce)|\b(anchov\w*|shrimp paste|prawns?|salmon|cod)\b", "no fish dishes"),
          (r"\d\s?°C", None)]
STYLE = {c.slug: run("pdftotext", "-layout", os.path.join(RECIPES, c.slug + ".pdf"), "-") for c in cards.values()}
# conversion-chart.pdf is exempt: it exists to convert cups
STYLE["shopping-list-staged"] = run("pdftotext", "-layout", os.path.join(RECIPES, "shopping-list-staged.pdf"), "-")
for slug, txt in STYLE.items():
    for pat, why in BANNED:
        if why and re.search(pat, txt, re.I):
            fail(f"{slug}: {why}: {re.search(pat, txt, re.I).group(0)!r}")
    if re.search(r"\d\s?°\s?C", txt) and re.search(r"\d°C", txt):
        fail(f"{slug}: use a space before the degree sign ('160 °C')")

# ---- 4. same ingredient, same name and brand across cards
print("== ingredient names")
groups = defaultdict(set)
for c in cards.values():
    for _, rows in c.sections:
        for r in rows:
            brand = re.search(r"\(([^)]*)\)", r.name)
            base = re.sub(r"\(.*?\)", "", r.name).split(",")[0].strip().lower()
            groups[base].add((brand.group(1) if brand else "", c.slug))
for base, uses in sorted(groups.items()):
    brands = {b for b, _ in uses if b}
    if len(brands) > 1:
        fail(f"{base!r} has differing brand tags: {sorted(brands)}")
    elif brands and any(not b for b, _ in uses):
        who = sorted(s for b, s in uses if not b)
        print(f"  note: {base!r} has a brand elsewhere but not in {who}")

# ---- 5. every Chi Yip item on a card is covered by a shopping-list stage at or before its stage
print("== pantry coverage")
for c in cards.values():
    st = staged.get(c.slug, 0)
    pool = " ".join((i[0] + " " + i[2]).lower() for s in shopping.STAGES if s["n"] <= st for i in s["items"])
    pool += " " + " ".join(str(h).lower() for s in shopping.STAGES if s["n"] <= st for h in s["home"])
    for entry in c.meta["chi"]:
        if "home stock" in entry or any(w in shopping.ASSUMED.lower() for w in re.findall(r"[a-z]{4,}", entry.lower())):
            continue   # assumed in the kitchen, not bought
        brand = entry.split()[0].lower()   # each entry starts with its brand, e.g. "Easia white pepper"
        if brand not in pool:
            fail(f"{c.slug}: Chi Yip item {entry!r} not in stage {st} or earlier")

# ---- 6. PDF template conformity
print("== pdf template")
for slug in list(slugs) + ["shopping-list-staged", "conversion-chart", "recipe-binder", "title-page"]:
    p = os.path.join(RECIPES, slug + ".pdf")
    info = run("pdfinfo", p)
    if not re.search(r"Page size:\s+595\.\d+ x 841\.\d+ pts \(A4\)", info): fail(f"{slug}: not A4")
    if not re.search(r"^Author:\s+Recipe cards$", info, re.M): fail(f"{slug}: PDF author must be 'Recipe cards'")
    if "CC BY 4.0" not in run("pdftotext", p, "-") or "github.com/spbkaizo/i-am-learning-to-wok" not in run("pdftotext", p, "-"):
        fail(f"{slug}: missing CC BY 4.0 / repo footer")
    fonts = run("pdffonts", p)
    names = {l.split()[0].split("+")[-1] for l in fonts.splitlines()[2:] if l.strip()}
    allowed = {"Helvetica", "Helvetica-Bold", "Helvetica-Oblique", "NotoSansSC-Regular"}
    if names - allowed: fail(f"{slug}: unexpected fonts {sorted(names - allowed)}")
    for l in fonts.splitlines()[2:]:
        if "NotoSansSC" in l and " yes " not in l: fail(f"{slug}: Noto font not embedded")

# ---- 6b. every PDF has a preview thumbnail
for slug in list(slugs) + ["shopping-list-staged", "conversion-chart"]:
    if not os.path.exists(os.path.join(ROOT, "docs", "previews", slug + ".png")):
        # CI builds and commits thumbnails; locally a new card has none until then
        if os.environ.get("CI"): fail(f"{slug}: no docs/previews thumbnail")
        else: print(f"  note: {slug}: no docs/previews thumbnail yet (CI creates it)")

# ---- 7. privacy hygiene (generic; personal patterns are never committed)
print("== hygiene")
tracked = run("git", "-C", ROOT, "ls-files").split("\n")
for f in tracked:
    if not f or f.endswith((".ttf", ".pdf", ".png", ".jpg", ".zip")): continue
    t = open(os.path.join(ROOT, f), encoding="utf-8", errors="ignore").read()
    if "/Us" "ers/" in t: fail(f"{f}: contains a local path")
    for e in re.findall(r"[\w.+-]+@[\w-]+\.[\w.]+", t):
        if "noreply" not in e and "example" not in e: fail(f"{f}: email address {e!r}")
for f in tracked:
    if f.lower().endswith((".jpg", ".jpeg", ".png", ".heic")) and not re.match(r"docs/(previews/[\w-]+|equipment/[\w-]+|social-preview)\.png$", f):
        fail(f"{f}: image committed (only docs/previews/*.png, docs/equipment/*.png and docs/social-preview.png are allowed)")
for slug, txt in STYLE.items():
    if re.search(r"[\w.+-]+@[\w-]+\.[\w.]+", txt): fail(f"{slug}.pdf contains an email address")

# ---- 8. site, badges, community files
print("== site and repo files")
import pages
if not pages.build(write=False): fail("docs/index.html or the README grid/badge is stale: run python recipes/src/pages.py")
m = re.search(r"badge/cards-(\d+)-", readme)
if not m or int(m.group(1)) != len(cards): fail("README cards badge does not match the number of cards")
if "spbkaizo.github.io/i-am-learning-to-wok" not in readme: fail("README does not link the Pages site")
import yaml
for f in glob.glob(os.path.join(ROOT, ".github", "ISSUE_TEMPLATE", "*.yml")) + [os.path.join(ROOT, "CITATION.cff"), os.path.join(ROOT, ".github", "dependabot.yml")]:
    try: yaml.safe_load(open(f, encoding="utf-8"))
    except Exception as e: fail(f"{os.path.relpath(f, ROOT)}: invalid YAML ({e})")
for f in ("SECURITY.md", "CITATION.cff", ".github/CODEOWNERS", ".github/PULL_REQUEST_TEMPLATE.md", "LICENSE", "CONTRIBUTING.md"):
    if not os.path.exists(os.path.join(ROOT, f)): fail(f"missing {f}")

print("FAIL" if bad else "OK", bad)
sys.exit(1 if bad else 0)
