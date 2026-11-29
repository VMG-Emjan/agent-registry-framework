# Skill: AD_PERFORMANCE

## Amaç
Sitedeki reklamların görüntülenme, tıklanma ve CTR verilerini hesapla. En iyi ve en kötü performanslı reklamları bul.

## KPI Bağlantısı
- Reklam tıklama oranı — hedef: %5+

## Veri Kaynağı
`data/imports/fgb_analytics_YYYY-MM-DD.json` → `ads` dizisi

## Reklam Envanteri
Site üzerindeki takipli reklamlar:
| Ad ID | Konum | Tip |
|-------|-------|-----|
| hero-banner-yaz-kampanyasi | Hero bölümü | Banner |
| sidebar-garanti | Ürünler yan | Sidebar |
| kampanya-taksit | Kampanyalar | Card |
| kampanya-ucretsiz-kargo | Kampanyalar | Card |
| kampanya-eski-al-yeni-al | Kampanyalar | Card |
| kampanya-energy-star | Kampanyalar | Card |
| about-servis | Hakkımızda | Banner |
| floating-indirim | Floating | Popup |

## Çalıştırma Adımları

### 1. Veriyi Segmentle
```
impressions = ads.filter(a => a.type === 'ad_impression')
clicks = ads.filter(a => a.type === 'ad_click')
banner_clicks = ads.filter(a => a.type === 'ad_banner_click')
```

### 2. Her Reklam İçin Hesapla
```
for each adId:
  imp = impressions.filter(a => a.adId === adId).length
  clk = clicks.filter(a => a.adId === adId).length + banner_clicks.filter(...)
  ctr = imp > 0 ? (clk / imp * 100).toFixed(1) + '%' : 'N/A'
```

### 3. Sırala
- CTR'a göre azalan sırala
- Görüntülenip hiç tıklanmayan reklamları işaretle ⚠️
- Hiç görüntülenmeyen reklamları işaretle 🔴

### 4. Zaman Analizi
- Reklamlar günün hangi saatinde daha çok tıklanıyor?
- `ts` alanından saat çıkar, grupla

## Çıktı Formatı

```markdown
## Reklam Performans Raporu — YYYY-MM-DD

### Genel Bakış
- Toplam reklam görüntülemesi: X
- Toplam reklam tıklaması: X
- Ortalama CTR: %X

### Reklam Bazında Performans
| Reklam | Görüntüleme | Tıklama | CTR | Durum |
|--------|-------------|---------|-----|-------|
| [ad] | X | X | %X | ✅/⚠️/🔴 |

### En İyi Performanslı Reklam
**[Ad ID]** — %X CTR
Neden işe yarıyor: [yorum]

### En Kötü Performanslı Reklam
**[Ad ID]** — %X CTR (veya görüntülenmedi)
Öneri: [somut aksiyon]

### Aksiyonable Öneriler
1. [öneri 1]
2. [öneri 2]
```

## Yorumlama Rehberi
- CTR < %1 → Reklam içeriği veya konumu sorunlu
- CTR %1-%3 → Orta — A/B test fırsatı
- CTR %3-%5 → İyi
- CTR > %5 → Hedef başarıldı ✅
- Görüntülenme = 0 → Reklam scroll erişim alanı dışında veya sayfa çok yüklü
