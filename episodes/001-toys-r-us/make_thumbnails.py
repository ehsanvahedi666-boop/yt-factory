"""Three thumbnail variants for episode 001, for YouTube's thumbnail A/B test.

Brand rules: deep ink background, cream text, amber only for the key number. Max 4 words.
No company logos and no third-party imagery. Output: visuals/thumb_{a,b,c}.png (1280x720).
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H = 1280, 720
DEEP_INK, INK, AMBER, CREAM, BLUE, GRID = "#042C53", "#0C447C", "#EF9F27", "#F1EFE8", "#378ADD", "#1A4F85"
OUT = Path(__file__).parent / "visuals"
LORA = "/usr/share/fonts/truetype/google-fonts/Lora-Variable.ttf"
INTER = "/usr/share/fonts/opentype/inter/Inter-{}.otf"


def lora(size):
    f = ImageFont.truetype(LORA, size)
    f.set_variation_by_axes([700])
    return f


def inter(size, weight="Bold"):
    return ImageFont.truetype(INTER.format(weight), size)


def base():
    img = Image.new("RGB", (W, H), DEEP_INK)
    d = ImageDraw.Draw(img)
    d.rectangle([0, H - 14, W, H], fill=AMBER)
    return img, d


def tag(d, text="TOYS \"R\" US"):
    f = inter(34, "Bold")
    w = d.textlength(text, font=f)
    d.rounded_rectangle([56, 52, 56 + w + 40, 112], radius=8, fill=CREAM)
    d.text((76, 60), text, font=f, fill=DEEP_INK)


def variant_a():
    """The two numbers."""
    img, d = base()
    tag(d)
    f_word, f_num = inter(96, "Bold"), inter(170, "ExtraBold")
    for y, word, num, colour in ((175, "MADE", "$460M", CREAM), (410, "PAID", "$457M", AMBER)):
        d.text((56, y + 52), word, font=f_word, fill=colour)
        d.text((56 + d.textlength(word + " ", font=f_word) + 10, y), num, font=f_num, fill=colour)
    return img


def variant_b():
    """The myth crossed out."""
    img, d = base()
    tag(d)
    f = inter(150, "ExtraBold")
    d.text((56, 170), "AMAZON?", font=f, fill=CREAM)
    w = d.textlength("AMAZON?", font=f)
    d.line([(46, 265), (56 + w + 10, 245)], fill=AMBER, width=22)
    d.text((56, 380), "THE DEBT.", font=inter(170, "ExtraBold"), fill=AMBER)
    return img


def variant_c():
    """The chart: two almost equal bars."""
    img, d = base()
    tag(d)
    d.text((56, 150), "99%", font=inter(220, "ExtraBold"), fill=AMBER)
    d.text((60, 395), "went to interest", font=lora(64), fill=CREAM)
    left, right = 640, 1210
    d.rounded_rectangle([left, 200, right, 300], radius=8, fill=CREAM)
    d.rounded_rectangle([left, 340, right - 4, 440], radius=8, fill=AMBER)
    d.line([(right + 6, 180), (right + 6, 460)], fill=AMBER, width=8)
    d.text((left, 150), "PROFIT", font=inter(40, "Bold"), fill=CREAM)
    d.text((left, 450), "INTEREST", font=inter(40, "Bold"), fill=AMBER)
    d.rounded_rectangle([56, 560, 56 + 360, 640], radius=8, outline=CREAM, width=3)
    d.text((80, 574), "Fiscal 2016", font=inter(44, "SemiBold"), fill=CREAM)
    return img


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for name, fn in {"a": variant_a, "b": variant_b, "c": variant_c}.items():
        fn().save(OUT / f"thumb_{name}.png", optimize=True)
    print("ok")
