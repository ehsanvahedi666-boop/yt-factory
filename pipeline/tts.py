#!/usr/bin/env python3
"""ElevenLabs narration with character timestamps.

Usage:
  python3 pipeline/tts.py TEXT_FILE OUT_BASENAME [--model eleven_multilingual_v2] [--voice ID]
                          [--stability 0.5 --similarity 0.75 --style 0.0 --speed 1.0]

Writes OUT_BASENAME.mp3 and OUT_BASENAME.align.json (word start/end times in seconds).
The key is read from ELEVENLABS_API_KEY in .env (git-ignored) and is never printed.
Pronunciation rules from the voice test kit are applied before sending.
"""
import argparse
import base64
import json
import os
import re
import sys
import urllib.error
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_VOICE = "nPczCjzI2devNBz1zQrb"  # Brian

RULES = [
    (r'(Toys|Babies|Kids) "R" Us', r"\1 R Us"),
    (r"\bKKR\b", "K K R"),
    (r"\bWal-Mart\b", "Walmart"),
    (r"\b10-K\b", "ten K"),
    (r"\bS-1\b", "S one"),
    (r"\bChapter 11\b", "Chapter eleven"),
    (r"\s*\[F\d{3}\]", ""),                     # fact ids
    (r"\s*\(Our arithmetic[^)]*\)", ""),        # on-screen notes, not spoken
]


def load_key():
    path = os.path.join(ROOT, ".env")
    if os.path.exists(path):
        for line in open(path, encoding="utf-8"):
            if line.startswith("ELEVENLABS_API_KEY="):
                return line.split("=", 1)[1].strip().strip('"').strip("'")
    return os.environ.get("ELEVENLABS_API_KEY")


def clean(text):
    for pat, rep in RULES:
        text = re.sub(pat, rep, text)
    return re.sub(r"[ \t]+", " ", text).strip()


def words_from_chars(chars, starts, ends):
    words, cur, s0 = [], "", None
    for c, s, e in zip(chars, starts, ends):
        if c.isspace():
            if cur:
                words.append({"w": cur, "start": s0, "end": last_e})
                cur = ""
            continue
        if not cur:
            s0 = s
        cur += c
        last_e = e
    if cur:
        words.append({"w": cur, "start": s0, "end": last_e})
    return words


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("text_file")
    ap.add_argument("out")
    ap.add_argument("--model", default="eleven_multilingual_v2")
    ap.add_argument("--voice", default=DEFAULT_VOICE)
    ap.add_argument("--stability", type=float, default=0.5)
    ap.add_argument("--similarity", type=float, default=0.75)
    ap.add_argument("--style", type=float, default=0.0)
    ap.add_argument("--speed", type=float, default=1.0)
    a = ap.parse_args()

    key = load_key()
    if not key:
        sys.exit("No ELEVENLABS_API_KEY in .env")
    text = clean(open(a.text_file, encoding="utf-8").read())
    body = {
        "text": text,
        "model_id": a.model,
        "voice_settings": {
            "stability": a.stability,
            "similarity_boost": a.similarity,
            "style": a.style,
            "use_speaker_boost": True,
            "speed": a.speed,
        },
    }
    url = f"https://api.elevenlabs.io/v1/text-to-speech/{a.voice}/with-timestamps?output_format=mp3_44100_192"
    req = urllib.request.Request(
        url,
        data=json.dumps(body).encode(),
        headers={"xi-api-key": key, "Content-Type": "application/json", "Accept": "application/json"},
    )
    try:
        with urllib.request.urlopen(req, timeout=300) as r:
            res = json.load(r)
    except urllib.error.HTTPError as e:
        sys.exit(f"ElevenLabs HTTP {e.code}: {e.read().decode(errors='replace')[:400]}")

    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    with open(a.out + ".mp3", "wb") as f:
        f.write(base64.b64decode(res["audio_base64"]))
    al = res.get("normalized_alignment") or res.get("alignment") or {}
    words = words_from_chars(
        al.get("characters", []), al.get("character_start_times_seconds", []), al.get("character_end_times_seconds", [])
    )
    json.dump(
        {"model": a.model, "voice": a.voice, "chars_sent": len(text), "words": words},
        open(a.out + ".align.json", "w"),
        indent=1,
    )
    dur = words[-1]["end"] if words else 0
    print(f"ok {a.out}.mp3  chars={len(text)}  words={len(words)}  duration={dur:.1f}s  wpm={len(words) / dur * 60 if dur else 0:.0f}")


if __name__ == "__main__":
    main()
