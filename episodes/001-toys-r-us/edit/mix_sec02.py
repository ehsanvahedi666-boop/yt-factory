"""Ep001 sample section mix (global 1331..3867 frames = 44.367 s .. 128.900 s).

Voice: edit/animatic_audio.wav (narration v3.6, already levelled).
Music and SFX: Epidemic Sound (licensed), audio/epidemic/.
Music is ducked under the voice with a smoothed side-chain; every SFX is placed so that its
peak lands on the frame of the visual event it belongs to (see Ep001Sec02.tsx).
Output: edit/sec02_mix.wav (48 kHz stereo), then loudness-normalised to -14 LUFS, -1 dBTP.
"""
import os
import subprocess
import numpy as np
from scipy.signal import lfilter

HERE = os.path.dirname(os.path.abspath(__file__))
EP = os.path.dirname(HERE)
EPI = os.path.join(EP, "audio", "epidemic")
SR = 48000
F0, F1 = 1331, 3867
T0 = F0 / 30
DUR = (F1 - F0) / 30


def load(path, ss=0.0, t=None, mono=False):
    cmd = ["ffmpeg", "-v", "error", "-ss", f"{ss}", "-i", path]
    if t:
        cmd += ["-t", f"{t}"]
    cmd += ["-ac", "1" if mono else "2", "-ar", str(SR), "-f", "f32le", "-"]
    a = np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32)
    return a.reshape(-1, 1 if mono else 2).copy()


def db(x):
    return 10 ** (x / 20)


N = int(round(DUR * SR))
bus_music = np.zeros((N, 2), np.float32)
bus_fx = np.zeros((N, 2), np.float32)
bus_amb = np.zeros((N, 2), np.float32)


def place(bus, clip, t_global, gain_db=0.0, fade_in=0.0, fade_out=0.0):
    """Put clip so it starts at global time t_global (s)."""
    c = clip.copy() * db(gain_db)
    if fade_in > 0:
        k = min(len(c), int(fade_in * SR))
        c[:k] *= np.linspace(0, 1, k)[:, None]
    if fade_out > 0:
        k = min(len(c), int(fade_out * SR))
        c[-k:] *= np.linspace(1, 0, k)[:, None]
    i0 = int(round((t_global - T0) * SR))
    a, b = max(0, i0), min(N, i0 + len(c))
    if b > a:
        bus[a:b] += c[a - i0:b - i0]


def fx(name, peak_at, peak_offset, gain_db, ss=0.0, t=None, **kw):
    place(bus_fx, load(os.path.join(EPI, name), ss, t), peak_at - peak_offset, gain_db, **kw)


f = lambda fr: fr / 30  # global frame -> seconds

# ---------------- voice
voice = load(os.path.join(HERE, "animatic_audio.wav"), T0, DUR)
voice = np.pad(voice, ((0, max(0, N - len(voice))), (0, 0)))[:N]

# ---------------- music
# A: "Where Does It End" (Max Anson): scene 02, from the section start, out before the chapter card
A = load(os.path.join(EPI, "M_where_does_it_end.wav"), 0, 29.6)
place(bus_music, A, T0, -9.5, fade_in=0.4, fade_out=1.6)
# B: "A Common Memory" (Trevor Kowalski): scene 03, in under the 1948 still, out as the floor cracks
B = load(os.path.join(EPI, "M_a_common_memory.wav"), 0, f(3720) - 76.8)
place(bus_music, B, 76.8, -10.5, fade_in=1.4, fade_out=1.3)

# ---------------- ambience
place(bus_amb, load(os.path.join(EPI, "S_amb_toystore.wav"), 2, f(1505) - T0), T0, -27, fade_in=0.3, fade_out=1.6)    # aisle in 2.1
place(bus_amb, load(os.path.join(EPI, "S_amb_supermarket.wav"), 5, f(2972) - f(2775)), f(2775), -30, fade_in=0.8, fade_out=0.6)  # 1957 store
toy = load(os.path.join(EPI, "S_amb_toystore.wav"), 20, f(3700) - f(3418))
toy *= np.linspace(db(-29), db(-23), len(toy))[:, None].astype(np.float32)
place(bus_amb, toy, f(3418), 0, fade_in=0.6, fade_out=0.03)                     # doors open -> destination, hard cut at the crack

# ---------------- sfx (peak lands on the visual event)
fx("S_whoosh_medium.wav", f(1504), 0.86, -16)                                   # timeline draws
fx("S_pop_glass.wav", f(1542), 0.60, -15)                                       # 2005 dot
for i in range(12):                                                             # one tick per year 2006-2017
    fx("S_click.wav", f(1649 + 4 * i), 0.01, -24 + 0.5 * i)
fx("S_whoosh_soft.wav", f(1717), 0.29, -19)                                     # method
for k, fr in enumerate((1832, 1840, 1848)):                                     # three filings land
    fx("S_doc_slide.wav", f(fr + 6), 0.23, -15 - 2 * k)
for (ss, fr) in ((0.80, 1884), (1.90, 1895), (2.90, 1903)):                     # line by line
    fx("S_highlighter.wav", f(fr), 0.0, -6, ss=ss, t=0.42, fade_in=0.02, fade_out=0.08)
fx("S_boom_low.wav", f(1958), 0.40, -13)                                        # "twist"
fx("S_whoosh_soft.wav", f(1982), 0.29, -20)
fx("S_card_flip.wav", f(2160), 0.44, -20)                                       # open loop pinned
fx("S_riser.wav", f(2212), 1.08, -17, fade_in=0.4)                              # chapter card
fx("S_boom_low.wav", f(2212), 0.40, -11)
fx("S_shop_bell.wav", f(2448), 0.97, -19)                                       # "opened" a store
fx("S_whoosh_softhit.wav", f(2565), 0.40, -20)
fx("S_pop_glass.wav", f(2717), 0.60, -14)                                       # ">"
fx("S_card_flip.wav", f(2998), 0.44, -15)                                       # the R flips
fx("S_whoosh_soft.wav", f(3065), 0.29, -20)
fx("S_pop_glass.wav", f(3140), 0.60, -17)                                       # 581
fx("S_pop_glass.wav", f(3284), 0.60, -12)                                       # 710
fx("S_door_slide_open.wav", f(3424), 0.82, -12)                                 # "slide open"
fx("S_whoosh_soft.wav", f(3550), 0.29, -21)
fx("S_boom_low.wav", f(3655), 0.40, -21)                                        # "destination", soft
fx("S_rumble.wav", f(3712), 0.0, -18, ss=1.0, t=f(3867) - f(3712), fade_in=1.8, fade_out=0.25)
fx("S_crack.wav", f(3833), 0.10, -9)                                            # "move"
fx("S_boom_low.wav", f(3833), 0.40, -12)

# ---------------- side-chain duck: music and ambience sit lower while the narrator speaks
env = np.sqrt(lfilter([1], [1, -0.999], voice[:, 0] ** 2) * 0.001)
active = (env > db(-38)).astype(np.float32)
att, rel = np.exp(-1 / (0.06 * SR)), np.exp(-1 / (0.45 * SR))
g = np.zeros(N, np.float32)
y = 0.0
for i in range(0, N, 48):  # 1 ms control rate
    x = active[i]
    y = (att if x > y else rel) * y + (1 - (att if x > y else rel)) * x
    g[i:i + 48] = y
duck = db(-10.0) ** g  # up to -10 dB under speech
bed = (bus_music + bus_amb * 0.9) * duck[:, None]
mix = voice + bed + bus_fx
sp = g > 0.9
lv = 10 * np.log10(np.mean(voice[sp] ** 2)); lb = 10 * np.log10(np.mean(bed[sp] ** 2)); lp = 10 * np.log10(np.mean(bed[g < 0.1] ** 2) + 1e-12)
print(f"under speech: voice {lv:.1f} dB, music+amb {lb:.1f} dB, gap {lv - lb:.1f} dB; bed in pauses {lp:.1f} dB")

raw = os.path.join(HERE, "sec02_mix_raw.wav")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", raw], input=mix.astype(np.float32).tobytes(), check=True)
print("peak dBFS", round(20 * np.log10(np.abs(mix).max() + 1e-9), 2))
