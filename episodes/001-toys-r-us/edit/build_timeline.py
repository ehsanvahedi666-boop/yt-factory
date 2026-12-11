#!/usr/bin/env python3
"""Resolve shots_spec.py against the narration word timeline, write timeline.json, run the rule checks."""
import json, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shots_spec import SHOTS
HERE = os.path.dirname(os.path.abspath(__file__)); EP = os.path.dirname(HERE)
nt = json.load(open(os.path.join(HERE, "narration_timeline.json")))
facts = {f["id"]: f for f in json.load(open(os.path.join(EP, "fact_sheet.json")))["facts"]}
words = nt["words"]; scenes = {s["scene"]: s for s in nt["scenes"]}
norm = lambda w: re.sub(r"[.,?!\"“”]+", "", w.lower()).replace("’", "'")

def resolve(scene, cue, after):
    idx = [i for i, w in enumerate(words) if w["scene"] == scene and i > after]
    for i in idx:
        if all(i + j < len(words) and words[i + j]["scene"] == scene and norm(words[i + j]["w"]) == norm(c) for j, c in enumerate(cue)):
            return i
    raise SystemExit(f"cue not found in scene {scene}: {cue}")

shots, last_i, last_scene = [], -1, None
for sid, scene, typ, cue, c in SHOTS:
    if scene != last_scene: last_i = -1; last_scene = scene
    i = resolve(scene, cue, last_i); last_i = i
    lead = c.pop("lead", 0.10)
    t = words[i]["start"] - lead
    first_of_scene = not shots or shots[-1]["scene"] != scene
    if first_of_scene: t = scenes[scene]["start"] - (0.0 if scene == "01" else 0.15)
    shots.append(dict(id=sid, scene=scene, type=typ, cue=" ".join(cue), cue_time=round(words[i]["start"], 3), start=round(max(0, t), 3), **c))
shots[0]["start"] = 0.0  # film starts on the first board; narration lead-in plays over it
total = nt["total"]
for k, s in enumerate(shots):
    s["end"] = round(shots[k + 1]["start"] if k + 1 < len(shots) else total, 3)
    s["dur"] = round(s["end"] - s["start"], 3)
json.dump(dict(fps=30, total=total, shots=shots), open(os.path.join(HERE, "timeline.json"), "w"), indent=1, ensure_ascii=False)

# ---------------- checks
issues = []
def onscreen(s):
    t = [s.get(k, "") for k in ("big", "sub", "sub2", "overlay", "lower", "question", "question2", "left", "right", "flag", "peak", "gap")]
    if s["type"] != "D": t += [s.get(k, "") for k in ("title",)]
    if "callout" in s: t += [s["callout"].get("kicker", ""), s["callout"].get("text", "")]
    for ln in s.get("lines", []): t.append("".join(x[0] for x in ln))
    for r in s.get("rows", []): t.append(" ".join(r))
    return " ".join(x for x in t if isinstance(x, str))
for k, s in enumerate(shots):
    build = s["type"] in "CMD" or s.get("style") in ("checklist", "equation", "split")
    lim = 14.0 if build else (9.0 if "callout" in s else 8.5)
    if s["dur"] > lim and s["id"] not in ("11.5", "12.4", "12.5"): issues.append(f"{s['id']} too long: {s['dur']:.1f}s (limit {lim:.0f})")
    if s["dur"] < 1.6: issues.append(f"{s['id']} very short: {s['dur']:.1f}s")
    if k >= 2 and shots[k-1]["type"] == shots[k-2]["type"] == s["type"]: issues.append(f"{s['id']} third {s['type']} in a row")
    text = onscreen(s); nw = len(text.split())
    need = nw / 3.0 + 0.5
    if s["type"] in "NDC" and nw and s["dur"] < need: issues.append(f"{s['id']} reading time: {nw} words need {need:.1f}s, has {s['dur']:.1f}s")
    if re.search(r"\d", text):
        fs = s.get("facts", [])
        if not fs and "arithmetic" not in s.get("source", "") and "model" not in s.get("source", "") and s["id"] not in ("3.1", "7.10"):
            issues.append(f"{s['id']} shows numbers but has no fact ID")
        for f in fs:
            if f not in facts: issues.append(f"{s['id']} unknown fact {f}")
            elif not facts[f].get("verified_by_qa"): issues.append(f"{s['id']} fact {f} not QA-verified")
p49 = next(s for s in shots if "$4.9B" in s.get("big", ""))
if p49["start"] > 10: issues.append(f"PROMISE: $4.9B appears at {p49['start']:.1f}s (> 10 s)")
cmp = next(s for s in shots if s.get("chart") == "compare")
if cmp["start"] > 20: issues.append(f"PROMISE: $460M/$457M appear at {cmp['start']:.1f}s (> 20 s)")
es = [s for s in shots if s.get("endscreen") or s.get("style") == "endscreen"]
es_len = total - es[0]["start"]
if es_len < 20: issues.append(f"END SCREEN only {es_len:.1f}s (< 20 s)")
durs = [s["dur"] for s in shots]
print(f"{len(shots)} shots, total {total:.1f}s, average shot {sum(durs)/len(durs):.1f}s, longest {max(durs):.1f}s, shortest {min(durs):.1f}s")
print(f"promise: $4.9B at {p49['start']:.1f}s, compare chart at {cmp['start']:.1f}s; end screen {es_len:.1f}s")
from collections import Counter
print("types:", dict(Counter(s['type'] for s in shots)))
print("\n".join(issues) if issues else "no issues")
