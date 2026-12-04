# Skill: YouTube Benchmark Review

## Purpose
Actually watch the YouTube Shorts links given by the user in the browser (with frame-by-frame screenshots), and compare them visually/structurally with the videos produced by your own pipeline.

## Serves Goals
- Usable video rate ≥ 80%
- Average quality score ≥ 7.5
- Improvement cycle ≤ 1 cycle/week

## Inputs
- YouTube Shorts URLs given by the user (benchmark)
- Your own produced video to compare (`data/imports/`)
- Playwright MCP (browser access)

## Process

### A. Watch the benchmark video
1. Go to the YouTube link with `browser_navigate`
2. If there is an ad/cookie banner, close it (find the element with `browser_press_key` / `browser_snapshot`)
3. If the video is playing, pause it: 
   ```js
   () => { const v = document.querySelector('video'); v.pause(); return {duration: v.duration}; }
   ```
4. Get the duration, pick 5 time points: 0%, 25%, 50%, 75%, 95%
5. For each point:
   ```js
   (t) => { const v = document.querySelector('video'); v.currentTime = t; }
   ```
   then `browser_wait_for({time: 0.5})`, then `browser_take_screenshot`
6. Examine each screenshot with Read and take notes:
   - Hook/opening (first frame): what is shown, is there text
   - Visual quality: resolution, sharpness, color
   - Subtitle style: font, position, contrast, animation
   - Composition: is the frame full (does it fill 9:16 completely), are there margins
   - Closing/CTA frame

### B. Watch your own video the same way
7. **`file://` is blocked in Playwright** — start a simple HTTP server in the `data/imports/` folder (`python -m http.server <port> --bind 127.0.0.1`, in the background), then go to `http://127.0.0.1:<port>/<dosya>` with `browser_navigate` and add the video element:
   ```js
   () => { document.body.innerHTML = '<video src="<url>" style="width:100vw"></video>'; }
   ```
8. **Seeking with `v.currentTime = X` does not update the frame in headless mode** (a stale frame ends up in the screenshot). Instead: `v.currentTime=0; v.play()`, `browser_wait_for` for a few seconds, then `v.pause()` and a screenshot. In some browsers it may jump straight to the end instead of playing in real time — a separate play/pause cycle for the start and end frames may be enough.
9. Apply the note template from section A (at least the start + end frames)

### C. Compare
9. Benchmark vs your own video, take side-by-side notes criterion by criterion:

   | Criterion | Benchmark (link) | Own video | Difference/Problem |
   |--------|-------------------|--------------|------------|
   | Hook/opening | | | |
   | Visual quality/resolution | | | |
   | Subtitle style | | | |
   | Composition (9:16 fill) | | | |
   | Closing/CTA | | | |

10. Feed each "Difference/Problem" row into the VIDEO_QUALITY_AUDIT scoring (update/justify the score of the related criterion)
11. If there are recurring/concrete differences, flag them as input for IMPROVEMENT_REQUEST

## Outputs
- `outputs/YYYY-MM-DD_video-kalite-agent_benchmark-compare.md`: comparison table + screenshot observations
- Reference/update to the VIDEO_QUALITY_AUDIT report

## Quality Bar
- For each criterion, a note based on at least one screenshot observation each from the benchmark and your own video
- Not "better/worse" — describe the concrete visual difference (e.g. "in the benchmark the subtitles are in the bottom 20% of the screen with a yellow outline; in ours it is plain white text in the middle, low readability")

## Tools
- `mcp__playwright__browser_navigate`
- `mcp__playwright__browser_evaluate` (video seek/pause, local file render)
- `mcp__playwright__browser_take_screenshot`
- `mcp__playwright__browser_wait_for`

## Integration
- Feeds/updates VIDEO_QUALITY_AUDIT
- The result goes into IMPROVEMENT_REQUEST as a concrete difference backed by visual evidence
