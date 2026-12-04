# Skill: WORD_SCRIPT

## Purpose
Turn ASR word timings into correct text that can be shown on screen: fix mishearings,
pin onsets, convert to Turkish uppercase, and split into groups of
≤3 words without breaking the sentence.

## Serves Goals
- Text must stay readable
- (indirectly) Script must build in one pass — invalid grouping stops the generator

## Inputs
- `*_transcript.json` → `word_timestamps` (Whisper)
- `TimeTable.md` — line text, **onset corrections**, ASR deviation notes
- Script text (if any) — the correct version of mishearings
- Offset from CLOCK_ALIGN

## Process
1. Extract the word list and add the offset to every timing → **video clock**.
2. Apply the onset corrections from the TimeTable notes. A word's **start** comes
   from the TimeTable, its **end** stays from the ASR.
3. Sort ASR errors into three classes and fix them:
   | class | example | action |
   |---|---|---|
   | mishearing | `an çepli` → `UNSHAPED'İ`, `still` → `STİL` | fix the text, keep the timing |
   | word split | `asla`+`satları` → `STATLAR`, `arena`+`'ya` → `ARENAYA` | merge the slots |
   | early onset | `Usta` ASR 0.02 / real 0.42 | TimeTable onset |
   The TimeTable's "Sapmalar" (deviations) note usually already lists these corrections — look there first.
4. Convert to Turkish uppercase. **Do not use `.upper()`** — `i → İ`, `ı → I` by hand.
5. Group: at most 3 words on screen. Give the groups **by hand**, splitting at sentence/phrase boundaries.
   The automatic counter produces meaning-breaking readings like `TEK LİMİTİ / İSE HAYAL`.
6. Write to `captions.json` as `words` and `groups`.
   In the texture/glow preset, an exact `start/end` time is mandatory for every `words[]` entry;
   the active-word glow uses these timings directly.
7. If the user fine-tuned layer boundaries in AE by feel for the audio lead-in/tail,
   do not change the raw `words` timings. First match the human's grouping with `groups`,
   then write the exact `inPoint/outPoint` differences into the 1-based `chunkOverrides`.

## Outputs
- The `words` (in video clock, CAPS) and `groups` blocks in `captions.json`
- To the report: a one-by-one list of the ASR corrections made

## Quality Bar
- Every group is ≤3 words (enforced by the generator).
- No group spans two zones.
- Every word is grouped exactly once (the generator reports missing/duplicate indices by name).
- Group boundaries are sentence/phrase boundaries — not counter boundaries.
- Turkish CAPS are correct: `İLK`, `BAŞLADIK`, `MANTIK`, `ÇIKIYORSUN`.
- The text on screen and the audio heard are **the same word** (not what the ASR misheard).
- If there is a human timing reference, no single global offset was applied; each difference is kept
  in the `chunkOverrides` entry of the relevant caption.
- In the texture/glow preset, all visible words match `words[]` one to one;
  no estimated/evenly split timings are produced for the highlight.

## Tools
- `.claude/skills/ae-text-caption/scripts/gen_captions.py` — grouping validation happens here

## Integration
Takes the offset from CLOCK_ALIGN. Completes `captions.json` together with ZONE_MAP.
Group boundaries must be compatible with ZONE_MAP's zone windows — otherwise the generator stops.
