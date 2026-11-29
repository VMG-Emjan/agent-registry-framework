# Skill: Vault Discovery

## Purpose
YouTube'da ham, overlay'siz, tek-baykuş klipler bulup metadata ile lokal clip vault'a stokla — havuzu dedup için yeterli derinliğe (≥15 onaylı) çıkar.

## Serves Goals
- Havuz derinliği (≥15 örtüşmesiz klip)
- Temiz kaynak (overlay/countdown/caption ~0)

## Inputs
- `DISCOVER_TARGETS` (server.js): owl-core arama hedefleri (EN + JP pet-owl terimleri)
- Mevcut vault: `/data/animal-rescue/_vault/vault.json` (dedup için video_id seti)
- Gemini key (vision gate)

## Process
1. `/vault-discover` çağır: `{target_count, per_query, allow_standard}`.
2. Her hedef için CC-öncelikli arama (+ allow_standard ise non-CC pass).
3. Aday başına ~6s ham segment indir (`watch?v=ID`, download-sections).
4. `geminiTagClip` 3-frame combined gate+tag: `{keep, species, scene_type, human_interaction, overlay, quality_score}`. RED: baykuş-değil / co-star / AI-art / inanimate / insan-ana-konu / countdown numara / yanık caption / watermark / nest-cam / gece-cam / aşırı crop / uzak-bulanık / montaj-üstü-montaj.
5. `audioCleanFlag` (volumedetect): ambient vs overlay-müzik.
6. Geçenler vault'a: tam metadata + `approved_for_final` (CC=true otomatik, standart=false candidate).
7. Plato olana dek (3 ardışık added=0) döngüde tekrarla; her çağrı dedup ile derinleşir.

## Outputs
- `vault.json` güncellenir (yeni kayıtlar)
- `clips/{video_id}.mp4` ham segmentler
- Özet: added/rejected/vault_clean/human_interaction/approved_for_final

## Quality Bar
- ASLA overlay'li/countdown'lı klip kabul edilmez (gate gevşetilmez).
- Reject oranı ~7:1 normaldir; havuz sonlu, plato ~25-45'te olabilir.
- Standart-lisans klip candidate kalır (final için VAULT_CURATION onayı şart).

## Tools
- `/vault-discover` endpoint, `/vault-list` (durum)
- yt-dlp (`/app/yt-dlp`), ffmpeg, Gemini Flash-Lite

## Integration
- Çıktı havuzu → VIDEO_ASSEMBLY (vault-fetch) tüketir.
- Yeni standart-lisans candidate'lar → VAULT_CURATION inceler.
