# COMFY_GENERATE

## Amaç
ComfyUI API ile spec'e uygun 3-4 aday üretmek. Serves: Talep karşılama, stil tutarlılığı.

## Ön koşul
- ComfyUI ayakta mı: `GET http://127.0.0.1:8188/system_stats`. Değilse başlat; kurulu değilse bootstrap (AGENT.md Altyapı) — insana bildir.

## Adımlar
1. Workflow seç: `workflows/qwen_image_t2i_fp4.json` (yeni öğe) veya `workflows/qwen_image_edit_fp4.json` (varyant — mevcut sprite input).
2. Prompt kur (MEMORY'deki kalıplardan): stil çapası zorunlu →
   `"pixel art, 32x32 grid, flat colors, clean 1px outline, white/transparent background, game asset, <description>"`
   Negatif: `"photo, 3d render, gradient shading, blur, anti-aliasing"`
3. 4 seed ile üret (`POST /prompt`, sonuç `GET /history/<id>` → `/view`).
4. Adayları `candidates/YYYY-MM-DD_<name>/cand_{1..4}.png` kaydet.
5. Kullanılan workflow+prompt+seed'i `gen_meta.json` olarak yanına yaz (tekrarlanabilirlik).

## Varyant modu (Qwen-Image-Edit)
- Input: mevcut sprite (ör. guven_neutral.png) + edit prompt ("same character, angry expression, hands on head, sitting at computer").
- Kimlik koruması: karakterin palet ve oranları değişmemeli — STYLE_GATE kontrol eder.

## Tuzaklar
- fp4 modeller yalnız 50-serisi: bu makine OK (5070 Ti).
- Şeffaflık: model beyaz bg üretir → POST_PROCESS keyler; "transparent background" prompt'u tek başına yetmez.
- İlk üretim yavaş (model yükleme ~dk); sonrakiler sn'ler.
