"""Episode 001 thumbnails v2: real, freely licensed Wikimedia Commons photos.

Concept: a liquidation-sale price tag whose "price" is the debt: $4.9B (fact F017).
Photo credits and licences must be listed in the description before publishing.
  real_auburn.jpg  - closing store, Auburn MA, 24 Jun 2018 (Commons, author JJBers)
  real_ghost.jpg   - store after its sign was removed (Commons; author to confirm)
Output: out/R1_auburn.png, out/R2_ghost.png, out/mobile_check_v2.png
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageFont

HERE = Path(__file__).parent
SRC, OUT = HERE / "src", HERE / "out"
W, H = 1280, 720
ANTON = "/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf"
YELLOW, RED, BLACK, NIGHT = (255, 222, 0), (214, 28, 36), (18, 18, 18), (2, 18, 38)


def f(size):
    return ImageFont.truetype(ANTON, size)


def crop16x9(im, x0, y0, width):
    return im.crop((x0, y0, x0 + width, y0 + round(width * 9 / 16))).resize((W, H), Image.LANCZOS)


def grade(im, contrast=1.1, color=1.12, bright=1.0):
    im = ImageEnhance.Contrast(im).enhance(contrast)
    im = ImageEnhance.Color(im).enhance(color)
    return ImageEnhance.Brightness(im).enhance(bright)


def vignette(im, strength=0.5, cx=W // 2, cy=H // 2):
    m = Image.new("L", im.size, 0)
    ImageDraw.Draw(m).ellipse((cx - W * 0.62, cy - H * 0.72, cx + W * 0.62, cy + H * 0.72), fill=255)
    m = m.filter(ImageFilter.GaussianBlur(170))
    m = Image.eval(m, lambda v: int((255 - v) * strength))
    return Image.composite(Image.new("RGB", im.size, NIGHT), im, m)


def sky_darken(im, until_y, alpha=150):
    """Graduated filter on the sky, the way a photographer would darken it."""
    m = Image.new("L", im.size, 0)
    d = ImageDraw.Draw(m)
    for y in range(until_y):
        d.line([(0, y), (W, y)], fill=int(alpha * (1 - y / until_y) ** 1.3))
    return Image.composite(Image.new("RGB", im.size, NIGHT), im, m)


def price_tag(scale=1.0, angle=-9):
    """Liquidation-sale tag in the same yellow/red/black as the store's own posters."""
    tw, th = int(560 * scale), int(330 * scale)
    pad = int(60 * scale)
    tag = Image.new("RGBA", (tw + 2 * pad, th + 2 * pad), (0, 0, 0, 0))
    d = ImageDraw.Draw(tag)
    nx = int(90 * scale)                                   # notch depth (tag points left)
    x0, y0, x1, y1 = pad, pad, pad + tw, pad + th
    shape = [(x0 + nx, y0), (x1, y0), (x1, y1), (x0 + nx, y1), (x0, (y0 + y1) // 2)]
    d.polygon(shape, fill=YELLOW, outline=BLACK, width=max(3, int(6 * scale)))
    hr = int(16 * scale)                                   # eyelet
    hx, hy = x0 + int(60 * scale), (y0 + y1) // 2
    d.ellipse((hx - hr - 6, hy - hr - 6, hx + hr + 6, hy + hr + 6), fill=(235, 235, 235), outline=BLACK, width=3)
    d.ellipse((hx - hr, hy - hr, hx + hr, hy + hr), fill=(0, 0, 0, 0))
    band_y = y1 - int(92 * scale)                           # red band like the store posters
    d.polygon([(x0 + nx + int(18 * scale), band_y), (x1 - int(14 * scale), band_y),
               (x1 - int(14 * scale), y1 - int(14 * scale)), (x0 + nx + int(18 * scale), y1 - int(14 * scale))], fill=RED)
    cx = (x0 + nx + x1) // 2 + int(10 * scale)
    d.text((cx, y0 + int(118 * scale)), "$4.9B", font=f(int(200 * scale)), fill=RED,
           stroke_width=max(2, int(5 * scale)), stroke_fill=BLACK, anchor="mm")
    d.text((cx, band_y + int(45 * scale)), "IN DEBT", font=f(int(70 * scale)), fill=YELLOW, anchor="mm")
    # paper shading so the tag reads as an object, not clip-art
    shade = Image.new("L", tag.size, 0)
    ImageDraw.Draw(shade).rectangle((0, int(tag.size[1] * 0.55), tag.size[0], tag.size[1]), fill=60)
    shade = shade.filter(ImageFilter.GaussianBlur(40))
    dark = Image.new("RGBA", tag.size, (0, 0, 0, 255))
    dark.putalpha(Image.composite(shade, Image.new("L", tag.size, 0), tag.split()[-1]))
    tag.alpha_composite(dark)
    tag = tag.rotate(angle, resample=Image.BICUBIC, expand=True)
    return tag


def place(im, tag, xy, string_to=None):
    base = im.convert("RGBA")
    if string_to:                                          # string from a nail to the eyelet
        d = ImageDraw.Draw(base)
        d.line([string_to, (xy[0] + int(tag.size[0] * 0.13), xy[1] + int(tag.size[1] * 0.52))],
               fill=(30, 30, 30, 255), width=4)
        d.ellipse((string_to[0] - 7, string_to[1] - 7, string_to[0] + 7, string_to[1] + 7), fill=(60, 60, 60, 255))
    alpha = tag.split()[-1]
    sh = Image.new("RGBA", tag.size, (0, 0, 0, 0))
    sh.putalpha(alpha.point(lambda v: int(v * 0.75)))
    sh = sh.filter(ImageFilter.GaussianBlur(16))
    base.alpha_composite(sh, (xy[0] + 14, xy[1] + 20))
    base.alpha_composite(tag, xy)
    return base.convert("RGB")


def r1_auburn():
    im = crop16x9(Image.open(SRC / "real_auburn.jpg").convert("RGB"), 250, 360, 1670)
    im = grade(im, 1.12, 1.18, 0.97)
    im = sky_darken(im, 200, 110)
    im = vignette(im, 0.4, cx=W // 2 + 120, cy=H // 2 - 40)
    tag = price_tag(0.74, angle=-8)
    return place(im, tag, (150, 345))


def r2_ghost():
    im = crop16x9(Image.open(SRC / "real_ghost.jpg").convert("RGB"), 470, 200, 1300)
    im = grade(im, 1.15, 1.1, 0.95)
    im = sky_darken(im, 150, 200)
    im = vignette(im, 0.5, cx=W // 2 + 60, cy=H // 2 - 30)
    tag = price_tag(0.74, angle=-7)
    return place(im, tag, (30, 375))


if __name__ == "__main__":
    outs = {"R1_auburn": r1_auburn(), "R2_ghost": r2_ghost()}
    for k, im in outs.items():
        im.save(OUT / f"{k}.png")
    sheet = Image.new("RGB", (2 * 360 + 3 * 20, 202 + 40), (15, 15, 15))
    for i, im in enumerate(outs.values()):
        sheet.paste(im.resize((360, 202), Image.LANCZOS), (20 + i * 380, 20))
    sheet.save(OUT / "mobile_check_v2.png")
    print("ok")
