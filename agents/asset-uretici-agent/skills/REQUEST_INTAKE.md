# REQUEST_INTAKE

## Purpose
Normalize asset requests. Serves: Request fulfilment.

## Steps
1. Source: video-kurgu-agent journal `missing` list or a direct human request.
2. Extract a spec for each request:
   - `name`: compliant with the file-naming rule (`guven_angry_01.png`, `icon_poison_01_framed_400.png`)
   - `category`: Guven Sprites / Skill İcons / Stat İcons / UI / Backgrounds
   - `size`: category standard (sprite 320×320, framed icon 128×128, bar 1536×1024)
   - `style_refs`: 2-3 existing files from the same category
   - `description`: pose/emotion/content (by its name in the script)
3. Choose a generation route: variant requests (new pose of an existing character) → Qwen-Image-Edit; new element → Qwen-Image t2i; composition work → derivation.
4. Write the spec to `candidates/YYYY-MM-DD_<name>/spec.json`.

## Known request pool (from the Part 1 document, 2026-07-07)
Güven variants: angry (at the computer), pointing, hurray, thuglife glasses, surprised, finger-raising, amazed, arms open, chibi-angry, pop-up ("abone ol" = "subscribe"). UI: game emblem, rising y=x² graph, confetti. VFX clips (slow-mo, dashes, stances) → OUT OF SCOPE (video; requires recording from the game — to a human).
