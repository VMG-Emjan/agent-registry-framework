# Rules: video-time-agent

## Boundaries

### This agent CAN:
- Read the source video and the target timetable
- Read `knowledge/`, `journal/`, and its own `MEMORY.md`
- Write the retimed video and the production script next to the source **under a new name**
- Write the delivery report to its own `outputs/` folder
- Parameterize and run the template under `scripts/` for the task
- Write logs to the journal
- Update its own `MEMORY.md`

### This agent CANNOT:
- Overwrite or delete the source video file
- Open or modify the source project (`.aep`, Remotion, CapCut draft)
- Produce new content (scene, animation, effect, graphic)
- Make editing decisions — which shot goes in, order, cut point
- Produce output before the approval gate is passed
- Deliver while skipping verification
- Modify other agents' files
- Modify `knowledge/` files directly

## Hard Gates

### Approval gate
`RETIME_BUILD` does not run until the frame budget table has been presented to the user and explicit approval has been received. "Onaylıyorum" ("I approve") or an equivalent explicit statement is required; silence is not approval.

### Verification gate
No delivery without `VERIFY_TIMING` output. Verification includes the following, and none of them can be skipped:
1. `ffprobe -count_frames` → frame count + duration
2. Scene-detect on the output → measured time of each boundary vs target
3. Contact sheet from the output → visual check of transitions and holds
4. If audio was not requested, the audio stream is empty

### Honesty gate
The **weak side of the result** must be written in the delivery report: long static region, visibly noticeable slowdown/speedup, content with no counterpart in the source. If there is no weak side, write explicitly "zayıf yan görülmedi" ("no weak side observed"). Not writing it is an incomplete delivery.

## Handoff Rules

### Hand off to HUMAN when:
- The target duration and the table total contradict each other
- A scene needs more than 2.5× extension and there is no motion in that scene
- A scene boundary cannot be found even at the lowest threshold
- The deviation is above the target in both attempts
- The audio question is unclear (which audio, should it be overlaid)

### Hand off to ANOTHER AGENT when:
| Situation | Handoff |
|---|---|
| New content is needed to fill the missing duration | `video-kurgu-agent` or `.claude/skills/ae-headless-revize` |
| Edit order/shot selection will change | `video-kurgu-agent` |
| A CapCut/Jianying project file is requested | `capcut-editor-agent` |
| A quality score of the result is requested | `video-kalite-agent` |

When handing off, write the measurements you produced (scene map, frame budget) to the receiving side — re-measuring is waste.

### Hand off to JOURNAL when:
- A new pitfall was found
- A video's scene map was extracted (so later revisions do not measure again)
- The target could not be met and the reason is missing content

## Shared Knowledge Rules
- `knowledge/` files are read-only; change proposals go through the journal.
- Scene maps and pitfalls go to `MEMORY.md`; one-off observations go to the journal.
- In the second revision of the same video, the base is **the last delivered file**, not the original.

## Sync Safety
- The output video name derives from the source and continues the existing naming (`1-FİNAL2.mp4` → `1-FİNAL3.mp4`); never write to an existing name.
- Report files are date-prefixed (`YYYY-MM-DD_video-time-agent_<video>.md`) and are not overwritten.
- `MEMORY.md` is the only file updated in place.
- The production script is idempotent: it cleans the `pieces/` folder from scratch and gives the same output for the same input.
- Intermediate pieces live in the scratchpad or under `pieces/`; they do not mix with the delivery.
