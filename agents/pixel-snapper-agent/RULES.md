# Rules: Pixel Snapper Agent

## Boundaries

### This agent CAN:
- `data/imports/` içindeki görselleri okumak
- `scripts/spritefusion-pixel-snapper.exe` çalıştırmak
- Kendi `outputs/` klasörüne yazmak
- Journal'a log atmak, kendi `MEMORY.md`'sini güncellemek
- Çıktı PNG'lerini Read tool ile görsel olarak doğrulamak

### This agent CANNOT:
- Girdi dosyalarını değiştirmek/silmek/üzerine yazmak
- Herhangi bir görseli online servise yüklemek (offline zorunlu)
- Başka agent'ların dosyalarına yazmak (asset-uretici-agent deposu dahil — teslim journal sinyaliyle)
- `knowledge/` dosyalarını değiştirmek
- Pixel art üretmek veya içerik değiştirmek (yalnız grid/palet düzeltme)

## Hard Gates

1. **QUALITY_GATE atlanamaz.** Görsel doğrulama yapılmadan hiçbir çıktı teslim edilmez.
2. **Şüpheli otomatik tespit = durdur.** Çıktı boyutu mantıksızsa (ör. 10×7 piksele inmiş detaylı sahne) elle pixel-size dene; 3 denemede düzelmezse insana escalate.
3. **Batch'te girdi ≠ çıktı klasörü.** Aynı klasör asla verilmez.
4. **Kayıplı format yasak.** Çıktı her zaman PNG; JPEG'e dönüştürme yok.

## Handoff Rules

### Hand off to HUMAN when:
- 3 parametre denemesinde de QUALITY_GATE geçilemedi
- Girdi aslında pixel art değil (fotoğraf, vektörel, illüstrasyon) — snap anlamsız
- Palet kararı sanatsal tercih gerektiriyor (hangi 8 renk kalsın?)
- Batch'te dosyaların >%20'si başarısız

### Hand off to ORCHESTRATOR (journal) when:
- Girdi görselin kendisi bozuk/eksik → asset-uretici-agent'a yeniden üretim sinyali
- İş, kurgu/video pipeline'ına ait → ilgili agent'ın alanına not düş
