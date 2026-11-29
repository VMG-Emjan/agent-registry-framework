# POST_PROCESS

## Amaç
Ham üretimi teslim standardına getirmek. Serves: Teknik uygunluk (%100 RGBA + doğru boyut + temiz kenar).

## Adımlar
1. Arka plan temizliği: beyaz/düz bg → alpha (ImageMagick `-fuzz 8% -transparent white` veya rembg; pixel-art'ta fuzz düşük tut, iç beyazları koruma kontrolü yap).
2. Kırpma + hizalama: içerik bounding-box'ı bul, kategori tuvaline ortala (sprite 320×320, ikon 128×128).
3. Ölçek: SADECE nearest-neighbor (`-filter point` / ffmpeg `flags=neighbor`) — pixel-art'ta bilinear bulanıklaştırır, YASAK.
4. Kenar kontrolü: yarı-şeffaf kenar pikseli kalmamalı (alpha 0 veya 255'e yuvarla).
5. Doğrulama: `ffprobe` pix_fmt=rgba + boyut; PNG optimize (opsiyonel `pngquant` — palet zaten dar).

## Çıktı
`candidates/.../final_{n}.png` — STYLE_GATE'e gider.
