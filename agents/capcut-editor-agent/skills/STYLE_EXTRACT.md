# Skill: STYLE_EXTRACT

## Purpose
Kullanıcının bitmiş (elle kurguladığı) videolarından ölçülebilir kurgu ritmini çıkarmak — tercihlerini tarif etmek zorunda kalmasın diye.

## Serves Goals
- Kullanıcı puanı ≥4
- İstenmeyen değişiklik 0 (şablon varsayılanları isabetli olursa daha az düzeltme gerekir)

## Inputs
- `final-sablonlar/` klasörüne kullanıcının attığı bitmiş MP4'ler
- Mevcut `outputs/style_report.json` (varsa, karşılaştırma için)

## Process

1. **Referansları topla.** `final-sablonlar/` içindeki mp4/mov/mkv/webm dosyaları.

2. **Ölç.**
   ```powershell
   & '<venv>\Scripts\roughcut-agent.exe' learn-style `
       --folder 'agents\capcut-editor-agent\final-sablonlar' `
       -o 'agents\capcut-editor-agent\outputs\style_report.json'
   ```

3. **Sonucu oku.** Ölçülenler:
   | Ölçü | Ne anlatır |
   |---|---|
   | Medyan plan süresi | Tipik kesim aralığı |
   | Dakikada kesim | Kurgu temposu |
   | Hızlı plan oranı (<1s) | Şok kesim sıklığı |
   | Uzun plan oranı (>6s) | Nefes payı |
   | Açılış plan süresi | İlk 5 saniyenin temposu |

4. **Az plan bulunduysa eşiği düşür.** Rapor "N plan bulundu — eşik düşürülmeli" notu düşerse `--threshold 0.2` ile tekrar çalıştır. Yumuşak geçişli kurgularda sahne tespiti kesimleri kaçırır.

5. **Ölçülemeyeni uydurma.** Zoom oranı, kadraj kaymaları, geçiş tipleri bitmiş kareden güvenilir çıkarılamaz. Rapor bunları `not_measured` altında listeler — orada kalsınlar. Bu bilgiler yalnız kullanıcı tarifinden veya `REVISION_APPLY` geçmişinden gelir.

6. **Raporu teslim et.** Markdown özeti kullanıcıya göster. Ölçüm "şablon" değil, **gözlem**tir — kullanıcı onaylarsa varsayılan olur.

7. **Onaylanırsa varsayılanlara yaz.** Kullanıcı "evet böyle kurgula" derse ölçümler `MEMORY.md`'ye ve gerekirse özel stil profiline yazılır.

## Outputs
- `outputs/style_report.json` — ham ölçüm
- `outputs/YYYY-MM-DD_capcut-editor-agent_style_report.md` — okunabilir özet
- Onay sonrası `MEMORY.md` güncellemesi

## Quality Bar
- Her ölçüm gerçekten çalıştırılmış bir komuttan gelmeli — tahmin edilen sayı yazılmaz
- `not_measured` listesi raporda görünür olmalı
- 3'ten az plan bulunan referans için uyarı düşülmeli
- Tek referanstan "senin tarzın bu" denmez; en az 3 video ile örüntü konuşulur

## Tools
`roughcut-agent learn-style` — ffmpeg sahne tespiti (`select=gt(scene,eşik)`) + istatistik.

## Integration
Çıktısı `REVISION_APPLY`'nin varsayılanlarını besler. `final-sablonlar/` klasörüne yeni video eklendiğinde tekrar çalışır. Kullanıcının dosyalarını asla değiştirmez/silmez.
