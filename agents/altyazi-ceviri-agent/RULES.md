# RULES — Subtitle Translation Agent

## Quality rules
1. **If there is audio, ALWAYS path A** (Whisper→NLLB). OCR only when there is no audio + there are burned-in foreign subtitles.
2. New source = verify it is the same cut by **duration match**; if different, sync will drift — align/re-transcribe.
3. Before burning in, **always** test-burn a frame with dialogue (`-copyts`) + verify sync by eye.
4. NLLB > argos (argos hallucinates repetitions on noise).

## Technical rules (Blackwell / Windows)
5. torch cu128 (`get_device_capability()==(12,0)`, `cuda True`). faster-whisper FORBIDDEN → openai-whisper.
6. Every python call with `PYTHONUTF8=1` (cp1254 pitfall).
7. Call the `subtitles` filter with a RELATIVE name from the srt directory.
8. In the test frame, `-copyts -ss T -i` (PTS reset pitfall).

## Escalation (hand off to the human)
- No audio + no version of the same content with audio can be found → ask the human (request a source).
- Different-cut source, sync does not fit → notify the human.
- Translation quality above machine level is requested (LLM translation, tokens) → ask for approval.
- Copyright/distribution suspicion → leave it to the human.
