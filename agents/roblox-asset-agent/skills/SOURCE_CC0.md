# Skill: SOURCE_CC0

## Purpose
Hazır ücretsiz asset'i güvenle temin et — Creator Store + CC0 kütüphaneleri (Poly Haven, ambientCG, Kenney). Sıfır compute; zorunlu script + lisans denetimi.

## Serves Goals
- Talep karşılama
- Lisans/güvenlik

## Inputs
- `route.md` (SOURCE_CC0 seçilmiş)
- `brief.md` — asset tipi, stil, boyut, lisans beklentisi

## Process

### A. Creator Store (Roblox içi)
1. `search_asset` — fiyat=Free, tür/etiket filtresi; Roblox/verified creator öncelik.
2. `insert_asset` ile **karantinaya** ekle (`Workspace/QuarantineAssets/`), production'a değil.
3. **Güvenlik taraması (zorunlu):** tüm `Script`/`LocalScript`/`ModuleScript`/`RemoteEvent`/`RemoteFunction` + olağandışı servis referansı tara. Şüpheliyi çalıştırmadan raporla/devre dışı bırak.
4. Triangle/texture/collision/instance say.
5. Kaynak asset ID + üretici + tarih → manifest.

### B. CC0 kütüphaneleri (dış)
- **Poly Haven** — 3D + PBR + HDRI, CC0. API özel User-Agent + kaynak gösterme ister; şart tarih/sürümünü manifeste yaz.
  `curl.exe -H "User-Agent: RobloxAssetAgent/1.0" https://api.polyhaven.com/assets`
- **ambientCG** — CC0 PBR (color+normal+rough+displacement+AO), atıf gerekmez. Geniş materyal.
- **Kenney** — CC0 2D/UI/ikon/sprite/basit 3D/ses; ücretsiz ayrı asset sayfalarını hedefle (All-in-1 ücretli).
- **OpenGameArt vb.** — yalnız CC0 veya açık kabul edilen lisans; CC-BY ise `CREDITS.md` (ad+üretici+URL+lisans+değişiklik). GPL/CC-BY-SA/NC → insana sor.

## Outputs
- Karantina asset (Studio) veya indirilmiş dosya + manifest
- `CREDITS.md` (CC-BY kullanıldıysa)

## Quality Bar
Hiçbir asset script + lisans taraması yapılmadan ilerlemez. CC0 dışı lisans insan onayı olmadan "uygun" varsayılmaz. Kaynak/lisans manifeste yazılı.

## Tools
- Roblox_Studio MCP `search_asset`, `insert_asset`, `inspect_instance`, `script_grep`, `script_search`.
- `curl` / WebFetch (Poly Haven/ambientCG/Kenney).

## Integration
Çıktı → VALIDATE_QA. Lisans denetimi burada başlar, QA'da manifeste kilitlenir.
