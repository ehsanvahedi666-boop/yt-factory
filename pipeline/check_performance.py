#!/usr/bin/env python3
"""Prove a performance script keeps the script's words exactly.
Usage: python3 pipeline/check_performance.py episodes/NNN/script.md episodes/NNN/performance_script.md
Exit 0 = identical word sequence per scene; exit 1 = differences printed."""
import difflib, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tts

def words(t):
    t = re.sub(r"\[[^\]]*\]", " ", t).replace("…", " ").lower()
    t = t.replace("’", "'")
    t = re.sub(r"[^a-z0-9'\-]+", " ", t)
    return [w.strip("-'") for w in t.split() if w.strip("-'")]

script = open(sys.argv[1], encoding="utf-8").read()
perf = open(sys.argv[2], encoding="utf-8").read()
src = [tts.clean(" ".join(l.strip() for l in m.group(1).splitlines() if l.strip()))
       for m in re.finditer(r"## Scene \d+[^\n]*\n+- \*\*Narration:\*\*\n(.*?)\n- \*\*Visual", script, re.S)]
parts = re.split(r"^## \d\d [^\n]*\n", perf, flags=re.M)[1:]
if len(src) != len(parts):
    sys.exit(f"scene count differs: script {len(src)}, performance {len(parts)}")
bad = 0
for i, (a, b) in enumerate(zip(src, parts), 1):
    wa, wb = words(a), words(b)
    if wa != wb:
        bad += 1
        print(f"Scene {i:02d}: DIFFERENT")
        for op in difflib.SequenceMatcher(None, wa, wb).get_opcodes():
            if op[0] != "equal":
                print("  ", op[0], " ".join(wa[op[1]:op[2]]), "->", " ".join(wb[op[3]:op[4]]))
    else:
        print(f"Scene {i:02d}: OK ({len(wa)} words)")
sys.exit(1 if bad else 0)
