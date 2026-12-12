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

## 11. Teardown of four top videos (transcripts via vidIQ, 2026-12-12, 20 credits)

| Video | Views / outlier | Length | Speech rate |
|---|---|---|---|
| WSJ, "How Toys 'R' Us Went Bankrupt" (W9CxiNsX0zs) | about 1.25M; direct competitor | 12:36 | about 145-150 wpm, with interviews |
| Modern MBA, "Why Crumbl Cookies Can't Survive" (Ha2oNXDZuSg) | 2.3M, 3.29x | about 31 min | about 185 wpm |
| Modern MBA, "The Crumbling Business of Marijuana" (niQ7mk13xew) | 1.8M, 5.29x | 53 min, 9,041 words | 168 wpm |
| MagnatesMedia, "The Nazi Brothers Who Started Rival Shoe Companies" (QpNJcAEI-Ts) | 1.68M, 4.79x | 26:55 | about 175 wpm |

Our narration is about 166 wpm overall, inside this range.

Patterns that all four share:

1. **Paradox in the first 15 s.** Two facts that should not both be true:
   - corporations losing money while small shops survive;
   - two rival giants in one tiny town;
   - the trend-setter is never the first mover;
   - competition was not the biggest problem, debt was.
2. **Explicit promise plus roadmap by about 1:40.** Examples:
   - "we'll break down their never-before-seen financials";
   - "from the macro to the micro";
   - "this is the story of how…".
   The title card comes after the promise, never before the hook.
3. **Every chapter ends on a forward hook (cliffhanger).** MagnatesMedia, almost word for word in structure:
   - "nobody could have predicted that this joint venture would tear the family apart";
   - "the aftermath … would be the beginning of the end";
   - "very soon the sons would have their own reasons to hate each other".
4. **Chapter interstitials every 3-5 min**: a music sting or title card. This acts as a pattern interrupt.
5. **Numbers carry the story at unit level** (revenue per store, margins 30% to 10%, fees raised). Each number is a turn in the plot, not decoration.
6. **A human layer.** WSJ uses former employees; Modern MBA uses owner interviews. We cannot fake humans, so our substitute is:
   - documented human consequences, sourced (jobs, severance, court testimony);
   - the viewer's own memory ("if you remember walking…").
7. **The ending bridges into the next video inside the story.** MagnatesMedia: "maybe they'd have built the number one sports brand, but instead Nike did … click this thumbnail".
8. **Title formulas of the outliers:**
   - "Why X Can't Survive";
   - "How X Wasted $113 Billion on Y";
   - "How A Single Hedge Fund Killed X";
   - "Bars Have 90% Margins. Most Still Go Broke." (paradox plus number);
   - "The INSANE Truth About X".
9. **Length.** The top channels now publish 25-60 min videos and still get 1.5-5x outliers. For a new channel, 12-14 min stays right; test longer formats only after retention data exists.
10. **Sponsor or self-promo** comes after the promise (about 2-2.5 min), never before it.

WSJ (our direct competitor) does not show the fiscal 2016 arithmetic. It gives only "$400 million annually". It mentions the Amazon deal in one sentence. Our angle stays unique.

## 12. Ep001 actions from the teardown

| # | Action | Needs |
|---|---|---|
| 1 | Chapter cards at scene boundaries (2 s, numbered, matching YouTube chapters) | edit only |
| 2 | Scene 02: add an explicit promise of method, e.g. "We'll go through its own filings, line by line." | script change, QA, about 1 re-voiced line |
| 3 | Forward hooks at the ends of scenes 05, 07, 10 (they end on summaries now) | script change, QA, 3 re-voiced lines |
| 4 | Ending: a story-linked tease for Bed Bath & Beyond (a sourced paradox, not just a name) | research, fact IDs, QA, 1 line |
| 5 | Title candidates in the paradox-plus-number form, e.g. "Toys R Us Made $460 Million. Its Interest Bill Was $457 Million." / "Amazon Didn't Kill Toys R Us. This Number Did." | packaging stage, A/B test |
| 6 | Optional human layer: a sourced aftermath line (for example the employee severance fund) | research, owner decision |

## 13. Known gaps in this playbook

- Benchmarks in section 3 are vendor estimates, not YouTube data.
- No frame-level cut counts for competitor videos (we cannot download them). Visual pacing targets come from our own rule (a visual event every 2-4 s), not from measurement.
- vidIQ balance after this teardown: 0 credits (renewal 2027-01-09).
