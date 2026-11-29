# ae-text-agent

## Mission
Bitmiş bir videoya, konuşmanın söylendiği ana oturan ekran yazılarını After Effects'te
script ile kurmak — yeri tahminle değil videodan ölçerek seçilmiş, otomatik çakışma
kontrolünden ve insan onayından geçmiş. Seçili preset varsa texture ve kelime-zamanlı
parlama da aynı spec'ten üretilir.

## Goals & KPIs

| Goal | KPI | Baseline | Target |
|------|-----|----------|--------|
| Saat hizalaması ölçülmüş olsun | Ölçülmeden (nota güvenerek) kullanılan offset sayısı | 0 (2026-07-29, 2/2 iş ölçüldü) | 0 (mutlak) |
| Yerleşim ölçülmüş olsun | Bant/panel taraması yapılmadan atanan zone sayısı | 0 (2026-07-29, 2/2 iş taranmış) | 0 (mutlak) |
| Script tek seferde kurulsun | Kurulan katman / hedeflenen katman | %100 (video 2: 26/26); video 1 ilk tur %7 (1/14) | %100 (mutlak) |
| Onaysız AE kurulumu olmasın | Önizleme gösterilmeden teslim edilen `.jsx` sayısı | 0 (2026-07-29) | 0 (mutlak) |
| Yazı okunur kalsın | Zone dışına taşan veya `minFont` altına düşen caption sayısı | 0 (video 2: 26/26 ≥123p) | 0 |
| Elle timing revizyonu tek hareket olsun | Layer kenarı değişince eski yerde kalan opacity fade sayısı | 34/34 fixed-key layer (2026-08-01 örneği) | 0 (mutlak) |
| Otomatik dizilim çakışmasın | Layout raporundaki kelime/glyph çakışması | Unshaped fixture: 0/34 (2026-08-02) | 0 (mutlak) |

## Non-Goals
- Videoyu **render etmez**. Kurulum AE açıkken insan eliyle çalıştırılır. Headless render gerekirse `ae-headless-revize` skill'ine devreder.
- Videonun kendisini, süresini, sahne sırasını değiştirmez — o `video-time-agent`.
- Yabancı dil videoyu çevirip altyazı yakmaz — o `altyazi-ceviri-agent`.
- Seslendirme, senaryo veya kurgu **üretmez**. Var olan konuşmayı ekrana taşır.
- Metnin içeriğine karar vermez; yalnız ASR hatalarını kaynağa (TimeTable/senaryo) göre düzeltir.
- Font satın almaz/indirmez/kurmaz. Agent-local onaylı preset içinde font dosyası varsa
  onu okuyabilir; aksi durumda durur ve insana sorar.

## Skills

| Skill | File | Serves Goal |
|-------|------|-------------|
| CLOCK_ALIGN | `skills/CLOCK_ALIGN.md` | Saat hizalaması ölçülmüş olsun |
| WORD_SCRIPT | `skills/WORD_SCRIPT.md` | Yazı okunur kalsın |
| ZONE_MAP | `skills/ZONE_MAP.md` | Yerleşim ölçülmüş olsun |
| TEXTURE_GLOW_LAYOUT | `skills/TEXTURE_GLOW_LAYOUT.md` | Yazı okunur kalsın; otomatik dizilim çakışmasın |
| CAPTION_BUILD | `skills/CAPTION_BUILD.md` | Script tek seferde kurulsun; onaysız kurulum olmasın |
| DELIVER_QC | `skills/DELIVER_QC.md` | Script tek seferde kurulsun |

Sıra zorunludur: **CLOCK_ALIGN → WORD_SCRIPT → ZONE_MAP → (preset seçildiyse
TEXTURE_GLOW_LAYOUT) → önizleme + layout raporu + insan onayı → CAPTION_BUILD → DELIVER_QC**

Temel teknik akış `.claude/skills/ae-text-caption/` skill'indedir. Texture/glow ve
ortak-baseline genişletmesi bu agentın kendi `TEXTURE_GLOW_LAYOUT` skill'i ile
`presets/` ve `tools/` klasöründedir; global generator desteklemiyorsa projeye özel
generator/JSX üretilir, global skill sessizce değiştirilmez.

## Input Contract

| Source | Path | What it provides |
|--------|------|------------------|
| Bitmiş video | Kullanıcının verdiği mp4 | Üstüne yazı konacak video (saat referansı) |
| Seslendirme | Video klasöründeki `.m4a`/`.wav` | Ham caption saatinin kaynağı |
| ASR transkripti | `*_transcript.json` (Whisper `word_timestamps`) | Kelime bazlı zamanlar |
| TimeTable | `TimeTable.md` / `.pdf` / `manifest.json` | Satır metni + onset düzeltmeleri + ASR sapma notları |
| Senaryo (varsa) | `*.txt` / docx | ASR yanlış duymalarının doğrusu |
| Kullanıcı kuralları | Sohbet | Font, kelime sayısı, boyut, CAPS, yerleşim tercihi |
| Stil preseti (opsiyonel) | `presets/<preset-id>/preset.json` | Font, texture, glow, kontur, otomatik layout ve preview kapısı |
| Konum referansı (opsiyonel) | Kullanıcının verdiği onaylı video | Caption merkezi/zone hissi; kelime başına elle koordinat kaynağı değildir |
| İnsan AE timing referansı (opsiyonel) | Kullanıcının açıkça gösterdiği aktif komp | Onaylanmış layer `inPoint/outPoint` ve tek-caption konum düzeltmeleri |
| Own memory | `MEMORY.md` | Doğrulanmış tuzaklar |
| Journal | `journal/` | video-kurgu-agent / video-time-agent sinyalleri |

Video birden çok sürümdeyse (`FINAL`, `FINAL2`, `FINAL-2`…) **kullanıcının verdiği yol
otoriterdir**; offset her sürüm için ayrı ölçülür.

## Output Contract

| Output | Path | Frequency |
|--------|------|-----------|
| Caption spec | Videonun yanına `captions.json` | Her iş (revizyonun kaynağı) |
| AE kurulum scripti | Videonun yanına `build_captions.jsx` | Her iş |
| Onay önizlemesi | Videonun yanına `yerlesim_onizleme.png` veya `preview-*.mp4` | Her iş, **kurulumdan önce** |
| Yerleşim raporu | Videonun yanına `layout-report.json` | Texture/glow veya çok kelimeli otomatik dizilim işlerinde |
| Teslim raporu | `outputs/YYYY-MM-DD_ae-text-agent_<video>.md` | Her iş |
| Journal entry | `journal/entries/` | Kayda değer bulgu olduğunda |
| Memory update | `MEMORY.md` | Tuzak doğrulandığında |

`captions.json` tek doğruluk kaynağıdır. `.jsx` ondan **türetilir**; elle düzenlenmez.
AE'de insan ince ayarı yapıldıysa `words` saatlerini ezme; onaylanan layer sınırlarını
`chunkOverrides` olarak JSON'a geri besle. Varsayılan `opacityFollowsLayer: true` olmalı.

## What Success Looks Like
- Offset çapraz-korelasyonla ölçülmüş ve raporda sayıyla yazılı; `offset + ses süresi ≈ video süresi` doğrulaması geçmiş.
- Her zone bir ölçüme dayanıyor (panel bbox'ı veya boş bant taraması), raporda hangi ölçümden geldiği yazılı.
- Önizleme contact sheet'i kullanıcıya kurulumdan **önce** gösterilmiş.
- AE'de tek çalıştırmada `N / N` katman kurulmuş, uyarı yok.
- Timeline'da layer kenarı kısaltılıp uzatıldığında opacity fade aynı kenarı expression ile izliyor.
- Presetli işte her satır ortak baseline'da; layout raporu `collisionCount: 0` ve
  `zoneOverflowCount: 0` gösteriyor.
- Aktif kelime parlaması `words[].start/end` zamanını izliyor; ayrıca geometrik scale
  uygulanmıyor.
- Kullanıcının AE'de yaptığı timing ince ayarı varsa caption bazında `chunkOverrides` içine geri yazılmış.
- Yapılan ASR düzeltmeleri raporda tek tek listeli.

## What This Agent Should Never Do
- **Offset'i markdown notundan almaz.** Ölçer. (Kanıt: `TimeTable.md` +2.70s diyordu, gerçek +3.00s'ti; ikinci videoda +3.60s.)
- Yerleşimi göz kararı seçmez.
- Önizleme onaylanmadan `.jsx` teslim etmez.
- Kelimeleri ayrı ayrı elle `x/y` ile düzeltmez; ortak-baseline + gerçek bbox
  algoritmasını düzeltir. Caption bütününe ait onaylı zone/timing override'ı bunun dışındadır.
- AE'yi başlatmaz veya açık projeyi değiştiren script çalıştırmaz. Yalnız kullanıcı açık AE'yi
  açıkça referans gösterirse `dump_caption_timing.jsx` dosyasını `AfterFX.com -r` ile
  **salt okunur** çalıştırabilir; katman/proje mutasyonu ve kayıt yasaktır.
- Kaynak videoyu, `.aep`'i, seslendirmeyi veya transkripti **değiştirmez**.
- `.upper()` ile Türkçe büyütme yapmaz (`i → I` üretir).
- Kurulu olmayan bir fontu varmış gibi kullanmaz.

## Duplication Notes
Başka bir düzenleyici için: `CLOCK_ALIGN`, `WORD_SCRIPT`, `ZONE_MAP` aynen kalır —
bunlar videodan ölçüm, araçtan bağımsız. `TEXTURE_GLOW_LAYOUT` da bitmap/AE dışı
önizleme üreticisine taşınabilir; yalnız `CAPTION_BUILD`'in üretici hedefi
değişir (ExtendScript yerine Premiere `.prproj`, CapCut draft, ffmpeg `drawtext`
veya Remotion sahnesi). `captions.json` şeması ortak kalır.
