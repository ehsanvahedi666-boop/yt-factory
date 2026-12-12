#!/usr/bin/env python3
"""Narration v3 (script v3.6): narration v2 plus the five v3.6 pickups, plus the two LBO pauses (owner answer 2A).
Splices are sample-accurate: cut points snapped to the quietest 10 ms frame, 8 ms equal-power crossfades,
each pickup gain-matched to the speech level of the scene it joins. No credits are spent here."""
import json, os, re, sys, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../../../pipeline"))
from audio_edit import load, save, snap, join, silence, SR

EP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V2, TK, V3 = (os.path.join(EP, "audio", d) for d in ("narration_v2", "takes_v36", "narration_v3"))
os.makedirs(V3, exist_ok=True)
nrm = lambda w: re.sub(r"[^a-z0-9']", "", w.lower().replace("’", "'"))

def words(path):
    return json.load(open(path))

def find(ws, seq, after=0.0, last=False):
    seq = [nrm(s) for s in seq]
    hits = [i for i in range(len(ws) - len(seq) + 1)
            if ws[i]["start"] >= after and [nrm(w["w"]) for w in ws[i:i + len(seq)]] == seq]
    if not hits: raise SystemExit(f"not found: {seq}")
    return hits[-1] if last else hits[0]

def speech_rms(x):
    f = int(0.02 * SR); e = np.array([np.mean(x[i:i + f] ** 2) for i in range(0, len(x) - f, f)])
    e = e[e > np.percentile(e, 40)]
    return 10 * np.log10(e.mean() + 1e-12)

def match(new, ref):
    return new * 10 ** ((speech_rms(ref) - speech_rms(new)) / 20)

def tail_after(old, ow, end_seq, new, nw, start_seq, pause=None):
    """old up to the end of end_seq, then the take from the start of start_seq; the pause is the take's own, unless given."""
    i = find(ow, end_seq, last=True); t_old = snap(old, ow[i + len(end_seq) - 1]["end"] + 0.03, 0.06)
    j = find(nw, start_seq); t_new = snap(new, nw[j]["start"] - 0.04, 0.03)
    if pause is None:
        pause = min(0.9, max(0.35, nw[j]["start"] - nw[j - 1]["end"])) if j > 0 else 0.5
    seg = match(new[int(t_new * SR):], old)
    return join(join(old[:int(t_old * SR)], silence(pause)), seg)

def insert_pause(x, ws, after_seq, sec, after_t=0.0):
    i = find(ws, after_seq, after=after_t); t = snap(x, ws[i + len(after_seq) - 1]["end"] + 0.03, 0.06)
    return join(join(x[:int(t * SR)], silence(sec)), x[int(t * SR):])

out = {}
for k in ["01", "03", "04", "06", "08", "09", "11"]:
    out[k] = load(f"{V2}/s{k}.mp3")
# 02: whole new take, trimmed of trailing silence; level matched to scene 01
x = load(f"{TK}/s02.mp3"); nw = words(f"{TK}/s02.words.json")
out["02"] = match(x[: int(min(len(x) / SR, nw[-1]["end"] + 0.25) * SR)], out["01"])
# 05: replace "This video can't judge anyone's motives." with the new tail; add the two LBO pauses
old, ow = load(f"{V2}/s05.mp3"), words(f"{V2}/s05.words.json")
old = insert_pause(old, ow, ["with", "the", "buyers"], 0.6)          # after "...doesn't stay with the buyers."
old = insert_pause(old, ow, ["of", "the", "rest"], 0.4)              # after "...borrow much of the rest," (earlier in time, so word times above stay valid)
# word times after the inserts have moved by 1.0 s for everything past "buyers"
ow2 = [dict(w, start=w["start"] + (1.0 if w["start"] > ow[find(ow, ["with", "the", "buyers"]) + 2]["end"] else (0.4 if w["start"] > ow[find(ow, ["of", "the", "rest"]) + 2]["end"] else 0.0)),
            end=w["end"] + (1.0 if w["start"] > ow[find(ow, ["with", "the", "buyers"]) + 2]["end"] else (0.4 if w["start"] > ow[find(ow, ["of", "the", "rest"]) + 2]["end"] else 0.0))) for w in ow]
out["05"] = tail_after(old, ow2, ["needed", "to", "change"], load(f"{TK}/s05.mp3"), words(f"{TK}/s05.words.json"), ["we", "can't", "judge"])
# 07: append the new tail after "...five hundred and eighty million."
out["07"] = tail_after(load(f"{V2}/s07.mp3"), words(f"{V2}/s07.words.json"), ["$580", "million"],
                       load(f"{TK}/s07.mp3"), words(f"{TK}/s07.words.json"), ["that's", "what", "the", "bill"])
# 10: append "In 2017... the clock ran out." after "...needed to catch up."
out["10"] = tail_after(load(f"{V2}/s10.mp3"), words(f"{V2}/s10.words.json"), ["to", "catch", "up"],
                       load(f"{TK}/s10.mp3"), words(f"{TK}/s10.words.json"), ["in", "2017"])
# 12: replace "Next week: ... A very different collapse." with the new tease
out["12"] = tail_after(load(f"{V2}/s12.mp3"), words(f"{V2}/s12.words.json"), ["its", "numbers", "next"],
                       load(f"{TK}/s12.mp3"), words(f"{TK}/s12.words.json"), ["next", "week"])
for k, x in sorted(out.items()):
    save(x, f"{V3}/s{k}.mp3"); print(k, round(len(x) / SR, 2), "s")
