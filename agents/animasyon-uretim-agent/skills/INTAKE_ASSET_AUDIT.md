# Skill — INTAKE_ASSET_AUDIT

## Amaç

Animasyona başlamadan önce girdileri kaynağa dayalı biçimde envanterlemek, eksikleri bulmak ve yeniden üretilebilir bir iş sözleşmesi oluşturmak.

## Girdiler

- Kullanıcının görev metni ve çalışma modu
- Materyal klasörü ve varsa referanslar
- Hedef çıktı klasörü/slug
- Önceki `scene-manifest.json`, `assets-manifest.json` ve revizyon kaydı

## Uygulama

1. Materyal klasörünü salt okunur tara; uzantıya güvenmeden gerçek codec/ölçü/süre/alfa bilgisini çıkar.
2. Her kullanılan dosya için göreli kaynak yolu, byte boyutu, SHA-256, rolü ve lisans/not alanını kaydet.
3. PNG/SVG/GIF/video/ses için şu bilgileri ölç:
   - raster: genişlik, yükseklik, renk modu ve alfa varlığı;
   - GIF: kare sayısı, kare süreleri, loop ve disposal bilgisi;
   - video/ses: ffprobe stream/format, gerçek kare sayısı, FPS, süre, codec ve ses akışı;
   - font: aile, ağırlık ve kullanım izni.
4. Hedef teknik özellikleri kullanıcı isteği → referans → onaylı önceki iş → paket varsayılanı sırasıyla belirle.
5. Eksik karar sonucu maddi biçimde değiştiriyorsa tek ve somut soru sor; aksi hâlde varsayımı manifestte açık yaz.
6. `job-spec.json` ve `assets-manifest.json` üret; orijinal dosyalara yazma.

## Kalite kapısı

- Kullanılan her asset hash'li ve izlenebilir.
- Alfa/codec/süre yalnız dosya adına bakılarak varsayılmamış.
- Output yolu ve slug kesin.
- `MATCH_REFERENCE` için referans ve ölçülebilir golden set mevcut; yoksa eşleşme iddiası durdurulmuş.

## Çıktılar

- `job-spec.json`
- `assets-manifest.json`
- Kısa eksik/varsayım raporu

