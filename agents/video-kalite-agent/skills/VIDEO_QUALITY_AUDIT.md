# Skill: Video Quality Audit

## Purpose
Score every video produced by the "AI Animal Rescue Shorts - Auto Pipeline" workflow 0-10 against a fixed set of criteria, and list problems concretely.

## Serves Goals
- Usable video rate ≥ 80%
- Average quality score ≥ 7.5

## Inputs
- New video files in `data/imports/` + script/voiceover/subtitle/thumbnail metadata, if any
- The workflow's expected output format (duration, resolution, format) — learned from the user/journal

## Process
1. List the new videos in `data/imports/` (determine the not-yet-audited ones based on MEMORY.md)
2. **Visual/audio review (with Playwright MCP):**
   - Open the video file in the browser via a `file:///` URL (e.g. a simple HTML wrapper containing a `<video>` tag, or opening the file directly)
   - Seek the video to a few critical time points (0s, 25%, 50%, 75%, last frame)
   - Take a screenshot at each point (`browser_take_screenshot`)
   - Examine the screenshots with Read: visual quality, AI artifacts, subtitle readability, composition
   - If possible, also evaluate the audio (browser audio playback + a short confirmation/note from the user; the agent cannot listen to audio)
3. Give each video a 0-10 score on the criteria below:

   | Criterion | What to look at |
   |--------|--------------|
   | Hook strength (first 3s) | Does it hold the viewer, is the opening clear |
   | Narrative/script quality | Story flow, language errors, repetition |
   | Audio-video sync | Timing of the voiceover against visuals/subtitles |
   | Visual quality | Resolution, AI artifacts, transition quality |
   | Subtitle/text readability | Font, contrast, timing, spelling errors |
   | Format compliance | 9:16, duration (Shorts limit), audio level normalization |
   | CTA/closing | Is there a clear closing, is the brand/subscribe call appropriate |

3. Overall score = average of criteria (0-10), 1 decimal place
4. For each criterion with a score < 6, write a concrete problem description (with timestamp, if available)
5. Mark score ≥ 7 as "usable", < 7 as "unusable"
6. Write the results to `outputs/YYYY-MM-DD_video-kalite-agent_audit.md`

## Outputs
- `outputs/YYYY-MM-DD_video-kalite-agent_audit.md`:
  - Per video: overall score, criterion scores, concrete problem list, usable/unusable label
  - Batch summary: average score, usable video %

## Quality Bar
- Every low score (< 6) must be backed by a concrete, verifiable observation (timestamp, screenshot ref, etc.) — saying "bad" is not enough
- Criterion scores are not subjective; a short justification is written for each criterion

## Tools
- Playwright MCP (`browser_navigate`, `browser_take_screenshot`, `browser_evaluate` — `<video>.currentTime` for video seeking)
- For audio criteria: a human can share a short note (the agent cannot listen to audio)

## Integration
- The output is the input of the IMPROVEMENT_REQUEST skill: recurring/below-threshold problems turn into workflow requests there
- WEEKLY_QUALITY_REVIEW collects these reports
