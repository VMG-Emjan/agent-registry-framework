# Skill — ALPHA_RENDER

## Purpose

Reliably export a transparent animation as WebM and/or ProRes 4444 suitable for editing software.

## WebM VP9 alpha

```powershell
npx remotion render src/index.ts <CompositionId> <output.webm> --props=<job.json> --codec=vp9 --image-format=png --pixel-format=yuva420p --crf=10 --color-space=bt709 --muted --overwrite=false
```

- The intermediate frame format for alpha must be PNG.
- A local single-chunk render is preferred; chunk boundaries can cause alpha inconsistency.
- `ffprobe` may show `pix_fmt=yuv420p` for WebM. Verify the alpha flag with `TAG:alpha_mode=1` together with the real alpha plane via the decoder.

## ProRes 4444 alpha

```powershell
npx remotion render src/index.ts <CompositionId> <output.mov> --props=<job.json> --codec=prores --prores-profile=4444 --pixel-format=yuva444p10le --image-format=png --color-space=bt709 --muted --overwrite=false
```

- Acceptance: codec `prores`, profile `4444`/`4444 XQ`, and the decoded format must be an alpha-carrying `yuva*`.
- Some FFmpeg versions may report the requested `yuva444p10le` output as `yuva444p12le`; if the real alpha is preserved, do not count this as an error.

## Audio policy

- `none`: video-only; fail if an audio stream is found.
- `silent-48k-stereo`: if explicitly requested, produce a silent PCM/Opus stream and verify 48 kHz stereo.
- `provided-audio`: use only the provided audio file, verify duration/sync.

## Mandatory verification

Check decode, dimensions, FPS, frame count, codec, profile, alpha and audio policy with `scripts/verify_render.py`. Review at least the start/middle/end frames on black, white and checkerboard.
