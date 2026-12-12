# yt-factory: rules for every Claude agent working in this repository

This repository is the production system of an English-language YouTube channel of
business and strategy case studies. Every video is built on primary-source company
numbers and shown with original animated charts.

The channel bible is `docs/channel-bible.md`. Read it before writing anything for an episode.
The algorithm and retention playbook is `docs/algorithm-playbook.md`. Every episode must pass its pre-publish checklist (section 9).
The operating checklist is `docs/production-standard.md`. Work through it stage by stage on every episode; a stage is done only with evidence.

## Non-negotiable rules

1. **Every number has a source.** Each figure in a script must reference a fact ID in that
   episode's `fact_sheet.json`, and each fact needs a URL plus the page or section of the source.
   A number with no source is removed, not guessed.
2. **No third-party footage.** Never download, embed or re-upload clips from other creators,
   TV broadcasts or social media. Visuals are our own charts, maps and generated illustrations,
   plus licensed stock. This follows YouTube's reused-content policy and its 2026 Shorts-reach rules.
3. **No investment advice, and no fake human expert.** The narrator is an openly AI-voiced
   narrator. It never claims to be a person, a financial adviser or an insider.
4. **No templated sameness.** Each episode needs its own angle, thesis and structure, chosen
   from `docs/channel-bible.md` and then adapted. YouTube's inauthentic-content policy demonetizes
   channels that look mass-produced.
5. **Licensed tools only.** Commercial use needs a paid licence (for example ElevenLabs).
   Never use free tiers whose terms forbid commercial use, and never rotate accounts to dodge limits.
6. **Humans approve publishing.** Agents prepare `publish_package.md`. Only the owner uploads,
   or approves an upload, after reading it.
7. **No secrets in git.** API keys live in `.env`, which is git-ignored. Never commit keys,
   tokens or passwords.

## Pipeline and hand-off files

One folder per episode: `episodes/NNN-slug/`. A stage starts only when its input exists, and
only after QA has passed where QA is required.

| Stage | Owner | Reads | Writes |
| --- | --- | --- | --- |
| 1. Topic | Orchestrator | backlog, outlier reports | `topic_brief.md` |
| 2. Research | Research agent | `topic_brief.md` | `fact_sheet.json` (must validate against `schemas/fact_sheet.schema.json`) |
| 3. Script | Writer skill | `topic_brief.md`, `fact_sheet.json` | `script.md` |
| 4. QA gate 1 | QA agent (must not have written the script) | `script.md`, `fact_sheet.json` | `qa_report.md` with PASS or FAIL |
| 5. Production | Production agent | `script.md` | `audio/`, `visuals/`, `asset_manifest.json`, `rough_cut.mp4` (media is git-ignored) |
| 6. QA gate 2 | QA agent | rough cut, `asset_manifest.json` | appends to `qa_report.md` |
| 7. Packaging | Packaging skill | everything above | `publish_package.md` |
| 8. Approval | Owner (human) | `publish_package.md` | upload decision |
| 9. Analytics | Analytics agent (weekly) | YouTube data via vidIQ | `reports/weekly-YYYY-MM-DD.md` |

Templates for each file are in `templates/`.

## Process rule (2026-12-10)

Only the QA agent sets `verified_by_qa` in a fact sheet. The orchestrator set it on two rewritten facts in episode 001; QA flagged it and re-verified both.
