# I am learning to wok

Printable Chinese home-cooking recipe cards. Each card is one A4 page (print one-sided), metric only, with ingredient quantities scaled for **1, 2, 3 or 4 people**. A staged shopping list tells you what to buy, in what order.

Written for a blue steel wok and a cast iron pan. Pantry items are named by the brands used while testing (bought at a Chinese supermarket), but any equivalent product works. No fish dishes.

## Staged shopping list

[shopping-list-staged.pdf](recipes/shopping-list-staged.pdf): print pages 1-3 and take one stage per supermarket trip. Each stage page is a checklist that works on its own (Chinese supermarket items with Chinese names, fresh items grouped by meal, and the meals it unlocks). Pages 4-5 are our real purchases, with prices, grouped by trip.

| Stage | Name | Adds | Unlocks |
|---|---|---|---|
| 1 | Starter pantry | 9 items | 4 meals (4 of 10) |
| 2 | The Sichuan kit | 4 items | 2 more meals (6 of 10) |
| 3 | Sauces and braises | 7 items | 4 more meals (10 of 10) |

## Conversion chart

[conversion-chart.pdf](recipes/conversion-chart.pdf): one page. Cups and spoons to ml (US 240 ml and metric 250 ml cups), plus grams to ml for the pantry (soy, oils, starch, spices, rice and more). Approximate.

## Cards

| Stage | Card | PDF |
|---|---|---|
| 1 | Chicken fried rice | [chicken-fried-rice.pdf](recipes/chicken-fried-rice.pdf) |
| 1 | Oyster sauce beef and greens | [oyster-sauce-beef-greens.pdf](recipes/oyster-sauce-beef-greens.pdf) |
| 1 | Salt and pepper chicken | [salt-and-pepper-chicken.pdf](recipes/salt-and-pepper-chicken.pdf) |
| 1 | Salt and pepper chips | [salt-and-pepper-chips.pdf](recipes/salt-and-pepper-chips.pdf) |
| 2 | Kung pao chicken | [kung-pao-chicken.pdf](recipes/kung-pao-chicken.pdf) |
| 2 | Singapore noodles | [singapore-noodles.pdf](recipes/singapore-noodles.pdf) |
| 3 | Mapo tofu | [mapo-tofu.pdf](recipes/mapo-tofu.pdf) |
| 3 | Red-braised chicken thighs | [red-braised-chicken-thighs.pdf](recipes/red-braised-chicken-thighs.pdf) |
| 3 | Chow mein | [chow-mein.pdf](recipes/chow-mein.pdf) |
| 3 | Twice-cooked pork | [twice-cooked-pork.pdf](recipes/twice-cooked-pork.pdf) |

Beef chow fun is parked: it needs fresh ho fun.

## Printing

A4, 100% scale (no "fit to page"). The cards are one-sided. The shopping list is 5 pages.

## Scaling notes

- Base recipes serve 2. Columns are x0.5, x1, x1.5 and x2, rounded to sensible kitchen measures (g, ml, tbsp, tsp, pinch).
- A few rows are set by hand where straight maths is wrong, for example star anise, cinnamon and frying oil depth.
- For 3 or 4 people the stir-fries are cooked in two batches so the wok stays hot.
- Check the salt yourself. Doubanjiang, oyster sauce and soy vary a lot between brands.
- Prices on the shopping list are what we paid in the UK in Sep-Nov 2026. They will change. "n/r" means not recorded.

## Fonts

Cards use Helvetica. The shopping list shows Chinese names in Noto Sans SC, embedded as a subset in the PDF, so they render in every viewer. Noto Sans SC is licensed under the SIL Open Font License 1.1; the font and licence are in [`recipes/fonts/`](recipes/fonts/). The bundled `.ttf` is a TrueType conversion of Google's official static OTF, because reportlab cannot embed CFF fonts.

## Rebuilding the PDFs

```sh
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python recipes/src/mapo_tofu.py          # one card
.venv/bin/python recipes/src/shopping_list.py      # shopping list (data in recipes/data/purchases.json)
.venv/bin/python recipes/src/qa.py                 # arithmetic, prices, placeholders, page counts
```

Shared layout and quantity scaling live in `recipes/src/card_common.py`. Each card is one script in `recipes/src/`. QA also needs `pdftotext` and `pdfinfo` (poppler).

## Licence

[CC BY 4.0](LICENSE). Share and adapt the recipes, PDFs and scripts with credit.

## CI

On every push to `main` that touches `recipes/src`, `recipes/data`, `recipes/fonts` or `requirements.txt`, GitHub Actions rebuilds every PDF, runs `recipes/src/qa.py`, uploads the PDFs as a `pdfs` artifact and commits any changed PDFs back. Builds are deterministic (`RL_invariant=1`). CI also runs `lint.py`, which checks that cards, stages, README and PDFs stay consistent; run the same locally with `make check`. See [CONTRIBUTING.md](CONTRIBUTING.md). Run it by hand from the Actions tab.
