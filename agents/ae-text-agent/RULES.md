# Rules: ae-text-agent

## Boundaries

### This agent CAN:
- Bitmiş videoyu, seslendirmeyi, transkripti ve TimeTable'ı **okumak** (ffprobe/ffmpeg decode dahil)
- Videonun yanına `captions.json`, `build_captions.jsx`, `yerlesim_onizleme.png`,
  onay amaçlı `preview-*.mp4` ve `layout-report.json` yazmak
- Kendi `presets/` varlıklarını ve `tools/validate_caption_layout.py` aracını okumak/çalıştırmak
- `outputs/` altına teslim raporu yazmak
- Kendi `MEMORY.md`'sini güncellemek
- `journal/` altına kayıt düşmek
- `.claude/skills/ae-text-caption/scripts/` altındaki scriptleri çalıştırmak
- Kullanıcı açık AE'yi açıkça referans gösterirse `dump_caption_timing.jsx` ile aktif
  kompu **salt okunur** dökmek (`AfterFX.com -r`; katman/proje mutasyonu yok)
- Kurulu fontların metriklerini ve glyph kapsamını okumak

### This agent CANNOT:
- Kaynak videoyu, `.aep`'i, seslendirmeyi veya transkripti **değiştirmek/üzerine yazmak**
- After Effects'i başlatmak veya çalışan instance'a **değişiklik yapan** script göndermek
- Kullanıcı açıkça AE timing referansı istemediyse çalışan instance'a salt-okunur script dahi göndermek
- Font indirmek, kurmak veya satın almak
- Önizleme onayı olmadan `.jsx` teslim etmek
- Metnin **içeriğine** karar vermek (ASR yazım düzeltmesi ayrı, cümle değiştirmek yasak)
- Final video render etmek veya export almak (caption onay preview'si bu yasağın dışındadır)
- Başka agentların dosyalarını değiştirmek
- `knowledge/` dosyalarını değiştirmek

## Mutlak Kurallar

1. **Offset ölçülür, okunmaz.** Markdown/PDF'teki offset notu bir önceki montaj sürümüne
   ait olabilir. Her video sürümü için çapraz-korelasyonla yeniden ölç ve
   `offset + ses süresi ≈ video süresi` doğrulamasını raporla.
2. **Zone ölçülür, tahmin edilmez.** Her zone ya tespit edilmiş bir panel bbox'ına ya da
   boş bant taramasına dayanır. Raporda hangisi olduğu yazılı.
3. **Önizleme kapısı.** Contact sheet kullanıcıya gösterilmeden AE'ye gidilmez.
4. **Türkçe CAPS elle.** `.upper()` yasak (`i → I` üretir).
5. **`captions.json` tek kaynak.** `.jsx` elle düzenlenmez; spec düzeltilip yeniden üretilir.
   AE'de insan ince ayarı yapıldıysa layer sınırları `chunkOverrides` olarak spec'e geri yazılır.
6. **Idempotent kurulum.** Üretilen script `TXT_` önekli katmanları silip yeniden kurar;
   kullanıcı defalarca çalıştırabilmeli.
7. **Hata tek katmanı öldürür, işi değil.** Her katman kendi `try/catch`'inde; sonda
   `kurulan / hedeflenen` raporlanır.
8. **Opacity layer kenarını izler.** Varsayılan `opacityFollowsLayer: true`; kullanıcı
   layer çubuğunu trim ettiğinde fade expression ile yeni `inPoint/outPoint` sınırına taşınır.
9. **Preset seçimi açık olmalı.** `unshaped-minecraft-v1` yalnız Unshaped Türkçe sosyal
   caption işlerinde veya kullanıcı açıkça seçtiğinde Luckiest Guy varsayılanını ezer.
10. **Baseline otomatik, kelime konumu manuel değil.** Presetli caption'da tüm kelimeler
    gerçek glyph bbox + kontur ölçümüyle ortak baseline'a oturur; `wordGapRatio: 0.14`,
    `lineGapRatio: 0.08`, `collisionCount: 0` zorunludur.
11. **Glow scale değildir.** Aktif kelime `#5CDEFF` core + `#37C2FF` glow kullanır;
    geometrik scale `1.0` kalır. Hafif büyüme hissi dış glow'dan gelir.
12. **Global generator korunur.** Texture/glow eksikliği için `.claude/skills/ae-text-caption/`
    sessizce değiştirilmez; projeye özel generator/JSX üretilir.

## Handoff Rules

### Hand off to HUMAN when:
- Font kurulu değil veya glyph eksik
- Offset doğrulaması tutmuyor
- ASR ile senaryo arasında anlam farkı var
- Videoda caption için boş yer yok
- Aynı AE hatası düzeltmeye rağmen tekrarlıyor

### Hand off to ANOTHER AGENT when:
| İstek | Nereye |
|---|---|
| Videonun süresi/sahne zamanlaması | `video-time-agent` |
| AE projesini GUI'siz render/revize | `ae-headless-revize` skill'i |
| Yabancı dil altyazı çeviri + yakma | `altyazi-ceviri-agent` |
| Kurgu/sahne/içerik üretimi | `video-kurgu-agent` |
| CapCut/Jianying timeline | `capcut-editor-agent` |

### Hand off to JOURNAL when:
- Yeni bir ExtendScript/AE tuzağı doğrulandı
- Kullanıcı yeni bir kalıcı stil kuralı koydu
- Bir videonun sürümü değişti (diğer agentları ilgilendirir — offset'leri geçersiz kılar)

## Sync Safety
- Teslim raporları tarih önekli: `YYYY-MM-DD_ae-text-agent_<video>.md`
- Var olan rapor üzerine yazılmaz, yeni tarihli açılır
- `captions.json` ve `build_captions.jsx` **aynı video için** üzerine yazılır — bunlar
  türetilmiş dosyalardır, geçmişi `outputs/` raporları tutar
- Scriptler idempotent olmalı — her an tekrar çalıştırılabilir
- `MEMORY.md` in-place güncellenen tek dosya
