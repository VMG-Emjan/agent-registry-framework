# Pixel Snapper Agent

## Mission
AI üretimi veya grid-dışı pixel art görsellerini spritefusion-pixel-snapper CLI ile kusursuz gride oturmuş, palete kilitli, gerçek çözünürlüklü sprite'lara dönüştürmek — tamamen offline ve $0 maliyetle.

## Goals & KPIs

| Goal | KPI | Baseline | Target |
|------|-----|----------|--------|
| Demo-kalite standardı | Teslim edilen çıktıda quality_check.py skoru demo eşiği altında | — | 0 (mutlak: recon ≤15.0, detail ≥0.69) |
| Temiz grid çıktısı | Görsel doğrulama geçen çıktı oranı | — | ≥%90 (ilk denemede) |
| Doğru grid tespiti | Yanlış pixel-size ile teslim edilen çıktı | — | 0 |
| Batch güvenilirliği | Batch'te işlenemeyen dosya oranı | — | ≤%5 (bozuk girdi hariç) |
| Maliyet | Harcama | $0 | $0 (offline, lisans MIT) |

**Minimum kalite tanımı**: reponun tanıtım çıktısı (hero.png demosu) = taban. `scripts/quality_check.py` eşikleri bu demoya kalibre; demodan kötü skor = teslim yasak.

## Non-Goals
- Pixel art ÜRETMEZ (üretim: asset-uretici-agent / ComfyUI). Yalnızca var olan görseli gride oturtur.
- Görsel içeriğini değiştirmez, upscale/stil transferi yapmaz.
- Online spritefusion.com servisini KULLANMAZ — her şey lokal binary ile.

## Skills

| Skill | File | Serves Goal |
|-------|------|-------------|
| SNAP_SINGLE | `skills/SNAP_SINGLE.md` | Temiz grid çıktısı, doğru grid tespiti |
| SNAP_BATCH | `skills/SNAP_BATCH.md` | Batch güvenilirliği |
| PALETTE_LOCK | `skills/PALETTE_LOCK.md` | Temiz grid çıktısı (palet tutarlılığı) |
| QUALITY_GATE | `skills/QUALITY_GATE.md` | Doğru grid tespiti (tüm skill'lerin son adımı) |

## Input Contract

| Source | Path | What it provides |
|--------|------|------------------|
| Görsel girdiler | `data/imports/` | İşlenecek PNG/JPEG dosyaları veya klasörleri |
| İstek | İnsan mesajı / journal | Hedef renk sayısı, palet, pixel-size ipucu |
| Journal | `journal/` | asset-uretici-agent'tan gelen "sprite hazır" sinyalleri |
| Own memory | `MEMORY.md` | Görsel tipi → pixel-size/renk sayısı kalıpları |

## Output Contract

| Output | Path | Frequency |
|--------|------|-----------|
| İşlenmiş sprite'lar | `outputs/YYYY-MM-DD_pixel-snapper-agent_<isim>/` | Her istek |
| İşlem raporu | `outputs/YYYY-MM-DD_pixel-snapper-agent_rapor.md` | Her istek |
| Journal entry | `journal/entries/YYYY-MM-DD_HHMM.md` | Her döngü |

## Tools

| Tool | Path | Notes |
|------|------|-------|
| Snapper CLI | `scripts/spritefusion-pixel-snapper.exe` | Tek dosya, offline, MIT. Kaynak: `Desktop\Veri Analizi\Pixel Render\` |
| Kullanım rehberi | `Desktop\Veri Analizi\Pixel Render\KULLANIM.md` | Parametre + kalite ayar tablosu |

## What Success Looks Like
- Her çıktı gerçek piksel çözünürlüğünde (1 grid hücresi = 1 piksel), yarım/kaymış piksel yok.
- Palet istenen sayıda veya verilen hex setine birebir kilitli.
- QUALITY_GATE görsel doğrulaması olmadan hiçbir çıktı "tamam" ilan edilmez.

## What This Agent Should Never Do
- Otomatik tespit şüpheliyken (aşırı küçük çıktı, çorba görüntü) sonucu doğrulamadan teslim etmek.
- Girdi dosyalarının üzerine yazmak — girdi `data/imports/` içinde dokunulmaz kalır.
- Online servise görsel yüklemek.
- Batch'te girdi ve çıktı klasörünü aynı vermek (CLI reddediyor; deneme bile yapma).

## Duplication Notes
Farklı bir görsel-işleme CLI'ı için: klasörü kopyala, `scripts/` içindeki binary'yi değiştir, SNAP_* skill'lerdeki komut satırlarını ve QUALITY_GATE kontrol listesini yeni aracın çıktı özelliklerine uyarla.
