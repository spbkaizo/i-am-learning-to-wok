"""Generate docs/index.html (GitHub Pages) and keep the README preview grid and card-count badge
in sync with recipes/cards/*.yml. Run: python recipes/src/pages.py   (lint.py runs it in check mode)."""
import os
import re
import sys
from html import escape

import card_common as cc
import shopping_list as sl

ROOT = os.path.abspath(os.path.join(cc.OUT_DIR, ".."))
REPO = cc.REPO_URL
PAGES = "https://spbkaizo.github.io/i-am-learning-to-wok/"
RAW = REPO + "/raw/main/recipes/"
GRID_START, GRID_END = "<!-- grid:start -->", "<!-- grid:end -->"


def pdf(slug):
    return RAW + slug + ".pdf"


def cards():
    return {c.slug: c for c in cc.load_all()}


def readme_grid(by):
    items = [("Shopping list", "shopping-list-staged"), ("Conversion chart", "conversion-chart")]
    for s in sl.STAGES:
        items += [(by[slug].title, slug) for _, slug in s["meals"] + s.get("prep", [])]
    cells = [f'<td align="center" valign="top"><a href="recipes/{slug}.pdf"><img src="docs/previews/{slug}.png" '
             f'width="200" alt="{escape(name)}"><br>{escape(name)}</a></td>' for name, slug in items]
    rows = ["<tr>" + "".join(cells[i:i + 4] + ['<td></td>'] * (4 - len(cells[i:i + 4]))) + "</tr>"
            for i in range(0, len(cells), 4)]
    return "<table>\n" + "\n".join(rows) + "\n</table>"


def sync_readme(by, write=True):
    path = os.path.join(ROOT, "README.md")
    text = open(path, encoding="utf-8").read()
    new = re.sub(rf"{re.escape(GRID_START)}.*?{re.escape(GRID_END)}",
                 lambda m: f"{GRID_START}\n{readme_grid(by)}\n{GRID_END}", text, flags=re.S)
    new = re.sub(r"badge/cards-\d+-", f"badge/cards-{len(by)}-", new)
    if write and new != text:
        open(path, "w", encoding="utf-8").write(new)
    return new == text


CSS = """
:root{--bg:#faf6f0;--fg:#2E2A26;--accent:#9C4A1A;--light:#F3EDE5;--rule:#C9BCA9;--muted:#5A5248;--card:#fff}
@media(prefers-color-scheme:dark){:root:not([data-theme=light]){--bg:#1d1a17;--fg:#efe7dc;--accent:#e08a55;--light:#2a2521;--rule:#4a4238;--muted:#b9ad9e;--card:#262220}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--fg);font:16px/1.55 -apple-system,"Segoe UI",Helvetica,Arial,sans-serif}
main{max-width:1040px;margin:0 auto;padding:0 16px 56px}
header{padding:48px 0 24px;border-bottom:1px solid var(--rule)}
h1{font-size:clamp(2.2rem,6vw,3.4rem);line-height:1.05;margin:0 0 8px;letter-spacing:-.02em}
h1 span{color:var(--accent)}
.lead{font-size:1.15rem;color:var(--muted);max-width:42em;margin:0}
.btns{display:flex;flex-wrap:wrap;gap:10px;margin:22px 0 0}
.btn{display:inline-block;padding:10px 16px;border-radius:8px;border:1px solid var(--accent);color:var(--accent);text-decoration:none;font-weight:600}
.btn.primary{background:var(--accent);color:#fff}
.btn:hover,.btn:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
h2{font-size:1.5rem;color:var(--accent);margin:40px 0 4px}
.sub{color:var(--muted);margin:0 0 16px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:16px}
.card{background:var(--card);border:1px solid var(--rule);border-radius:10px;overflow:hidden;display:flex;flex-direction:column;text-decoration:none;color:inherit}
.card:hover,.card:focus-visible{border-color:var(--accent);outline:none;box-shadow:0 0 0 2px var(--accent)}
.card img{width:100%;display:block;background:#fff;border-bottom:1px solid var(--rule)}
.card div{padding:10px 12px 12px}.card b{display:block}.card small{color:var(--muted)}
.tag{display:inline-block;font-size:.72rem;font-weight:700;letter-spacing:.04em;text-transform:uppercase;color:var(--accent);border:1px solid var(--accent);border-radius:99px;padding:0 7px;margin-bottom:4px}
footer{margin-top:48px;padding-top:16px;border-top:1px solid var(--rule);color:var(--muted);font-size:.9rem}
a{color:var(--accent)}
"""


def build_page(by):
    def card_html(name, slug, blurb, tag=""):
        tag_html = f'<span class="tag">{escape(tag)}</span>' if tag else ""
        return (f'<a class="card" href="{pdf(slug)}"><img src="previews/{slug}.png" alt="Preview of {escape(name)}" '
                f'loading="lazy" width="420"><div>{tag_html}<b>{escape(name)}</b><small>{escape(blurb)}</small></div></a>')

    sections = []
    for s in sl.STAGES:
        cs = [card_html(by[slug].title, slug, by[slug].meta["subtitle"].split(". ")[0].rstrip("."))
              for _, slug in s["meals"]]
        cs += [card_html(by[slug].title, slug, "Batch prep: make once, freeze, use all month", "prep")
               for _, slug in s.get("prep", [])]
        sections.append(f'<h2>Stage {s["n"]}: {escape(s["name"])}</h2>'
                        f'<p class="sub">Adds {len(s["items"])} pantry items, unlocks {len(s["meals"])} meals.</p>'
                        f'<div class="grid">{"".join(cs)}</div>')
    tools = [card_html("Staged shopping list", "shopping-list-staged", "Three checklists, one per trip, with real prices"),
             card_html("Conversion chart", "conversion-chart", "Cups, spoons and grams to ml")]
    n = len(by)
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>I am learning to wok</title>
<meta name="description" content="Printable one-page A4 Chinese home-cooking recipe cards, metric, scaled for 1, 2, 3 or 4 people.">
<style>{CSS}</style></head><body><main>
<header><h1>I am learning to <span>wok</span></h1>
<p class="lead">{n} printable Chinese home-cooking recipe cards. One A4 page each, metric only, scaled for 1, 2, 3 or 4 people,
with a staged shopping list so you buy the pantry in three easy trips. Free to print and share (CC BY 4.0).</p>
<div class="btns"><a class="btn primary" href="{pdf('recipe-binder')}">Download everything (PDF)</a>
<a class="btn" href="{pdf('shopping-list-staged')}">Shopping list</a>
<a class="btn" href="{REPO}">Source on GitHub</a></div></header>
{''.join(sections)}
<h2>Tools</h2><p class="sub">Print these alongside the cards.</p><div class="grid">{''.join(tools)}</div>
<footer>CC BY 4.0. Pages are built from <a href="{REPO}">the repository</a> by CI. Print at 100% on A4.</footer>
</main></body></html>
"""


def build(write=True):
    by = cards()
    page = build_page(by)
    path = os.path.join(ROOT, "docs", "index.html")
    old = open(path, encoding="utf-8").read() if os.path.exists(path) else ""
    if write:
        open(path, "w", encoding="utf-8").write(page)
        open(os.path.join(ROOT, "docs", ".nojekyll"), "w").close()
    return page == old and sync_readme(by, write)


if __name__ == "__main__":
    if "--check" in sys.argv:
        ok = build(write=False)
        print("in sync" if ok else "OUT OF SYNC: run python recipes/src/pages.py")
        sys.exit(0 if ok else 1)
    build()
    print("docs/index.html and README grid updated")
