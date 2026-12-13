# Ep 001 audio assets (Epidemic Sound, licensed via the owner's Creator subscription)

Music
- "Where Does It End", Max Anson (id 910013af-425f-3b74-9440-ea5f1d16e0ac): scene 02 bed
- "A Common Memory", Trevor Kowalski (id 05469786-61e7-3e76-8a1c-d0a4a6be0289): scene 03 bed

Sound effects (Epidemic Sound): sliding glass door open, shop door bell, soft/medium whooshes,
soft hit, dark low boom, thick document slide, glass UI pop, UI click, marker highlighter,
short dramatic riser, toy-store children walla, supermarket aisle ambience, earthquake crack 01,
tremor rumble, playing-card flip. Files: audio/epidemic/ (git-ignored).

Mix rules used (edit/mix_sec02.py): voice untouched; music and ambience ducked up to 10 dB under
speech (60 ms attack, 450 ms release); every SFX peak placed on its visual event frame;
final loudness -14 LUFS integrated, true peak -1.5 dBFS (two-pass loudnorm, linear).
Measured on the sample section: voice sits 15.8 dB above music+ambience under speech.
