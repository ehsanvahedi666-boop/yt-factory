# Motion engine (Remotion)

Professional motion graphics for every episode: camera moves, kinetic type, depth, transitions,
film grain and vignette, synthesised sound design. Replaces the PIL chart prototypes in `pipeline/charts/`.

- Licence: Remotion Free License (individuals and companies of up to 3 people, commercial use allowed).
  Re-check if the team grows past 3 people.
- Render (concurrency 1 is required: with 2+ Chrome tabs, frames come out tiled/half-drawn):
  `npx remotion render src/index.ts Hook out/hook_tmp.mp4 --browser-executable=/usr/bin/google-chrome --concurrency=1 --crf=18 --x264-preset=veryfast`
- Check every render: `python3 check_frames.py out/<file>.mp4` (exit 1 = broken frames found).
- Sound: `python3 sound/sfx.py sound/<cues>.json out/<file>.wav` (all sounds synthesised, no samples),
  then `ffmpeg -i video.mp4 -i sfx.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k out.mp4`.
- Brand primitives: `src/brand.tsx` (Backdrop, Finish, Camera, Whip, Rise, Counter).
