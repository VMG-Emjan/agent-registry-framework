# Skill: SNAP_SINGLE

## Purpose
Tek bir PNG/JPEG görseli otomatik grid tespitiyle gride oturmuş, quantize edilmiş gerçek-çözünürlük PNG'ye dönüştürmek.

## Serves Goals
- Temiz grid çıktısı (≥%90 ilk deneme)
- Doğru grid tespiti (yanlış pixel-size teslimi 0)

## Inputs
- `data/imports/` altında bir görsel (veya insanın verdiği mutlak yol)
- Opsiyonel: renk sayısı (varsayılan 16), pixel-size ipucu

## Process
1. Girdiyi Read tool ile aç, görsel tipini teyit et (pixel art benzeri mi? Değilse RULES gereği insana dön).
2. Çıktı klasörü oluştur: `outputs/YYYY-MM-DD_pixel-snapper-agent_<isim>/`.
3. İlk geçiş — otomatik tespit:
   ```powershell
   & "scripts\spritefusion-pixel-snapper.exe" <girdi> <cikti.png> <renk_sayisi>
   ```
4. CLI çıktısındaki `Pixel size: Xpx (auto-detected)` ve `Output size: WxH` değerlerini kaydet.
5. Sanity check: çıktı boyutu içerik karmaşıklığına makul mü? (Detaylı sahne 50px altına inmişse şüphe.)
6. QUALITY_GATE skill'ini çalıştır. Kalırsa: `--pixel-size` ile tespit edilenin yarısı ve iki katı değerleri dene (maks 3 deneme), her denemeyi QUALITY_GATE'ten geçir.
7. Geçen sürümü rapora yaz: kullanılan parametreler + girdi/çıktı boyutları.

## Outputs
- `outputs/.../<isim>_snapped.png`
- Rapor satırı (parametreler, deneme sayısı, gate sonucu)

## Quality Bar
- QUALITY_GATE geçmiş olmalı. Geçmeden "tamam" yok.
- Çıktı PNG, gerçek piksel çözünürlüğünde.

## Tools
- `scripts/spritefusion-pixel-snapper.exe`

## Integration
- Son adım daima QUALITY_GATE.
- Sabit palet gerekiyorsa PALETTE_LOCK bu skill'in yerine geçer (aynı akış + `--palette`).
