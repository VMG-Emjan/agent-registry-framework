# Skill: SECTION_TIME

## Amaç
Kullanıcıların hangi sayfa bölümünde ne kadar süre geçirdiğini ölç. İlgi odaklarını ve kaçış noktalarını bul.

## KPI Bağlantısı
- Ürünler bölümünde ortalama süre — hedef: 120s+
- Scroll derinliği — hedef: %60+

## Veri Kaynağı
`data/imports/fgb_analytics_YYYY-MM-DD.json` → `sectionTotals` ve `sections` dizisi

## Bölüm Envanteri
| Section ID | Bölüm Adı | İçerik |
|-----------|-----------|--------|
| anasayfa | Ana Sayfa | Hero + CTA |
| urunler | Ürünler | 6 ürün kartı + filtreler |
| kampanyalar | Kampanyalar | 4 kampanya reklamı |
| hakkimizda | Hakkımızda | Şirket bilgisi |
| iletisim | İletişim | Form + iletişim bilgisi |

## Çalıştırma Adımları

### 1. Toplam Süreleri Oku
```
sectionTotals = data.sectionTotals  # {anasayfa: ms, urunler: ms, ...}
totalMs = sum(sectionTotals.values())
```

### 2. Her Bölüm İçin Hesapla
```
for each section:
  ms = sectionTotals[section] || 0
  pct = totalMs > 0 ? (ms / totalMs * 100).toFixed(1) : 0
  formatted = ms < 1000 ? ms+'ms' : (ms/1000).toFixed(1)+'s'
```

### 3. Enter/Leave Event'lerinden Ortalama Hesapla
```
sections_log = data.sections.filter(s => s.type === 'section_leave')
for each section:
  events = sections_log.filter(s => s.section === section)
  avg = events.length > 0 ? avg(events.map(e => e.durationMs)) : null
  visits = sections_log.filter(s => s.section === section).length
```

### 4. Scroll Verisi
```
scroll = data.scroll.filter(s => s.type === 'scroll_depth')
maxScroll = max(scroll.map(s => s.maxPct))
avgScroll = avg(scroll.map(s => s.avgPct))
```

### 5. Yorumla
- Toplamın %50'sinden fazlası bir bölümde → ilgi odağı
- Bölüm süresi < 5s → hızlı geçiş (ilgisizlik veya teknik sorun)
- Scroll < %30 → kullanıcı Kampanyalar/Hakkımızda'ya hiç ulaşmıyor

## Çıktı Formatı

```markdown
## Bölüm Süre Analizi — YYYY-MM-DD

### Süre Dağılımı
| Bölüm | Toplam Süre | Oran | Ort. Ziyaret Süresi | Ziyaret Sayısı |
|-------|-------------|------|---------------------|----------------|
| Ürünler | X | %X | Xs | X |
| Ana Sayfa | X | %X | Xs | X |
| ... | | | | |

### Scroll Derinliği
- Maksimum: %X
- Ortalama: %X
- [Durum: hedef %60+]

### Bulgular
1. **En çok zaman:** [bölüm] — kullanıcı [yorum]
2. **En az zaman:** [bölüm] — [yorum]
3. **Scroll durumu:** [yorum]

### Aksiyonable Öneriler
> [öneri 1]
> [öneri 2]
```

## Yorumlama Rehberi
- Urunler > 120s: ✅ Hedef başarıldı
- Urunler 60-120s: ⚠️ İyi ama gelişmeye açık — daha fazla ürün görseli ekle
- Urunler < 60s: 🔴 Sorun — sayfa yüklemesi yavaş veya ürünler ilgi çekici değil
- Scroll < %30: Sayfa çok uzun veya hero yeterince güçlü CTA içermiyor
