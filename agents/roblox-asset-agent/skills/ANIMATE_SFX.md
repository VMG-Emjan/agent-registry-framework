# Skill: ANIMATE_SFX

## Purpose
Hareket ve ses üret/temin et — GPU-sıfır yollarla. Animasyon (humanoid + mekanik/prop + custom rig) ve SFX (prosedürel sentez + CC0 kütüphane + Roblox ses arama). Ağır lokal AI yok; import yalnız insan onayıyla.

## Serves Goals
- Talep karşılama (animasyon + ses tipleri)
- Donanım disiplini (hepsi CPU / sunucu-taraflı / dış işlem)
- Lisans/güvenlik (CC0 ses + atıf)

## Inputs
- `route.md` (ANIMATE_SFX seçilmiş — animasyon veya ses dalı)
- `brief.md` — hareket tipi (humanoid/mekanik/UI), süre, loop mu; ses tipi (UI click/impact/pickup/ambient loop), süre, ton
- Rig/hedef model (animasyon için) — R15/R6/custom
- Sabit seed (prosedürel ses tekrar üretimi)

## Process

### ANIMASYON

#### A1. Humanoid animasyon → Mixamo
1. Karakter/rig al; Mixamo'da auto-rig + hazır animasyon (walk/run/idle/emote) seç.
2. FBX indir (Adobe tarafında işlenir — yerel GPU yok).
3. Studio'da **R15/R6 retarget**; `Animation` + `KeyframeSequence` objesi çıkar.
4. Pivot/HipHeight/root motion doğrula (yer kayması yok).

#### A2. Mekanik / prop / kamera animasyonu → Luau (CPU, kotasız)
1. `TweenService` (kapı, platform, asansör, dönen dişli, yüzen prop) veya deterministik `KeyframeSequence`.
2. Loop gerekli mi (`TweenInfo` reverse/repeat) — brief'ten.
3. Anchored/parça pivotu doğru; ağ sahipliği (server-driven) not.
4. Generator script + parametre → manifest (yalnız kod + seed Git'te).

#### A3. Custom rig / iskeletli mesh → Blender headless (CPU) veya Roblox Animation Editor
1. Blender Python ile keyframe bake → `.glb`/FBX export (yavaş ama GPU'suz).
2. Veya Studio **Animation Editor** plugin ile elle keyframe — insan-döngüde adım, not düş.
3. Bone sayısı/ağırlık boyaması makul; ölçek `.glb` ile doğrula.

#### A4. Hazır animasyon paketi → Creator Store / Mixamo kütüphane
- `search_asset` free `Animation` bundle (Roblox/verified creator öncelik) → **karantina + script tara**.
- Mixamo geniş CC0 hareket kütüphanesi (retarget şart).

### SFX
> **FAZ KAPISI (RULES: Ses = Son Faz).** Ses oyunun son adımı, insan onayıyla toplu üretilir. Pipeline ortasında gelen ses isteği → `outputs/<...>/audio_queue.md`'ye yaz, ÜRETME. Aşağıdaki S1/S2/S3 yalnız insan "ses fazına geç" (veya "şu sesi şimdi yap") tetikleyince çalışır.

#### S1. Prosedürel sentez → Python/NumPy + FFmpeg (CPU)
1. 48 kHz mono WAV; envelope ile baş/son click engelle; DC offset yok; peak < -1 dBFS.
2. Tip şablonları:
   - **UI click/hover** — kısa sine ping + hızlı decay.
   - **Pickup/coin** — yükselen 2-3 nota arpej.
   - **Impact/hit** — noise transient + low sine thump + kısa tail.
   - **Ambient loop** — katmanlı filtrelenmiş noise; **seamless** (baş/son crossfade, sıfır-geçiş kırp).
3. 3-5 seed varyantı, loudness farkı ≤1 dB.
4. Loop ise: döngü noktasında pop yok (tile testi — arka arkaya 3x çal, dinle/analiz).

#### S2. CC0 ses kütüphanesi → SOURCE_CC0'a delege
- **Kenney audio** (CC0), **Freesound** (lisans filtresi = CC0), **OpenGameArt** (yalnız CC0). Atıf gereken lisans → `CREDITS.md`.
- İndir → **format/lisans denetimi** → import kotası kontrolü.

#### S3. Roblox ses arama → Creator Store free audio
- `search_asset` tür=Audio, free, verified creator; moderasyon geçmiş asset ID.
- Karantinada tut, **kullanmadan lisans/uygunluk** doğrula.

## Import Kota Kapısı (SES — zorunlu)
- Audio import kotası: **doğrulanmış hesap 2000/30gün, doğrulanmamış 100/30gün**. Kullanmadan `create.roblox.com` üzerinden doğrula.
- Kota upload GEREKTİRİR → **DUR, insan onayı iste** (VALIDATE_QA onay kapısı). Onaysız audio import yok.
- Animasyon `KeyframeSequence` Studio-içi kalır (upload gerekmez); yalnız publish/paylaşım insan onayı ister.

## Outputs
- Animasyon: `Animation`/`KeyframeSequence` (karantina) + generator/rig kaynağı + retarget notu
- Ses: `outputs/<...>/*.wav` (+ seed/parametre) veya karantina Audio asset ID
- Manifest alanları: `source_type: mixamo | luau_anim | blender_anim | creator_store | proc_audio | cc0_audio`, `loop: true/false`, `duration_s`, `import_required: true/false`

## Quality Bar
- **Animasyon:** root motion kayması yok, pivot doğru, loop dikişsiz, retarget iskelete oturmuş, oynatma testi geçti (`start_stop_play`).
- **Ses:** click/pop yok, DC offset yok, peak < -1 dBFS, loop seamless (3x tile testi), loudness varyant içi ≤1 dB.
- **Hepsi:** `local_gpu_used: false`. Ses import gerekiyorsa insan onayı olmadan yapılmaz. CC0 dışı lisans → insana sor.

## Tools
- Roblox_Studio MCP: `execute_luau`, `multi_edit`, `start_stop_play`, `screen_capture`, `get_console_output`, `search_asset`, `insert_asset`, `script_grep`, `upload_image` (audio import ayrı, onay kapısı).
- Python: NumPy, FFmpeg (ses — CPU). Blender headless (custom rig — CPU). Mixamo (Adobe web, ücretsiz hesap).

## Integration
Çıktı → VALIDATE_QA (oynatma/loop/click kontrol + manifest). CC0 ses temini → SOURCE_CC0 lisans/güvenlik denetimini paylaşır. Ders → SELF_IMPROVE (hangi hareket/ses tipi hangi yol tuttu).
