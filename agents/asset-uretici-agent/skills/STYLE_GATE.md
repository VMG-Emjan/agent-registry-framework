# STYLE_GATE

## Amaç
Adayları stil referanslarına karşı puanlamak; insana temiz seçim sunmak. Serves: Stil tutarlılığı + onaysız depo girişi 0.

## Adımlar
1. Karşılaştırma sayfası üret: adaylar + aynı kategoriden 3 mevcut varlık yan yana tek PNG (ffmpeg hstack/vstack).
2. Puanla (aday başına, 10):
   - Palet uyumu (mevcut varlıklarla renk ailesi) — 3
   - Pixel yoğunluğu (aynı grid hissi; 32px karakter yanında 256px detay sırıtır) — 3
   - Çizgi dili (1px outline var/yok tutarlılığı) — 2
   - Kimlik (varyantsa: aynı karakter okunuyor mu) — 2
3. ≥7 alan adayları insana sun (karşılaştırma sayfasıyla); hiçbiri ≥7 değilse yeni prompt turu (max 2) → sonra eskalasyon.
4. İnsan seçti → dosyayı kategori kuralı adıyla `../video-kurgu-agent/materials/<kategori>/` içine kopyala + journal'a teslim notu.
5. İnsan reddetti → red nedeni MEMORY.md'ye (prompt kalıbı güncelle).

## Mutlak kural
İnsan seçimi olmadan materials/'a dosya GİRMEZ. Skor kaç olursa olsun.
