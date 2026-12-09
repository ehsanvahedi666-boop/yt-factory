# yt-factory

The production system for an AI-run YouTube channel of data-driven business case studies.

- `CLAUDE.md`: rules every agent follows, and the pipeline with its hand-off files.
- `docs/channel-bible.md`: positioning, signature segment, structure library, visual system.
- `schemas/`: machine-checkable formats (the fact sheet).
- `templates/`: starting files for each stage of an episode.
- `episodes/NNN-slug/`: one folder per video.
- `pipeline/`: production code (voice, charts, rough cut), built in phase 2.

## فارسی

این مخزن «کارخانه»ی کانال است. ایجنت‌های Claude هر ویدیو را مرحله‌به‌مرحله در پوشه‌ی
`episodes/` می‌سازند: موضوع، پژوهش با منبع، اسکریپت، بازبینی، تولید، بسته‌بندی.
انتشار فقط با تأیید صاحب کانال انجام می‌شود.
