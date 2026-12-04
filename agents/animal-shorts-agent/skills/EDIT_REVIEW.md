# Skill: Edit Review

**Serves:** Reading the edit score → a SINGLE-variable improvement in the next video.

**Golden rule:** The user gives the score. The agent does not invent scores, does not evaluate itself, does not say "I'd give it an 8".

## When to run
The user said they filled in a `{row}/edit_score.md` file, or the score fields in the file are filled.

## Form (generated automatically at the end of the build)

```
## 1. Ritim & sıra          Puan: __   Not: ...
## 2. Overlay & yazı düzeni Puan: __   Not: ...
## 3. Kadraj & geçişler     Puan: __   Not: ...
## 4. Müzik & ses           Puan: __   Not: ...
## Ortalama:
## Bir sonraki videoda düzeltilecek TEK şey:
```

(English gloss of the form fields: 1. rhythm & order, 2. overlay & text layout, 3. framing & transitions, 4. music & audio; `Puan` = score, `Not` = note, `Ortalama` = average, last line = "the ONE thing to fix in the next video".)

Host path: `%USERPROFILE%\Desktop\Veri Analizi\n8n\animal-rescue\{row}\edit_score.md`
A filled-in form is NEVER overwritten.

## Steps

### 1. Read
Read the form together with the same row's `build.json` — the score must match what was actually done in that video.

### 2. Pick the lowest axis
If more than one axis is equally low, the user's "düzeltilecek TEK şey" (the ONE thing to fix) line decides. If that is also empty, ask the user.

### 3. Define a single variable
Map from axis to action — each row is a SINGLE change:

| Dropped axis | Likely root cause | Single variable |
|---|---|---|
| Ritim & sıra (rhythm & order) | Weak opening / flat ending | Order rule (hook metric) or ask the user for a different clip cut |
| Ritim & sıra (rhythm & order) | Video feels long/short | Number of clips or the user's cut duration — **the code does not cut**; tell the user |
| Overlay & yazı (overlay & text) | Caption unreadable / overflowing | Font size, line spacing or caption length (28-character limit) |
| Overlay & yazı (overlay & text) | Title band overpowering | Band opacity / font size |
| Kadraj & geçişler (framing & transitions) | Blurred band takes up too much space | **A source problem, not code** — ask for a vertical clip; a crop suggestion is the user's decision |
| Kadraj & geçişler (framing & transitions) | Transitions are harsh | Suggest adding a transition effect (currently a hard cut) |
| Müzik & ses (music & audio) | Silent gap is audible | Music is OFF (rule 6b) — do not bring the bed back. Single variable: pick a clip without in-clip pauses (measure with `silencedetect`) |
| Müzik & ses (music & audio) | Clip audio noisy/muted | **DO NOT ADD a filtering gate to the engine** (rule 6e, 2026-09-08 — secondary filtering is forbidden). Single variable = pick another clip |

### 4. Apply and measure
- Make the change (server.js or a build parameter).
- Build into a new row **with the same clip set** — so the difference comes from the edit change, not from the clips.
- Ask the user for a new form.

### 5. Decide
| Result | Action |
|---|---|
| Axis rose | Make the change permanent, write it to `MEMORY.md` as a "Confirmed Pattern" |
| Axis same/dropped | REVERT the change, write it to `MEMORY.md` as a "failed hypothesis", **STOP and ask a HUMAN** |
| Same axis low in 2 consecutive videos | STOP, report the root cause, do not move on to a third attempt on your own |

### 6. Log
`journal/entries/`: row, dropped axis, the single change made, result. Do not write keys.

## Pitfalls
- If two variables are changed at once, it cannot be measured which one worked — in the past this turned fixes into whack-a-mole.
- Some axes are not solved with CODE (framing = source clip is horizontal, rhythm = the user's cut). If the root cause is in the source, do not change code; tell the user.
- If the user says verbally "that was bad", write it into the form (relaying the note, without inventing a score on the user's behalf) and proceed that way.
