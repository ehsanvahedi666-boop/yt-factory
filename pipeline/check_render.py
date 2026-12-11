#!/usr/bin/env python3
"""Check EVERY frame of a render for corrupted frames and one-frame flashes. Usage: check_render.py video.mp4
Exit 1 on any problem. Lesson from ep001 hook v1: a 2-worker render produced tiled/garbled frames that spot checks missed."""
import subprocess, sys, numpy as np
v = sys.argv[1]
raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", v, "-vf", "scale=320:180,format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout
a = np.frombuffer(raw, np.uint8).reshape(-1, 180, 320).astype(np.float32)
m = a.mean((1, 2)); j = np.diff(m)
def corr(x, y):
    x = x - x.mean(); y = y - y.mean(); return float((x * y).sum() / (np.sqrt((x * x).sum() * (y * y).sum()) + 1e-9))
cand = [i + 1 for i in range(len(j) - 1) if abs(j[i]) > 4 and abs(j[i + 1]) > 4 and np.sign(j[i]) != np.sign(j[i + 1]) and abs(j[i] + j[i + 1]) < 0.5 * abs(j[i])]
# a designed dip (fade through dark) keeps the picture's structure; a corrupted frame does not
flash = [i for i in cand if corr(a[i], (a[i - 1] + a[i + 1]) / 2) < 0.9]
tiled = [i for i, f in enumerate(a) if f.std() > 12 and np.abs(f[60:120, 107:214] - f[:60, :107]).mean() < 2 and np.abs(f[:60, 107:214] - f[:60, :107]).mean() < 2]
print(f"{len(a)} frames checked; one-frame flashes: {flash or 'none'}; tiled/corrupt frames: {tiled or 'none'}")
sys.exit(1 if flash or tiled else 0)
