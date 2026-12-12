# Production standard (internal operating checklist, every episode)

This is the working checklist Claude follows on every episode, step by step. It turns
`docs/algorithm-playbook.md` (why) and the lessons of episode 001 (what went wrong) into gates (what to do).
A stage is done only when every box is ticked **with evidence**: a file, a measurement or a frame.
"Looks fine" is never evidence.

## 0. Standing rules
- [ ] Any spend (ElevenLabs, vidIQ, Adobe, stock) is asked first with the exact figure. No spend on assumptions.
- [ ] The owner makes AI images. Claude writes prompts and inspects every image at 100%.
- [ ] Nothing is sent to the owner unrendered or unchecked. Every video passes `pipeline/check_render.py`.
- [ ] Owner messages: Persian, short, "where we are / what's next", decisions as lettered options.
- [ ] Every change is committed. Media stays out of git.

## 1. Topic (gate: proven demand plus a unique angle)
- [ ] At least 3 existing videos on the topic with above-channel-average views. This proves demand.
- [ ] Write down what they all miss. That gap is our angle. It must be a number or a paradox from primary sources.
- [ ] Write the paradox in one sentence. If it cannot be written, there is no episode.
- [ ] The structure differs from the previous episode (inauthentic-content policy).

## 2. Research (gate: QA-verified fact sheet)
- [ ] Every number traces to a primary source (10-K, 8-K, S-1, court filing, annual report) with a page or section.
- [ ] Unit-level numbers that turn the plot (margins, interest vs profit, per-store figures), not decoration.
- [ ] Only the QA agent sets `verified_by_qa`.

## 3. Script (gate: QA gate 1 PASS plus a structure audit)
- [ ] 0:00-0:15: the paradox, stated with the most striking number.
- [ ] By 0:20: the title and thumbnail promise is visibly paid off on screen.
- [ ] By about 1:00: an explicit promise of method ("we go through its own filings, line by line") and a roadmap.
- [ ] At least 2 open loops in the first 90 s; every loop closed by the end. List set and paid timecodes.
- [ ] **Every scene ends on a forward hook** (question, cliffhanger, "but…"), never on a summary.
- [ ] A re-hook at least every 90 s.
- [ ] Subscribe ask after value has been delivered (25-30% mark), one sentence, never before 0:45.
- [ ] One central decision, explained with the clearest visual of the film.
- [ ] Human layer, sourced (jobs, severance, testimony on the record), never invented.
- [ ] Ending: callback to the hook image, one transferable lesson, and a story-linked tease of the next episode (a sourced paradox, not just a name).
- [ ] 1,900-2,300 words for 12-14 min. Overall 160-175 wpm; key concepts read at 2.0-2.3 words/s.
- [ ] No AI persona, no advice, no hype words.

## 4. Voice (gate: ASR-verified narration)
- [ ] Voice Logan (`fXpOD56ByhVaodJgM2Ls`), eleven_v4. Never a v4 tag on the first words of a generation.
- [ ] Generate per scene; pickups with lead-in context; splice at snapped word times with an 8 ms equal-power crossfade.
- [ ] ASR check (faster-whisper medium.en) against `performance_script.md`; the owner checks flagged words by ear.
- [ ] Scene parts level-matched (-18 LUFS each), designed pauses inserted, word timeline rebuilt.

## 5. Animatic and picture lock (gate: owner approval)
- [ ] `shots_spec.py` gives every shot a cue word. `build_timeline.py` passes:
  - no type three times in a row;
  - promise timings met;
  - every on-screen number has a QA-verified fact ID;
  - 20 s end screen.
- [ ] **A visual event every 2-4 s** (a new element, camera move or highlight), measured from the timeline.
- [ ] Chapter cards at chapter boundaries (2 s), matching the YouTube chapters in the description.
- [ ] Retention map (speech rate, cuts per minute, number density, risk zones) and fixes for each risk zone.
- [ ] Final image list with prompts goes to the owner only after picture lock.

## 6. Images (gate: every image inspected)
- [ ] Mix real and AI images:
  - real images: public domain (Library of Congress, government) or CC (Wikimedia, licence checked per image, attribution in the description);
  - paid stock only after the owner's yes.
- [ ] AI images: no faces of real people, no logos, no readable text, no identifiable buildings unless noted. On-screen "AI-generated image" tag.
- [ ] Upscale with EDSR x2 in tiles (256 px, 16 px overlap). Depth map with Depth Anything V2 small. Parallax plate via `parallax.py`.

## 7. Motion (gate: frame checks at full size and at phone size)
- [ ] Colour meaning never changes:
  - cream = profit;
  - amber, then red = interest and debt;
  - blue = investment, and Amazon;
  - navy = ground.
- [ ] Fonts: Lora for sentences, Inter for numbers. Minimum text size 42 px at 1080p (source lines 22 px).
- [ ] Nothing inside YouTube's UI zones; end-screen layout reserved.
- [ ] No static frame: camera breathes 3-6% per shot; no two adjacent shots share a move.
- [ ] Easing only (enter 12-18 frames, exit 8-10); springs on landings; motion blur on fast moves.
- [ ] Numbers land 2-4 frames before they are spoken; counters run with the spoken word.
- [ ] Transitions motivated by the story (match cut, zoom-through, mask, whip); hard cut plus silence only for shocks.
- [ ] Words passed to `<Word>` never get an opacity override (bug in v1: "killed" showed early).
- [ ] Before each full render, look at the frames with the most on screen, at full size.

## 8. Sound (gate: measured, then the owner listens on phone and headphones)
- [ ] Voice chain: high-pass 80 Hz, gentle de-ess, light compression, very subtle room. Scenes level-matched.
- [ ] Music (Epidemic Sound, licensed, channel safelisted). Cue map per scene; edit on the bar; hits on visual events.
- [ ] Ducking: automation at key moments, 0.3-0.5 s ramps, no pumping. Music sits 12-18 dB under the voice while it speaks. Carve 2-5 kHz in the music.
- [ ] Only one element owns the sub-bass at a time (impact or music).
- [ ] SFX on the exact frame, never before the picture; 60-90 per 13 min; never on a key word.
- [ ] The debt motif recurs at every "interest" beat.
- [ ] 10-30 ms fades on every audio edit; room tone instead of digital silence except designed silences.
- [ ] Master: -14 LUFS integrated, -1 dBTP; mono-compatibility check.

## 9. Render (gate: `check_render.py` PASS)
- [ ] Remotion `--concurrency=1` (two workers corrupted frames in hook v1). `--browser-executable=/usr/bin/google-chrome`.
- [ ] `python3 pipeline/check_render.py file.mp4` gives 0 flashes and 0 corrupt frames, or no delivery.
- [ ] Spot-check sync with ASR at 3 random cue points.

## 10. QA gate 2 (independent agent)
- [ ] Rough cut checked against `asset_manifest.json`, fact sheet, policy rules and this checklist. QA writes PASS or FAIL.

## 11. Packaging (gate: 3 genuinely different packages)
- [ ] Titles in the paradox-plus-number form, about 60 characters or fewer. Three different reasons to click (number, myth, irony).
- [ ] Thumbnails: one idea, three elements at most, readable at 160 px, high contrast, no real executive likeness. Three variants for Test & Compare.
- [ ] Description: chapters, sources (with attribution for CC images), AI disclosure. Pinned comment with sources.

## 12. Publish and learn
- [ ] The owner uploads, or approves the upload, after reading `publish_package.md`.
- [ ] 24 h: CTR on Home and Suggested; intro % at 0:30. 72 h: dips and spikes; A/B result.
- [ ] Weekly report. **Every lesson becomes a rule in this file** (with the date and the episode it came from).

## Targets (per episode)
| Metric | Floor | Target |
|---|---|---|
| Still watching at 0:30 | 60% | 70%+ |
| Average % viewed (12-14 min) | 30% | 45%+ |
| CTR, Home + Suggested, first 24 h | 4% | 7%+ |

## Lessons log
- 2026-12-11 (ep001): spending credits without an explicit yes is never acceptable.
- 2026-12-11 (ep001 hook v1): a 2-worker render produced 38 corrupted frames; spot checks missed them. Hence `check_render.py` on every frame.
- 2026-12-11 (ep001 animatic): an 8.8 s static opening shot was the biggest retention risk. No shot over 8.5 s without movement.
- 2026-12-12 (teardown): scene endings must be forward hooks; the method promise must come by about 1:00; add chapter cards.
