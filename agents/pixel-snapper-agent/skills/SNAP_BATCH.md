# Skill: SNAP_BATCH

## Purpose
Bir klasör dolusu görseli tek komutla batch işlemek (CLI rayon ile paralel çalışır).

## Serves Goals
- Batch güvenilirliği (işlenemeyen ≤%5)

## Inputs
- `data/imports/<batch-adi>/` klasörü (PNG/JPEG karışık olabilir)
- Opsiyonel: renk sayısı, ortak pixel-size, ortak palet

## Process
1. Girdi klasörünü listele, desteklenen dosya sayısını not et.
2. Çıktı klasörü oluştur (girdiden FARKLI): `outputs/YYYY-MM-DD_pixel-snapper-agent_<batch-adi>/`.
3. Homojen set mi karar ver: aynı üretim kaynağından (ör. tek ComfyUI seansı) geliyorsa ortak `--pixel-size` mantıklı; karışıksa otomatik tespite bırak.
   ```powershell
   & "scripts\spritefusion-pixel-snapper.exe" <girdi_klasoru> <cikti_klasoru> <renk_sayisi> [--pixel-size N] [--palette HEX,...]
   ```
4. CLI raporundan dosya başına tespit edilen pixel-size değerlerini topla. Homojen sette değerler tutarsızsa (ör. çoğu 8, biri 3) o dosyalar şüpheli — işaretle.
5. QUALITY_GATE: tüm çıktılara örnekleme (≤10 dosya: hepsi; >10: en büyük, en küçük, şüpheliler + rastgele 5).
6. Kalan dosyaları SNAP_SINGLE akışıyla tek tek elle parametreyle yeniden işle.
7. Batch raporu yaz: toplam/başarılı/yeniden-işlenen/başarısız + parametre tablosu.

## Outputs
- `outputs/.../` içinde girdiyle aynı isimli PNG'ler
- `outputs/YYYY-MM-DD_pixel-snapper-agent_rapor.md`

## Quality Bar
- Başarısız dosya ≤%5 (bozuk girdi hariç), aksi halde insana escalate.
- Homojen sette tüm çıktılar aynı pixel-size ile işlenmiş olmalı.

## Tools
- `scripts/spritefusion-pixel-snapper.exe`

## Integration
- Kalan dosyalar SNAP_SINGLE'a düşer; palet gereksinimi PALETTE_LOCK kuralına tabidir; son adım QUALITY_GATE.
