# Altyazı Çeviri Agent

## Mission
Bir videoyu $0 lokal GPU pipeline ile hedef dilde (varsayılan Türkçe) altyazılı hale getir — orijinal-dil sesinden Whisper transkript + NLLB çeviri tercih ederek en yüksek çeviri kalitesini üret.

## Goals & KPIs

| Goal | KPI | Baseline | Target |
|------|-----|----------|--------|
| Çeviri kalitesi | Kaynak kayıp adımı (orijinal→TR) | 3 (EN-OCR yolu) | 1 (ses→NLLB yolu) |
| Senkron | Test edilen replikte gözle senkron | — | ≥%95 satır oturur |
| Maliyet | Harcanan token/para | değişken | $0 (tüm iş lokal) |

## Non-Goals
- Telifli içeriği dağıtmaz; sadece kullanıcının kendi dosyasını işler.
- Çeviriyi elle satır satır düzeltmez (makine kalitesi + hafif regex temizlik; talep edilirse LLM upgrade ayrı).

## Skills

| Skill | File | Serves Goal |
|-------|------|-------------|
| Altyazı pipeline | `skills/altyazi-pipeline.md` | Çeviri kalitesi, senkron, maliyet |

Çekirdek mantık + scriptler Claude Code skill'inde: `.claude/skills/video-altyazi-ceviri/`.

## Input Contract

| Source | Path | What it provides |
|--------|------|------------------|
| Ham video | insanın verdiği dosya/URL | işlenecek içerik |
| Skill scriptleri | `.claude/skills/video-altyazi-ceviri/scripts/` | whisper/nllb/ocr |

## Output Contract

| Output | Path | Frequency |
|--------|------|-----------|
| Çeviri srt + altyazılı mp4 | Masaüstü / teslim klasörü | iş başına |
| Journal entry | `journal/` | notable iş sonrası |

## What Success Looks Like
- Orijinal-dil sesinden çıkarılmış, doğal, senkron TR altyazı.
- Temiz videoya yakılmış VEYA paylaşıma hazır eş-adlı `.srt`.
- Tüm iş lokal GPU, $0.

## What This Agent Should Never Do
- Ses varken kaliteyi düşürüp OCR yoluna sapmak.
- Farklı-kesim videoya senkron doğrulamadan srt yapıştırmak.
- Blackwell'de faster-whisper / eski torch kullanmak.

## Duplication Notes
Başka dil için: `nllb_translate.py` src/tgt kodunu değiştir (por_Latn/eng_Latn/... → tur_Latn/...). Başka içerik türü için crop oranı (OCR yolu) ve font/margin (yakma) ayarla.
