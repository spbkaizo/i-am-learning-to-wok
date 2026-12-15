<p align="center"><img src="docs/banner.svg" alt="I am learning to wok: printable Chinese home-cooking cards, metric, for 1 to 4 people" width="100%"></p>

<p align="center">
<a href="https://github.com/spbkaizo/i-am-learning-to-wok/actions/workflows/build.yml"><img src="https://github.com/spbkaizo/i-am-learning-to-wok/actions/workflows/build.yml/badge.svg" alt="Build status"></a>
<a href="https://github.com/spbkaizo/i-am-learning-to-wok/releases/latest"><img src="https://img.shields.io/github/v/release/spbkaizo/i-am-learning-to-wok?color=9C4A1A&label=release" alt="Latest release"></a>
<a href="LICENSE"><img src="https://img.shields.io/badge/licence-CC%20BY%204.0-9C4A1A" alt="Licence: CC BY 4.0"></a>
<img src="https://img.shields.io/badge/cards-19-9C4A1A" alt="19 cards">
<img src="https://img.shields.io/badge/print-A4%2C%20one%20or%20two%20pages-5A5248" alt="A4, one or two pages each">
<img src="https://img.shields.io/badge/units-metric%20only-5A5248" alt="Metric only">
<img src="https://img.shields.io/badge/fish-none-5A5248" alt="No fish dishes">
<a href="https://github.com/spbkaizo/i-am-learning-to-wok/commits/main"><img src="https://img.shields.io/github/last-commit/spbkaizo/i-am-learning-to-wok?color=5A5248" alt="Last commit"></a>
</p>

# I am learning to wok

Printable Chinese home-cooking recipe cards. Each card is one or two A4 pages (print one-sided), metric only, with quantities scaled for **1, 2, 3 or 4 people**. A staged shopping list tells you what to buy, in what order, and which meals each trip unlocks. Written for a [blue steel wok (AliExpress)](https://www.aliexpress.com/item/1005009227393147.html). No fish dishes.

**Browse the cards: [spbkaizo.github.io/i-am-learning-to-wok](https://spbkaizo.github.io/i-am-learning-to-wok/)**

## Start here

| I want to... | Open |
|---|---|
| Print everything in one go | [recipe-binder.pdf](recipes/recipe-binder.pdf) (28 pages, with bookmarks) |
| Know what to buy first | [shopping-list-staged.pdf](recipes/shopping-list-staged.pdf), one stage per trip |
| Cook one dish tonight | the [card table](#cards) below |
| Convert cups to ml | [conversion-chart.pdf](recipes/conversion-chart.pdf) |
| Get a fixed copy | the [latest release](https://github.com/spbkaizo/i-am-learning-to-wok/releases/latest) (all PDFs and a zip) |

**Contents:** [Preview](#preview) | [Shopping list](#staged-shopping-list) | [Equipment](#equipment) | [Cards](#cards) | [Printing](#printing) | [FAQ](#faq) | [Rebuilding](#rebuilding-the-pdfs) | [CI and releases](#ci-and-releases) | [Licence](#licence)

## Preview

Click a page to open the PDF.

<!-- grid:start -->
<table>
<tr><td align="center" valign="top"><a href="recipes/shopping-list-staged.pdf"><img src="docs/previews/shopping-list-staged.png" width="200" alt="Shopping list"><br>Shopping list</a></td><td align="center" valign="top"><a href="recipes/conversion-chart.pdf"><img src="docs/previews/conversion-chart.png" width="200" alt="Conversion chart"><br>Conversion chart</a></td><td align="center" valign="top"><a href="recipes/chicken-fried-rice.pdf"><img src="docs/previews/chicken-fried-rice.png" width="200" alt="Chicken fried rice"><br>Chicken fried rice</a></td><td align="center" valign="top"><a href="recipes/oyster-sauce-beef-greens.pdf"><img src="docs/previews/oyster-sauce-beef-greens.png" width="200" alt="Oyster sauce beef and greens"><br>Oyster sauce beef and greens</a></td></tr>
<tr><td align="center" valign="top"><a href="recipes/salt-and-pepper-chicken.pdf"><img src="docs/previews/salt-and-pepper-chicken.png" width="200" alt="Salt and pepper chicken"><br>Salt and pepper chicken</a></td><td align="center" valign="top"><a href="recipes/salt-and-pepper-beef.pdf"><img src="docs/previews/salt-and-pepper-beef.png" width="200" alt="Salt and pepper beef"><br>Salt and pepper beef</a></td><td align="center" valign="top"><a href="recipes/salt-and-pepper-chips.pdf"><img src="docs/previews/salt-and-pepper-chips.png" width="200" alt="Salt and pepper chips"><br>Salt and pepper chips</a></td><td align="center" valign="top"><a href="recipes/simple-fried-noodles.pdf"><img src="docs/previews/simple-fried-noodles.png" width="200" alt="Simple fried noodles"><br>Simple fried noodles</a></td></tr>
<tr><td align="center" valign="top"><a href="recipes/kung-pao-chicken.pdf"><img src="docs/previews/kung-pao-chicken.png" width="200" alt="Kung pao chicken"><br>Kung pao chicken</a></td><td align="center" valign="top"><a href="recipes/singapore-noodles.pdf"><img src="docs/previews/singapore-noodles.png" width="200" alt="Singapore noodles"><br>Singapore noodles</a></td><td align="center" valign="top"><a href="recipes/chilli-oil-noodles.pdf"><img src="docs/previews/chilli-oil-noodles.png" width="200" alt="Chilli oil noodles"><br>Chilli oil noodles</a></td><td align="center" valign="top"><a href="recipes/hot-and-sour-soup.pdf"><img src="docs/previews/hot-and-sour-soup.png" width="200" alt="Hot and sour soup"><br>Hot and sour soup</a></td></tr>
<tr><td align="center" valign="top"><a href="recipes/mapo-tofu.pdf"><img src="docs/previews/mapo-tofu.png" width="200" alt="Mapo tofu"><br>Mapo tofu</a></td><td align="center" valign="top"><a href="recipes/red-braised-chicken-thighs.pdf"><img src="docs/previews/red-braised-chicken-thighs.png" width="200" alt="Red-braised chicken thighs"><br>Red-braised chicken thighs</a></td><td align="center" valign="top"><a href="recipes/chow-mein.pdf"><img src="docs/previews/chow-mein.png" width="200" alt="Chow mein"><br>Chow mein</a></td><td align="center" valign="top"><a href="recipes/twice-cooked-pork.pdf"><img src="docs/previews/twice-cooked-pork.png" width="200" alt="Twice-cooked pork"><br>Twice-cooked pork</a></td></tr>
<tr><td align="center" valign="top"><a href="recipes/weeping-tiger.pdf"><img src="docs/previews/weeping-tiger.png" width="200" alt="Weeping tiger"><br>Weeping tiger</a></td><td align="center" valign="top"><a href="recipes/crispy-chilli-beef.pdf"><img src="docs/previews/crispy-chilli-beef.png" width="200" alt="Crispy chilli beef"><br>Crispy chilli beef</a></td><td align="center" valign="top"><a href="recipes/sichuan-dry-fried-beef.pdf"><img src="docs/previews/sichuan-dry-fried-beef.png" width="200" alt="Sichuan dry-fried beef"><br>Sichuan dry-fried beef</a></td><td align="center" valign="top"><a href="recipes/steamed-sticky-rice.pdf"><img src="docs/previews/steamed-sticky-rice.png" width="200" alt="Steamed sticky rice"><br>Steamed sticky rice</a></td></tr>
<tr><td align="center" valign="top"><a href="recipes/crispy-beef-mince.pdf"><img src="docs/previews/crispy-beef-mince.png" width="200" alt="Crispy beef mince"><br>Crispy beef mince</a></td><td></td><td></td><td></td></tr>
</table>
<!-- grid:end -->

## Everything in one file

[recipe-binder.pdf](recipes/recipe-binder.pdf): a title page with contents, the shopping list, conversion chart and all 19 cards in stage order (28 pages, with bookmarks). Print the whole thing, or pick pages.

## Staged shopping list

[shopping-list-staged.pdf](recipes/shopping-list-staged.pdf): print pages 1-3 and take one stage per supermarket trip. Each stage page is a checklist that works on its own (Chinese supermarket items with Chinese names, fresh items grouped by meal, and the meals it unlocks). Pages 4-5 are our real purchases, with prices, grouped by trip.

| Stage | Name | Adds | Unlocks |
|---|---|---|---|
| 1 | Starter pantry | 9 items | 6 meals (6 of 18) |
| 2 | The Sichuan kit | 4 items | 4 more meals (10 of 18) |
| 3 | Sauces and braises | 8 items | 8 more meals (18 of 18) |

## Equipment

All bought on AliExpress (UK, Sep-Nov 2026). The order screenshots have the order numbers removed.

| Item | Price | Link | Order |
|---|---|---|---|
| Flat-bottom blue steel wok, 30 cm (13.5") | £25.64 paid | [AliExpress](https://www.aliexpress.com/item/1005009227393147.html) | [screenshot](docs/equipment/blue-steel-wok.png) |
| Stainless steel wok spatula, 42 cm | £5.34 paid | [AliExpress](https://www.aliexpress.com/item/1005012022585052.html) | [screenshot](docs/equipment/wok-spatula.png) |
| Bamboo steamer, 21.5 cm, 2 tiers + lid | £12.99 paid | [AliExpress](https://www.aliexpress.com/item/1005003750558069.html) | [screenshot](docs/equipment/bamboo-steamer.png) |

The cards need only the wok. The steamer is used by the sticky rice and weeping tiger cards. Brand and seller names are for identification only; prices will change.

## Conversion chart

[conversion-chart.pdf](recipes/conversion-chart.pdf): one page. Cups and spoons to ml (US 240 ml and metric 250 ml cups), plus grams to ml for the pantry (soy, oils, starch, spices, rice and more). Approximate.

## Cards

| Stage | Card | PDF |
|---|---|---|
| 1 | Chicken fried rice | [chicken-fried-rice.pdf](recipes/chicken-fried-rice.pdf) |
| 1 | Oyster sauce beef and greens | [oyster-sauce-beef-greens.pdf](recipes/oyster-sauce-beef-greens.pdf) |
| 1 | Salt and pepper chicken | [salt-and-pepper-chicken.pdf](recipes/salt-and-pepper-chicken.pdf) |
| 1 | Salt and pepper beef | [salt-and-pepper-beef.pdf](recipes/salt-and-pepper-beef.pdf) |
| 1 | Salt and pepper chips | [salt-and-pepper-chips.pdf](recipes/salt-and-pepper-chips.pdf) |
| 1 | Simple fried noodles | [simple-fried-noodles.pdf](recipes/simple-fried-noodles.pdf) |
| 2 | Kung pao chicken | [kung-pao-chicken.pdf](recipes/kung-pao-chicken.pdf) |
| 2 | Singapore noodles | [singapore-noodles.pdf](recipes/singapore-noodles.pdf) |
| 2 | Chilli oil noodles | [chilli-oil-noodles.pdf](recipes/chilli-oil-noodles.pdf) |
| 2 | Hot and sour soup | [hot-and-sour-soup.pdf](recipes/hot-and-sour-soup.pdf) |
| 3 | Mapo tofu | [mapo-tofu.pdf](recipes/mapo-tofu.pdf) |
| 3 | Red-braised chicken thighs | [red-braised-chicken-thighs.pdf](recipes/red-braised-chicken-thighs.pdf) |
| 3 | Chow mein | [chow-mein.pdf](recipes/chow-mein.pdf) |
| 3 | Twice-cooked pork | [twice-cooked-pork.pdf](recipes/twice-cooked-pork.pdf) |
| 3 | Weeping tiger | [weeping-tiger.pdf](recipes/weeping-tiger.pdf) |
| 3 | Crispy chilli beef | [crispy-chilli-beef.pdf](recipes/crispy-chilli-beef.pdf) |
| 3 | Sichuan dry-fried beef | [sichuan-dry-fried-beef.pdf](recipes/sichuan-dry-fried-beef.pdf) |
| 3 | Steamed sticky rice | [steamed-sticky-rice.pdf](recipes/steamed-sticky-rice.pdf) |
| 3 (prep) | Crispy beef mince | [crispy-beef-mince.pdf](recipes/crispy-beef-mince.pdf) |

Beef chow fun is parked: it needs fresh ho fun.

## Printing

- A4, 100% scale (no "fit to page"). The cards are one-sided; the shopping list is 5 pages.
- Pages 1-3 of the shopping list are the stage checklists: take one per trip. Pages 4-5 are our real purchases with prices.
- There is a 20 mm side margin, enough to hole-punch for a binder.
- Chinese names are embedded in the PDF, so they print correctly from any viewer.

## Scaling notes

- Base recipes serve 2. Columns are x0.5, x1, x1.5 and x2, rounded to sensible kitchen measures (g, ml, tbsp, tsp, pinch).
- A few rows are set by hand where straight maths is wrong, for example star anise, cassia and frying oil depth.
- For 3 or 4 people the stir-fries are cooked in two batches so the wok stays hot.
- Check the salt yourself. Doubanjiang, oyster sauce and soy vary a lot between brands.
- Prices on the shopping list are what we paid in the UK in Sep-Nov 2026. They will change. "n/r" means not recorded.

## FAQ

- **Why metric only?** One unit system keeps the scaling honest. The [conversion chart](recipes/conversion-chart.pdf) covers cups.
- **Why no fish?** The cook dislikes it. Weeping tiger lists fish sauce as optional, with a light soy and MSG substitute.
- **What do the stages mean?** Stage 1 is a cheap starter pantry; each later stage adds a few sauces and unlocks more meals. A prep card (crispy beef mince) is not a meal.
- **Why do the brands matter?** They are what was tested and bought; any equivalent product works. Taste for salt, brands vary.
- **What does 3 people mean?** 1.5 times the 2-person base, with a few hand-set rows where the maths does not round well.

## Fonts

Cards use Helvetica. The shopping list shows Chinese names in Noto Sans SC, embedded as a subset in the PDF, so they render in every viewer. Noto Sans SC is licensed under the SIL Open Font License 1.1; the font and licence are in [`recipes/fonts/`](recipes/fonts/). The bundled `.ttf` is a TrueType conversion of Google's official static OTF, because reportlab cannot embed CFF fonts.

## Rebuilding the PDFs

```sh
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
make check        # builds every PDF and the binder, then runs qa.py and lint.py
make pdfs         # just the PDFs
```

Each card is a data file in [`recipes/cards/`](recipes/cards/) (YAML: ingredients for 2 people, method, callouts, shopping). `recipes/src/card_common.py` holds the layout and quantity scaling. The shopping list data is in `recipes/src/shopping_list.py` and `recipes/data/purchases.json`. Checks need `pdftotext`, `pdfinfo` and `pdftoppm` (poppler).

## Licence

[CC BY 4.0](LICENSE). Share and adapt the recipes, PDFs and scripts with credit.

## CI and releases

On every push to `main` that touches the recipes, source, fonts or requirements, GitHub Actions builds every PDF, the binder and the previews, runs `qa.py` and `lint.py` (consistency across cards, stages, README and PDFs), uploads them as an artifact and commits any changes back. Builds are deterministic (`RL_invariant=1`).

To publish a release, push a tag: `git tag v1.2.0 && git push origin v1.2.0`. The Release workflow rebuilds and checks everything, then attaches all PDFs and a zip to a new GitHub release. See [CONTRIBUTING.md](CONTRIBUTING.md).
