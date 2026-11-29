# final-sablonlar

Buraya **kendi bitirdiğin** (elle kurguladığın) videoları at. Agent bunları okur, ölçer, kurgu ritmini öğrenir.

## Nasıl kullanılır

1. Bitmiş videoyu bu klasöre kopyala (mp4 / mov / mkv / webm)
2. "şablonu güncelle" de
3. Agent `STYLE_EXTRACT` çalıştırır, `outputs/style_report.json` + markdown özet üretir

## Ne ölçülüyor

| Ölçü | Anlamı |
|---|---|
| Medyan plan süresi | Tipik kesim aralığın |
| Dakikada kesim | Kurgu temposun |
| Hızlı plan oranı (<1sn) | Ne kadar sık şok kesim yapıyorsun |
| Uzun plan oranı (>6sn) | Nefes alma payı |
| Açılış plan süresi | İlk 5 saniyeyi nasıl kurguluyorsun |

## Ne ÖLÇÜLEMİYOR (dürüst sınır)

- **Zoom oranı ve kadraj kaymaları** — bitmiş kareden güvenilir çıkarılamaz, uydurma sayı üretmez
- Geçiş/efekt tipleri
- Kesimin ses mi görüntü mü tarafından motive edildiği

Bunlar için ya tarif edersin ("hep %118 zoom kullanırım"), ya da revizyon geçmişinden zamanla öğrenilir.

## Kaç video gerekli

En az **3**. Tek videodan "senin tarzın bu" denmez — o video o içeriğe özel olabilir.

## Agent bu dosyalara dokunmaz

Sadece okur. Değiştirmez, silmez, taşımaz.
