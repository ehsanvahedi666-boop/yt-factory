# Algorithm & retention playbook (internal, for every agent)

Written 2026-12-12 from YouTube's own documentation and public channel data. Each rule names its evidence.
Every episode is checked against the checklist in section 9 before `publish_package.md` is written.

## 1. What the system actually rewards (YouTube's own statements)

- Recommendations "pull" videos for each viewer. The home feed is driven mainly by that viewer's watch history; "Up next" is driven mainly by the video being watched. (support.google.com/youtube/answer/16089387)
- Signals: clicks, watch time, likes/dislikes, shares, and **satisfaction surveys**. YouTube counts **"valued watch time"**: only time on videos the viewer rates 4 or 5 stars counts, and a model predicts that rating for everyone. (blog.youtube "On YouTube's recommendation system"; howyoutubeworks archive)
- Consequence for us: clickbait that is not paid off **loses** (low predicted satisfaction), even when CTR is high.
- Title/thumbnail A/B tests (Test & Compare) pick the winner by **watch time share**, not CTR. (support.google.com/youtube/answer/13861714, /16391400)
- CTR: half of all channels and videos sit between 2% and 10% impressions CTR. Judge CTR on Home and Suggested in the first 24 h, on videos with above-average impressions. (answer/7628154, answer/12340300)
- "Intro" in the retention report is the share of viewers still watching at 30 s. A high intro means the first 30 s matched the title and thumbnail. (answer/9314415)
- "Top moments" late in a video should be moved earlier, because audience size falls over the length of a video. (answer/9314415)

## 2. Targets for this channel

| Metric | Floor | Target | Why |
|---|---|---|---|
| Intro (still watching at 0:30) | 60% | 70%+ | about 60% is a commonly cited "good"; 70%+ is strong (vidIQ, Uppbeat) |
| Average % viewed (12-min video) | 30% | 45%+ | about 30% is typical for long-form (vidIQ) |
| Impressions CTR, Home + Suggested, first 24 h | 4% | 7%+ | inside YouTube's 2-10% band, upper half |
| A/B packaging test | 3 variants on every upload | | winner by watch time share |

## 3. Niche benchmarks (faceless business documentaries)

Vendor snapshot (OutlierKit, 2026):

| Channel | Subscribers | Average views |
|---|---|---|
| ColdFusion | 5.2M | 983K |
| Business Casual | 1.1M | 1.1M |
| How Money Works | 1.7M | 903K |
| Modern MBA | 801K | 794K |
| MagnatesMedia | 1.9M | 757K |
| Company Man | 1.8M | 653K |

Common traits of the winners:
- primary-source research;
- **one central decision** with consequences shown in sequence;
- concrete numbers in the aftermath;
- one transferable lesson;
- evergreen topics.

Common failures:
- summarising instead of sequencing;
- unlicensed news clips;
- obscure companies.

Typical shape:
- 9-12 min, 1,400-1,800 words;
- cold open with the outcome first;
- **no logo, intro or subscribe ask in the first 45 s**;
- title pattern is the outcome reveal ("How X lost Y").

Visual styles:
- MagnatesMedia: maps and archive;
- Modern MBA: slide-style animation plus press-headline overlays;
- Wall Street Millennial: charts and filings.

**Our lane:** Modern MBA rigour plus cinematic motion. Every number on screen is traceable to a filing, which also makes the channel hard to clone.

## 4. Competitor map: Toys "R" Us (demand is proven)

- WSJ, "How Toys 'R' Us Went Bankrupt" (12:36, 2019): about 1.25M views.
- Company Man, "The Decline of Toys R Us…What Happened?" (2017) and "Toys R Us - The Final Chapter" (2018).
- CNBC, "The rise and fall of Toys 'R' Us" (2018).
- Modern MBA, "How GameStop Fell Apart": covers Toys R Us along the way; about 724K views.

Gaps none of them lead with:
1. the exact fiscal 2016 arithmetic ($460M operating profit against $457M interest);
2. myth against number ("Amazon killed it");
3. the irony that Toys R Us once outsourced its website to Amazon.

Our packaging must make those three things visible.

## 5. Packaging rules (title + thumbnail)

- The title promises **one** specific surprise that the first 30 s pays off. Mismatch kills the intro score and satisfaction.
- Title: outcome or number reveal, about 60 characters or fewer, no ALL CAPS words, no question the video does not answer.
- Thumbnail:
  - one idea, three elements at most;
  - must read at phone size (about 160 px wide);
  - high contrast;
  - a number or a contrast (460 vs 457) beats a generic store photo;
  - no fake text from the video;
  - no real executive likeness.
- Make **three genuinely different reasons to click** for Test & Compare (for example: the number; the myth; the irony). Three shades of one idea return noise.
- Never change packaging mid-test unless it contains an error.

## 6. Retention engineering (structure)

| Window | Job |
|---|---|
| 0:00-0:30 | Pay off the title promise immediately with the most striking number. Open the main question. No branding. |
| 0:30-1:00 | State the thesis and open a second loop (a twist promised for later). |
| every 60-90 s | A re-hook: new question, reveal, or "but here's the part…". |
| ~25-30% | Subscribe ask, after value has been delivered, in one sentence. |
| decision beat | The single central decision, explained with the clearest visual of the film. |
| final 20% | Close every open loop; callback to the hook image; one lesson; 20 s end screen. |

- Visual change every 2-4 s (new element, camera move, highlight), not necessarily a new shot.
- Pattern interrupts at re-hooks: silence, a sting, a colour or format change.
- The most re-watchable moment ("top moment") goes as early as the story allows.
- Words per second: slow down (about 2.0-2.3/s) on concepts and numbers. Never read the key concept fastest.

## 7. Satisfaction (valued watch time)

- Every claim is sourced and every number is shown with its source.
- The title promise is fully kept.
- No hype words and no fake urgency.
- The viewer leaves with one transferable idea (for Toys "R" Us: a strong competitor is survivable; a fixed bill is survivable; both at once is fatal).
- Pinned comment with sources. Answer early comments in the first 24 h.

## 8. Policy guardrails (monetisation)

- YouTube's inauthentic-content policy (clarified July 2026) demonetises:
  1. generic, repetitive or template-based videos;
  2. unsatisfying or off-putting content;
  3. AI personas discussing sensitive topics.
- Finance counts as a sensitive topic, so:
  - our narrator is an openly AI-voiced narrator, never a persona or "expert";
  - no investment advice;
  - each episode's structure and angle must differ visibly.
- Altered or synthetic content disclosure stays ON.
- AI images carry an on-screen tag.

## 9. Pre-publish checklist (every episode)

- [ ] First 30 s pays off the title and thumbnail promise (same number or claim on screen by 0:20).
- [ ] No branding or subscribe ask before 0:45.
- [ ] At least 2 open loops set in the first 90 s; every loop closed by the end.
- [ ] A re-hook at least every 90 s (list the timecodes).
- [ ] A visual event every 2-4 s (measured from the timeline).
- [ ] Key concept read at 2.0-2.3 words/s or slower.
- [ ] Top moment placed as early as the story allows.
- [ ] Three packaging variants with different reasons to click; Test & Compare set before publishing.
- [ ] All numbers sourced; QA PASS; pinned sources comment drafted.
- [ ] Every rendered frame checked (`pipeline/check_render.py`); loudness -14 LUFS, true peak -1 dB.
- [ ] Policy: AI disclosure on, no persona, no advice, the episode's structure differs from the previous one.

## 10. After publishing (feedback loop)

- **24 h:** CTR on Home and Suggested; intro % at 30 s; comments.
- **72 h:** retention key moments (dips, spikes); A/B result.
- **Weekly:** analytics report (`reports/weekly-*.md`), where every lesson becomes a rule change in this file.

## 11. Known gaps in this playbook

- vidIQ credits were 0 on 2026-12-12 (renewal 2027-01-09, 150 credits). Transcript-level teardown of competitor videos (exact hook wording, cut counts, words per minute) is therefore not done yet. Do it when credits are available, and only after the owner's yes.
- Benchmarks in section 3 are vendor estimates, not YouTube data.
