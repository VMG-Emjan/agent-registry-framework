# Skill: Video Assembly

## Purpose
Vault'tan temiz klipler seçip Owl Core countdown Shorts üret: hybrid ses + içeriğe özel caption + renkli sayılı overlay (#1 en sonda).

## Serves Goals
- Stabil kalite (≥7.0)
- Klip çeşitliliği (dedup, son 5 row'da kullanılan tekrar yok)
- Referans his (≥4 insan-etkileşim dengeli)

## Inputs
- Vault: onaylı, overlay'siz klipler (`/vault-fetch`)
- Music bed: `_assets/music_bed.m4a`
- Overlay payload: `{title, highlight, label, auto_captions:true}`

## Process
1. `/mkdir {row}` (container-owned dizin + default captions.srt).
2. `/vault-fetch {row, count, dedup_window, final_only, require_human}`:
   - `final_only=true` (varsayılan): sadece `approved_for_final` klipler.
   - `require_human=true`: insan-etkileşim dengeli seçim.
   - Dedup: son 5 row'da kullanılanı hariç tut. Klipleri `scene_NN_1.mp4` kopyala.
   - **Not:** `count`'u 6-8 tut — curate bazılarını eleyebilir, ≥3 kalmalı.
3. `/curate {row}`: assembly-seviye 3-frame vision gate (vault'tan kaçan overlay/toy/hawk son savunma); hayatta kalanları contiguous renumber.
4. `/run {row, overlay}`:
   - Klip i → rank `N-i` (#1 en SON klipte, suspense).
   - Hybrid ses: clip audio (0.9, ambient ise) + music bed (0.15) + loudnorm -14 LUFS; loud-overlay sesli klip MUTE.
   - auto_captions: her klibe Gemini bakıp içeriğe özel caption + dedup.
   - ASS: Arial Black başlık+renkli numara, ince bant, Verdana label.

## Outputs
- `/data/animal-rescue/{row}/output.mp4` (host: `%USERPROFILE%\Desktop\n8n\animal-rescue\{row}\output.mp4`)
- `attribution.txt` (kaynak + lisans)

## Quality Bar
- `/run` <3 temiz klipte hata fırlatır → count artır / vault genişlet.
- Final karede SADECE bizim overlay (kaynak yanık numara/caption yok).
- Ses var (probe: aac).

## Failure Modes (öğrenilmiş)
- Dedup, TEST row'larını da dışlar → iyi klipler kilitlenir, kuyruk zayıflar. Üretim öncesi test-row usage'ı temizle veya `dedup_window` ayarla.
- Başarısız run klipleri "used" işaretler (fetch-anında) → dedup zehirlenir. Düzeltme: kullanım sadece başarılı render'da işaretlenmeli (`_vault_pick.json` sidecar).

## Integration
- Vault'tan tüketir (VAULT_DISCOVERY çıktısı).
- Çıktı → QUALITY_GATE skoru.
