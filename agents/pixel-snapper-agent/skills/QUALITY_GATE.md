# Skill: QUALITY_GATE

## Purpose
Her snap çıktısını teslimden önce görsel + programatik kontrolle doğrulamak. Tüm skill'lerin zorunlu son adımı.

## Serves Goals
- Doğru grid tespiti (yanlış pixel-size teslimi 0)
- Temiz grid çıktısı

## Inputs
- Girdi görseli + çıktı PNG + CLI'ın raporladığı pixel-size ve output size

## Minimum Kalite Standardı (MUTLAK)
Referans = reponun kendi tanıtım çıktısı (hero.png demosu). `scripts/quality_check.py` eşikleri bu demoya kalibre edildi (2026-07-17): reconstruction ≤15.0 (demo 14.1), detail-retention ≥0.69 (demo 0.6997). **Demodan kötü skorlanan hiçbir çıktı teslim edilemez.** Eşikler yalnızca yeniden kalibrasyonla (demo değişirse) güncellenir, vaka bazında gevşetilemez.

## Process
0. **Programatik gate (zorunlu ilk adım)**:
   ```powershell
   python scripts/quality_check.py <girdi> <cikti.png> <pixel_size> <renk_sayisi>
   ```
   5 kontrol: size-sanity, palette, alpha-crispness, reconstruction, detail-retention. Exit 1 = KALDI → parametre değiştir (pixel-size küçült / renk artır), görsel incelemeye geçme. Script ayrıca `*_sidebyside.png` üretir.
1. **Görsel karşılaştırma**: Script'in ürettiği side-by-side'ı Read tool ile aç. Kontrol listesi:
   - Ana şekiller/siluet korunmuş mu? (Kafa, obje sınırları tanınıyor mu?)
   - Detay kaybı kabul edilebilir mi? (Göz, desen gibi kritik detaylar yaşıyor mu?)
   - Çorbalaşma yok mu? (Bloklar birbirine karışıp anlamsızlaştı mı?)
2. **Boyut sanity**: `output_w × pixel_size ≈ input_w` mi? Sapma büyükse tespit şüpheli.
3. **Aşırı küçülme kontrolü**: Detaylı sahne <50px kenara indiyse pixel-size fazla büyük seçilmiş → SNAP_SINGLE adım 6'ya dön.
4. **Renk kontrolü** (palet verildiyse): PALETTE_LOCK adım 4'teki programatik doğrulama.
5. **Renk sadakati şüphesi**: küçük ama anlam taşıyan renk bölgesi (dil, göz rengi, vurgu) kuantizasyonda kaybolduysa renk sayısını artırıp (16→24) yeniden dene — guven_amazed dersinde pembe dil 16 renkte amber'e kaydı, 24'te geri geldi.
6. Karar: GEÇTİ / KALDI (+ nedeni ve önerilen parametre değişikliği). GEÇTİ = hem script hem görsel kontrol geçmiş demektir; tek başına biri yetmez.

## Outputs
- Rapor satırı: `[GEÇTİ|KALDI] <dosya> — pixel-size X, çıktı WxH, not`

## Quality Bar
- "Göz attım, iyi görünüyor" YETMEZ — kontrol listesi maddeleri tek tek yanıtlanır.
- KALDI çıktısı asla outputs teslim listesine girmez.

## Tools
- Read tool (PNG görsel inceleme)
- Gerekirse Pillow ile benzersiz renk sayımı

## Integration
- SNAP_SINGLE, SNAP_BATCH, PALETTE_LOCK'un son adımı. 3 başarısız denemede RULES gereği insana escalate.
