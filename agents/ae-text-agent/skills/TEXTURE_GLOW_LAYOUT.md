# Skill: TEXTURE_GLOW_LAYOUT

## Purpose

Unshaped Türkçe sosyal medya caption'larını Minecraft texture, siyah piksel kontur ve
kelime-zamanlı gök mavisi parlama ile üretirken kelimeleri elle taşımadan aynı baseline'a
oturtmak ve gerçek glyph sınırlarıyla çakışmayı sıfıra indirmek.

Bu skill yalnız `presets/unshaped-minecraft-v1/preset.json` seçildiğinde zorunludur.
Başka işlerde kullanıcı yeni stil seçmediyse mevcut Luckiest Guy akışı korunur.

## Onaylı Görsel Sözleşme

- Font: `Minecraft-TR.ttf` / PostScript `Minecraft-TR`.
- Dolgu: `texture-selected.png`, B yoğunluğu, harf alpha matte'i içinde 1:1.
- Kontur: siyah, puntoya oranla `%10`, dolguyu kapatmadan arkada.
- Aktif kelime core: `#5CDEFF`, güç `0.72`.
- Aktif kelime glow: `#37C2FF`, opacity `0.48`, 1080 genişlikte radius `18 px`.
- Attack/release: `2/2` kare.
- Geometrik scale: `1.0`. Parlama sırasında görülen hafif büyüme yalnız optik glow'dur;
  ayrıca scale keyframe'i eklenmez.
- Caption fade: `2/2` kare ve canlı layer `inPoint/outPoint` sınırını izler.

## Otomatik Yerleşim Algoritması

1. Her satırdaki kelimeleri aynı tipografik baseline üzerinde ölç. `lt`/üst-sol anchor
   ile ayrı ayrı hizalama kullanma; `İ`, `Ö`, `Ğ` gibi üst işaretler baseline'ı değiştirmez.
2. `Minecraft-TR.ttf` gerçek glyph bbox'ını siyah kontur dahil ölç.
3. Komşu kelime origin'leri arasında fontun doğal space advance'i +
   `fontSize * 0.14` ek boşluk kullan; gerçek boyalı bbox aralığını raporla.
4. Satırların gerçek boyalı bbox'ları arasına `fontSize * 0.08` boşluk koy.
5. Her satırı kendi gerçek genişliğine göre ortala; sonra bütün satırların union bbox'ını
   caption'ın `(x, y)` merkezine taşı.
6. Union bbox zone genişliğini aşıyorsa tüm caption'ı tek puntoyla küçült. Kelime başına
   ayrı punto veya ayrı Y değeri verme.
7. `tools/validate_caption_layout.py` ile rapor üret. `collisionCount != 0` veya
   `zoneOverflowCount != 0` ise önizleme üretme; algoritmayı/spec'i düzelt.

Caption bütününe ait onaylı `(x, y)` zone merkezi override'ı geçerlidir. Kelime başına
elle `x/y` override yazmak ve her kelimeyi ayrı elle konumlandırılmış AE
katmanı yapmak yasaktır. İstisna yalnız caption'ın bütününe uygulanan, kullanıcı onaylı
`chunkOverrides` timing veya zone değişikliğidir.

## Texture ve AE Katman Modeli

- Caption başına şeffaf tam-boy bir precomp üret.
- Precomp içinde düzenlenebilir `Minecraft-TR` metni alpha matte olur; seçili texture
  metnin merkezinde 1:1 durur; siyah kontur en üstte görünür.
- Aktif kelime rengi/glow'u `words[].start/end` saatlerinden türetilir. Ayrı kelime
  katmanları gerekiyorsa konumları yalnız ortak-baseline algoritmasının çıktısıdır;
  elle taşınmaz.
- Ana comp'ta caption başına yalnız `TXT_XX_ZONE` precomp katmanı görünür.
- Ana katmanın in/out, zone, punto, satır kırılımı, pop davranışı ve kullanıcı timing
  düzeltmeleri korunur.
- Opacity expression'ı ana precomp'un canlı `inPoint/outPoint` değerini kullanır; layer
  kenarı trim edilince texture, glow ve fade tek hareketle birlikte güncellenir.

Global `.claude/skills/ae-text-caption/` generator'ı texture/glow'u desteklemiyorsa onu
sessizce değiştirme. `captions.json`dan projeye özel generator/JSX üret ve teslim raporunda
bu ayrımı yaz.

## Önizleme Kapısı

1. En az 540x960, 30 FPS tam süreli önizleme üret.
2. Aynı turda `layout-report.json` ve problem sahneleri contact sheet'i üret.
3. Özellikle daha önce hata görülen caption'ları kontrol et: `TXT_07`, `TXT_09`,
   `TXT_10`, `TXT_14`, `TXT_16`, `TXT_21`, `TXT_26`, `TXT_28`, `TXT_30`.
4. Rapor `0` çakışma göstermeden ve kullanıcı önizlemeyi açıkça onaylamadan final JSX
   teslim edilmez.

## Onaylı Fixture

`presets/unshaped-minecraft-v1/` içinde şu kanıtlar bulunur:

- `approved-preview.mp4`: kullanıcının onayladığı tam süreli gök mavisi preview.
- `approved-contact-sheet.png` ve `approved-preview-settings.json`: hızlı görsel karşılaştırma
  ve preview parametrelerinin makine-okunur kaydı.
- `approved-problem-scenes-vs-reference.png`: sorunlu sahneler ile konum referansı.
- `approved-layout-plan.json`: 34 caption'lık regresyon girdisi.
- `approved-layout-report.json`: gerçek preview renderer raporu; 34 caption, 0 çakışma.
- `validator-self-test-report.json`: agent doğrulayıcısının fixture sonucu.
- `approved-preview-renderer.py`: onaylı preview'ı üretmiş referans kod; proje yolları
  sabittir, yeni işe kopyalanıp parametreleştirilmeden genel araç gibi çalıştırılmaz.

`ATEŞİ, ATEŞ,` karşılaştırmasında noktalı `İ` üst işareti kelimeyi optik olarak daha
büyük gösterebilir; iki kelimenin puntosu ve baseline'ı aynı korunur. `K` glyph'i
orijinal Minecraft fontuyla karşılaştırıldı, outline/metric farkı bulunmadı; özel
düzeltme uygulanmaz.
