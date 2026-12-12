#!/usr/bin/env python3
"""Assemble the full narration from narration_v3/sNN.mp3: each scene level-matched to -18 LUFS, joined with the
designed scene gaps, mastered to -16 LUFS (48 kHz). Writes edit/animatic_audio.wav, edit/narration_timeline.json
(every word with its global time) and audio/ep001_narration_v3_full.mp3."""
import json, os, subprocess, tempfile
EP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(EP, "audio", "narration_v3")
LEAD = 0.4
GAPS = {"01": 0.8, "02": 1.2, "03": 0.7, "04": 1.2, "05": 0.8, "06": 1.2, "07": 0.8, "08": 0.8, "09": 1.0, "10": 1.2, "11": 2.0, "12": 4.0}
tmp = tempfile.mkdtemp()
def run(*a): subprocess.run(a, check=True, capture_output=True)
def dur(f): return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], capture_output=True, text=True).stdout)
parts, words, scenes, t = [], [], [], LEAD
run("ffmpeg", "-y", "-f", "lavfi", "-i", f"anullsrc=r=48000:cl=mono", "-t", str(LEAD), f"{tmp}/lead.wav"); parts.append(f"{tmp}/lead.wav")
for k in sorted(GAPS):
    src = f"{SRC}/s{k}.mp3"; out = f"{tmp}/n{k}.wav"
    run("ffmpeg", "-y", "-i", src, "-af", "loudnorm=I=-18:TP=-2:LRA=11", "-ar", "48000", "-ac", "1", out)
    d = dur(src)
    scenes.append({"scene": k, "start": round(t, 3), "end": round(t + d, 3)})
    for w in json.load(open(f"{SRC}/s{k}.words.json")):
        words.append({"scene": k, "w": w["w"], "start": round(t + w["start"], 3), "end": round(t + w["end"], 3)})
    parts.append(out)
    run("ffmpeg", "-y", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=mono", "-t", str(GAPS[k]), f"{tmp}/g{k}.wav"); parts.append(f"{tmp}/g{k}.wav")
    t += d + GAPS[k]
open(f"{tmp}/list.txt", "w").write("".join(f"file '{p}'\n" for p in parts))
run("ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", f"{tmp}/list.txt", "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-ar", "48000", os.path.join(EP, "edit", "animatic_audio.wav"))
run("ffmpeg", "-y", "-i", os.path.join(EP, "edit", "animatic_audio.wav"), "-b:a", "192k", os.path.join(EP, "audio", "ep001_narration_v3_full.mp3"))
json.dump({"lead": LEAD, "gaps": GAPS, "total": round(t, 3), "scenes": scenes, "words": words}, open(os.path.join(EP, "edit", "narration_timeline.json"), "w"), indent=0)
print("total", round(t, 2), "s =", f"{int(t // 60)}:{t % 60:04.1f}")
for s in scenes: print(s["scene"], f"{int(s['start'] // 60)}:{s['start'] % 60:04.1f}")
