# Skill: PALETTE_LOCK

## Purpose
Çıktıyı belirli bir hex paletine kilitlemek — oyunun mevcut paletiyle veya bilinen retro paletlerle (PICO-8, SLSO8 vb.) birebir uyum.

## Serves Goals
- Temiz grid çıktısı (palet tutarlılığı)

## Inputs
- Görsel(ler) + palet kaynağı. Palet üç yoldan gelir:
  1. İnsan doğrudan hex listesi verir
  2. Referans sprite verilir → paletini çıkar (aşağıda)
  3. Bilinen palet adı verilir → MEMORY.md / bilinen paletler tablosundan al

## Process
1. Palet listesini hazırla: 6 haneli hex, virgülle ayrık, `#` işareti YOK (CLI kabul etmiyor).
2. Referans sprite'tan palet çıkarma gerekiyorsa: Python/PowerShell ile benzersiz renkleri say; >24 renkse insana sor (hangi renkler öncelikli?).
3. Çalıştır:
   ```powershell
   & "scripts\spritefusion-pixel-snapper.exe" <girdi> <cikti.png> --palette "0d2b45,203c56,544e68,8d697a"
   ```
   Not: `--palette` verilince renk sayısı argümanı gereksiz — palet kazanır.
4. QUALITY_GATE + ek kontrol: çıktıdaki benzersiz renkler palet alt kümesi mi? (Script ile doğrula, göz kararı değil.)
5. Rapora paleti ve renk-sadakat sonucunu yaz.

## Outputs
- Palete kilitli PNG(ler)
- Raporda kullanılan palet hex listesi

## Quality Bar
- Çıktıda palet dışı TEK renk bile olmamalı (programatik doğrulama zorunlu).
- Palet ≤4 renkse ve görsel çorbalaşıyorsa insana geri dön (palet çok dar).

## Tools
- `scripts/spritefusion-pixel-snapper.exe`
- Renk doğrulama tek-satırlık Python (Pillow) veya PowerShell script

## Integration
- SNAP_SINGLE/SNAP_BATCH akışının `--palette`'li varyantı; son adım yine QUALITY_GATE.
- Sık kullanılan paletleri MEMORY.md'ye isimle kaydet (ör. "unshaped-ana-palet: ...").
