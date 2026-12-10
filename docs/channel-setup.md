# Channel setup pack: Ruin & Revenue

Everything to enter in YouTube Studio. Brand files are in `brand/out/`.

## Customization, then Profile

- **Name:** Ruin & Revenue
- **Handle:** @TheRuinAndRevenue (live 2026-12-10; channel ID UCrs17O6I_Kt1t-vvylAqBzA, owner account ehsanvahedi666@gmail.com)
- **Applied 2026-12-10:** name, handle, description, banner, profile picture, watermark (entire video). Verified on the public page; screenshot in `brand/out/channel_live.png`.
- **Account check:** before any change in YouTube Studio, confirm the signed-in account is ehsanvahedi666@gmail.com and the channel ID above. Chrome may default to another Google account.
- **Description:**

> How do the companies you know actually make money, and how do they lose it?
>
> Ruin & Revenue tells the stories of real businesses through their own numbers: annual reports, regulatory filings, earnings calls and public data. Every week, one case study: the rise and fall of a familiar brand, the economics of a business model, or how a company really earns its money.
>
> Every figure on screen comes from a named source, listed in each video's description. When a popular explanation doesn't hold up, we show you the number that breaks it.
>
> How the videos are made: research, scripts and charts are produced with AI tools and checked against the original sources before publishing. The narration is an AI voice.
>
> Education only. Nothing on this channel is investment advice.
>
> New case study every week.

- **Picture:** `brand/out/avatar_800.png`
- **Banner:** `brand/out/banner_2560x1440.png` (all text sits in YouTube's 1546x423 safe area)
- **Video watermark:** `brand/out/watermark_150.png`, display time: entire video

## Settings, then Channel

- **Country of residence:** the owner's real legal country. AdSense later verifies identity and bank details against it.
- **Keywords:** business case study, business documentary, company history, rise and fall, why companies fail, business explained, economics explained, corporate history, business strategy, annual report
- **Advanced settings:** audience "No, set this channel as not made for kids".

## Settings, then Upload defaults

- **Category:** Education
- **Language:** English
- **Description template:**

```
[One-paragraph summary of the episode]

Chapters
[added per video]

Sources
[every source from fact_sheet.json, one per line]

How this video was made: research, script and charts made with AI tools and checked against the sources above. AI narration.
Education only, not investment advice.
```

- **Altered or synthetic content:** decided per video by the QA gate. Turn it on whenever a video contains realistic AI-generated people, places or events.

## Applied 2026-12-10 (day)

- Country of residence: Austria. Keywords: the 10 above. Audience: not made for kids.
- Upload defaults: description template (with "Edited by Ehsan."), category Education, video language English, title and description language English.
- Playlists created (public, empty until videos are added): "Rise & Fall: How Famous Companies Collapsed", "How They Make Money: Business Models Explained".
- Not yet: phone verification (owner) for intermediate features (custom thumbnails, videos over 15 minutes); home tab sections and trailer (after the first video).
- Studio note: Chrome auto-translates Studio into Persian, so some fields show stale text after a change. Check values with the DOM (aria-selected), not the visible label. Open Studio with ?authuser=1; the default Google account in this Chrome is someone else's.
- Logo B (monogram) published 2026-12-10 (picture, banner, watermark); verified on the public page (`brand/out/channel_live_b.png`).

## Tooling decision (2026-12-10)

- Connected and kept: vidIQ (research; free plan), Claude in Chrome (YouTube Studio tasks), Google Drive, Docs, Sheets and Slides (harmless, not needed).
- To do, all free:
  1. Allow these network domains in claude.ai Settings > Capabilities: api.elevenlabs.io (voice), www.sec.gov and efts.sec.gov (primary filings), commons.wikimedia.org and upload.wikimedia.org (licensed photos).
  2. ElevenLabs Starter: the API key goes only into `.env`, restricted to Text to Speech with a credit limit. Do not use the ElevenLabs directory connector; it manages voice agents, not narration.
  3. Connect the YouTube channel to vidIQ for analytics (retention, A/B tests, weekly report). Use the ehsanvahedi666 Google account only.
- Not installed, because they duplicate what we have or don't fit: TubeAlfred, YouTube Transcriber, Arcmira (vidIQ already covers transcripts); Exa (WebSearch covers search); equity-research, market-researcher, Distilla, Financial Datasets (built for live public stocks, while our cases rely on SEC primary filings); Canva and Figma; Zapier and Windsor.ai (paid duplicates); Gmail and Calendar.
- Project skills (research, script, packaging): build them after episode 001 has gone end to end, from the process that actually worked, not before.
- Revisit later: Distilla or Financial Datasets if pillar 2 covers live companies; a paid vidIQ plan only if the free credits block weekly research.
