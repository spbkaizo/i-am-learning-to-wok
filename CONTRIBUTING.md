# Adding or changing a card

1. Copy a data file in `recipes/cards/` (e.g. `mapo-tofu.yml`). File name = slug. Quantities are for 2 people; add `q1`..`q4` to override a computed value.
2. Add the meal to a stage in `recipes/src/shopping_list.py` (`fresh` and `meals`) and any new pantry item to that stage's `items`.
3. Add a row to the card table in `README.md`, a cell in the preview grid, update the "N of N" counts, and the counts in `recipes/src/qa.py`.
4. Run `make check` (builds every PDF and the binder, then runs `qa.py` and `lint.py`). CI builds the thumbnails (`make previews`) and commits them; do not commit locally built ones, they differ by platform. The README preview grid needs a cell for it, and the binder page count in `lint.py` updates itself. CI runs the same on every push.
5. Release: push a tag like `v1.2.0`; the Release workflow builds and publishes.

## Rules the checks enforce

- One or two A4 pages per card (one page unless the recipe needs more), one page for the conversion chart (the only file allowed to mention cups), shopping list exactly 5 pages, Helvetica only (Noto Sans SC embedded for Chinese).
- 1/2/3/4 person columns; quantities within tolerance of the 2-person base (hand overrides are listed, not errors).
- Metric only: g, ml, tsp, tbsp, `160 °C`. No imperial units, no fish.
- Every card: 2+ ingredient sections, 3+ method steps, a callout with a blue steel care note, a Chi Yip and a Tesco list, subtitle ending "Scaled for 1, 2, 3 or 4".
- The same ingredient carries the same brand tag on every card. Every Chi Yip item must be in the shopping list at or before the card's stage.
- Card script, PDF, shopping-list stage and README row all exist and agree (name, stage, counts).
- No local paths, email addresses or images in the repo.

## Site and protection

- `make previews` (CI runs it) also regenerates `docs/index.html` (the GitHub Pages site) and the README preview grid from the card files. Run `python recipes/src/pages.py` yourself if you edit cards.
- `main` cannot be force-pushed or deleted and keeps a linear history; `v*` tags and their releases are immutable. The CI bot commits rebuilt PDFs straight to `main`, so pull before you push.
