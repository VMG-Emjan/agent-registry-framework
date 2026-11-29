# Skill: WEEKLY_REPORT

## Amaç
Tüm haftalık verileri birleştirerek yönetici özeti ve aksiyonable öneriler içeren bir haftalık rapor üret.

## KPI Bağlantısı
- Tüm hedefler: reklam CTR, bölüm süreleri, sepete ekleme, sekme terk, scroll

## Veri Kaynağı
- Son 7 günün `outputs/YYYY-MM-DD_site-analitik-agent_*.md` dosyaları
- `data/imports/` klasöründeki tüm haftalık JSON export'ları

## Çalıştırma Adımları

### 1. Haftalık Veriyi Birleştir
```
outputs = glob('outputs/*hafta*') + glob('outputs/*gunluk*')  # son 7 gün
json_files = glob('data/imports/fgb_analytics_*.json')  # tüm hafta
```

### 2. KPI Tablosu Doldur
Her günlük rapordaki metrikleri çek, haftalık ortalamasını hesapla.

### 3. Trend Analizi
- Reklam CTR: artıyor mu / azalıyor mu?
- Bölüm süreleri: kararlı mı / dalgalı mı?
- Sepete ekleme: hangi ürün tutarlı ilgi görüyor?

### 4. Top 3 Bulgu
En önemli 3 içgörüyü seç. Her biri bir aksiyon önerisiyle eşleşmeli.

### 5. MEMORY.md Güncelle
Doğrulanmış her pattern MEMORY.md'ye eklenir.

## Çıktı Formatı

```markdown
# FrigoBest Haftalık Analitik Raporu
**Hafta:** YYYY-MM-DD → YYYY-MM-DD
**Ajan:** site-analitik-agent

---

## Yönetici Özeti
[2-3 cümle: ne öğrendik, ne değişti, ne yapılmalı]

## KPI Performansı
| Metrik | Hedef | Bu Hafta | Durum | Trend |
|--------|-------|----------|-------|-------|
| Reklam CTR | %5+ | %X | ✅/⚠️/🔴 | ↑/↓/→ |
| Ürünler bölüm süresi | 120s+ | Xs | ✅/⚠️/🔴 | ↑/↓/→ |
| Sepete ekleme | 10+ | X | ✅/⚠️/🔴 | ↑/↓/→ |
| Sekme terk oranı | <%40 | %X | ✅/⚠️/🔴 | ↑/↓/→ |
| Scroll derinliği | %60+ | %X | ✅/⚠️/🔴 | ↑/↓/→ |

## Top 3 Bulgu

### 1. [Başlık]
- **Ne:** [gözlem]
- **Neden önemli:** [bağlam]
- **Aksiyon:** [somut adım]

### 2. [Başlık]
...

### 3. [Başlık]
...

## Reklam Önerileri
1. [En kötü reklam için spesifik iyileştirme]
2. [En iyi reklamdan öğrenilen pattern]

## Önümüzdeki Hafta İçin Öncelikler
1. [ ] [aksiyon 1]
2. [ ] [aksiyon 2]
3. [ ] [aksiyon 3]

---
*Rapor: site-analitik-agent | WEEKLY_REPORT skill | 2026-05-23*
```
