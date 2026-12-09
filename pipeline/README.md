# Pipeline (phase 2: not built yet)

Planned modules, each runnable on its own and tested on the pilot episode:

1. `validate.py`: check `fact_sheet.json` against the schema, and check that every `[Fnnn]` in `script.md` exists.
2. `voice.py`: narration via the ElevenLabs text-to-speech-with-timestamps API, giving audio plus timing per line.
3. `charts/`: Remotion compositions that render brand-styled charts from the fact sheet.
4. `assemble.py`: build the rough cut from the timing data (ffmpeg), one visual per narration beat.
5. `captions.py`: subtitles from the same timing data.

Requires keys in `.env` (never committed): `ELEVENLABS_API_KEY`, and image/video generation keys as chosen in phase 2.
