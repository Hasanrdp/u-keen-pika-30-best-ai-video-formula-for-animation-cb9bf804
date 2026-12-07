[![make.fun](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![rank](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/Hasanrdp/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/rank.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![reward](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/Hasanrdp/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/reward.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)

# LOCKED-3 Formula — Best AI Video Formula for Animation

A compact, repeatable formula for AI animation video that locks three things
across every scene: the character, the sound, and the visual quality.

`main.py` writes the formula to `/output/entry.txt` (998 characters, inside
the 1–1000 character gate). The formula names a prompt template, a step-by-step
workflow, a tool chain with exact settings, and applies itself scene by scene
to the example story "Milo the Orange Cat and the Rain Lantern".

## The formula in brief

- **Character lock:** one character sheet pasted verbatim into every prompt,
  fixed seed 4177, and `milo_ref.png` as the first frame of every scene.
- **Sound lock:** one voice per character (ElevenLabs "Warm Kitten"), a rain
  loop at -18dB in every scene, the same 4-bar piano motif, and one recorded
  meow take reused across scenes.
- **Quality lock:** 9:16, 24fps, Pixar-style 3D, soft warm light, motion 4/10,
  with a frame-by-frame QC pass that re-rolls on the same seed only.
- **Carry-over:** each clip ends on the next clip's first frame, so the
  sequence stays continuous from scene to scene.

## Run

```sh
python3 main.py
```

Writes `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`) and prints
its character count and sha256, asserting the gate before it exits.
