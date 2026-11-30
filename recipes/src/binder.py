"""Merge everything into one print-ready PDF with bookmarks: recipes/recipe-binder.pdf.
Order: title page, staged shopping list, conversion chart, then the cards in stage order.
Run after the other builds: python recipes/src/binder.py"""
import os

from pypdf import PdfReader, PdfWriter

import card_common as cc
import shopping_list as sl
import title_page

OUT = os.path.join(cc.OUT_DIR, "recipe-binder.pdf")


def build():
    titles = {c.slug: c.title for c in cc.load_all()}
    parts = [("Staged shopping list", "shopping-list-staged"), ("Conversion chart", "conversion-chart")]
    for s in sl.STAGES:
        parts += [(f"Stage {s['n']}: {titles[slug]}", slug) for _, slug in s["meals"]]
        parts += [(f"Stage {s['n']} prep: {titles[slug]}", slug) for _, slug in s.get("prep", [])]
    # binder page numbers for the title page's contents (title page is page 1)
    starts, n = {}, 2
    for _, slug in parts:
        starts[slug] = n
        n += len(PdfReader(os.path.join(cc.OUT_DIR, slug + ".pdf")).pages)
    title_page.build(starts)
    parts = [("Title page", "title-page")] + parts
    w = PdfWriter()
    for label, slug in parts:
        start = len(w.pages)
        for page in PdfReader(os.path.join(cc.OUT_DIR, slug + ".pdf")).pages:
            w.add_page(page)
        w.add_outline_item(title=label, page_number=start)
    w.add_metadata({"/Title": "I am learning to wok: recipe binder", "/Author": "Recipe cards"})
    w.page_mode = "/UseOutlines"
    with open(OUT, "wb") as f:
        w.write(f)
    return OUT


if __name__ == "__main__":
    print(build(), len(PdfReader(OUT).pages), "pages")
