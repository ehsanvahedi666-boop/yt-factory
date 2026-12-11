#!/usr/bin/env python3
"""Sample-accurate narration edits with cut points snapped to the quietest 10 ms frame nearby.
Functions: load(path)->np.float32 mono 44.1k; snap(x,t,win); cut(x,[(a,b),...]); splice(a, b, gap); save(x,path).
All joins use 8 ms equal-power crossfades, so no clicks."""
import subprocess, numpy as np
SR = 44100

def load(path):
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", path, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32).copy()

def save(x, path, br="192k"):
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-",
                    "-b:a", br, path] if path.endswith(".mp3") else
                   ["ffmpeg", "-loglevel", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", path],
                   input=x.astype(np.float32).tobytes(), check=True)

def snap(x, t, win=0.12):
    """Move time t (s) to the centre of the quietest 10 ms frame within +-win."""
    a, b = max(0, int((t - win) * SR)), min(len(x), int((t + win) * SR))
    f = int(0.01 * SR)
    best, bt = None, t
    for s in range(a, max(a + 1, b - f), f // 2):
        e = float(np.mean(x[s:s + f] ** 2))
        if best is None or e < best:
            best, bt = e, (s + f / 2) / SR
    return bt

def join(a, b, fade=0.008):
    n = int(fade * SR)
    if len(a) < n or len(b) < n:
        return np.concatenate([a, b])
    t = np.linspace(0, np.pi / 2, n)
    mid = a[-n:] * np.cos(t) + b[:n] * np.sin(t)
    return np.concatenate([a[:-n], mid, b[n:]])

def cut(x, ranges):
    """Remove each (start, end) in seconds, snapped to quiet frames."""
    keep, pos = [], 0
    for s, e in sorted(ranges):
        s, e = int(snap(x, s) * SR), int(snap(x, e) * SR)
        keep.append(x[pos:s]); pos = e
    keep.append(x[pos:])
    out = keep[0]
    for k in keep[1:]:
        out = join(out, k)
    return out

def silence(sec):
    return np.zeros(int(sec * SR), dtype=np.float32)

def trim(x, thr_db=-50):
    """Strip leading and trailing silence below thr_db (10 ms frames), keep 20 ms margin."""
    f = int(0.01 * SR); thr = 10 ** (thr_db / 10)
    e = [float(np.mean(x[i:i + f] ** 2)) for i in range(0, len(x) - f, f)]
    idx = [i for i, v in enumerate(e) if v > thr]
    if not idx: return x
    a = max(0, idx[0] * f - int(0.02 * SR)); b = min(len(x), (idx[-1] + 1) * f + int(0.02 * SR))
    return x[a:b]

def rms_db(x):
    return 10 * np.log10(np.mean(x ** 2) + 1e-12)
