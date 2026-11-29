# ASSET_RESOLVE — Materyal Kontrolü

## Amaç

Kullanıcının hedef klasöre koyduğu materyalleri revizyon aralıklarıyla eşleştir; eksikleri bildir ve eksik materyal yüzünden diğer uygulanabilir revizyonları durdurma.

## Kaynak

- Öncelikli kaynak, kullanıcının gösterdiği hedef klasördür.
- Kullanıcı ayrıca açık bir dosya yolu verdiyse o yolu kullan.
- Global materyal deposu, `assets_map.json` veya eski alias listelerini zorunlu kaynak olarak kabul etme.
- İki sabit istisna hedef klasör dışından okunur:
  - `%USERPROFILE%\Desktop\Veri Analizi\video-kurgu-output\Outro.mp4`
  - `%USERPROFILE%\Desktop\Veri Analizi\video-kurgu-output\Rasgele Arkaplan.mp4` (rasgele arka plan havuzu — `RANDOM_BACKGROUND.md`)

## Adımlar

1. Her revizyon aralığının ihtiyaç duyduğu materyali belirle.
2. Hedef klasörde dosya adı, türü, boyutu ve kullanılabilirliğini kontrol et.
3. Materyal bulunduysa ilgili zaman aralığına bağla.
4. Materyal bulunamadıysa:
   - Eksik dosyanın ne olduğunu yaz.
   - Etkilenen `tbaşlangıç-tbitiş` aralığını yaz.
   - O aralığı atla.
   - Diğer uygulanabilir aralıklarla devam et.
5. Eksik materyal yerine sessizce başka asset seçme veya üretme. Rasgele arka plan da eksik materyalin yerine geçmez.

## İlk kompozisyon istisnası

İlk kompozisyonda final asset henüz gelmemiş olabilir:

- Boş çerçeve, nötr arka plan veya önemsiz/geçici materyal kullanılabilir.
- Geçici öğeyi açıkça bildir.
- Bu öğe kalite hatası değil, sonraki revizyon için ayrılmış yer tutucudur.

## Asset üretim istisnası

Varsayılan olarak asset üretme.

Kullanıcı açıkça “bu asset yok, üret” derse:

- Yalnız istenen asseti üret.
- Üretilen dosyayı hedef klasörün içine koy.
- Hangi aralıkta kullanıldığını bildir.
- Kullanıcının açık talebini diğer eksik assetler için genel izin sayma.

## Çıktı

- Kullanılan materyaller
- Geçici materyaller
- Eksik materyaller
- Atlanan zaman aralıkları
