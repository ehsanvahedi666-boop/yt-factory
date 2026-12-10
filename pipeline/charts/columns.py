"""Animated column chart: columns rise one by one with labels; optional finale that sums them.

Spec keys: title, subtitle, source, columns [{label, value, colour?, note?}], unit_prefix, unit_suffix,
max, seconds, total {at, label} (optional: columns slide into one stacked total column).
Usage: python pipeline/charts/columns.py spec.json out.mp4
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

from PIL import ImageDraw

sys.path.insert(0, str(Path(__file__).parent))
from style import AMBER, COLOURS, CREAM, FPS, GRID, H, MUTED, W, VideoWriter, ease_out, frame, header, inter  # noqa: E402


def fmt(spec, v):
    return f"{spec.get('unit_prefix', '$')}{round(v):,}{spec.get('unit_suffix', 'M')}"


def render(spec: dict, out: Path) -> None:
    cols = spec["columns"]
    vmax = spec.get("max", max(c["value"] for c in cols) * 1.15)
    seconds = spec.get("seconds", 8)
    left, right, base, top = 200, W - 200, 900, 330
    n = len(cols)
    slot = (right - left) / n
    cw = slot * 0.56
    total = spec.get("total")
    vw = VideoWriter(out)
    f_val, f_lab, f_note = inter(40, "SemiBold"), inter(32, "Medium"), inter(22)
    for i in range(int(seconds * FPS)):
        t = i / FPS
        img = frame()
        d = ImageDraw.Draw(img)
        header(d, spec)
        d.line([(left - 20, base), (right + 20, base)], fill=GRID, width=3)
        merge = ease_out((t - total["at"]) / 1.2) if total else 0.0
        stack_y = base
        for k, c in enumerate(cols):
            start = 0.4 + 0.45 * k
            p = ease_out((t - start) / 0.9)
            if p <= 0:
                continue
            colour = COLOURS[c.get("colour", "amber")]
            h = (base - top) * c["value"] / vmax * p
            x = left + slot * k + (slot - cw) / 2
            if merge > 0:
                # slide every column onto one stack in the centre
                tx = W / 2 - cw / 2
                th = (base - top) * c["value"] / (sum(cc["value"] for cc in cols) * 1.05)
                x = x + (tx - x) * merge
                h = h + (th - h) * merge
                y1 = base + (stack_y - base) * merge
                stack_y -= th
            else:
                y1 = base
            d.rectangle([x, y1 - h, x + cw, y1], fill=colour, outline="#042C53" if merge > 0 else None, width=3)
            if merge < 0.2:
                d.text((x + cw / 2, base - h - 18), fmt(spec, c["value"] * p), font=f_val, fill=CREAM, anchor="ms")
                d.text((x + cw / 2, base + 46), c["label"], font=f_lab, fill=MUTED, anchor="ms")
                if c.get("note"):
                    d.text((x + cw / 2, base + 82), c["note"], font=f_note, fill=MUTED, anchor="ms")
        if total and merge >= 1:
            s = sum(c["value"] for c in cols)
            d.text((W / 2 + cw / 2 + 40, top + 40), total["label"], font=inter(64, "Bold"), fill=AMBER)
            d.text((W / 2 + cw / 2 + 40, top + 125), f"= {fmt(spec, s)} (our arithmetic)", font=inter(32), fill=CREAM)
        vw.write(img)
    vw.close()


if __name__ == "__main__":
    render(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")), Path(sys.argv[2]))
