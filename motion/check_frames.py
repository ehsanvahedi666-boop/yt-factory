"""Find broken frames in a rendered video: a frame that differs sharply from both neighbours
while the neighbours match each other (rendering glitches, tiling, flashes).
Usage: python check_frames.py video.mp4  -> prints suspicious frame numbers, exit 1 if any.
"""

import subprocess
import sys

import numpy as np

W, H = 160, 90
raw = subprocess.run(
    ["ffmpeg", "-loglevel", "error", "-i", sys.argv[1], "-vf", f"scale={W}:{H},format=gray", "-f", "rawvideo", "-"],
    capture_output=True, check=True,
).stdout
frames = np.frombuffer(raw, np.uint8).reshape(-1, H, W).astype(np.float32)
bad = []
for i in range(1, len(frames) - 1):
    a = np.abs(frames[i] - frames[i - 1]).mean()
    b = np.abs(frames[i] - frames[i + 1]).mean()
    n = np.abs(frames[i - 1] - frames[i + 1]).mean()
    if min(a, b) > 6 and n < 0.5 * min(a, b):
        bad.append((i, round(float(a), 1), round(float(b), 1), round(float(n), 1)))
print(f"{len(frames)} frames checked; suspicious: {bad if bad else 'none'}")
sys.exit(1 if bad else 0)
