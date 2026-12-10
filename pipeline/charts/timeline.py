"""Animated timeline: a line draws left to right; events pop in as cards above or below it.

Spec keys: title, subtitle, source, start, end, seconds, events [{year, label, sub?, colour?, side?}].
side is "up" (default) or "down"; level 1, 2, 3 stacks cards higher. Usage: python pipeline/charts/timeline.py spec.json out.mp4
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

from PIL import ImageDraw

sys.path.insert(0, str(Path(__file__).parent))
from style import COLOURS, CREAM, DEEP_INK, FPS, GRID, MUTED, W, VideoWriter, ease_out, frame, header, inter  # noqa: E402


def render(spec: dict, out: Path) -> None:
    left, right, y = 180, W - 180, 640
    a, b = spec["start"], spec["end"]
    seconds = spec.get("seconds", 9)
    draw_time = 1.6
    events = sorted(spec["events"], key=lambda e: e["year"])
    vw = VideoWriter(out)
    f_year, f_lab, f_sub = inter(34, "Bold"), inter(30, "SemiBold"), inter(24)

    def xpos(year):
        return left + (right - left) * (year - a) / (b - a)

    for i in range(int(seconds * FPS)):
        t = i / FPS
        img = frame()
        d = ImageDraw.Draw(img)
        header(d, spec)
        p = ease_out(t / draw_time)
        d.line([(left, y), (left + (right - left) * p, y)], fill=GRID, width=6)
        for yr in range(a, b + 1):
            if (yr - a) % max(1, (b - a) // 9) == 0 and xpos(yr) <= left + (right - left) * p:
                d.text((xpos(yr), y + 44), str(yr), font=inter(22), fill=MUTED, anchor="ms")
        for k, e in enumerate(events):
            start = draw_time + 0.2 + k * ((seconds - draw_time - 1.5) / max(1, len(events)))
            q = ease_out((t - start) / 0.5)
            if q <= 0:
                continue
            x = xpos(e["year"])
            colour = COLOURS[e.get("colour", "cream")]
            r = 14 * q
            d.ellipse([x - r, y - r, x + r, y + r], fill=colour)
            up = e.get("side", "up") == "up"
            stem = 150 + 135 * (e.get("level", 1) - 1)
            stem_end = y - stem if up else y + stem
            d.line([(x, y - 18 if up else y + 62), (x, y + (stem_end - y) * q)], fill=colour, width=3)
            if q >= 0.6:
                w = max(d.textlength(f"{e['year']}  ", font=f_year) + d.textlength(e["label"], font=f_lab), d.textlength(e.get("sub", ""), font=f_sub)) + 48
                bx = min(max(x - w / 2, 60), W - 60 - w)
                by = stem_end - 112 if up else stem_end
                d.rounded_rectangle([bx, by, bx + w, by + 112], radius=10, fill=DEEP_INK, outline=colour, width=3)
                d.text((bx + 24, by + 14), f"{e['year']}", font=f_year, fill=colour)
                d.text((bx + 24 + d.textlength(f"{e['year']}  ", font=f_year), by + 18), e["label"], font=f_lab, fill=CREAM)
                if e.get("sub"):
                    d.text((bx + 24, by + 66), e["sub"], font=f_sub, fill=MUTED)
        vw.write(img)
    vw.close()


if __name__ == "__main__":
    render(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")), Path(sys.argv[2]))
