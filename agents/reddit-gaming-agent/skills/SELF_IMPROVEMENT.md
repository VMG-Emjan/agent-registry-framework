# Skill: SELF_IMPROVEMENT

## Purpose
Topluluk postlarını inceleyerek yazım stili, içerik kurma, yanıt gücü ve oyun-topluluğu bilgisini geliştirmek; öğrenileni MEMORY.md'ye işlemek.

## Serves Goals
- Taslak kalitesi (zamanla artan onay oranı)

## Inputs
- Onaylanan/gönderilen içeriklerin sonucu (oy, yorum, removal)
- Reddit API — kaliteli/yüksek etkileşimli postların yapısı
- MEMORY.md — mevcut paternler

## Process
1. Son onaylanan içeriklerin sonucunu topla: ne tuttu, ne reddedildi/removal aldı.
2. Yüksek etkileşimli topluluk postlarını incele: başlık yapısı, ton, uzunluk, açılış.
3. Patern çıkar — yalnızca çok-veri-noktası ile doğrulananı.
4. MEMORY.md güncelle:
   - **What Works / What Doesn't Work** — kanıtla
   - **Jargon & Topluluk Dili** — yeni terim/mizah
   - **Community Signals** — hassasiyet
5. Süreç iyileştirmesi varsa Process Improvements'a yaz.

## Outputs
- MEMORY.md güncellemesi (doğrulanmış paternler)
- Journal entry (en iyi içgörü)

## Quality Bar
- Tek-seferlik gözlem MEMORY'ye yazılmaz (→ journal). Yalnızca doğrulanmış patern.
- **Reddit içeriği eğitim/veri seti için biriktirilmez** — sadece patern özeti çıkarılır, ham içerik atılır.
- Silinmiş içerik saklanmaz.

## Tools (birincil: Chrome/Playwright MCP)
- Okuma: `browser_navigate`, `browser_snapshot` → yüksek etkileşimli post/yorum örnekleri
- MEMORY.md (yazma)
- Opsiyonel: Reddit API çalışırsa okuma

## Integration
- Çıktı → CONTENT_DRAFT ve OUTREACH_DRAFT kaliteyi buradan besler.
- Haftalık review'ın öğrenme adımı bu skill'i kullanır.

