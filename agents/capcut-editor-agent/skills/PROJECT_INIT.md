# Skill: PROJECT_INIT

## Purpose
Ham videodan **karar vermeden** başlangıç projesi üretmek — tüm kurgu kullanıcı emriyle gelsin diye.

## Serves Goals
- İstenmeyen değişiklik 0 (mutlak)
- Doğrulama geçen teslim %100

## Inputs
- Ham video yolu (kullanıcı verir)
- Hedef kanvas (varsayılan **1080x1920 dikey**; kullanıcı başka derse o)

## Process

1. **Medyayı doğrula.**
   ```powershell
   & '<venv>\Scripts\roughcut-agent.exe' init '<video>' `
       -o 'outputs\<proje>\roughcut.v001.json' --canvas 1080x1920
   ```
   Araç ffprobe ile süre/çözünürlük/fps/ses okur, sha256 alır.

2. **Çıktıyı kontrol et.** `mode: "manual"` olmalı. Tek segment, sıfır metin, sıfır marker. Zoom yok.

3. **Kanvas uyuşmazlığını bildir, çözme.** Kaynak 16:9 ama hedef 9:16 ise kırpma gerekir — bu bir karardır, kullanıcıya sor: "hangi tarafı kırpayım / kimi kadraja alayım?" Kendi başına kırpma.

4. **Ses yoksa dur.** Kaynakta ses yoksa bildir; konuşma tabanlı kurgu yapılamaz.

5. **İlk projeyi derle (opsiyonel).** Kullanıcı "önce bir görelim" derse `build` çalıştır; ham video tek parça olarak Jianying'e girer.

6. **Emir bekle.** Bu skill burada durur. Kesim/zoom/altyazı ÜRETME.

## Outputs
- `outputs/<proje>/roughcut.v001.json` — ham başlangıç
- İstenirse Jianying projesi `<slug>_v001_<zaman>`

## Quality Bar
- `len(segments) == 1`, `texts == []`, `markers == []`
- `timeline_duration_us == source.duration_us` (hiçbir şey kesilmemiş)
- `transform.base_scale == 1.0`, `keyframes == []`
- `generator.mode == "manual"`

## Tools
`roughcut-agent init` — ffprobe manifesti + tek segment. Karar motoru (`decide`) bu akışta ÇAĞRILMAZ.

## Integration
Çıktı `REVISION_APPLY`'nin girdisidir. Otomatik karar motoru (`run` komutu) bu agent'ın varsayılan akışında kullanılmaz — kullanıcı açıkça "sen bir taslak çıkar" derse devreye girer.
