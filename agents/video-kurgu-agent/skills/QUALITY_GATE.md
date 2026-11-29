# QUALITY_GATE — Teslim Öncesi Kontrol

## Amaç

Sayısal kalite skoru veya KPI üretmeden, videonun teknik olarak açıldığını ve kullanıcının sabit kurallarının ihlal edilmediğini doğrula.

Kullanıcı nihai kalite hakemidir ve eksikleri revizyon olarak bildirir.

## Kontroller

1. Çıktı video açılıyor ve beklenen sürede oynuyor mu?
2. Yeni kompozisyon 1080×1920 ve 30 FPS mi?
3. Mevcut video revizyonunda kaynak çözünürlük, FPS ve ses kullanıcı istemeden değişmiş mi?
4. Kullanıcının istediği `tbaşlangıç-tbitiş` aralıkları uygulanmış mı?
5. Eksik materyal bulunan aralıklar atlanmış ve kullanıcıya bildirilmiş mi?
6. Başlangıç logosu eklenmiş mi? Eklenmemeli.
7. Köşe kristali veya köşe logosu eklenmiş mi? Eklenmemeli.
8. Metin, caption, altyazı veya typewriter eklenmiş mi? Eklenmemeli.
9. `%USERPROFILE%\Desktop\Veri Analizi\video-kurgu-output\Outro.mp4` finalde yalnız bir kez bulunuyor mu?
10. Orijinal video/proje korunmuş mu?
11. Yeni animasyonlar yumuşak mı?
12. Rasgele arka plan kullanıldıysa:
    - Kaynak `Rasgele Arkaplan.mp4` mı?
    - Arka plan sesi final videoya karışmış mı? Karışmamalı.
    - Her aralık farklı ofset almış ve hiçbir kesit 119,5 sn kaynağı taşmamış mı?
    - Kadraj `cover` mı, siyah bant veya ölçek bozulması var mı?
    - Bulanıklık uygulanmış ve ön plan okunur mu?
    - Logo açılışı ve outro aralıkları arka plansız (siyah) mı?
    - Kullanılan ofsetler teslim notunda yazılmış mı?

## Kontrol yöntemi

- Frame numarası veya `frames/revN/INDEX.md` üretme.
- Kullanıcının verdiği saniye aralıklarını ve video zaman çizelgesini kullan.
- Teknik özellikleri `ffprobe` ile doğrula.
- Gerekirse yalnız ilgili zaman aralıklarını kısa önizlemelerle kontrol et.

## Teslim

Sayısal skor verme. Şunları bildir:

- Uygulanan aralıklar
- Rasgele arka plan alan aralıklar ve ofsetleri
- Atlanan aralıklar
- Eksik materyaller
- Teknik özellikler
- Çıktı yolu
- Kullanıcı incelemesi bekleyen noktalar
