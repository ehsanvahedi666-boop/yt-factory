#!/usr/bin/env python3
"""Tame AI-voice breaths. WARNING (2026-12-11): the level-and-spectrum heuristic alone cut the "S" of a word
on a test file. Production use must pass word timestamps so only gaps BETWEEN words are touched.
Tame AI-voice breaths. Usage: breath_tamer.py IN.mp3 OUT.wav [--cut-lead] [--atten 14]
- Leading breath (noise before the first voiced frame) is removed, with a 12 ms fade-in.
- Inner breaths (noise-like, quiet frames between words) are turned down by --atten dB, not deleted,
  so the read keeps its natural rhythm. Prints what it changed."""
import argparse, subprocess, numpy as np

ap = argparse.ArgumentParser(); ap.add_argument("inp"); ap.add_argument("out")
ap.add_argument("--atten", type=float, default=14.0); a = ap.parse_args()
sr = 44100
raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", a.inp, "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"],
                     capture_output=True, check=True).stdout
x = np.frombuffer(raw, dtype=np.float32).copy()
hop, win = 441, 2048  # 10 ms hop
n = (len(x) - win) // hop
rms = np.empty(n); flat = np.empty(n)
w = np.hanning(win)
for i in range(n):
    s = x[i * hop:i * hop + win] * w
    m = np.abs(np.fft.rfft(s))[20:600] + 1e-9          # ~430 Hz to 13 kHz
    rms[i] = 20 * np.log10(np.sqrt(np.mean(s ** 2)) + 1e-9)
    flat[i] = np.exp(np.mean(np.log(m))) / np.mean(m)
voiced = (flat < 0.30) & (rms > -38)
breath = (flat > 0.38) & (rms > -52) & (rms < -26) & ~voiced
gain = np.ones(n)
i = 0; found = []
while i < n:
    if breath[i]:
        j = i
        while j < n and breath[j]: j += 1
        # a breath lasts at least 180 ms and touches a pause (silence just before or after);
        # shorter noise next to speech is a consonant (s, f, sh) and is left alone
        before = rms[max(0, i - 6):i]; after = rms[j:j + 6]
        touches_pause = (len(before) and before.min() < -50) or (len(after) and after.min() < -50) or i < 5
        if (j - i) >= 18 and touches_pause:
            gain[i:j] = 10 ** (-a.atten / 20); found.append((i / 100, j / 100))
        i = j
    else:
        i += 1
first = int(np.argmax(voiced))
g = np.repeat(gain, hop)[:len(x)]; g = np.pad(g, (0, len(x) - len(g)), constant_values=1)
k = np.ones(441) / 441; g = np.convolve(g, k, mode="same")      # 10 ms smoothing, no clicks
y = x * g
start = 0  # lead cut disabled until word timestamps are wired in (see warning above)
y = y[start:]; fade = int(0.012 * sr); y[:fade] *= np.linspace(0, 1, fade)
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "f32le", "-ar", str(sr), "-ac", "1", "-i", "-", a.out],
               input=y.astype(np.float32).tobytes(), check=True)
print(f"lead removed: {start / sr:.2f} s; inner breaths turned down {a.atten:.0f} dB: {len(found)}",
      [f"{s:.2f}-{e:.2f}" for s, e in found][:12])
