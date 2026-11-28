"""Render docs/social-preview.png (1280x640) for GitHub's social card. Not part of CI: run by hand,
then upload it in Settings > Social preview. Needs Pillow."""
import os
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
FONT = os.path.join(ROOT, "recipes", "fonts", "NotoSansSC-Regular.ttf")
DARK, ACCENT, LIGHT, MUTED = "#2E2A26", "#9C4A1A", "#F3EDE5", "#5A5248"
CARDS = ["mapo-tofu", "chicken-fried-rice", "weeping-tiger", "kung-pao-chicken"]


def font(size):
    return ImageFont.truetype(FONT, size)


def main():
    im = Image.new("RGB", (1280, 640), LIGHT)
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 18, 640], fill=ACCENT)
    d.text((70, 90), "I am learning", font=font(92), fill=DARK)
    d.text((70, 196), "to wok", font=font(92), fill=ACCENT)
    d.text((72, 330), "Printable one-page Chinese", font=font(36), fill=MUTED)
    d.text((72, 376), "home-cooking cards. Metric.", font=font(36), fill=MUTED)
    d.text((72, 422), "For 1, 2, 3 or 4 people.", font=font(36), fill=MUTED)
    x = 72
    for label in ("12 cards", "A4", "CC BY 4.0"):
        w = int(d.textlength(label, font=font(26))) + 40
        d.rounded_rectangle([x, 520, x + w, 574], radius=27, outline=ACCENT, width=3)
        d.text((x + 20, 530), label, font=font(26), fill=ACCENT)
        x += w + 16
    # fanned card thumbnails on the right
    for i, slug in enumerate(CARDS):
        th = Image.open(os.path.join(ROOT, "docs", "previews", slug + ".png")).convert("RGB")
        th = th.resize((300, int(300 * th.height / th.width)))
        th = ImageOps_border(th)
        th = th.rotate(8 - 5 * i, expand=True, resample=Image.BICUBIC, fillcolor=LIGHT)
        shadow = Image.new("RGBA", th.size, (0, 0, 0, 0))
        im.paste(th, (690 + i * 120, 70 + (i % 2) * 70))
    out = os.path.join(ROOT, "docs", "social-preview.png")
    im.save(out, optimize=True)
    print(out)


def ImageOps_border(img):
    from PIL import ImageOps
    return ImageOps.expand(img, border=2, fill="#C9BCA9")


if __name__ == "__main__":
    main()
