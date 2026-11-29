# Skill: CAPTION_BUILD

## Purpose
`captions.json`'ı önce insana onaylatılabilir bir önizlemeye, sonra AE'de tek seferde
kurulan bir ExtendScript'e çevirmek.

## Serves Goals
- Script tek seferde kurulsun (%100, mutlak)
- Onaysız AE kurulumu olmasın (0, mutlak)
- Yazı okunur kalsın

## Inputs
- Tamamlanmış `captions.json` (WORD_SCRIPT + ZONE_MAP çıktısı)
- Final video (önizleme kareleri için)
- Font `.ttf` yolu + PostScript adı
- Seçildiyse agent-local `presets/<preset-id>/preset.json`

## Process
1. **Font doğrula:** `font_info.py <parça>` → PostScript adını al, dilin glyph'lerini
   kontrol et. `td.font` menü adını değil PostScript adını ister; kurulu değilse veya
   glyph eksikse **dur, insana sor.**
2. Preset seçildiyse önce `TEXTURE_GLOW_LAYOUT` çalıştır. Gerçek glyph bbox + konturla
   ortak-baseline dizilimini hesapla; kelime başına manuel `x/y` yazma.
3. **Önizleme üret:** legacy işte `preview_captions.py`; texture/glow işinde aynı font,
   texture, kontur ve kelime saatlerini kullanan projeye özel renderer ile tercihen tam
   süreli 540x960 MP4 + contact sheet üret.
4. Presetli işte `tools/validate_caption_layout.py --plan ... --preset ... --report ...`
   çalıştır. `collisionCount` veya `zoneOverflowCount` sıfır değilse onaya çıkarma.
5. **ONAY KAPISI — atlanamaz.** Preview ve layout raporunu kullanıcıya göster.
   Yerleşim, boyut, bölme, zamanlama, texture ve glow burada onaylanır.
6. Revizyon geldiyse `captions.json`/planı yamala, 2'ye dön. Tekrarlayan layout hatasını
   caption başına manuel koordinatla kapatma; algoritmayı/preset oranlarını düzelt.
7. **Script üret:** legacy işte `gen_captions.py captions.json build_captions.jsx`.
   Punto AE'den önce gerçek `.ttf` ile ölçülüp zone'a fit edilir; AE yalnız sayıları uygular.
   Texture/glow desteği global generator'da yoksa global skill'i sessizce değiştirmeden
   projeye özel generator/JSX üret. Caption başına tek ana precomp, içeride alpha matte
   texture + düzenlenebilir metin + siyah kontur; highlight `words` saatlerinden gelir.
8. Kullanıcıya kurulum talimatını ver: AE'de `File > Scripts > Run Script File...`
   **Kurulum scriptini sen çalıştırma** — `AfterFX.exe -r build_captions.jsx` çalışan
   instance'a gider ve kullanıcının kaydedilmemiş durumuna müdahale eder.
9. Kullanıcı açık AE'yi timing referansı olarak **açıkça** gösterirse yalnız
   `dump_caption_timing.jsx` dosyasını `AfterFX.com -r` ile salt-okunur çalıştır.
   `%TEMP%/ae-caption-timing.json` içindeki insan `inPoint/outPoint` değerlerini
   `chunkOverrides` olarak spec'e geri yaz; gruplama değişmişse önce `groups` sırasını
   eşle. Tek-caption satır/punto düzeltmesini `lines`/`fontSize` ile koru.
   Yeniden önizle ve onaydan sonra `.jsx` üret.

## Outputs
- `yerlesim_onizleme.png` — onay contact sheet'i (kurulumdan önce)
- Presetli işte `preview-*.mp4` + `layout-report.json` — onay ve otomatik QC kanıtı
- `build_captions.jsx` — AE kurulum scripti
- `captions.json` — revizyonun kaynağı (elle `.jsx` düzenlenmez)

## Quality Bar
- Önizleme kullanıcıya **kurulumdan önce** gösterilmiş.
- Presetli işte layout raporu `collisionCount: 0` ve `zoneOverflowCount: 0` göstermiş.
- Aktif kelime `words[].start/end` saatini izliyor; geometrik scale `1.0`, hafif büyüme
  hissi glow kaynaklı.
- Texture metin alpha matte'i dışına taşmıyor ve siyah `%10` konturu kapatmıyor.
- Hiçbir caption `minFont` altına düşmemiş (düşecekse zone'u taşar, ekran dışına asla çıkmaz).
- Üretilen script idempotent: `TXT_` önekli katmanları silip yeniden kurar.
- `opacityFollowsLayer: true`: layer kenarı trim edildiğinde opacity fade expression ile
  aynı kenara taşınır; kullanıcı ayrıca opacity keyframe'i sürüklemez.
- İnsan timing referansı alındıysa ham `words` saatleri korunmuş, farklar
  caption bazında `chunkOverrides` içine yazılmış. Ölçülen küçük overlap varsa
  yalnız o işte `maxOverlapSeconds` ile üst sınırı açıkça belirtilmiş.
- Her katman kendi `try/catch`'inde; sonda `kurulan / hedeflenen` raporlanıyor.
- Zamanlar video katmanının `inPoint`'ine göre (`sourceHint`), kompa göre değil.

## Tools
- `.claude/skills/ae-text-caption/scripts/font_info.py`
- `.claude/skills/ae-text-caption/scripts/preview_captions.py`
- `.claude/skills/ae-text-caption/scripts/gen_captions.py`
- `.claude/skills/ae-text-caption/scripts/dump_caption_timing.jsx` (yalnız açık kullanıcı izniyle, salt-okunur)
- `tools/validate_caption_layout.py` (agent-local presetli layout doğrulaması)
- `presets/unshaped-minecraft-v1/` (onaylı stil ve 34-caption regresyon fixture'ı)

## Integration
ZONE_MAP + WORD_SCRIPT'in birleşik çıktısını, preset varsa TEXTURE_GLOW_LAYOUT sonucunu
tüketir. DELIVER_QC'ye devreder.
Kullanıcı yeni bir stil kuralı koyarsa (font, kelime sayısı, boyut) `captions.json`
varsayılanları güncellenir ve sonraki videolarda da geçerli olur.

## ExtendScript tuzakları
Tam liste `.claude/skills/ae-text-caption/SKILL.md` içinde. Kritik olanlar:
- **Position uzamsal property** → `setTemporalEaseAtKey` **1 elemanlı** dizi ister.
- **Tek hata tüm döngüyü öldürür** → katman bazlı `try/catch`, `finally` içinde `endUndoGroup`.
- **`td.font` PostScript adı ister**, menü adı sessizce başarısız olur → uygulandı mı kontrol et.
- **Türkçe karakter `\u` escape**, satır sonu `\r`.
- **`addText()` anchor'ı taban çizgisinde bırakır** → `sourceRectAtTime` ile merkeze taşı.
- **Sabit opacity keyframe'i layer trim'ini izlemez** → varsayılan
  `opacityFollowsLayer: true`; fade canlı `inPoint/outPoint` expression'ından gelsin.
- **Üst-anchor kelimeleri aynı satırda hizalı göstermez** → tüm kelimeler ortak
  tipografik baseline ve kontur dahil gerçek bbox ile yerleşsin.
