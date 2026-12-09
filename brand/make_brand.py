"""Generate the Ruin & Revenue brand assets from code.

Outputs (in brand/out/):
- avatar_800.png      channel profile picture (YouTube shows it as a circle)
- banner_2560x1440.png channel banner; all text sits inside YouTube's 1546x423 safe area
- watermark_150.png   video watermark (YouTube "branding" setting)
- wordmark.png        horizontal logo on transparent background, for videos and documents

Fonts: Lora (wordmark) and Inter (supporting text), both SIL Open Font License.
Run: python3 brand/make_brand.py
"""

from pathlib import Path

import cairosvg
from PIL import ImageFont

OUT = Path(__file__).resolve().parent / "out"
LORA = "/usr/share/fonts/truetype/google-fonts/Lora-Variable.ttf"


def text_width(text, size, weight=700):
    """Width of a Lora string in px. Used to centre text with text-anchor="start",
    because the SVG renderer mis-centres text that contains coloured <tspan>s."""
    font = ImageFont.truetype(LORA, size)
    font.set_variation_by_axes([weight])
    return font.getlength(text)


def centred_x(center, text, size, weight=700):
    return center - text_width(text, size, weight) / 2

# Palette (approved 2026-12-10, "ink and amber")
DEEP_INK = "#042C53"   # backgrounds
INK = "#0C447C"        # primary brand blue
AMBER = "#EF9F27"      # accent: annotations, key numbers
CREAM = "#F1EFE8"      # text on dark
GRID = "#1A4F85"       # faint chart grid on deep ink

# The signature line: a rise, a peak (annotated) and a fall.
# Points are in a 0..100 x 0..100 box, y down.
LINE = [(0, 78), (14, 70), (26, 58), (38, 44), (50, 30), (58, 18), (64, 22), (72, 46), (82, 70), (100, 88)]
PEAK = (58, 18)


def line_path(x0, y0, w, h):
    pts = [f"{x0 + x / 100 * w:.1f},{y0 + y / 100 * h:.1f}" for x, y in LINE]
    return "M" + " L".join(pts)


def peak_xy(x0, y0, w, h):
    return x0 + PEAK[0] / 100 * w, y0 + PEAK[1] / 100 * h


def avatar_svg(size=800):
    x0, y0, w, h = 150, 210, 500, 300
    px, py = peak_xy(x0, y0, w, h)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 800 800">
  <rect width="800" height="800" fill="{DEEP_INK}"/>
  <path d="{line_path(x0, y0, w, h)}" fill="none" stroke="{CREAM}" stroke-width="26" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="{px:.1f}" cy="{py:.1f}" r="52" fill="none" stroke="{AMBER}" stroke-width="16"/>
  <text x="{centred_x(400, 'R&R', 120):.1f}" y="640" font-family="Lora" font-weight="700" font-size="120" fill="{CREAM}">R<tspan fill="{AMBER}">&amp;</tspan>R</text>
</svg>"""


def banner_svg():
    W, H = 2560, 1440
    # Safe area for all devices: 1546x423, centred.
    sx, sy = (W - 1546) / 2, (H - 423) / 2
    grid = "".join(
        f'<line x1="0" y1="{y}" x2="{W}" y2="{y}" stroke="{GRID}" stroke-width="2"/>' for y in range(160, H, 160)
    )
    # Banner line runs under the text block and peaks to the right of it, so it never crosses the words.
    pts = [(0, 1330), (500, 1270), (900, 1220), (1300, 1170), (1700, 1080), (2000, 900), (2250, 600), (2400, 760), (2560, 1060)]
    path = "M" + " L".join(f"{x},{y}" for x, y in pts)
    title = "Ruin & Revenue"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
  <rect width="{W}" height="{H}" fill="{DEEP_INK}"/>
  {grid}
  <path d="{path}" fill="none" stroke="{INK}" stroke-width="22" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="2250" cy="600" r="70" fill="none" stroke="{AMBER}" stroke-width="10"/>
  <text x="{centred_x(W / 2, title, 150):.1f}" y="{sy + 215}" xml:space="preserve" font-family="Lora" font-weight="700" font-size="150" fill="{CREAM}">Ruin <tspan fill="{AMBER}">&amp;</tspan> Revenue</text>
  <text x="{W / 2}" y="{sy + 300}" text-anchor="middle" font-family="Inter" font-weight="500" font-size="52" fill="{CREAM}" fill-opacity="0.85">The numbers behind the business</text>
  <text x="{W / 2}" y="{sy + 380}" text-anchor="middle" font-family="Inter" font-weight="400" font-size="40" letter-spacing="4" fill="{AMBER}">NEW CASE STUDY EVERY WEEK</text>
</svg>"""


def watermark_svg(size=150):
    x0, y0, w, h = 22, 34, 106, 70
    px, py = peak_xy(x0, y0, w, h)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 150 150">
  <circle cx="75" cy="75" r="73" fill="{DEEP_INK}" fill-opacity="0.9"/>
  <path d="{line_path(x0, y0, w, h)}" fill="none" stroke="{CREAM}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="{px:.1f}" cy="{py:.1f}" r="12" fill="none" stroke="{AMBER}" stroke-width="4"/>
  <text x="{centred_x(75, 'R&R', 24):.1f}" y="128" font-family="Lora" font-weight="700" font-size="24" fill="{CREAM}">R<tspan fill="{AMBER}">&amp;</tspan>R</text>
</svg>"""


def wordmark_svg():
    x0, y0, w, h = 20, 40, 150, 100
    px, py = peak_xy(x0, y0, w, h)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1400" height="180" viewBox="0 0 1400 180">
  <path d="{line_path(x0, y0, w, h)}" fill="none" stroke="{INK}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="{px:.1f}" cy="{py:.1f}" r="16" fill="none" stroke="{AMBER}" stroke-width="6"/>
  <text x="200" y="122" font-family="Lora" font-weight="700" font-size="104" fill="{INK}">Ruin <tspan fill="{AMBER}">&amp;</tspan> Revenue</text>
</svg>"""


def main():
    OUT.mkdir(exist_ok=True)
    jobs = {
        "avatar_800.png": avatar_svg(),
        "banner_2560x1440.png": banner_svg(),
        "watermark_150.png": watermark_svg(),
        "wordmark.png": wordmark_svg(),
    }
    for name, svg in jobs.items():
        cairosvg.svg2png(bytestring=svg.encode("utf-8"), write_to=str(OUT / name))
        print("wrote", OUT / name)


if __name__ == "__main__":
    main()
