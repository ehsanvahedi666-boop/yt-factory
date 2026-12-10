"""Shared brand style and video writer for the chart engine."""

from __future__ import annotations

import subprocess
from pathlib import Path

from PIL import Image, ImageFont

W, H, FPS = 1920, 1080, 30
DEEP_INK, INK, AMBER, CREAM, GRID = "#042C53", "#0C447C", "#EF9F27", "#F1EFE8", "#1A4F85"
BLUE, MUTED = "#378ADD", "#B5D4F4"
COLOURS = {"cream": CREAM, "amber": AMBER, "blue": BLUE, "grid": GRID}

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


def frame() -> Image.Image:
    return Image.new("RGB", (W, H), DEEP_INK)


class VideoWriter:
    """Pipe RGB frames to ffmpeg (H.264, veryfast)."""

    def __init__(self, out: Path):
        self.proc = subprocess.Popen(
            ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
             "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast",
             "-crf", "18", "-pix_fmt", "yuv420p", str(out)],
            stdin=subprocess.PIPE,
        )

    def write(self, img: Image.Image) -> None:
        self.proc.stdin.write(img.tobytes())

    def close(self) -> None:
        self.proc.stdin.close()
        if self.proc.wait():
            raise SystemExit("ffmpeg failed")


def header(d, spec, left=160):
    d.text((left, 110), spec["title"], font=lora(64), fill=CREAM)
    if spec.get("subtitle"):
        d.text((left, 200), spec["subtitle"], font=inter(30), fill=MUTED)
    if spec.get("source"):
        d.text((left, H - 80), spec["source"], font=inter(24), fill=MUTED)
