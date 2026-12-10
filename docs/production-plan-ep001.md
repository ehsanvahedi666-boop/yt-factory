# Episode 001: production plan (Claude's working path)

Target: upload Thu 2026-12-17, 14:00 ET (22:30 Tehran), after owner approval on Wed 2026-12-16.
Rule: quality before the date. If a step slips, tell the owner the same day.

## Not blocked (start now, in this order)
1. Storyboard: every visual of the 12 scenes, marked as chart or diagram (built in Remotion) or image (generated or licensed photo). Fix one in-video illustration style.
2. Remotion: reusable chart components (bars, line, stacked column, timeline, counter, card) and rebuild the hook around $4.9B.
3. Voice-test kit: the scene 01 text and a pronunciation list (KKR, Vornado, Lazarus, "Toys R Us").
4. Packaging drafts: a description with all v3.2 sources, chapters from the scene timings, and scripts for 3 Shorts (facts from the fact sheet only).
5. Photo licences: check the Commons photos (Auburn, Kingstowne, Winston-Salem). Blocked 2026-12-10 by a Wikimedia rate limit; retry later.

## Blocked on the ElevenLabs key (owner, Fri 2026-12-11)
6. Voice test: Flash v2.5 against Multilingual v2; the owner picks by ear.
7. Full narration with word timestamps.
8. Sync every scene to the narration and render the rough cut. Check for broken frames with check_frames.py.

## After the rough cut
9. Music (YouTube Audio Library) and SRT captions.
10. QA gate 2 by an independent agent, then fixes.
11. publish_package.md, then owner approval, then upload.

## Update 2026-12-11: visuals
- Storyboard v1 done: `episodes/001-toys-r-us/storyboard.md` (about 100 shots, 28 AI still prompts).
- Style frame rendered and checked: `episodes/001-toys-r-us/visuals/ep001_style_sample.mp4`.
- Canva test: the quality is good enough for the film, and Canva's terms allow commercial use. But the free AI allowance ran out after 4 images, and each full-size export through the connector also uses that allowance. Not usable for about 34 images per episode.
- Image source: waiting on the owner. Recommended: a Gemini API key on a paid plan (about $0.04 per image, so about $1.50 per episode), which needs the domain generativelanguage.googleapis.com added to the allowlist. Alternatives: Canva Pro, or the owner makes the images by hand from the prompt list.
