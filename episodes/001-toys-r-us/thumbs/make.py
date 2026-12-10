"""Episode 001 thumbnails: composite brand text onto AI-generated backgrounds.

Backgrounds: Gemini-generated images in src/ (commercial use allowed).
Numbers used: $4.9B debt at Chapter 11 = fact F017.
Output: out/A_debt.png, out/B_closing.png, out/C_split.png (1280x720) + mobile preview.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageFont

HERE = Path(__file__).parent
SRC, OUT = HERE / "src", HERE / "out"
OUT.mkdir(exist_ok=True)
W, H = 1280, 720
ANTON = "/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf"
AMBER, CREAM, NIGHT = (255, 182, 72), (246, 243, 236), (2, 18, 38)


def font(size):
    return ImageFont.truetype(ANTON, size)


def load(name, box):
    """Crop box (in source pixels, 16:9) and resize to 1280x720."""
    return Image.open(SRC / name).convert("RGB").crop(box).resize((W, H), Image.LANCZOS)


def grade(im, contrast=1.12, color=1.15, bright=1.0):
    im = ImageEnhance.Contrast(im).enhance(contrast)
    im = ImageEnhance.Color(im).enhance(color)
    return ImageEnhance.Brightness(im).enhance(bright)


def radial(size, cx, cy, rx, ry, blur=120):
    m = Image.new("L", size, 0)
    ImageDraw.Draw(m).ellipse((cx - rx, cy - ry, cx + rx, cy + ry), fill=255)
    return m.filter(ImageFilter.GaussianBlur(blur))


def lift(im, cx, cy, rx, ry, amount=1.35):
    """Brighten the subject so it reads at phone size."""
    return Image.composite(ImageEnhance.Brightness(im).enhance(amount), im, radial(im.size, cx, cy, rx, ry))


def vignette(im, strength=0.55):
    dark = Image.new("RGB", im.size, NIGHT)
    mask = Image.eval(radial(im.size, W // 2, H // 2, int(W * 0.62), int(H * 0.7), 160), lambda v: 255 - v)
    mask = Image.eval(mask, lambda v: int(v * strength))
    return Image.composite(dark, im, mask)


def side_shade(im, x0, x1, alpha=170):
    """Darken a band (for text) with a soft horizontal gradient."""
    shade = Image.new("L", im.size, 0)
    d = ImageDraw.Draw(shade)
    for x in range(W):
        if x <= x0:
            a = alpha
        elif x >= x1:
            a = 0
        else:
            a = int(alpha * (1 - (x - x0) / (x1 - x0)) ** 1.6)
        d.line([(x, 0), (x, H)], fill=a)
    return Image.composite(Image.new("RGB", im.size, NIGHT), im, shade)


def text(im, xy, s, size, fill, stroke=6, shadow=14, anchor="la", tracking=0):
    """Heavy outlined text with a soft drop shadow (the genre standard)."""
    f = font(size)
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).text((xy[0] + 6, xy[1] + 8), s, font=f, fill=(0, 0, 0, 230),
                            stroke_width=stroke + 4, stroke_fill=(0, 0, 0, 230), anchor=anchor)
    sh = sh.filter(ImageFilter.GaussianBlur(shadow))
    base = im.convert("RGBA")
    base.alpha_composite(sh)
    ImageDraw.Draw(base).text(xy, s, font=f, fill=fill, stroke_width=stroke,
                              stroke_fill=NIGHT, anchor=anchor)
    return base.convert("RGB")


def pill(im, xy, s, size, bg=(214, 40, 40), fg=CREAM, pad=(18, 8)):
    f = font(size)
    d = ImageDraw.Draw(im)
    l, t, r, b = d.textbbox(xy, s, font=f)
    d.rounded_rectangle((l - pad[0], t - pad[1], r + pad[0], b + pad[1]), radius=8, fill=bg)
    d.text(xy, s, font=f, fill=fg)
    return im


# ---------- A: debt ball (primary: carries the episode's thesis) ----------
def make_a():
    im = load("debt.jpg", (70, 18, 1334, 729))           # slight zoom: subjects larger on phones
    im = grade(im, 1.15, 1.2)
    im = lift(im, 600, 470, 260, 170, 1.4)                # wagon
    im = lift(im, 1060, 470, 230, 210, 1.25)              # ball
    im = side_shade(im, 300, 640, 150)
    im = vignette(im, 0.45)
    im = text(im, (52, 70), "TOYS R US", 92, CREAM, stroke=5)
    im = text(im, (44, 165), "$4.9B", 215, AMBER, stroke=8, shadow=18)  # F017; the ball already says DEBT
    return im


def clean_closing():
    """Inpaint the AI-invented store sign (fake brand) and soften garbled poster text."""
    import cv2, numpy as np
    im = cv2.imread(str(SRC / "closing.jpg"))
    hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV).astype(int)
    h, s, v = hsv[..., 0], hsv[..., 1], hsv[..., 2]
    yy, xx = np.mgrid[0:im.shape[0], 0:im.shape[1]]
    zone = (xx >= 598) & (xx <= 872) & (yy >= 150) & (yy <= 322) & (yy > 252 - 0.311 * (xx - 580))
    neon = ((s > 95) & (v > 120)) | (((h < 90) | (h > 135)) & (s > 60) & (v > 95)) | ((v > 200) & (s < 80))
    mask = cv2.dilate((neon & zone).astype(np.uint8) * 255, np.ones((7, 7), np.uint8), iterations=2)
    mask &= zone.astype(np.uint8) * 255
    out = cv2.inpaint(im, mask, 7, cv2.INPAINT_TELEA)
    m3 = (cv2.GaussianBlur(mask, (15, 15), 0) / 255.0)[..., None]
    out = np.clip(out + np.random.default_rng(1).normal(0, 6, out.shape) * m3, 0, 255).astype(np.uint8)
    for x0, y0, x1, y1 in [(1000, 440, 1170, 520), (870, 420, 945, 500), (630, 430, 690, 500)]:
        out[y0:y1, x0:x1] = cv2.GaussianBlur(out[y0:y1, x0:x1], (0, 0), 3)
    return Image.fromarray(cv2.cvtColor(out, cv2.COLOR_BGR2RGB))


# ---------- B: closing store (genre-native, nostalgia click) ----------
def make_b():
    src = clean_closing()  # invented "Toy of Toys" sign removed, garbled posters softened
    im = src.crop((0, 0, 1344, 756)).resize((W, H), Image.LANCZOS)
    im = grade(im, 1.12, 1.2)
    im = lift(im, 830, 360, 330, 150, 1.15)
    im = side_shade(im, 280, 620, 150)
    im = vignette(im, 0.4)
    im = text(im, (48, 60), "TOYS R US", 112, CREAM, stroke=6)
    im = text(im, (48, 190), "NOT JUST", 120, AMBER, stroke=7)
    im = text(im, (48, 320), "AMAZON", 120, AMBER, stroke=7)
    return im


# ---------- C: then vs now ----------
def make_c():
    im = load("split.jpg", (0, 0, 1344, 756))
    im = grade(im, 1.1, 1.15)
    im = vignette(im, 0.35)
    band = Image.new("L", im.size, 0)
    ImageDraw.Draw(band).rectangle((0, 250, W, 470), fill=150)
    im = Image.composite(Image.new("RGB", im.size, NIGHT), im, band.filter(ImageFilter.GaussianBlur(40)))
    im = text(im, (W // 2, 360), "WHAT HAPPENED?", 150, CREAM, stroke=8, anchor="mm")
    im = text(im, (W // 2, 230), "TOYS R US", 90, AMBER, stroke=6, anchor="mm")
    return im


if __name__ == "__main__":
    outs = {"A_debt": make_a(), "B_closing": make_b(), "C_split": make_c()}
    for k, im in outs.items():
        im.save(OUT / f"{k}.png")
    # Phone-size check: three thumbnails at 320x180 on YouTube's dark feed colour.
    sheet = Image.new("RGB", (3 * 320 + 4 * 20, 180 + 40), (15, 15, 15))
    for i, im in enumerate(outs.values()):
        sheet.paste(im.resize((320, 180), Image.LANCZOS), (20 + i * 340, 20))
    sheet.save(OUT / "mobile_check.png")
    print("ok")
