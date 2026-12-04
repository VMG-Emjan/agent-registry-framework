# Skill: SCENE_MAP

## Purpose
Find the scene boundaries and transition windows in the source video with frame accuracy, and map what each block shows on screen to the scene in the target timetable.

## Serves Goals
- Scene boundaries fit the table (boundary deviation ≤2 frames)
- Transitions stay intact (detecting the transition windows correctly first is essential)

## Inputs
- Source video path
- Target timetable (TimeTable md/pdf/json) — scene name, text, start/end/duration
- `MEMORY.md` → known pitfalls

## Process

### 1. Technical profile
```bash
ffprobe -v error -show_entries stream=index,codec_type,codec_name,r_frame_rate,nb_frames,width,height:format=duration -of default=nw=1 "SRC.mp4"
```
fps, total frames, duration, whether there is an audio stream — note them all. Frame duration = 1/fps; from here on everything is in frames.

### 2. Read the target table
If it is a PDF, extract the text with `pypdf` (`pdftoppm` is **not installed** on this machine, and the Read tool cannot open the PDF):
```python
from pypdf import PdfReader
print("\n".join(p.extract_text() for p in PdfReader(PATH).pages))
```
If there are multiple copies, the path the user gave is authoritative. Compare it with the local duplicate and report any difference.

Extract from the table: the scene groups and each group's absolute start/end time. Add the gaps between groups (the difference between one scene's end and the next one's start) to the preceding scene — the total must equal the target.

### 3. Scan boundaries in stages
**Do not settle for a single threshold.** All three thresholds are run:
```bash
ffmpeg -i "SRC.mp4" -filter:v "select='gt(scene,0.2)',showinfo"  -f null - 2>&1 | grep -oE "pts_time:[0-9.]+" | tr '\n' ' '
ffmpeg -i "SRC.mp4" -filter:v "select='gt(scene,0.06)',showinfo" -f null - 2>&1 | grep -oE "pts_time:[0-9.]+" | tr '\n' ' '
ffmpeg -i "SRC.mp4" -filter:v "select='gt(scene,0.02)',showinfo" -f null - 2>&1 | grep -oE "pts_time:[0-9.]+" | tr '\n' ' '
```
- 0.2 → hard cuts
- 0.06 → flash / fast transition
- 0.02 → slow dissolve

A cluster of consecutive pts values is **a single transition window**, not separate scenes. Note the start and end of the window separately; both are needed in the frame budget.

To focus on a specific range, add `-ss <t> -t <d>` — the returned pts values are **relative to the `-ss` offset**; add the offset to them.

If the scene count still does not match the table, go down to 0.01. If it is not found there either, escalate — do not fabricate the boundary.

### 4. Map content by eye
Boundary times are only numbers. No mapping is done without seeing which block belongs to which text.

Sample 2-4 frames from inside each block:
```bash
ffmpeg -v error -ss <t> -i "SRC.mp4" -frames:v 1 -vf scale=180:-1 "fr/t<t>.png" -y
```
Assemble a contact sheet (PIL, `scripts/contact_sheet.py`) and **read it**.

### 5. Write the map
| video range (s) | frame range | what is on screen | target scene | target duration |
|---|---|---|---|---|

Also a transition windows table:
| window (s) | frame range | type (cut/dissolve/flash) | which scene it belongs to |
|---|---|---|---|

## Outputs
- Scene map + transition window table (shown to the user, input to `TIME_BUDGET`)
- Contact sheet image (scratchpad)
- Note: the map is written to the journal so the next revision of the same video does not measure again

## Quality Bar
- Every target scene has a counterpart in the video **or** its absence is written explicitly
- The start and end frame of every transition window is determined
- The sum of the block frame ranges equals the source frame count
- The mapping was made by looking at the contact sheet, not guessed from time proximity

## Tools
- `ffprobe`, `ffmpeg` (scenedetect + showinfo)
- `pypdf` (reading PDF tables)
- `scripts/contact_sheet.py`
- Bash tool mandatory — in PowerShell, `movie=` lavfi silently returns empty on a Windows path

## Integration
Its output is the direct input of `TIME_BUDGET`. If the scene count does not match the table, `TIME_BUDGET` is not run; escalate.
