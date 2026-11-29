# Skill — MOTION_QUALITY

## Amaç

Animasyonu mekanik keyframe dizisi olmaktan çıkarıp okunabilir, kontrollü ve referansla tutarlı bir hareket sistemine dönüştürmek.

## İlkeler

- Her hareketin tek bir amacı ve okunabilir başlangıç/yerleşme anı olsun.
- Hız değil olay karesi konuşulur: ilk görünür, tepe, overshoot, settle, hold ve çıkış.
- `spring()` veya easing parametreleri adlandırılmış motion token'larından gelir; bileşen içine rastgele sabit saçılmaz.
- İkon/öğe girişleri görsel hiyerarşiye göre stagger edilir. Referans aynı anda giriş gösteriyorsa zorla stagger eklenmez.
- Transform origin gerçek hareket kaynağına bağlanır; düşünce balonu kuyruğundan, halka merkezden doğar.
- Pixel-art assetlerde `imageRendering: pixelated`, tam piksel yerleşimi ve integer boyutlar korunur.
- `Math.random()`/`Date.now()` kullanılmaz. Gerekiyorsa görev manifestindeki seed ile deterministik PRNG kullanılır.
- Blur, glow ve gölge alfa kenarında halo üretmeyecek kadar sınırlı tutulur; siyah ve beyaz fonda kontrol edilir.
- 60 FPS için 1–2 karelik istemsiz titreşim, sub-pixel shimmer ve son kare sıçraması kabul edilmez.

## Motion token çıktısı

Her kompozisyonda en az şu alanlar manifestte bulunur:

- `enterStartFrame`
- `firstVisibleFrame`
- `settleFrame`
- `exitStartFrame` veya `null`
- `spring`/`easing` parametreleri
- `staggerFrames`
- `transformOrigin`
- loop varsa seam testi

## Kontrol

Kilit kareleri render et, ardışık kare farkını ve alfa bbox hareketini incele. Sayısal gate geçse bile okunabilirlik/estetik için insan incelemesi gerekir.

