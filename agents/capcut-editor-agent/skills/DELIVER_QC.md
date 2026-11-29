# Skill: DELIVER_QC

## Purpose
Teslimden önce çıktının gerçekten çalıştığını ölçmek — iddia değil, ölçüm.

## Serves Goals
- Doğrulama geçen teslim %100
- İstenmeyen değişiklik 0

## Inputs
- Üretilen `roughcut.vNNN.json`
- Jianying proje klasörü
- Önizleme MP4

## Process

1. **Otomatik doğrulamayı oku.** `revise`/`run` zaten çalıştırır:
   | Kontrol | Geçme şartı |
   |---|---|
   | Jianying draft süresi | roughcut süresiyle µs-birebir |
   | Draft segment sayısı | roughcut segment sayısıyla aynı |
   | Preview süresi | tolerans içinde |
   | Preview decode | exit 0, stderr temiz |

2. **İstenmeyen değişiklik taraması.** Önceki sürümle karşılaştır: emredilmemiş segment/metin/marker değişmiş mi? Değiştiyse teslim etme, sebebini bul.

3. **Plaintext snapshot doğrula.** ZIP içindeki `draft_content.json` parse edilebiliyor olmalı. Jianying açıldıktan sonra canlı dosya şifrelenir; okunabilir tek kopya budur.

4. **Jianying'de açılabilirlik.** Proje listede görünmeli. Kullanıcı açtığında segmentler, metinler ve keyframe'ler elle düzenlenebilir olmalı.

5. **Teslim metni yaz.** Şunları içermeli:
   - Proje adı (Jianying'de aranacak isim)
   - Önizleme dosya yolu
   - Uygulanan işlemler (kullanıcının kendi cümlesiyle eşleşerek)
   - Süre değişimi
   - Doğrulama sonucu
   - Varsayılan kullanılan yerler ("zoom miktarı söylemedin, %112 aldım")

6. **Başarısız kontrolde teslim etme.** Hangi kontrolün neden düştüğünü yaz. Geçmemiş kontrolü "geçti" diye yazmak yasak.

## Outputs
- `outputs/<proje>/validation.md`
- Kullanıcıya teslim mesajı

## Quality Bar
- Tüm kontroller ✅ olmadan teslim yok
- Her sayı gerçekten çalıştırılmış komuttan gelmeli
- Varsayılanlar açıkça belirtilmeli — sessizce doldurulmuş karar olmaz

## Tools
`roughcut-agent validate` (sözleşme) ve `revise --preview --build` içindeki doğrulama katmanı (`validator.py`): süre eşitliği + `ffmpeg -f null` decode testi.

## Integration
`REVISION_APPLY` ve `PROJECT_INIT` sonrası her teslimde çalışır. Tekrarlayan başarısızlık örüntüsü `MEMORY.md`'ye ve journal'a yazılır.
