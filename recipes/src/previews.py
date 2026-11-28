"""Render a PNG thumbnail of page 1 of each PDF into docs/previews/ (needs poppler's pdftoppm).
Run: python recipes/src/previews.py"""
import glob
import os
import subprocess

import card_common as cc

OUT = os.path.abspath(os.path.join(cc.OUT_DIR, "..", "docs", "previews"))


def build():
    os.makedirs(OUT, exist_ok=True)
    for pdf in sorted(glob.glob(os.path.join(cc.OUT_DIR, "*.pdf"))):
        slug = os.path.basename(pdf)[:-4]
        if slug == "recipe-binder":
            continue
        subprocess.run(["pdftoppm", "-f", "1", "-l", "1", "-scale-to-x", "420", "-scale-to-y", "-1",
                        "-png", "-singlefile", pdf, os.path.join(OUT, slug)], check=True)
    return OUT


if __name__ == "__main__":
    print(build())
