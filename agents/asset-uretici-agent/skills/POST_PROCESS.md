# POST_PROCESS

## Purpose
Bring the raw generation up to the delivery standard. Serves: Technical compliance (100% RGBA + correct size + clean edges).

## Steps
1. Background cleanup: white/flat bg → alpha (ImageMagick `-fuzz 8% -transparent white` or rembg; keep fuzz low for pixel art, check that interior whites are preserved).
2. Crop + alignment: find the content bounding box, center it on the category canvas (sprite 320×320, icon 128×128).
3. Scaling: ONLY nearest-neighbor (`-filter point` / ffmpeg `flags=neighbor`) — bilinear blurs pixel art; FORBIDDEN.
4. Edge check: no semi-transparent edge pixels may remain (round alpha to 0 or 255).
5. Verification: `ffprobe` pix_fmt=rgba + size; PNG optimization (optional `pngquant` — the palette is already narrow).

## Output
`candidates/.../final_{n}.png` — goes to STYLE_GATE.
