"""Animated brand bar chart: horizontal bars grow, values count up, then an amber callout.

Prototype of the chart engine (PIL frames piped to ffmpeg). Data comes from a JSON spec so the
same renderer serves every episode.

Usage: python pipeline/charts/bar_compare.py spec.json out.mp4
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1920, 1080, 30
DEEP_INK, INK, AMBER, CREAM, GRID = "#042C53", "#0C447C", "#EF9F27", "#F1EFE8", "#1A4F85"
BLUE = "#378ADD"
MUTED = "#B5D4F4"
COLOURS = {"cream": CREAM, "amber": AMBER, "blue": BLUE}

LORA = "/usr/share/fonts/truetype/google-fonts/Lora-Variable.ttf"
INTER = "/usr/share/fonts/opentype/inter/Inter-{}.otf"


def lora(size: int) -> ImageFont.FreeTypeFont:
    font = ImageFont.truetype(LORA, size)
    font.set_variation_by_axes([700])
    return font


def inter(size: int, weight: str = "Regular") -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(INTER.format(weight), size)


def ease_out(t: float) -> float:
    t = max(0.0, min(1.0, t))
    return 1 - (1 - t) ** 3


def render(spec: dict, out: Path) -> None:
    bars = spec["bars"]
    vmax = spec.get("max", max(b["value"] for b in bars) * 1.08)
    seconds = spec.get("seconds", 7)
    frames = int(seconds * FPS)

    f_title, f_sub = lora(64), inter(30)
    f_label, f_value = inter(38, "Medium"), inter(44, "SemiBold")
    f_call, f_src = inter(40, "SemiBold"), inter(24)

    left, right = 160, W - 260
    top, gap, bar_h = 330, 190, 74

    proc = subprocess.Popen(
        ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
         "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast",
         "-crf", "18", "-pix_fmt", "yuv420p", str(out)],
        stdin=subprocess.PIPE,
    )
    for i in range(frames):
        t = i / FPS
        img = Image.new("RGB", (W, H), DEEP_INK)
        d = ImageDraw.Draw(img)
        a = ease_out(t / 0.6)
        d.text((left, 110), spec["title"], font=f_title, fill=CREAM)
        d.text((left, 200), spec["subtitle"], font=f_sub, fill=MUTED)
        for gx in range(5):
            x = left + (right - left) * gx / 4
            d.line([(x, top - 30), (x, top + gap * len(bars) - 60)], fill=GRID, width=2)

        for k, b in enumerate(bars):
            start = 0.5 + 0.45 * k
            p = ease_out((t - start) / 1.4)
            y = top + k * gap
            colour = COLOURS[b.get("colour", "cream")]
            if t >= start:
                d.text((left, y - 10), b["label"], font=f_label, fill=colour if b.get("colour") == "amber" else CREAM)
                width = (right - left) * (b["value"] / vmax) * p
                d.rounded_rectangle([left, y + 46, left + max(width, 4), y + 46 + bar_h], radius=6, fill=colour)
                val = f"${round(b['value'] * p):,}M"
                d.text((left + width + 24, y + 52), val, font=f_value, fill=colour)

        call = spec.get("callout")
        if call:
            p = ease_out((t - call["at"]) / 0.5)
            if p > 0:
                x = left + (right - left) * (call["x_value"] / vmax)
                y0 = top + 46 - 18
                y1 = top + gap + 46 + bar_h + 18
                d.line([(x, y0), (x, y0 + (y1 - y0) * p)], fill=AMBER, width=6)
                if p >= 1:
                    d.text((x + 28, top + 46 + bar_h + 22), call["gap_label"], font=f_value, fill=AMBER)
                    d.text((left, top + gap * len(bars) - 20), call["text"], font=f_call, fill=AMBER)
        d.text((left, H - 80), spec["source"], font=f_src, fill=MUTED)
        proc.stdin.write(img.tobytes())
    proc.stdin.close()
    proc.wait()
    if proc.returncode:
        raise SystemExit(f"ffmpeg failed with {proc.returncode}")


if __name__ == "__main__":
    spec_path, out_path = Path(sys.argv[1]), Path(sys.argv[2])
    render(json.loads(spec_path.read_text(encoding="utf-8")), out_path)
