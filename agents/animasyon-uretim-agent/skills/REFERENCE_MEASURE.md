# Skill — REFERENCE_MEASURE

## Amaç

Referansın yalnız görünüşünü değil; kadrajını, alfa geometrisini, hareket olaylarını ve export davranışını ölçmek.

## Uygulama

1. Referansı `ffprobe` ile analiz et; width/height, FPS, `nb_frames`, stream/format duration, codec, profil, pix_fmt, alfa etiketi ve audio durumunu kaydet.
2. Başlangıç, ilk görünür piksel, ana hareket olayları, yerleşme, hold ve son kareleri seç. Değişim hızlıysa örnekleme aralığını sıklaştır.
3. Şeffaf master varsa kareleri alfa koruyan PNG olarak çıkar. Her kilit karede:
   - alfa bounding box,
   - alfa alan oranı,
   - ağırlık merkezi,
   - opak/yarı saydam piksel sayısı,
   - ana öğe merkez/ölçüleri
   ölçülür.
4. İlk görünür kare, tam form, overshoot/settle ve çıkış karelerini olay çizelgesine yaz.
5. Renk paletini alfa > 0 piksellerden ölç; şeffaf RGB değerlerini kıyaslamaya katma.
6. `references/GOLDEN_REFERENCE_SPEC.json` biçiminde spec ve `golden/` PNG seti üret.

## Eşleştirme ilkesi

`MATCH_REFERENCE` modunda aynı numaralı kareler önce aynı canvas ve alfa uzayında karşılaştırılır. Otomatik skorlar tanı amaçlıdır; contact sheet incelemesinin yerine geçmez.

## Kalite kapısı

- Kare numarası ile zaman dönüşümü `frame / fps` üzerinden deterministik.
- VFR/CFR ve stream-duration/format-duration farkları raporlanmış.
- WebM alfa yalnız `pix_fmt` alanına bakılarak reddedilmemiş; `alpha_mode`, decode ve gerçek alfa test edilmiştir.
- Golden kareler kayıpsız ve şeffaftır.

