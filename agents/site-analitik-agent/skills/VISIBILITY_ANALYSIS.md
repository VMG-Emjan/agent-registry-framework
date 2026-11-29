# Skill: VISIBILITY_ANALYSIS

## Amaç
Kullanıcıların siteyi aktif ne kadar süre kullandığını ve sekmeyi terk edip geri dönüp dönmediğini analiz et.

## KPI Bağlantısı
- Sekme terk oranı — hedef: <%40

## Veri Kaynağı
`data/imports/fgb_analytics_YYYY-MM-DD.json` → `visibility` dizisi

## Çalıştırma Adımları

### 1. Veriyi Yükle
```
visibility = data.visibility  # [{type: 'tab_hidden'|'tab_visible', awayMs, ts}, ...]
```

### 2. Temel Metrikler
```
hidden_events = visibility.filter(v => v.type === 'tab_hidden')
visible_events = visibility.filter(v => v.type === 'tab_visible')

tab_switch_count = hidden_events.length
return_count = visible_events.filter(v => v.awayMs > 0).length
never_returned = tab_switch_count - return_count  # yani sonuncusu
```

### 3. Away Süreleri Analizi
```
away_durations = visible_events.map(v => v.awayMs).filter(ms => ms > 0)
avg_away = avg(away_durations)
short_away = away_durations.filter(ms => ms < 30000).length    # <30s
medium_away = away_durations.filter(ms => 30000 <= ms < 300000).length  # 30s-5dk
long_away = away_durations.filter(ms => ms >= 300000).length   # >5dk
```

### 4. Terk Oranı
```
# Toplam oturum sayısı session.pageViews üzerinden alınabilir
# Basit yaklaşım: tab_switch / max(1, visible_events) oranı
abandon_rate = (tab_switch_count - return_count) / max(1, tab_switch_count)
```

### 5. Zaman Bazlı Desen
Günün hangi saatinde sekme daha çok terk ediliyor?
```
saatlik = hidden_events.map(v => new Date(v.ts).getHours())
→ grupla → say
```

## Çıktı Formatı

```markdown
## Sekme Görünürlük Analizi — YYYY-MM-DD

### Özet
- Sekme terk sayısı: X
- Geri dönme sayısı: X
- Terk oranı: %X [✅/⚠️/🔴]
- Ortalama uzakta kalma: Xs

### Away Süre Dağılımı
- Kısa (<30s): X kez — muhtemelen başka uygulamaya baktı
- Orta (30s-5dk): X kez — başka sekmeyi aktif kullanıyor
- Uzun (>5dk): X kez — dikkat tamamen dağıldı

### Geri Dönmeyenler
X kez sekme terk edildi ve kullanıcı geri dönmedi (oturumu kapattı).

### En Sık Terk Saati
Saat X:00 — X terk olayı

### Aksiyonable Öneriler
> [öneri 1 — örn: Hero'da countdown timer ekle]
> [öneri 2 — örn: Sayfa scroll'unda ürün başlıkları sticky kalmalı]
```

## Yorumlama Rehberi
- Terk oranı < %40: ✅ Hedef başarıldı
- Terk oranı %40-%60: ⚠️ Dikkat dağıtıcı unsurlar mevcut
- Terk oranı > %60: 🔴 İçerik yeterince bağlayıcı değil veya sayfa yavaş
- Ortalama away < 15s: Kullanıcı geri döndü — ilgi var
- Ortalama away > 2dk: Dikkat kalıcı olarak dağıldı
