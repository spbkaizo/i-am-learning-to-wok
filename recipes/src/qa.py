"""QA: 1/2/3/4 arithmetic, placeholder scan, page counts. Run: .venv/bin/python recipes/src/qa.py"""
import glob, importlib, os, re, subprocess, sys

sys.path.insert(0, os.path.dirname(__file__))
HERE = os.path.dirname(__file__)
TSP = {"tsp": 1, "tbsp": 3}


def num(tok):
    return sum(float(p.split("/")[0]) / float(p.split("/")[1]) if "/" in p else float(p)
               for p in tok.split())


def parse(s, unit):
    """Return midpoint in base units (tsp for spoons)."""
    s = re.sub(r"\(.*?\)", "", s).strip()
    if s == "pinch":
        return 0.125
    m = re.match(r"^(.+?)(?: (g|ml|tsp|tbsp))?$", s)
    body, u = m.group(1), m.group(2)
    if body.startswith("pinch-"):
        vals = [0.125, num(body[6:])]
    else:
        vals = [num(x) for x in body.split("-")]
    mid = sum(vals) / len(vals)
    return mid * TSP.get(u, 1)


bad = 0
for path in sorted(glob.glob(os.path.join(HERE, "*.py"))):
    name = os.path.basename(path)[:-3]
    if name in ("card_common", "qa"):
        continue
    card = importlib.import_module(name).card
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
    if pages > 1: print("  MORE THAN ONE PAGE"); bad += 1
print("FAIL" if bad else "OK", bad)
sys.exit(1 if bad else 0)
