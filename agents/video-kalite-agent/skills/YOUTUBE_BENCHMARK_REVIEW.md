# Skill: YouTube Benchmark İnceleme

## Purpose
Kullanıcının verdiği YouTube Shorts linklerini tarayıcıda gerçekten izleyip (frame-by-frame screenshot ile), kendi pipeline'ın ürettiği videolarla görsel/yapısal olarak karşılaştır.

## Serves Goals
- Kullanılabilir video oranı ≥ 80%
- Ortalama kalite skoru ≥ 7.5
- İyileştirme döngüsü ≤ 1 döngü/hafta

## Inputs
- Kullanıcının verdiği YouTube Shorts URL'leri (benchmark)
- Karşılaştırılacak kendi üretilen video (`data/imports/`)
- Playwright MCP (tarayıcı erişimi)

## Process

### A. Benchmark videoyu izle
1. `browser_navigate` ile YouTube linkine git
2. Reklam/cookie banner varsa kapat (`browser_press_key` / `browser_snapshot` ile element bul)
3. Video oynatılıyorsa duraklat: 
   ```js
   () => { const v = document.querySelector('video'); v.pause(); return {duration: v.duration}; }
   ```
4. Süreyi al, 5 zaman noktası belirle: %0, %25, %50, %75, %95
5. Her nokta için:
   ```js
   (t) => { const v = document.querySelector('video'); v.currentTime = t; }
   ```
   sonra `browser_wait_for({time: 0.5})`, sonra `browser_take_screenshot`
6. Her screenshot'ı Read ile incele ve not al:
   - Hook/açılış (ilk frame): ne gösteriliyor, metin var mı
   - Görsel kalite: çözünürlük, netlik, renk
   - Altyazı stili: font, konum, kontrast, animasyon
   - Kompozisyon: dolu kare mi (9:16 tam dolduruyor mu), kenar boşluğu var mı
   - Kapanış/CTA frame'i

### B. Kendi videonu aynı yöntemle izle
7. **`file://` Playwright'ta engelli** — `data/imports/` klasöründe basit bir HTTP server başlat (`python -m http.server <port> --bind 127.0.0.1`, arka planda), sonra `http://127.0.0.1:<port>/<dosya>` adresine `browser_navigate` ile git, video elementini ekle:
   ```js
   () => { document.body.innerHTML = '<video src="<url>" style="width:100vw"></video>'; }
   ```
8. **`v.currentTime = X` ile seek headless'ta frame'i güncellemez** (eski frame screenshot'a düşer). Bunun yerine: `v.currentTime=0; v.play()`, birkaç saniye `browser_wait_for`, sonra `v.pause()` ve screenshot. Gerçek zamanlı oynatma yerine bazı tarayıcılarda anında sona atlayabilir — başlangıç ve bitiş karesi için ayrı play/pause döngüsü yeterli olabilir.
9. A bölümündeki not şablonunu uygula (en az başlangıç + bitiş karesi)

### C. Karşılaştır
9. Benchmark vs kendi video, kriter kriter yan yana not çıkar:

   | Kriter | Benchmark (link) | Kendi video | Fark/Sorun |
   |--------|-------------------|--------------|------------|
   | Hook/açılış | | | |
   | Görsel kalite/çözünürlük | | | |
   | Altyazı stili | | | |
   | Kompozisyon (9:16 doluluk) | | | |
   | Kapanış/CTA | | | |

10. Her "Fark/Sorun" satırını VIDEO_QUALITY_AUDIT skorlamasına işle (ilgili kriterin skorunu güncelle/gerekçelendir)
11. Tekrarlayan/somut farklar varsa IMPROVEMENT_REQUEST'e girdi olarak işaretle

## Outputs
- `outputs/YYYY-MM-DD_video-kalite-agent_benchmark-compare.md`: karşılaştırma tablosu + ekran görüntüsü gözlemleri
- VIDEO_QUALITY_AUDIT raporuna referans/güncelleme

## Quality Bar
- Her kriter için en az benchmark + kendi video'dan birer screenshot gözlemine dayalı not
- "Daha iyi/kötü" değil, somut görsel fark tarif edilir (örn. "benchmark'ta altyazı ekranın alt %20'sinde sarı kontur, bizimkinde ortada beyaz düz yazı, okunaklılık düşük")

## Tools
- `mcp__playwright__browser_navigate`
- `mcp__playwright__browser_evaluate` (video seek/pause, local file render)
- `mcp__playwright__browser_take_screenshot`
- `mcp__playwright__browser_wait_for`

## Integration
- VIDEO_QUALITY_AUDIT'i besler/günceller
- Sonuç IMPROVEMENT_REQUEST'e somut, görsel kanıtlı fark olarak girer
