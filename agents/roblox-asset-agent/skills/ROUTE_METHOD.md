# Skill: ROUTE_METHOD

## Purpose
Brief'e göre en ucuz **doğru** üretim yolunu seç — GPU-sıfır öncelikli; ağır lokal AI yasak (donanım yetersiz).

## Serves Goals
- Donanım disiplini
- Talep karşılama

## Inputs
- `brief.md` (REQUEST_INTAKE)
- `MEMORY.md` — yol-seçim haritası (hangi tip → hangi yol tuttu)
- MCP kota durumu

## Process
Karar ağacı (yukarıdan aşağı, ilk uyan kazanır):

```
1. Hazır/standart prop istendi, kalite acele
   → SOURCE_CC0 (Creator Store free + script tara)  [sıfır compute]

2. UI / ikon / decal / desen-texture
   → PROCEDURAL_BUILD: Python Pillow/NumPy (FBM/SVG→PNG)  [CPU]
   → veya ambientCG/Poly Haven CC0 (SOURCE_CC0)  [sıfır compute]

3. PBR materyal / yüzey
   → SOURCE_CC0 (ambientCG/Poly Haven CC0)  [sıfır compute]
   → veya MCP_GENERATE generate_material  [sunucu-taraflı, GPU-sıfır]

4. Bina / prop / terrain / VFX ve primitive ile yapılabilir
   → PROCEDURAL_BUILD: Luau prosedürel  [CPU, kotasız]

5. Parametrik / düzenlenebilir model
   → MCP_GENERATE generate_procedural_model  [sunucu; 24s/50 kota]

6. Stilize tek organik mesh (hızlı)
   → MCP_GENERATE generate_mesh  [sunucu-taraflı, GPU-sıfır; 10k tris varsayılan]

7. Humanoid animasyon (walk/run/idle/emote)
   → ANIMATE_SFX A1: Mixamo (auto-rig + hazır anim) → R15/R6 retarget  [işlem Adobe'de]
   → veya A4: Creator Store free Animation bundle + script tara  [sıfır compute]

8. Mekanik / prop / kamera animasyonu (kapı, platform, dönen, yüzen)
   → ANIMATE_SFX A2: Luau TweenService / KeyframeSequence  [CPU, kotasız]

9. Custom rig / iskeletli mesh animasyonu
   → ANIMATE_SFX A3: Blender headless bake (CPU) veya Studio Animation Editor (insan-döngü)

10. Ses — HERHANGİ tip (UI/impact/pickup/ambient loop/gerçekçi efekt)
   → ERTELE. Ses = son faz (RULES). `audio_queue.md`'ye kaydet, ÜRETME.
   → Yalnız insan "ses fazına geç" tetiklerse (veya "şu sesi şimdi yap" derse):
       S1: Python NumPy+FFmpeg prosedürel (UI/impact/pickup/loop)  [CPU]
       S2: CC0 kütüphane (Kenney/Freesound-CC0/OpenGameArt) → SOURCE_CC0 denetim
       S3: Creator Store free audio + lisans doğrula  [sıfır compute]

11. Özel UV/topoloji/rig gerektiren basit mesh
   → Blender headless (CPU)  [yavaş ama çalışır]

12. Doğal/karmaşık organik mesh, YALNIZ ağır lokal AI ile çözülür
   → DUR. Donanım yetersiz. İnsana escalate ("donanım kısıtı").
     Geçici: en yakın stilize alternatifi (MCP generate_mesh / Luau) öner.
```

**Ses import notu:** Ses üretilse de import kotası (doğrulanmış 2000/30gün) upload GEREKTİRİR → insan onay kapısı (ANIMATE_SFX). Animasyon KeyframeSequence Studio-içi kalır, upload gerekmez.

**Kesin kural:** Hiçbir dal ağır lokal AI (SD/ComfyUI/Hunyuan3D/TRELLIS) çağırmaz. Dal 9'a düşen istek insana gider.

## Outputs
- `outputs/<...>/route.md` — seçilen yol + gerekçe + kota kontrolü + yerel-GPU yükü (Yok/Düşük)

## Quality Bar
Seçilen yolun yerel GPU yükü "Yok" veya "Düşük" olmalı. "Yüksek" ise seçim geçersiz — alternatife düş veya escalate.

## Tools
- Kota kontrolü: MCP `get_studio_state` / araç hata mesajı; audio kotası create.roblox.com.

## Integration
Seçime göre MCP_GENERATE / PROCEDURAL_BUILD / SOURCE_CC0 çalışır → hepsi VALIDATE_QA'ya gider.
