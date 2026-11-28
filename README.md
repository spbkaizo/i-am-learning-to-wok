# I am learning to wok

Printable Chinese home-cooking recipe cards. Each card is one A4 page (print one-sided), metric only, with ingredient quantities scaled for **1, 2, 3 or 4 people**.

Written for a blue steel wok and a cast iron pan. Pantry items are named by the brands used while testing (bought at a Chinese supermarket), but any equivalent product works.

## Cards

| Card | PDF |
|---|---|
| Chicken fried rice | [chicken-fried-rice.pdf](recipes/chicken-fried-rice.pdf) |
| Oyster sauce beef and greens | [oyster-sauce-beef-greens.pdf](recipes/oyster-sauce-beef-greens.pdf) |
| Salt and pepper chicken | [salt-and-pepper-chicken.pdf](recipes/salt-and-pepper-chicken.pdf) |
| Mapo tofu | [mapo-tofu.pdf](recipes/mapo-tofu.pdf) |
| Red-braised chicken thighs | [red-braised-chicken-thighs.pdf](recipes/red-braised-chicken-thighs.pdf) |
| Chow mein | [chow-mein.pdf](recipes/chow-mein.pdf) |
| Twice-cooked pork | [twice-cooked-pork.pdf](recipes/twice-cooked-pork.pdf) |

No fish dishes.

## Printing

A4, 100% scale (no "fit to page"), one-sided.

## Scaling notes

- Base recipes serve 2. Columns are x0.5, x1, x1.5 and x2, rounded to sensible kitchen measures (g, ml, tbsp, tsp, pinch).
- A few rows are set by hand where straight maths is wrong, for example star anise, cinnamon and frying oil depth.
- For 3 or 4 people the stir-fries are cooked in two batches so the wok stays hot.
- Check the salt yourself. Doubanjiang, oyster sauce and soy vary a lot between brands.

## Rebuilding the PDFs

```sh
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python recipes/src/mapo_tofu.py      # one card
.venv/bin/python recipes/src/qa.py             # arithmetic, placeholders, page count
```

Shared layout and quantity scaling live in `recipes/src/card_common.py`. Each card is one script in `recipes/src/`. QA also needs `pdftotext` and `pdfinfo` (poppler).

## Licence

[CC BY 4.0](LICENSE). Share and adapt the recipes, PDFs and scripts with credit.
