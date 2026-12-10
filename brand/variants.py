"""Alternative logo and banner concepts, for comparison with the current brand (A).

B "Monogram": R&R monogram over a rise-and-fall bar row.
C "Ledger":   an annual-report page with one number highlighted in amber.
Writes brand/out/variants/{b,c}_{avatar,banner}.png and compare.png.
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parent / "out" / "variants"
DEEP_INK, INK, AMBER, CREAM, GRID = "#042C53", "#0C447C", "#EF9F27", "#F1EFE8", "#1A4F85"
MUTED = "#B5D4F4"
LORA = "/usr/share/fonts/truetype/google-fonts/Lora-Variable.ttf"
INTER = "/usr/share/fonts/opentype/inter/Inter-{}.otf"
SS = 2  # supersampling


def lora(size, weight=700):
    f = ImageFont.truetype(LORA, size * SS)
    f.set_variation_by_axes([weight])
    return f


def inter(size, weight="Medium"):
    return ImageFont.truetype(INTER.format(weight), size * SS)


def canvas(w, h):
    img = Image.new("RGB", (w * SS, h * SS), DEEP_INK)
    return img, ImageDraw.Draw(img)


def done(img, w, h):
    return img.resize((w, h), Image.LANCZOS)


def s(v):
    return v * SS


def centre_text(d, cx, y, parts, font):
    """parts: list of (text, colour); drawn as one line centred on cx."""
    total = sum(d.textlength(t, font=font) for t, _ in parts)
    x = s(cx) - total / 2
    for t, c in parts:
        d.text((x, s(y)), t, font=font, fill=c)
        x += d.textlength(t, font=font)


BARS = [0.35, 0.55, 0.78, 1.0, 0.62, 0.30]  # rise, peak, fall


def bars(d, x0, y_base, width, height, colour=CREAM, last=AMBER, gap_ratio=0.35):
    n = len(BARS)
    bw = width / (n + (n - 1) * gap_ratio)
    for i, v in enumerate(BARS):
        x = x0 + i * bw * (1 + gap_ratio)
        d.rounded_rectangle([s(x), s(y_base - v * height), s(x + bw), s(y_base)], radius=s(bw * 0.18),
                            fill=last if i == n - 1 else colour)


def avatar_b():
    img, d = canvas(800, 800)
    centre_text(d, 400, 150, [("R", CREAM), ("&", AMBER), ("R", CREAM)], lora(230))
    bars(d, 245, 640, 310, 130)
    return done(img, 800, 800)


def banner_b():
    img, d = canvas(2560, 1440)
    for i in range(14):
        x = 1880 + i * 44
        v = [0.3, 0.38, 0.5, 0.6, 0.72, 0.85, 1.0, 0.9, 0.7, 0.55, 0.42, 0.32, 0.26, 0.2][i]
        d.rounded_rectangle([s(x), s(980 - v * 330), s(x + 30), s(980)], radius=s(5),
                            fill=AMBER if i == 6 else GRID)
    centre_text(d, 1280, 560, [("Ruin ", CREAM), ("& ", AMBER), ("Revenue", CREAM)], lora(120))
    centre_text(d, 1280, 735, [("The numbers behind the business", MUTED)], inter(48, "Regular"))
    centre_text(d, 1280, 815, [("NEW CASE STUDY EVERY WEEK", AMBER)], inter(34, "SemiBold"))
    return done(img, 2560, 1440)


def avatar_c():
    img, d = canvas(800, 800)
    d.rounded_rectangle([s(230), s(150), s(570), s(650)], radius=s(26), fill=CREAM)
    for k, y in enumerate((230, 300, 370, 510, 580)):
        d.rounded_rectangle([s(280), s(y), s(520 if k % 2 else 470), s(y + 22)], radius=s(11), fill="#B4B2A9")
    d.rounded_rectangle([s(262), s(422), s(538), s(486)], radius=s(12), fill=AMBER)
    d.rounded_rectangle([s(290), s(443), s(450), s(465)], radius=s(11), fill=DEEP_INK)
    return done(img, 800, 800)


def banner_c():
    img, d = canvas(2560, 1440)
    f = inter(30, "Regular")
    rows = ["12,361", "11,802", "11,540", "  (292)", "  (130)", "    (36)", "   4,642", "     252", "     457"]
    for i, y in enumerate(range(470, 1000, 62)):
        d.line([s(80), s(y + 46), s(2480), s(y + 46)], fill=GRID, width=s(2))
        for col, x in enumerate((140, 420, 2020, 2300)):
            d.text((s(x), s(y)), rows[(i + col * 3) % len(rows)], font=f, fill=GRID)
    d.rounded_rectangle([s(2280), s(650), s(2445), s(702)], radius=s(8), outline=AMBER, width=s(5))
    d.rectangle([s(700), s(500), s(1860), s(940)], fill=DEEP_INK)
    centre_text(d, 1280, 560, [("Ruin ", CREAM), ("& ", AMBER), ("Revenue", CREAM)], lora(120))
    centre_text(d, 1280, 735, [("The numbers behind the business", MUTED)], inter(48, "Regular"))
    centre_text(d, 1280, 815, [("NEW CASE STUDY EVERY WEEK", AMBER)], inter(34, "SemiBold"))
    return done(img, 2560, 1440)


def circle(img, size):
    small = img.resize((size, size), Image.LANCZOS)
    mask = Image.new("L", (size * 4, size * 4), 0)
    ImageDraw.Draw(mask).ellipse([0, 0, size * 4, size * 4], fill=255)
    out = Image.new("RGB", (size, size), "#0F0F0F")
    out.paste(small, (0, 0), mask.resize((size, size), Image.LANCZOS))
    return out


def compare(rows):
    """One row per variant: big avatar, small avatar (as in comments), banner desktop crop."""
    W, H = 1700, 330 * len(rows) + 20
    sheet = Image.new("RGB", (W, H), "#0F0F0F")
    d = ImageDraw.Draw(sheet)
    lab = ImageFont.truetype(INTER.format("Bold"), 44)
    for r, (name, av, bn) in enumerate(rows):
        y = 20 + r * 330
        d.text((20, y + 120), name, font=lab, fill=CREAM)
        sheet.paste(circle(av, 260), (90, y + 15))
        sheet.paste(circle(av, 48), (370, y + 120))
        crop = bn.crop((0, 1440 // 2 - 423 // 2 - 120, 2560, 1440 // 2 + 423 // 2 + 120))
        crop = crop.resize((1240, int(crop.height * 1240 / 2560)), Image.LANCZOS)
        sheet.paste(crop, (440, y + 15 + (300 - crop.height) // 2))
    return sheet


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    cur_av = Image.open(OUT.parent / "avatar_800.png").convert("RGB")
    cur_bn = Image.open(OUT.parent / "banner_2560x1440.png").convert("RGB")
    made = {"b": (avatar_b(), banner_b()), "c": (avatar_c(), banner_c())}
    for k, (av, bn) in made.items():
        av.save(OUT / f"{k}_avatar.png")
        bn.save(OUT / f"{k}_banner.png")
    compare([("A", cur_av, cur_bn), ("B", *made["b"]), ("C", *made["c"])]).save(OUT / "compare.png")
    print("ok")
