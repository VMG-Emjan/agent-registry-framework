# Skill: TIME_BUDGET

## Purpose
Turn the scene map into an **output frame budget** whose total exactly equals the target, and present it for human approval.

## Serves Goals
- Total duration fits the target (≤1 frame deviation)
- Transitions stay intact (1× regions are reserved in the budget)

## Inputs
- `SCENE_MAP` output: block frame ranges + transition windows + target scene mapping
- Target total duration
- fps

## Process

### 1. Target frame count
`hedef_kare = round(hedef_süre × fps)` (target frames = round(target duration × fps))

Most target durations do not divide evenly into frames (31.64 s @30fps = 949.2). Pick the nearest integer, **note the deviation and report it** — do not round silently.

### 2. Target frames per scene
Convert each target scene's duration to frames and round. If the total does not equal `hedef_kare` (target frames), add/subtract the difference to/from **the longest scene** (where the proportional effect is smallest).

### 3. Reserve the fixed regions
These regions are not retimed; their frame counts stay the same as the source:
- **Transition windows** (dissolve/flash/cut) → 1×, absolute
- **The last 0.2 s of each scene** (6 frames @30fps) → 1×, preserves the exit transition

The scene's body budget = scene target − fixed regions.

### 4. Body factor
`faktör = gövde_çıktı_kare / gövde_kaynak_kare` (factor = body output frames / body source frames)

| factor | meaning | decision |
|---|---|---|
| < 1 | speed-up | Speed up instead of dropping frames — leaves no seam. Up to 15% is not noticeable to the eye. |
| 1.0 – 2.0 | slow-down | Plain `setpts` is enough |
| > 2.0 | heavy slow-down | **Do not use plain slow-down.** Apply slow-down + freeze. |

### 5. Slow-down + freeze (factor > 2)
Split the scene into three:
1. **Body**: the source animation ~1.5× slower
2. **Hold**: the last frame of the body, frozen for the remaining duration
3. **Tail**: the last 0.2 s, 1×

`hold_kare = sahne_hedefi − gövde_çıktı − kuyruk − geçiş` (hold frames = scene target − body output − tail − transition)

The frame to freeze is the one **just before** the tail (so the tail does not replay it).

### 6. Verify the total
The sum of all piece output frames must equal `hedef_kare` **exactly**. If it does not, fix the table; do not proceed to `RETIME_BUILD`.

### 7. Present for approval
Two tables for the user:

**Frame budget**
| scene | source (s) | output (s) | output frames | operation |
|---|---|---|---|---|

**Risks** — approval is not requested until these are written:
- What percentage of the extension falls on a single scene
- Whether that scene has enough motion, or whether a long static region will result
- Scenes whose factor exceeds 1.5× or drops below 0.85×

Then **stop and wait for explicit approval.** Silence is not approval.

## Outputs
- Frame budget table (the source of the `PIECES` list for `RETIME_BUILD`)
- Risk note
- Approval record (who approved which table, and when)

## Quality Bar
- Piece frame total = target frames, exactly
- Every transition window is marked 1× in the budget
- The last 0.2 s of every scene is marked 1× in the budget
- No scene with factor > 2 is left to plain slow-down
- The risk note is written and numeric

## Tools
Arithmetic; no external tools. Show the arithmetic in writing — the user must be able to audit it.

## Integration
Takes input from `SCENE_MAP`; after approval it feeds `RETIME_BUILD`. Without approval the flow stops here.
