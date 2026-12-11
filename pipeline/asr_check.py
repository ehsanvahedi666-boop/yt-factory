#!/usr/bin/env python3
"""Transcribe narration parts locally (faster-whisper small.en, word timestamps) and diff them
against the performance script, after normalising numbers on both sides.
Usage: asr_check.py PERFORMANCE_SCRIPT AUDIO_DIR  -> writes AUDIO_DIR/sNN.words.json and prints a report."""
import difflib, json, os, re, subprocess, sys
import numpy as np
from faster_whisper import WhisperModel
from whisper_normalizer.english import EnglishTextNormalizer

norm = EnglishTextNormalizer()
perf, adir = sys.argv[1], sys.argv[2]
text = open(perf, encoding="utf-8").read()
parts = re.split(r"(?m)^## (\d\d) [^\n]*\n", text)[1:]
scenes = {parts[i]: re.sub(r"\[[^\]]*\]", " ", parts[i + 1]).replace("…", " ") for i in range(0, len(parts), 2)}
model = WhisperModel("small.en", device="cpu", compute_type="int8", cpu_threads=2)
total_err = 0
for k, ref in scenes.items():
    f = os.path.join(adir, f"s{k}.mp3")
    pcm = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", f, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    audio = np.frombuffer(pcm, dtype=np.float32)
    segs, _ = model.transcribe(audio, word_timestamps=True, beam_size=5, vad_filter=False,
                               initial_prompt="Toys R Us, KKR, Vornado, Imaginarium, NPD Group, Kids R Us, Babies R Us, Walmart.")
    words = [{"w": w.word.strip(), "start": round(w.start, 3), "end": round(w.end, 3), "p": round(w.probability, 3)}
             for s in segs for w in s.words]
    json.dump(words, open(os.path.join(adir, f"s{k}.words.json"), "w"), indent=0)
    hyp = " ".join(w["w"] for w in words)
    a, b = norm(ref).split(), norm(hyp).split()
    ops = [o for o in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes() if o[0] != "equal"]
    low = [w for w in words if w["p"] < 0.5]
    total_err += len(ops)
    print(f"Scene {k}: {len(a)} ref tokens, {len(ops)} differences, {len(low)} low-confidence words")
    for o in ops:
        print("   ", o[0], "| script:", " ".join(a[o[1]:o[2]]), "| heard:", " ".join(b[o[3]:o[4]]))
print("TOTAL differences:", total_err)
