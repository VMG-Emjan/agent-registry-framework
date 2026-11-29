# Skill — ALPHA_RENDER

## Amaç

Şeffaf animasyonu kurgu yazılımına uygun WebM ve/veya ProRes 4444 olarak güvenilir biçimde dışa aktarmak.

## WebM VP9 alfa

```powershell
npx remotion render src/index.ts <CompositionId> <output.webm> --props=<job.json> --codec=vp9 --image-format=png --pixel-format=yuva420p --crf=10 --color-space=bt709 --muted --overwrite=false
```

- Alfa için ara kare biçimi PNG olmalıdır.
- Yerel tek-parça render tercih edilir; chunk sınırı alfa tutarsızlığına yol açabilir.
- `ffprobe` WebM için `pix_fmt=yuv420p` gösterebilir. `TAG:alpha_mode=1` ile alfa işaretini ve decoder ile gerçek alfa düzlemini birlikte doğrula.

## ProRes 4444 alfa

```powershell
npx remotion render src/index.ts <CompositionId> <output.mov> --props=<job.json> --codec=prores --prores-profile=4444 --pixel-format=yuva444p10le --image-format=png --color-space=bt709 --muted --overwrite=false
```

- Kabul: codec `prores`, profile `4444`/`4444 XQ` ve decode edilen format alfa taşıyan `yuva*` olmalıdır.
- Bazı FFmpeg sürümleri istenen `yuva444p10le` çıktıyı `yuva444p12le` olarak raporlayabilir; gerçek alfa korunuyorsa bunu hata sayma.

## Ses politikası

- `none`: video-only; ses akışı bulunursa fail.
- `silent-48k-stereo`: açıkça istenirse sessiz PCM/Opus stream üret ve 48 kHz stereo doğrula.
- `provided-audio`: yalnız verilen ses dosyasını kullan, süre/senkronu doğrula.

## Zorunlu doğrulama

`scripts/verify_render.py` ile decode, ölçü, FPS, kare sayısı, codec, profil, alfa ve ses politikasını denetle. En az başlangıç/orta/son kareyi siyah, beyaz ve checkerboard üzerinde incele.
