# Skill — PLACEMENT_QA

## Amaç

Standalone alfa animasyonun tek başına iyi görünmesiyle yetinmeyip gerçek 1080×1920 kurgu içindeki ölçek, konum, z-order ve zamanını doğrulamak.

## Prosedür

1. Overlay ve parent video FPS'leri farklıysa kare numarasını doğrudan eşleme; `seconds = frame / fps` veya rasyonel zaman kullan.
2. `PlacementPreview` kompozisyonunda gerçek/temsili arka plan, hedef x/y/scale ve başlangıç zamanını props dosyasından uygula.
3. Overlay'in alfa masterına parent sahne geçişini yakma. Spin/blur/fade kurgu katmanına aitse placement manifestinde ayrı tanımla.
4. Başlangıç, tam form, vurgu ve parent çıkış anlarında 1080×1920 still/contact sheet üret.
5. Güvenli alan, karakter/başlık çakışması, z-order, okunabilir boyut ve kadraj dışına taşmayı insan gözüyle kontrol et.

## Ölçülmüş örnekler

- `element_halka`: 1:1, x=0, y=-60; parent videoda 10.000 sn başlangıç. Asset içinde çıkış yok; spin/blur parent editte.
- `baloncuk`: 1:1, x=136, y=532; parent videoda 25.000 sn başlangıç. Asset içinde fade yok; sahne fade'i parent editte.

## Kabul kapısı

- Standalone ve parent transition sorumluluğu ayrılmış.
- Farklı FPS eşlemesi saniye üzerinden doğrulanmış.
- Placement stilleri QA raporunda bulunuyor.
- Kullanıcı gerçek kadrajı görmeden “yerleşim tamam” denmiyor.

