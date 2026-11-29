# Skill: DELIVER_QC

## Purpose
Kurulumun gerçekten olduğunu doğrulamak, hata çıkarsa teşhis edip düzeltmek, ve çıkan
her yeni tuzağı **aynı turda** kalıcı hale getirmek.

## Serves Goals
- Script tek seferde kurulsun (%100, mutlak)

## Inputs
- Kullanıcının AE'de gördüğü sonuç mesajı (`N / M yazi katmani kuruldu` + varsa `HATA:` bloğu)
- Hata çıktıysa AE'nin gösterdiği tam metin

## Process
1. Kullanıcıdan sonuç mesajını iste. `N == M` ve uyarı yoksa iş bitti, rapora geç.
2. `UYARI: "<font>" fontu uygulanamadi` → PostScript adı yanlış. `font_info.py` ile
   doğrusunu al, `captions.json`'daki `fontPS`'i düzelt, yeniden üret.
3. `HATA:` bloğu varsa hangi katman(lar) olduğu yazılıdır — hata metnini **birebir** al.
   Tanınan hatalar için `MEMORY.md > What Doesn't Work` tablosuna bak.
4. `Video baslangici` değeri beklenenden farklıysa `sourceHint` yanlış eşleşmiş
   veya video katmanı timeline'da kaydırılmış demektir — hangisi olduğunu sor.
5. Düzeltmeyi `captions.json`'a veya generator'a uygula, yeniden üret, kullanıcı
   tekrar çalıştırsın (script idempotent, üst üste binmez).
6. Kullanıcı layer başlangıç/bitişlerini elle düzelttiyse ve açık AE'yi referans
   göstermişse `dump_caption_timing.jsx` ile salt-okunur döküm al. İnsan sınırlarını
   `chunkOverrides` içine geri yaz; `opacityFollowsLayer: true` olduğunu doğrula.
7. Texture/glow presetinde ana comp'ta hedeflenen caption kadar `TXT_XX_ZONE` precomp,
   içeride aynı sayıda texture-caption precomp düzeni olduğunu doğrula. Layout raporunda
   çakışma/overflow sıfır; texture matte dışına taşmıyor; aktif kelime sesi izliyor.
8. **Yeni bir tuzak çıktıysa aynı turda:**
   - `.claude/skills/ae-text-caption/SKILL.md` → "ExtendScript tuzakları"na ekle
   - mümkünse `gen_captions.py`'a kodla (anlatım değil, engelleme)
   - `MEMORY.md > What Doesn't Work`'e kanıtıyla yaz
9. Teslim raporunu `outputs/YYYY-MM-DD_ae-text-agent_<video>.md` olarak yaz.

## Outputs
- Teslim raporu: ölçülen offset + doğrulama, zone'lar ve dayandıkları ölçüm, caption
  sayısı, punto aralığı, yapılan ASR düzeltmeleri, kurulum sonucu (`N / M`)
- Yeni tuzak çıktıysa: güncellenmiş SKILL.md + MEMORY.md + (varsa) generator yaması

## Quality Bar
- Rapor "kuruldu" demiyor, **`N / M`** diyor.
- Her sayı ölçülmüş; tahmin yok.
- Çıkan hata metni birebir kayıtlı (parafraz değil).
- Bir hatanın **ikinci kez** patlaması bu agent için başarısızlıktır — ilk seferde
  skill'e ve mümkünse koda geçmiş olmalı.
- Presetli işte kurulum sayısı ile fixture/plan caption sayısı eşit; layout raporu
  sıfır çakışma ve sıfır taşma gösteriyor.

## Tools
- `.claude/skills/ae-text-caption/scripts/font_info.py`
- `.claude/skills/ae-text-caption/scripts/gen_captions.py`
- `.claude/skills/ae-text-caption/scripts/dump_caption_timing.jsx`

## Integration
CAPTION_BUILD'den devralır. Öğrendiğini SKILL.md + `MEMORY.md`'ye yazarak bir sonraki
işin CLOCK_ALIGN'ına besler.

## Kanıt
`1-FİNAL5.mp4`, tur 1:
```
Unable to execute script at line 117. After Effects error: Unable to call
"setTemporalEaseAtKey" because of parameter 2. Value array does not have 1 elements.
```
1. katmanda patladı, döngü durdu → kullanıcıda **1/14** katman kaldı. İki fix
(`easeKey()` sarmalayıcısı + katman bazlı `try/catch`) aynı turda koda ve skill'e girdi.
`2-FİNAL-2.mp4`'te aynı hata çıkmadı: **26/26**.
