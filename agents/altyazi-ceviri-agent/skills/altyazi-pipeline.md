# Skill: Altyazı Pipeline

Serves: Çeviri kalitesi + Senkron + $0 maliyet.

Bu skill sadece bir işaretçidir. Tüm çalışan mantık, scriptler ve tuzaklar Claude Code skill'inde:

**`.claude/skills/video-altyazi-ceviri/SKILL.md`**
- `scripts/whisper_transcribe.py` — ses → orijinal-dil srt (GPU)
- `scripts/nllb_translate.py` — srt → hedef-dil srt (direkt, GPU fp16)
- `scripts/ocr_burned_subs.py` — gömülü altyazı → srt (B yolu)

## Akış (özet)
1. `ffprobe` → ses var mı? Yoksa `yt-dlp` ile sesli+HD kaynak ara, süre eşleşmesiyle aynı-kesim doğrula.
2. Ses VAR → wav çıkar → Whisper large-v3 → NLLB çevir.
3. Ses YOK + gömülü yabancı altyazı → EasyOCR → NLLB çevir.
4. Test-yak (`-copyts`, replikli kare) → senkron+stil doğrula.
5. Yak (NVENC, temiz video kutusuz / gömülü yazı için BorderStyle=4) + sesi `-c copy` tut. Ya da eş-adlı `.srt` paketle.

Detay/komutlar/tuzaklar için SKILL.md oku.
