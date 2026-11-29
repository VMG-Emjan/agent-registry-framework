# Skill: PROCEDURAL_BUILD

## Purpose
Kodla deterministik asset üret — Luau ile mesh/yapı/VFX/UI, Python ile texture ve ses. Sıfır generation kotası, düşük yerel yük (CPU).

## Serves Goals
- Talep karşılama
- Donanım disiplini

## Inputs
- `route.md` (PROCEDURAL_BUILD seçilmiş)
- `brief.md` — boyut, parça, palet, desen/ses tipi
- Sabit seed (tekrar üretilebilirlik)

## Process

### A. Luau prosedürel (bina/prop/terrain/VFX/UI)
1. Seed sabit üretici script yaz (`execute_luau` veya Studio'ya generator).
2. Yalnız primitive (Part/WedgePart) + gerek/uygunsa MeshPart; tek PrimaryPart + doğru Pivot.
3. Fiziksel parça sayısını sınırla; collision yalnız ana gövdede.
4. Çıktıyı karantinaya modelle (`Workspace/QuarantineAssets/` veya `ReplicatedStorage/QuarantineAssets/`).
5. Manifest'e seed + parametreleri yaz (Git'te yalnız generator + manifest tutulur).

### B. Python prosedürel texture (Pillow/NumPy — CPU)
1. FBM/Perlin/Voronoi gürültü + sinüs distortion; kenarlar seamless (modulo wrap).
2. Palet brief'ten; 512 veya 1024 tileable PNG.
3. Normal map'i gri height'tan Sobel ile türet (gerekirse).
4. Watermark/anlamsız desen kontrolü (yok — üretim temiz).

### C. Python/FFmpeg prosedürel ses (CPU)
> **Ana skill: ANIMATE_SFX (S1).** Ses/SFX + animasyon detayı orada (tip şablonları, loop dikiş testi, import kota kapısı). Aşağısı özet.
1. 48 kHz mono WAV; envelope ile baş/son click engelle; DC offset yok; peak < -1 dBFS.
2. Katmanlı sentez (sine ping + noise transient + tail).
3. 3-5 seed varyantı, loudness farkı ≤1 dB.

## Outputs
- Studio karantina modeli (Luau) veya `outputs/<...>/*.png` / `*.wav`
- Generator kodu + seed + parametreler → manifest

## Quality Bar
Aynı seed → aynı çıktı (doğrula). Luau: fiziksel parça sınırı içinde, tek Pivot. Texture: seamless (tile testi). Ses: click yok, DC offset yok.

## Tools
- Roblox_Studio MCP `execute_luau`, `multi_edit`, `screen_capture`.
- Python: Pillow, NumPy; FFmpeg. (CPU — GPU gerekmez.)

## Integration
Çıktı → VALIDATE_QA. Texture/ses ise upload için `upload_image`/audio import (kota doğrula, onay kapısı).
