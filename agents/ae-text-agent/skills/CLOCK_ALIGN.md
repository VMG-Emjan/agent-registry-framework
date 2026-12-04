# Skill: CLOCK_ALIGN

## Purpose
**Measure** — not read — the shift between the clock in which caption timings are written (raw voice-over)
and the clock they will be placed on (final video).

## Serves Goals
- Clock alignment must be measured (unmeasured offsets 0, absolute)

## Inputs
- The final video given by the user (`.mp4`)
- The voice-over in the same folder (`.m4a` / `.wav`) — its name is written in the TimeTable notes
- (For verification) the offset claim in the `TimeTable.md` notes

## Process
1. Probe the video: duration, frame count, fps, resolution. These go into the report and
   verify `refWidth` and the fps assumption.
2. Run `.claude/skills/ae-text-caption/scripts/audio_offset.py FINAL.mp4 voiceover.m4a`
   — FFT cross-correlation.
3. Verify: `offset + voice-over duration ≈ video duration`. The script checks this itself
   and warns if it does not match. If it does not match, **stop** — wrong audio or wrong video version.
4. If the TimeTable contains an offset claim, compare it with the measurement. **If they differ, the measurement wins**,
   and the difference is written to the report.
5. If the folder has multiple final versions (`FINAL`, `FINAL2`, `FINAL-2`…), note that the offset
   is valid only for the file given by the user.

## Outputs
- Measured offset (seconds) — to be added to all word timings in `captions.json`
- To the report: video duration / frames / fps, audio duration, offset, verification result, TimeTable difference

## Quality Bar
- The offset must have been measured; the justification "TimeTable says +X" is not accepted.
- The `offset + audio ≈ video` check is in the report with numbers.
- If a different video version was switched to, the offset must have been measured **again**.

## Tools
- `.claude/skills/ae-text-caption/scripts/audio_offset.py`
- `ffprobe`

## Integration
Its output is WORD_SCRIPT's input — word timings are shifted by this offset.
If the video version changes, this skill runs from the start and the whole chain is refreshed.

## Evidence
| video | TimeTable claim | measured | result |
|---|---|---|---|
| `1-FİNAL5.mp4` | +2.70s | **+3.00s** | the note belonged to a previous edit version, 9-frame error |
| `2-FİNAL-2.mp4` | — | **+3.60s** | verification: 3.60 + 27.46 + 1.45 tail = 32.51 ✓ |

Two different offsets in two videos. It is not constant; measure it every time.
