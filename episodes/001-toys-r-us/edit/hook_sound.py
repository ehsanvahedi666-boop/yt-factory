#!/usr/bin/env python3
"""Temporary sound design for the ep001 hook (0:00-0:44.35), synthesized from scratch (no third-party audio,
no licence questions). Every event is placed on the same frame numbers as Ep001Hook.tsx (30 fps).
Music is NOT here: it will come from the licensed library (Epidemic Sound) at the music stage."""
import numpy as np, subprocess, sys, os
from scipy import signal

SR = 48000
DUR = 1331 / 30
N = int(DUR * SR)
rng = np.random.default_rng(11)
HERE = os.path.dirname(os.path.abspath(__file__))
fr = lambda f: f / 30.0

def t_(d): return np.arange(int(d * SR)) / SR
def env(n, a, r, shape=2.0):
    e = np.ones(n); A = max(1, int(a * SR)); R = max(1, int(r * SR))
    e[:A] = np.linspace(0, 1, A) ** shape; e[-R:] *= np.linspace(1, 0, R) ** shape; return e
def bp(x, lo, hi, o=2): return signal.sosfilt(signal.butter(o, [lo, hi], 'bandpass', fs=SR, output='sos'), x)
def lp(x, c, o=2): return signal.sosfilt(signal.butter(o, c, 'lowpass', fs=SR, output='sos'), x)
def hp(x, c, o=2): return signal.sosfilt(signal.butter(o, c, 'highpass', fs=SR, output='sos'), x)
def pink(n):
    w = rng.standard_normal(n); b = [0.049922035, -0.095993537, 0.050612699, -0.004408786]; a = [1, -2.494956002, 2.017265875, -0.522189400]
    return signal.lfilter(b, a, w) * 3
def db(x): return 10 ** (x / 20)

L = np.zeros(N); R = np.zeros(N)
def put(sig, at, gain_db=0.0, pan=0.0):
    i = int(at * SR); s = sig * db(gain_db)
    j = min(N, i + len(s)); s = s[: j - i]
    if i < 0: return
    L[i:j] += s * np.sqrt(0.5 * (1 - pan)) * 1.41; R[i:j] += s * np.sqrt(0.5 * (1 + pan)) * 1.41

def reverb(x, secs=1.6, wet=0.35):
    ir = rng.standard_normal(int(secs * SR)) * np.exp(-np.linspace(0, 6, int(secs * SR)))
    ir = lp(ir, 5000); w = signal.fftconvolve(x, ir)[: len(x) + len(ir) - 1]
    w = w / (np.abs(w).max() + 1e-9) * np.abs(x).max()
    out = np.zeros(len(w)); out[: len(x)] += x * (1 - wet); out += w * wet; return out

# ---- sound objects
def whoosh(d=0.55, lo=300, hi=6000, up=True):
    n = int(d * SR); x = pink(n); t = np.linspace(0, 1, n)
    out = np.zeros(n); seg = 64
    for k in range(0, n, n // seg):
        c = lo * (hi / lo) ** (t[k] if up else 1 - t[k]); s = slice(k, min(n, k + n // seg + 512))
        out[s] += bp(x[s], max(40, c * 0.6), min(SR / 2 - 100, c * 1.6))[: len(x[s])] * 0.5
    e = np.sin(np.pi * t) ** 1.6
    return lp(out * e, 9000) / (np.abs(out).max() + 1e-9)
def impact(d=2.2, f0=62, drop=0.55):
    t = t_(d); f = f0 * (1 - drop * (1 - np.exp(-t * 6)))
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 2.4)
    click = hp(rng.standard_normal(len(t)), 1500) * np.exp(-t * 60) * 0.35
    thump = lp(rng.standard_normal(len(t)), 180) * np.exp(-t * 9) * 1.2
    x = body + click + thump; return reverb(x / np.abs(x).max(), 2.2, 0.3)
def tick(d=0.035, f=3200):
    t = t_(d); x = np.sin(2 * np.pi * f * t) * np.exp(-t * 160) + hp(rng.standard_normal(len(t)), 2500) * np.exp(-t * 220) * 0.5
    return x / np.abs(x).max()
def thump(d=0.45, f=48):
    t = t_(d); x = np.sin(2 * np.pi * f * t * (1 - 0.3 * t)) * np.exp(-t * 9) + lp(rng.standard_normal(len(t)), 120) * np.exp(-t * 20) * 0.6
    return x / np.abs(x).max()
def bill_motif():  # "the bill": low double knock, the recurring sound of the interest bill
    a = thump(0.5, 44); b = thump(0.6, 40); out = np.zeros(int(0.9 * SR)); out[: len(a)] += a; k = int(0.24 * SR); out[k: k + len(b)] += b * 0.8; return reverb(out, 1.2, 0.25)
def riser(d=0.75):
    n = int(d * SR); t = np.linspace(0, 1, n); x = pink(n); out = np.zeros(n)
    for k in range(0, n, n // 40):
        c = 400 * (8000 / 400) ** t[k]; s = slice(k, min(n, k + n // 40 + 256)); out[s] += bp(x[s], c * 0.7, min(SR / 2 - 100, c * 1.4))[: len(x[s])]
    tone = np.sin(2 * np.pi * np.cumsum(120 * (8 ** t)) / SR) * 0.25
    return (out / np.abs(out).max() + tone) * t ** 2.2
def powerdown(d=1.1):
    t = t_(d); f = 220 * np.exp(-t * 2.2) + 30
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 2.0) + lp(rng.standard_normal(len(t)), 300) * np.exp(-t * 5) * 0.3
    return x / np.abs(x).max()
def pen(d=0.32):
    n = int(d * SR); x = bp(rng.standard_normal(n), 1800, 5200); t = np.linspace(0, 1, n)
    return x * (np.sin(np.pi * t) ** 0.7) * (0.8 + 0.2 * np.sin(2 * np.pi * 23 * t)) / np.abs(x).max()

# ---- 1. rain ambience 0 - 5.2 s
d = 5.3; n = int(d * SR); rain = bp(rng.standard_normal(n), 900, 9000) * 0.55 + lp(pink(n), 400) * 0.25
drops = np.zeros(n)
for _ in range(900):
    k = rng.integers(0, n - 800); drops[k: k + 400] += hp(rng.standard_normal(400), 3000) * np.exp(-np.arange(400) / 40) * rng.uniform(0.1, 0.6)
rain = (rain + drops * 0.4) * env(n, 0.6, 0.7)
put(rain / np.abs(rain).max(), 0.0, -17, -0.1)
put(thump(0.7, 52), fr(120), -9)                     # store lights go out on "close,"
# ---- 2. 735 stores
put(whoosh(0.6, 200, 5000, True), fr(141), -14, 0.3)
ticks_at = [151 + 49 * (1 - (1 - k / 22) ** (1 / 3)) for k in range(22)]
for k, f in enumerate(ticks_at): put(tick(0.03, 2600 + 40 * k), fr(f), -24, 0.15 * np.sin(k))
put(powerdown(1.2), fr(227), -12)
for k in range(28): put(tick(0.02, 1400), fr(227 + k * 0.95 + rng.uniform(0, 1.5)), -30, -0.6 + 1.2 * k / 28)   # relays clicking off, left to right
# ---- 3. $4.9B
put(whoosh(0.5, 300, 6000, False), fr(262), -14, -0.3)
for k in range(16): put(tick(0.03, 2400 + 60 * k), fr(381 + 43 * (1 - (1 - k / 16) ** (1 / 3))), -24)
put(impact(2.6, 58, 0.5), fr(423), -6)
# ---- 4/5. "Here's what that debt did." -> chart
put(whoosh(0.45, 250, 5000, True), fr(478), -16, 0.3)
put(whoosh(0.5, 300, 6000, True), fr(528), -15, -0.3)
for k in range(12): put(tick(0.03, 2800), fr(624 + 36 * (1 - (1 - k / 12) ** (1 / 2.2))), -25, -0.2)
put(thump(0.5, 56), fr(660), -14)
put(bill_motif(), fr(767), -8)                       # "its interest bill" (motif, first time)
for k in range(12): put(tick(0.03, 2500), fr(804 + 39 * (1 - (1 - k / 12) ** (1 / 2.2))), -25, 0.2)
put(thump(0.5, 50), fr(843), -13)
put(riser(0.8), fr(846) - 0.05, -13)
put(impact(1.8, 70, 0.4), fr(866), -9)               # "$3M left"
# ---- 6. 99 cents
put(bill_motif(), fr(880), -10)                      # "Its interest expense" (motif)
for k in range(30): put(tick(0.018, 3600), fr(928 + k * 1.1), -28, -0.4 + 0.8 * k / 30)
put(tick(0.06, 1800), fr(990), -20)
# ---- 7. the myth
put(whoosh(0.7, 200, 4000, False), fr(1046), -15)
put(lp(pink(int(5.2 * SR)), 250) * env(int(5.2 * SR), 0.8, 0.4) / 3, fr(1053), -26)   # room tone of the empty store
put(pen(0.34), fr(1158), -15, 0.2)                     # strike through "killed"
# ---- 8. silence, then the slam
put(impact(3.0, 50, 0.6), fr(1227), -4)
put(bill_motif(), fr(1227), -10)
# ---- 9. sting
put(whoosh(0.35, 600, 8000, True), fr(1290), -14)
put(impact(1.2, 90, 0.3), fr(1295), -12)

# ---- tension bed (a low drone, not music): in under the voice, cut to dead silence at 1206, gone by the slam
n = N; t = np.arange(n) / SR
bed = (np.sin(2 * np.pi * 55 * t) * 0.5 + np.sin(2 * np.pi * 82.41 * t) * 0.25 + np.sin(2 * np.pi * 110 * t + np.sin(t * 0.7)) * 0.15)
bed *= 0.75 + 0.25 * np.sin(2 * np.pi * t / 7.0)
bed += lp(pink(n), 220) * 0.18
shape = np.interp(t, [0, 2.0, 12.5, 14.2, 14.6, 27.5, 28.9, 29.4, 39.6, 40.2, 40.21, DUR], [0, 0.6, 0.75, 1.0, 0.55, 0.9, 1.0, 0.6, 0.8, 0.0, 0.0, 0.0])
bed *= shape
# voice: same audio as the film (narration v2), 0 - DUR
voice = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", os.path.join(HERE, "animatic_audio.wav"), "-t", f"{DUR}", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout
v = np.frombuffer(voice, np.float32).astype(np.float64); v = np.pad(v, (0, max(0, N - len(v))))[:N]
venv = np.sqrt(signal.sosfiltfilt(signal.butter(2, 3, fs=SR, output='sos'), v ** 2).clip(0))
duck = 1 - 0.55 * np.clip(venv / (np.percentile(venv, 90) + 1e-9), 0, 1)
bed = bed / np.abs(bed).max() * db(-24) * duck
sfx = np.stack([L, R]); sfx *= duck[None] ** 0.5   # sound effects step back a little under words
mix = np.stack([v, v]) * db(-1.0) + sfx * db(-3) + np.stack([bed, bed])
out = os.path.join(HERE, "hook_mix_raw.wav")
import wave
pcm = (mix / max(1.0, np.abs(mix).max()) * 32767 * 0.9).astype(np.int16).T.copy()
with wave.open(out, "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", out, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000", os.path.join(HERE, "hook_mix.wav")], check=True)
print("ok", DUR)
