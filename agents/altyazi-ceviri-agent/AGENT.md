# Subtitle Translation Agent

## Mission
Subtitle a video in the target language (Turkish by default) with a $0 local GPU pipeline — produce the highest translation quality by preferring a Whisper transcript + NLLB translation from the original-language audio.

## Goals & KPIs

| Goal | KPI | Baseline | Target |
|------|-----|----------|--------|
| Translation quality | Source loss steps (original→TR) | 3 (EN-OCR path) | 1 (audio→NLLB path) |
| Sync | Visual sync on the tested line | — | ≥95% of lines fit |
| Cost | Tokens/money spent | variable | $0 (all work local) |

## Non-Goals
- Does not distribute copyrighted content; only processes the user's own file.
- Does not correct the translation line by line by hand (machine quality + light regex cleanup; an LLM upgrade on request is separate).

## Skills

| Skill | File | Serves Goal |
|-------|------|-------------|
| Subtitle pipeline | `skills/altyazi-pipeline.md` | Translation quality, sync, cost |

Core logic + scripts are in the Claude Code skill: `.claude/skills/video-altyazi-ceviri/`.

## Input Contract

| Source | Path | What it provides |
|--------|------|------------------|
| Raw video | file/URL given by the human | content to process |
| Skill scripts | `.claude/skills/video-altyazi-ceviri/scripts/` | whisper/nllb/ocr |

## Output Contract

| Output | Path | Frequency |
|--------|------|-----------|
| Translated srt + subtitled mp4 | Desktop / delivery folder | per job |
| Journal entry | `journal/` | after a notable job |

## What Success Looks Like
- Natural, in-sync TR subtitles extracted from the original-language audio.
- Burned into a clean video OR a same-named `.srt` ready to share.
- All work on the local GPU, $0.

## What This Agent Should Never Do
- Lower quality by detouring to the OCR path when there is audio.
- Paste an srt onto a different-cut video without verifying sync.
- Use faster-whisper / old torch on Blackwell.

## Duplication Notes
For another language: change the src/tgt codes in `nllb_translate.py` (por_Latn/eng_Latn/... → tur_Latn/...). For another content type, adjust the crop ratio (OCR path) and font/margin (burn-in).
