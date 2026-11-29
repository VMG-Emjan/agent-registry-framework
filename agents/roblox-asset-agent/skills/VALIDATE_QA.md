# Skill: VALIDATE_QA

## Purpose
Asset'i "tamamlandı" saymadan önce statik + görsel + işlevsel doğrula, manifest yaz, karantinada tut — onaysız production/upload yok.

## Serves Goals
- Kalite kapısı
- Lisans/güvenlik
- Onay disiplini

## Inputs
- Üretilen/temin edilen asset (karantinada)
- `brief.md` (bütçe/collision/lisans hedefleri)
- Üretim parametreleri (yol, prompt/seed, kaynak ID)

## Process
1. **Statik doğrula:** format, boyut(stud), triangle sayısı (bütçe içi mi), materyal/texture sayısı, texture çözünürlük, alpha, pivot/PrimaryPart, script (0 olmalı — Creator Store'da tarandı), lisans.
2. **Görsel doğrula:** `screen_capture` iki açı + yakın/uzak + mobil çözünürlük. Watermark/baked shadow/anlamsız yazı/UI okunabilirlik kontrol.
3. **İşlevsel doğrula:** Collision tipi doğru, Anchored durumu, network ownership, animasyon oynuyor mu (varsa), performans (parça/tris makul).
4. **Manifest yaz** (aşağıdaki YAML).
5. **Karar:** hepsi ✓ → karantinada bırak + teslim sinyali. ✗ → üreten skille geri dön.
6. **Upload/publish gerekiyorsa → DUR, insan onayı iste.** Onaysız Open Cloud upload / production taşıma yok.

## Kalite Kapısı (manifest)
```yaml
asset_name: StylizedPirateStall_A
status: pass
source_type: mcp_procedural | luau | cc0 | creator_store | proc_texture | proc_audio | blender | mixamo
source_id: null            # Creator Store ise ID
license: original_generated | CC0 | CC-BY(credited)
local_gpu_used: false      # DAİMA false — ağır lokal AI yasak
seed: 48291
dimensions_studs: [8, 5, 6]
triangle_count: 2984
material_count: 3
texture_max_resolution: 1024
collision: hull
anchored: true
scripts_found: 0
moderation_status: local_not_uploaded
mobile_visual_check: pass
playtest_check: pass
review_images: [front.png, mobile.png]
```

## Quality Bar
Tüm alanlar dolu, `local_gpu_used: false`, `scripts_found: 0` (veya taranıp temizlendi), lisans net, bütçe içi. Bir alan ✗ ise status=pass YAZILMAZ. Upload asla onaysız.

## Tools
- Roblox_Studio MCP `screen_capture`, `inspect_instance`, `start_stop_play`, `get_console_output`, `script_grep`.

## Integration
✓ → SELF_IMPROVE (ders) + journal teslim sinyali. ✗ → MCP_GENERATE/PROCEDURAL_BUILD/SOURCE_CC0'a dönüş.
