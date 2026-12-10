"""Procedural sound design for motion pieces: drone bed, whooshes, ticks, risers, impacts, chime.

All sounds are synthesised here (no third-party samples), so there are no licensing questions.
Usage: python sound/sfx.py cues.json out.wav
cues.json: {"seconds": 42.7, "fps": 30, "cues": [{"type": "whoosh", "frame": 320}, ...]}
"""

import json
import sys
import wave

import numpy as np

SR = 48000
rng = np.random.default_rng(7)


def env(n, attack, release):
    a = max(1, int(attack * SR))
    r = max(1, int(release * SR))
    e = np.ones(n)
    e[:a] = np.linspace(0, 1, a) ** 2
    e[-r:] *= np.linspace(1, 0, r) ** 2
    return e


def lowpass(x, cutoff):
    # one-pole low-pass, cutoff may be an array (sweep)
    cutoff = np.broadcast_to(cutoff, x.shape)
    y = np.zeros_like(x)
    acc = 0.0
    for i in range(len(x)):
        a = 1 - np.exp(-2 * np.pi * cutoff[i] / SR)
        acc += a * (x[i] - acc)
        y[i] = acc
    return y


def whoosh(dur=0.7, up=True):
    n = int(dur * SR)
    noise = rng.standard_normal(n)
    sweep = np.linspace(300, 5000, n) if up else np.linspace(5000, 300, n)
    body = lowpass(noise, sweep) - lowpass(noise, sweep * 0.25)
    e = np.sin(np.linspace(0, np.pi, n)) ** 1.6
    return body * e * 0.55


def tick(freq=2400):
    n = int(0.06 * SR)
    t = np.arange(n) / SR
    return np.sin(2 * np.pi * freq * t) * np.exp(-t * 90) * 0.35


def impact():
    n = int(1.6 * SR)
    t = np.arange(n) / SR
    sub = np.sin(2 * np.pi * (55 - 20 * t) * t) * np.exp(-t * 2.6)
    click = rng.standard_normal(n) * np.exp(-t * 60) * 0.4
    return (sub * 0.9 + lowpass(click, 2500)) * 0.9


def riser(dur=1.1):
    n = int(dur * SR)
    t = np.arange(n) / SR
    noise = lowpass(rng.standard_normal(n), np.linspace(400, 8000, n))
    tone = np.sin(2 * np.pi * (180 + 500 * (t / dur) ** 2) * t) * 0.15
    return (noise * 0.35 + tone) * (t / dur) ** 2


def chime():
    n = int(2.5 * SR)
    t = np.arange(n) / SR
    s = sum(np.sin(2 * np.pi * f * t) * a for f, a in ((659.3, 0.5), (987.8, 0.3), (1318.5, 0.15)))
    return s * np.exp(-t * 1.6) * 0.35


def drone(seconds):
    n = int(seconds * SR)
    t = np.arange(n) / SR
    lfo = 0.6 + 0.4 * np.sin(2 * np.pi * 0.05 * t)
    s = (np.sin(2 * np.pi * 55 * t) + 0.6 * np.sin(2 * np.pi * 82.4 * t) + 0.3 * np.sin(2 * np.pi * 110.3 * t)) * lfo
    s *= env(n, 2.0, 2.5)
    return s * 0.06


MAKERS = {
    "whoosh": lambda c: whoosh(c.get("dur", 0.7), c.get("up", True)),
    "tick": lambda c: tick(c.get("freq", 2400)),
    "impact": lambda c: impact(),
    "riser": lambda c: riser(c.get("dur", 1.1)),
    "chime": lambda c: chime(),
}


def render(spec):
    seconds, fps = spec["seconds"], spec.get("fps", 30)
    n = int(seconds * SR)
    left = drone(seconds)
    right = left.copy()
    for c in spec["cues"]:
        snd = MAKERS[c["type"]](c) * c.get("gain", 1.0)
        start = int(c["frame"] / fps * SR) - int(c.get("lead", 0) * SR)
        start = max(0, start)
        end = min(n, start + len(snd))
        pan = c.get("pan", 0.0)
        left[start:end] += snd[: end - start] * (1 - max(0, pan))
        right[start:end] += snd[: end - start] * (1 + min(0, pan))
    mix = np.stack([left, right], axis=1)
    mix /= max(1e-6, np.abs(mix).max()) / 0.7
    return (mix * 32767).astype(np.int16)


if __name__ == "__main__":
    spec = json.load(open(sys.argv[1]))
    data = render(spec)
    with wave.open(sys.argv[2], "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(data.tobytes())
    print("ok", data.shape[0] / SR, "s")
