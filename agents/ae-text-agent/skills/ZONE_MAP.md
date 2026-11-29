# Skill: ZONE_MAP

## Purpose
Yazının nereye konacağını **videodan ölçerek** belirlemek: kurgunun zaten boş bıraktığı
panelleri bulmak, kalan sahnelerde en boş yatay bandı taramak.

## Serves Goals
- Yerleşim ölçülmüş olsun (ölçülmemiş zone 0, mutlak)
- Yazı okunur kalsın

## Inputs
- Final video
- WORD_SCRIPT'ten konuşma pencereleri (hangi aralıkta yazı olacak)
- Kullanıcının yerleşim tercihi ("karakterin üstüne", "boş çerçevelere", "alta")

## Process
1. **Panel tespiti:** `find_zones.py boxes FINAL.mp4`
   Düz koyu dikdörtgenleri bbox + **görünür kare aralığıyla** verir.
   - `FULL-FRAME` etiketli sonuç intro/outro kartıdır, caption evi değil.
   - Panel **çok kısaysa (≲2s)** caption evi olamaz — not et, geç.
2. **Boş bant taraması:** her konuşma penceresi için ayrı ayrı
   `find_zones.py bands FINAL.mp4 T0 T1 [yükseklik]`
   Pencere boyunca **worst-case** kenar enerjisi kullanır; shot ortasında beliren
   bir ikon yüzünden yazının altında kalmasını engeller.
3. Sonuçları karşılaştır:
   - Farklı pencereler **farklı** bantlar veriyorsa → sahne başına zone.
   - Hepsi **aynı** bandı veriyorsa → **tek zone**. Yazının yer değiştirmemesi
     okunurluk açısından daha iyi; sırf zone tanımlayabiliyoruz diye gezdirme.
4. Kullanıcının tercihini ölçümle eşle. "Karakterin üstüne" = karakterin kafasının
   üstünde kalan, üstteki overlay panellerin altındaki bant — tarama bunu zaten
   en boş bant olarak veriyor.
5. Zone tablosunu yaz: her zone bir merkez `(x, y)` + maksimum kutu `(w, h)`,
   artı `zoneAt` ile hangi zaman aralığında geçerli olduğu.
6. Panel içine yazılıyorsa kutuyu panelden dar tut (kenar payı), merkez panelin merkezi.
7. Texture/glow presetinde zone seçildikten sonra kelime başına konum düzeltmesi yapma.
   `TEXTURE_GLOW_LAYOUT` bütün caption union bbox'ını zone merkezine otomatik yerleştirir.

## Outputs
- `captions.json` içindeki `zones` ve `zoneAt` blokları
- Rapora: her zone'un hangi ölçümden geldiği (panel bbox'ı mı, bant taraması mı) + sayılar

## Quality Bar
- Her zone bir ölçüme dayanıyor; "göz kararı" gerekçe yok.
- Panel kullanılıyorsa caption'ın bitişi panelin görünür penceresini aşmıyor
  (generator zorluyor — yoksa panel kaybolurken yazı havada kalır).
- Yazı ekranın kenarına yapışmıyor, `hardWidth` tavanı aşılmıyor.
- Aynı bant her pencerede çıkıyorsa tek zone kullanılmış (gereksiz sıçrama yok).
- Presetli işte validator `zoneOverflowCount: 0` göstermiş.

## Tools
- `.claude/skills/ae-text-caption/scripts/find_zones.py` (`boxes` / `bands`)

## Integration
WORD_SCRIPT ile birlikte `captions.json`'ı tamamlar. Çıktısı CAPTION_BUILD'in punto
fit'ini belirler — dar zone küçük punto demektir, o yüzden zone kutusu gereğinden dar
tutulmaz.

## Kanıt
| video | ölçüm | sonuç |
|---|---|---|
| `1-FİNAL5.mp4` | 2 panel: `y1376-1812` (16.67-24.07s), `y64-680` (24.50-30.50s) | konuşma satırlarıyla neredeyse birebir örtüştü — editör oraya yazı bekliyormuş; 5 zone |
| `2-FİNAL-2.mp4` | 7 pencerenin **hepsinde** en boş bant `y1128-1384` | tek zone (`y1240`); tespit edilen panel yalnız 1.4s görünüyordu, elendi |
