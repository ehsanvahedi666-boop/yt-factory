# Episode 001: production checklist (v1, 2026-12-11)

Goal: a 15-minute film that matches or beats the AI breakout channels on picture and sound, with every number sourced.
Nothing moves to the next phase until its quality gate passes. Upload: Thu 2026-12-17, 14:00 ET (22:30 Tehran), after owner approval.

## Phase 0: setup and safety
- [x] ElevenLabs connected and checked: Starter, 40,000 credits, active; 50% MCP launch discount on 50 images and on speech.
- [x] Image source decided: ElevenLabs gpt-image-2.5-sunburst (test P01 passed).
- [ ] Archive rule: every voice file and image is downloaded into the repo workspace the same day, with its generation ID in `asset_manifest.json`. Reason: the account came from a reseller and could be closed; the owner accepted this risk on 2026-12-11.
- [ ] Credit budget kept in `asset_manifest.json`. Budget: narration about 11,600 + retakes about 3,000 + images about 6,000 (with discount) = about 21,000 of 40,000.

## Phase 1: voice (the most important part)
- [x] 1.1 Owner picked Logan.
- [ ] 1.2 Pronunciation test, one short line with every risky word: Toys R Us, Babies R Us, Kids R Us, Imaginarium, Lazarus, KKR, Vornado, NPD Group, ten K, S one, Chapter eleven, leveraged buyout, liquidate. Fix with spelling or IPA until all are right.
- [x] 1.3 Narration v1, then v2 after the expert review (script v3.5).
- [x] 1.4 Transcribe every part (Scribe) and diff it word by word against the script. Gate: zero missing, extra or wrong words. Any error means re-generating that sentence only.
- [x] 1.5 Pacing: cut at sentence ends and add designed pauses (0.35 s normal, 0.8-1.2 s after key numbers and turns). Target about 150 wpm.
- [ ] 1.6 Voice stem: de-click, gentle EQ, -16 LUFS. Gate: the owner listens to the full narration and approves.

## Phase 2: images
- [ ] 2.1 All prompts locked in `image_prompts.json` (P01-P28 plus spares), with one shared style block so the film looks like one film.
- [ ] 2.2 Generate 2 variations per prompt; pick the best.
- [ ] 2.3 Inspect every pick at full size. Gate: no faces, no logos, no readable or garbled text, no melted objects, right era. A failure means a re-roll with a fixed prompt.
- [ ] 2.4 Upscale to 1920x1080 and apply one shared colour grade.

## Phase 3: motion components (Remotion, data-driven)
- [ ] 3.1 Still with 5 camera moves (push, pull, pan, tilt, slow drift), never the same move twice in a row.
- [ ] 3.2 Callout, AI tag, DocCard, NumberCard (all text from data files).
- [ ] 3.3 Charts: bar, line, stack-into-total, comparison, hypothetical (dashed).
- [ ] 3.4 Map (store dots, counters), Timeline (markers, open loop pulse), WITHDRAWN stamp.
- [ ] 3.5 Signature "Myth vs the number" sting, subscribe lower third, end screen with 20 s free.
- [ ] Gate: each component rendered as a still and a short clip, checked at full size and at phone size.

## Phase 4: assembly
- [x] 4.0 Animatic v1: 122 boards cut to narration v2 (`edit/ep001_animatic_v1.mp4`, 12:52). Owner review, then picture lock.
- [x] 4.1 `timeline.json`: every shot anchored to a word in the narration timestamps (`edit/shots_spec.py` → `edit/build_timeline.py`).
- [ ] 4.2 Render scene by scene; `check_frames.py` on each.
- [x] 4.3 Automatic checks pass: $4.9B at 0:08.8, $460M / $457M at 0:16.0; no type three times in a row; every number cites a QA-verified fact. Shot length rule as built: stills 8.5 s (9 s with a callout); charts, diagrams and document cards that build on screen up to 14 s.

## Phase 5: sound
- [ ] 5.1 Music from the YouTube Audio Library (licence noted per track), at least 12 dB under the voice, ducked under speech.
- [ ] 5.2 Sound design: soft paper sound on document cards, low hit on key numbers, silence where the script asks.
- [ ] 5.3 Master: -14 LUFS, true peak -1 dB.

## Phase 6: QA gate 2 (independent agent that did not build the film)
- [ ] 10-point competitor-level checklist from the channel bible, plus every on-screen number against `fact_sheet.json`. Any fail goes back to the phase that caused it.

## Phase 7: packaging
- [ ] SRT captions from the final narration; chapters from the real times; description updated; thumbnail u2 final (u3 for A/B).
- [ ] Altered or synthetic content disclosure planned; `publish_package.md` written.

## Phase 8: owner approval and upload
- [ ] Owner watches the whole film and reads `publish_package.md`; upload only after a yes.

## Risks
| Risk | What we do |
| --- | --- |
| Reseller account closed mid-production | Archive everything the same day; generate all audio in one session |
| Credits run out | Budget tracked per call; images at 1K plus upscale; sentence-level retakes only |
| Voice misreads a word | Pronunciation test first; word-by-word transcript diff |
| AI artefacts in images | Full-size inspection gate; re-roll with fixed prompt |
| Film feels templated | Varied camera moves; shot-type rule; owner review of the rough cut |
