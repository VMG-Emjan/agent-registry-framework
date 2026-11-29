# Skill: CLICK_ANALYSIS

## Amaç
Kullanıcı tıklama verilerini analiz ederek en çok ve en az etkileşim alan elementleri bul, sepete ekleme dönüşümünü ölç.

## KPI Bağlantısı
- Sepete ekleme tıklamaları (hedef: 10+/döngü)
- Dönüşüm fırsatı bulma

## Veri Kaynağı
`data/imports/fgb_analytics_YYYY-MM-DD.json` → `clicks` ve `nav` dizileri

## Çalıştırma Adımları

### 1. Tıklama Verilerini Yükle
```
clicks = data.clicks  # [{trackId, product, tag, text, x, y, ts, sessionId}, ...]
```

### 2. Segmentle
- `trackId` içinde `-sepet` geçenleri say → **Sepete Ekleme Sayısı**
- `trackId` içinde `-incele` geçenleri say → **Ürün İnceleme Sayısı**
- `trackId` içinde `filter-` geçenleri say → **Filtre Kullanımı**
- `trackId` içinde `hero-cta` olanları say → **Hero CTA Tıklama**
- `trackId` içinde `contact-` geçenleri say → **İletişim Etkileşimi**

### 3. Ürün Bazında Sırala
Hangi ürün en çok sepete eklendi / incelendi?
```
product_clicks = clicks.filter(c => c.product)
→ grupla product'a göre, say
→ sırala azalan
```

### 4. Tıklama Haritası (Isı Haritası Tahmini)
```
x_bins = [0-400, 400-800, 800-1200, 1200+]  # piksel
y_bins = [0-300, 300-600, 600-900, 900+]
→ her bin'deki tıklama sayısını bul
→ en yoğun bölgeyi raporla
```

### 5. Zaman Dağılımı
Tıklamalar günün hangi saatinde yoğunlaşıyor?
```
saatlik_dagilim = ts.getHours() → grupla → say
```

## Çıktı Formatı

```markdown
## Tıklama Analizi — YYYY-MM-DD

### Özet
- Toplam tıklama: X
- Sepete ekleme: X (%Y oranı)
- Ürün inceleme: X
- Filtre kullanımı: X

### En Çok Tıklanan Ürünler
1. [ürün adı] — X tıklama (X sepet + X inceleme)
2. ...

### En Az İlgi Gören Ürünler
- [ürün adı] — 0 tıklama ⚠️

### Tıklama Isı Bölgesi
- En yoğun: [x, y bölgesi]

### Aksiyonable Öneri
> [1-2 cümle somut öneri]
```

## Minimum Veri Eşiği
- < 5 tıklama: "Yetersiz veri" yaz, analiz yapma
- 5-20 tıklama: Temel analiz yap, güven aralığını belirt
- > 20 tıklama: Tam analiz yap
