# final-sablonlar

Drop the videos **you finished yourself** (edited by hand) here. The agent reads them, measures them, and learns your editing rhythm.

## How to use

1. Copy the finished video into this folder (mp4 / mov / mkv / webm)
2. Say "şablonu güncelle" ("update the template")
3. The agent runs `STYLE_EXTRACT` and produces `outputs/style_report.json` + a markdown summary

## What is measured

| Measure | Meaning |
|---|---|
| Median shot length | Your typical cut interval |
| Cuts per minute | Your editing tempo |
| Fast shot ratio (<1s) | How often you make shock cuts |
| Long shot ratio (>6s) | Breathing room |
| Opening shot length | How you edit the first 5 seconds |

## What CANNOT be measured (honest limit)

- **Zoom ratio and framing shifts** — cannot be reliably extracted from a finished frame; no made-up numbers are produced
- Transition/effect types
- Whether a cut was motivated by the audio or the picture

For these, either you describe them ("I always use 118% zoom"), or they are learned over time from the revision history.

## How many videos are needed

At least **3**. "This is your style" is not concluded from a single video — that video may be specific to its content.

## The agent does not touch these files

It only reads them. It does not modify, delete or move them.
