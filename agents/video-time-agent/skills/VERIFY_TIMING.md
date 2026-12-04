# Skill: VERIFY_TIMING

## Purpose
Prove, by measuring the produced video, whether it hit the target, and report the weak side of the result honestly.

## Serves Goals
- Delivery is measured (deliveries with verification skipped: 0 — absolute)

## Inputs
- `RETIME_BUILD` output video
- Target total duration + target scene boundaries
- The approved `TIME_BUDGET` table

## Process

### 1. Duration and frames
```bash
ffprobe -v error -count_frames -select_streams v \
  -show_entries stream=nb_read_frames,r_frame_rate,width,height:format=duration \
  -of default=nw=1 "OUT.mp4"
```
Does the frame count equal the budget total, and how far does the duration deviate from the target — write both.

### 2. Re-measure the boundaries
Scene-detect is run again on the output (same staged thresholds):
```bash
ffmpeg -i "OUT.mp4" -filter:v "select='gt(scene,0.03)',showinfo" -f null - 2>&1 | grep -oE "pts_time:[0-9.]+" | tr '\n' ' '
```
Put the measured values next to the targets:

| boundary | measured (s) | target (s) | deviation |
|---|---|---|---|

**Dissolve reading note:** detect fires at the moment the dissolve *starts*; the scene boundary is where the window **ends**. Do not confuse the two — otherwise you will report a deviation that does not exist.

### 3. Visual check
Make a contact sheet from the output (`scripts/contact_sheet.py`) and **read it**:
- Are the transitions intact
- Is the hold in the expected place, holding the expected frame
- Are there jumps/seams in the sped-up scenes

### 4. Audio stream
If silent delivery was requested:
```bash
ffprobe -v error -select_streams a -show_entries stream=index -of csv=p=0 "OUT.mp4"
```
It must return empty.

### 5. Write the weak side
A mandatory section in the report. At least the following are checked:
- Is there a long static region (how many seconds, in which scene, is the cause the retime or was it already static in the source)
- Visibly noticeable slowdown/speedup
- Content that was filled in with no counterpart in the source

If no weak side was found, write explicitly **"zayıf yan görülmedi"** ("no weak side observed"). Leaving the section empty is an incomplete delivery.

### 6. Report
`outputs/YYYY-MM-DD_video-time-agent_<video>.md`:
1. Output path, frame count, duration, deviation from target
2. Scene-by-scene source → output → applied operation table
3. Measured boundary vs target deviation table
4. Number of source frames used / discarded
5. Weak side
6. If a part was handed off, to which agent

## Outputs
- Delivery report (`outputs/`)
- Journal entry
- If the target was not met: deviation number + escalation

## Quality Bar
- All four measurements (duration/frames, boundaries, contact sheet, audio) have been done
- Duration deviation ≤1 frame, largest boundary deviation ≤2 frames — otherwise escalate
- Deviations are not rounded, written as numbers
- The weak side section is filled in

## Tools
- `ffprobe -count_frames`
- `ffmpeg` scenedetect
- `scripts/contact_sheet.py`

## Integration
The last step of the flow. If the target was not met, go back to `TIME_BUDGET`; **if it still fails after two attempts**, stop, show the number, and hand off to a human (`HEARTBEAT.md` escalation).
