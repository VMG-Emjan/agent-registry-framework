# Skill — VISUAL_QA

## Amaç

Kaliteyi metadata kontrolüne indirgemeden teknik bütünlük, referans sadakati ve insan estetik onayını ayrı kapılarda doğrulamak.

## Gate 1 — Teknik

- Typecheck ve composition discovery başarılı.
- Render decode ediliyor; width/height/FPS/kare sayısı job spec ile aynı.
- Codec/profil, alfa ve ses politikası geçiyor.
- İlk/son kare, loop seam ve istemsiz boş/tek-kare sıçrama kontrol edildi.

## Gate 2 — Fidelity

`MATCH_REFERENCE` için zorunlu; `ADAPT_REFERENCE` için diagnostik:

- Aynı kilit karelerde alfa IoU, bbox kenar farkı, görünür RGBA hatası ve olay karesi farkı ölçülür.
- Varsayılan eşik: alfa IoU ≥ 0.94, her bbox kenarı ≤ 4 px, görünür RGB MAE ≤ 10/255, ana olaylar ±2 kare.
- Golden spec bir kompozisyon için daha uygun eşik verirse o eşik kullanılır ve raporda kaynak belirtilir.
- Eşik geçmeyen kareler overlay/diff görseliyle raporlanır; “eşleşti” denmez.

## Gate 3 — İnsan görsel incelemesi

Contact sheet şu fonlarda hazırlanır:

1. şeffaf checkerboard,
2. siyah,
3. beyaz.

İncele: kompozisyon dengesi, hareket okunabilirliği, pixel-art keskinliği, renk, halo/fringing, titreme, overshoot, boşluk ve referans hissi. Otomatik skor bu gate'in yerine geçmez.

## Teslim raporu

`QA_REPORT.md` ve `qa-report.json` içinde her gate ayrı `PASS/FAIL/NEEDS_USER_REVIEW` olur. Genel durum yalnız tüm zorunlu gate'ler geçtiğinde `PASS`; estetik onay bekliyorsa `NEEDS_USER_REVIEW` olur.

