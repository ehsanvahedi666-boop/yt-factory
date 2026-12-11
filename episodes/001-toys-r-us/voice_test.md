# Voice test kit: episode 001 (ElevenLabs, voice Brian nPczCjzI2devNBz1zQrb)

Test (updated 2026-12-11, script v3.4): the same hook text (`voice_test_text.txt`, 645 characters after the rules) in five takes. The owner picks by ear.
- A: Brian, Flash v2.5 (about 323 credits)
- B: Brian, Multilingual v2 (about 645)
- C: Brian, Eleven v3 (about 645)
- D: George (JBFqnCBsd6RMkjVDRZzb), Multilingual v2 (about 645)
- E: Daniel (onwK4e9ZLuTAKqWW03F9), Multilingual v2 (about 645)
Total about 2,900 of the 30,000 monthly credits. Run with `pipeline/tts.py`.
Cost: about 637 characters, so about 318 credits with Flash and about 637 with Multilingual (about 955 for both).

## Text (scene 01, v3.3, fact ids removed)
In March 2018, Toys R Us asked a court to let it close all seven hundred and thirty-five of its American stores. At its bankruptcy filing six months earlier, it carried about four point nine billion dollars of debt. Here's what that debt did. In its last full year before bankruptcy, the business made four hundred and sixty million dollars in operating profit. That same year, its interest bill came to four hundred and fifty-seven million. Its interest expense equalled ninety-nine cents of every dollar it earned from operations. Everyone says Amazon killed Toys R Us. Amazon hurt it. But this is the number that made the wound fatal.

## Pronunciation rules applied before sending text to the voice
| In the script | Sent to the voice as | Why |
| --- | --- | --- |
| Toys "R" Us / Babies "R" Us / Kids "R" Us | Toys R Us / Babies R Us / Kids R Us | the quotation marks cause odd pauses |
| KKR | K K R | otherwise read as a word |
| Wal-Mart | Walmart | smoother read |
| fiscal 2016 | fiscal twenty sixteen | year style |
| 10-K | ten K | filing name |
| S-1 | S one | filing name |
| Chapter 11 | Chapter eleven | clarity |

## Listening checklist (owner)
- Does it sound calm and authoritative, not salesy?
- Are numbers clear at normal speed?
- Is there any robotic stress on "interest bill" or "ninety-nine cents"?
- Pace: about 145 words a minute.

## Results, round 1 (2026-12-11, ElevenLabs connector, eleven_v4, 2 takes per voice)
Made on the connected workspace, which is on the FREE plan. These takes are for listening only: free-plan output cannot be used commercially. The final narration must be generated on the paid plan.

| Voice | Pace (wpm) | Pitch range (semitones, 5-95%) | Median pitch | Longest pause |
| --- | --- | --- | --- | --- |
| Brian (premade) | 165-169 | 16.2 | 104 Hz | 0.72 s |
| Christian, warm documentary (KMLpM4tgKxYUlv81Ue0p) | 166-169 | 16.0 | 104 Hz | 0.55 s |
| Logan, cinematic documentary (fXpOD56ByhVaodJgM2Ls) | 170 | 19.4 | 118 Hz | 0.56 s |

Findings:
- Every voice reads at about 168 wpm, not the 145 we planned. For a script dense with numbers, that is too fast to follow.
- No take has a pause longer than 0.72 s, so the dramatic beats (after "$4.9B", before "fatal") are missing.
- Logan has the widest pitch movement (the most engaging delivery on paper); Brian and Christian are flatter and calmer. The owner decides by ear.

Pacing decision: generate each scene as one piece (natural intonation), then cut at sentence ends using word timestamps and add designed pauses: 0.35 s after normal sentences, 0.8-1.2 s after key numbers and turns. Target about 150 wpm overall. This also gives charts time to land.
Runtime correction: narration is 2,056 words, so about 13.7 min at 150 wpm, plus about 1-1.5 min of chart builds and planned silence: about 15 minutes, not 16. We do not pad.

## Casting round 2 (2026-12-11, paid workspace, eleven_v4, performance script, scene 07 opening, 1 take each, 726 credits)
| Voice | Pace | Pitch range | Longest pause |
| --- | --- | --- | --- |
| Brian | 147 wpm | 15.9 st | 0.72 s |
| Christian | 148 wpm | 16.5 st | 0.65 s |
| Logan | 148 wpm | 15.8 st | 1.08 s |
Finding: with the performance marks, the pace fell from about 168 to about 148 wpm, the target, before any edit. The performance script works.

## Breath test (2026-12-11, 238 credits)
Owner heard a breathy "hhh" at Logan's opening. Measured: with `[focused]` on the first word, the first vowel was 12.5 dB under the take's peak and mostly noise (low-frequency share 0.56). Same text without the opening tag: 2.2 dB under peak, fully voiced (0.90), cleaner than Brian (5.8 dB, 0.60). Rule: no tag on the first words of any generation. Voice: Logan (owner pick, 2026-12-11).

## Narration v1 (2026-12-11, Logan, eleven_v4, 12 parts, 6,264 credits)
- Total 12:31 of speech (12:40 joined with 0.8 s gaps), average 164 wpm after the owner asked for fewer pauses.
- Local transcript check (faster-whisper small.en, then medium.en as second opinion) against the performance script, numbers normalised:
  - Scene 01 "asked a court" is read as "the court" in two takes (both models, 0.97-0.99 confidence). Script changed to "the court" (the bankruptcy court; same meaning, F018 unchanged). QA to confirm at gate 2.
  - Scene 01 "Amazon hurt it": the American flap makes it close to "heard it". Original take: medium.en hears "hurt"; a retake with stress was worse ("heard"). Original kept; owner listens at 0:38.
  - Scene 05 "now owned Toys" sounds like "now own Toys" (normal connected speech). Scene 07 adds "million" after 451 and 429 (numbers unchanged). Scene 04 "Imaginarium": owner to check by ear.
  - Everything else: no word differences.
- Two retakes (129 credits) discarded.
- Note: the connector's "transcription" of a generated node returns the input text with alignment times, so it is not an independent check. It is still useful: those times are the word timestamps for the edit.

## Narration v2 (2026-12-11, script v3.5, QA gate 1 PASS + re-check PASS)
- Regenerated whole: scene 07 (726 credits), scene 09 (678; "EBITDA" sent as IPA /iːˈbɪtdɑː/, heard as one word).
- Pickups with the previous sentence as lead-in for matching intonation, lead-in cut away: scene 04 1998-loss line (158), scene 05 CEO line (202), scene 08 first two sentences (69). Spliced at word timestamps, cut points snapped to the quietest 10 ms, 8 ms equal-power crossfades, level-matched to the replaced audio (within 1.2 dB).
- Cuts without new audio: scene 03 1980s/1984 lines (-13.4 s), scene 05 last sentence (-3.5 s).
- Designed pauses from the expert review: +0.45 s before the subscribe ask, +0.40 s before "Because the deal", +0.30 s before "After interest", +0.35 s before "Without it", +0.45 s before "No." (scene 10).
- Transcript check (faster-whisper small.en) vs performance script v2: no word errors. Known by-ear items: "hurt" at 0:38, "Imaginarium" (scene 04), "FAO Schwarz" (scene 07).
- Each part normalised to the same loudness; full file -16.6 LUFS, peak -1.7 dBFS, 12:44 (`audio/ep001_narration_v2_full.mp3`, git-ignored).
- Credits used in total this month: 10,710 of 40,000 (v2 work: 1,833).
