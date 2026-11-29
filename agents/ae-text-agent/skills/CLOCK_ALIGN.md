# Skill: CLOCK_ALIGN

## Purpose
Caption zamanlarının yazıldığı saat (ham seslendirme) ile konacağı saat (final video)
arasındaki kaymayı **ölçmek** — okumak değil.

## Serves Goals
- Saat hizalaması ölçülmüş olsun (ölçülmemiş offset 0, mutlak)

## Inputs
- Kullanıcının verdiği final video (`.mp4`)
- Aynı klasördeki seslendirme (`.m4a` / `.wav`) — TimeTable notlarında adı yazılı
- (Doğrulama için) `TimeTable.md` notlarındaki offset iddiası

## Process
1. Videoyu probe et: süre, kare sayısı, fps, çözünürlük. Bunlar rapora girer ve
   `refWidth` ile fps varsayımını doğrular.
2. `.claude/skills/ae-text-caption/scripts/audio_offset.py FINAL.mp4 voiceover.m4a`
   çalıştır — FFT çapraz-korelasyon.
3. Doğrula: `offset + seslendirme süresi ≈ video süresi`. Script bunu kendisi kontrol
   edip uymazsa uyarıyor. Uymuyorsa **dur** — yanlış ses veya yanlış video sürümü.
4. TimeTable'da bir offset iddiası varsa ölçümle karşılaştır. **Fark varsa ölçüm kazanır**,
   fark rapora yazılır.
5. Klasörde birden çok final sürümü varsa (`FINAL`, `FINAL2`, `FINAL-2`…) offset'in
   yalnız kullanıcının verdiği dosya için geçerli olduğunu not et.

## Outputs
- Ölçülen offset (saniye) — `captions.json`'daki tüm kelime zamanlarına eklenecek
- Rapora: video süresi / kare / fps, ses süresi, offset, doğrulama sonucu, TimeTable farkı

## Quality Bar
- Offset ölçülmüş olacak; "TimeTable +X diyor" gerekçesi kabul edilmez.
- `offset + ses ≈ video` doğrulaması raporda sayıyla.
- Farklı bir video sürümüne geçildiyse offset **yeniden** ölçülmüş olacak.

## Tools
- `.claude/skills/ae-text-caption/scripts/audio_offset.py`
- `ffprobe`

## Integration
Çıktısı WORD_SCRIPT'in girdisidir — kelime zamanları bu offset'le kaydırılır.
Video sürümü değişirse bu skill baştan çalışır ve tüm zincir yenilenir.

## Kanıt
| video | TimeTable iddiası | ölçülen | sonuç |
|---|---|---|---|
| `1-FİNAL5.mp4` | +2.70s | **+3.00s** | not önceki montaj sürümüne aitti, 9 kare hata |
| `2-FİNAL-2.mp4` | — | **+3.60s** | doğrulama: 3.60 + 27.46 + 1.45 kuyruk = 32.51 ✓ |

İki videoda iki farklı offset. Sabit değil, her seferinde ölç.
