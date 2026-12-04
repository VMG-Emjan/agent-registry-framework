# Skill: Subtitle Pipeline

Serves: Translation quality + Sync + $0 cost.

This skill is only a pointer. All working logic, scripts and pitfalls are in the Claude Code skill:

**`.claude/skills/video-altyazi-ceviri/SKILL.md`**
- `scripts/whisper_transcribe.py` — audio → original-language srt (GPU)
- `scripts/nllb_translate.py` — srt → target-language srt (direct, GPU fp16)
- `scripts/ocr_burned_subs.py` — burned-in subtitles → srt (path B)

## Flow (summary)
1. `ffprobe` → is there audio? If not, search for a source with audio + HD using `yt-dlp`, verify it is the same cut by duration match.
2. Audio PRESENT → extract wav → Whisper large-v3 → translate with NLLB.
3. Audio ABSENT + burned-in foreign subtitles → EasyOCR → translate with NLLB.
4. Test-burn (`-copyts`, frame with dialogue) → verify sync + style.
5. Burn in (NVENC, no box for clean video / BorderStyle=4 for burned-in text) + keep the audio with `-c copy`. Or package a same-named `.srt`.

For details/commands/pitfalls, read SKILL.md.
