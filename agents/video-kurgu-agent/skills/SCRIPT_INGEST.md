# SCRIPT_INGEST — Hedef ve İstek Çözümleme

## Amaç

Kullanıcının gösterdiği hedef video, proje veya klasörü ve zaman aralığıyla verdiği revizyon isteğini uygulanabilir bir çalışma planına dönüştür.

Bu skill senaryo metni yazmaz ve videoya metin eklemez.

## Girdiler

- Hedef video, proje veya klasör yolu
- Kullanıcının revizyon isteği
- `t1-t2`, `t3-t6` gibi saniye aralıkları
- Hedef klasörün içine kullanıcı tarafından taşınmış materyaller
- Animasyon referansı olarak gerekirse:
  `%USERPROFILE%\Downloads\Örnek Kurgu (remotion) .mp4`

## Adımlar

1. Hedef yolu ve klasör içeriğini incele.
2. Hedefin mevcut video revizyonu mu, ilk kompozisyon mu olduğunu belirle.
3. Sabit şablon veya eski proje yapısı varsayma.
4. Kullanıcının zaman aralıklarını saniye cinsinden başlangıç ve bitiş değerlerine çevir.
5. Her aralık için:
   - Yapılacak değişiklik
   - Gerekli materyal
   - Korunacak öğeler
   - Eksik veya belirsiz nokta
   bilgilerini çıkar.
6. Arkası boş, düz renk veya nötr kalacak aralıkları işaretle; bunlar `RANDOM_BACKGROUND.md` kuralıyla rasgele arka plan alır. Logo açılışı ve outro bu listeye girmez.
7. Metin, caption, konuşma metni ve font işlerini plana ekleme.
8. Birden fazla makul yorum varsa yalnız belirsiz kısmı kullanıcıya sor.

## İlk kompozisyon

Kullanıcı yalnız genel bir yön veriyorsa ilerlemek için basit bir başlangıç kompozisyonu belirle:

- Mevcut materyalleri kullan.
- Final asset yoksa boş çerçeve veya nötr/geçici görsel alan kullan.
- Geçici alanları sonraki revizyona hazır bırak.
- İlk düzeni nihai senaryo veya nihai tasarım gibi sunma.

## Çıktı

Kısa bir çalışma listesi üret:

```text
t1-t3: mevcut üst paneli yeni video ile değiştir
t3-t6: materyal eksik — atlanacak
t6-t8: geçiş yumuşatılacak
final: Outro.mp4 eklenecek
```
