# Skill: REVISION_APPLY

## Purpose
Kullanıcının serbest Türkçe revizyon metnini patch işlemlerine çevirip yeni bir proje sürümü üretmek.

## Serves Goals
- Talimat karşılama %100
- İstenmeyen değişiklik 0
- Kullanıcı puanı ≥4

## Inputs
- Kullanıcının revizyon metni (serbest Türkçe, birden çok istek içerebilir)
- Mevcut `roughcut.json` (en son sürüm)
- `MEMORY.md` — daha önce doğrulanmış tercihler

## Process

1. **Metni işlemlere ayır.** Her cümleyi/isteği ayrı op'a çevir. Bir cümlede iki iş varsa iki op yaz.

2. **Belirsizlik varsa SOR, tahmin etme.** Belirsizlik türleri ve ne sorulacağı:
   - Zaman verilmemiş ("şu kısmı kes") → hangi saniye aralığı?
   - Zoom miktarı belirtilmemiş → varsayılan static %112 kullan, teslimde belirt
   - "Kişiye zoom" ama kimin nerede olduğu belli değil → kadraj yönü nedir (üst/alt/sol/sağ)?
   - Zaman uzayı belirsiz → önizleme zamanı varsayılandır; kullanıcı "ham videoda" derse `space: source`

3. **Patch dosyası yaz.** `outputs/<proje>/patch_rNN.json`:
   ```json
   {
     "revision": 3,
     "note": "kullanıcının orijinal cümlesi buraya",
     "ops": [ ... ]
   }
   ```
   `note` alanına kullanıcının kendi cümlesini yaz — sonra "bunu neden yaptık" cevabı orada.

4. **Uygula.**
   ```powershell
   & '<venv>\Scripts\roughcut-agent.exe' revise `
       'outputs\<proje>\roughcut.vNNN.json' `
       'outputs\<proje>\patch_rNN.json' `
       --build --preview --slug <PROJE_SLUG>
   ```
   Jianying KAPALI olmalı — araç açıksa zaten reddeder.

5. **Sonucu oku, doğrula.** `applied` listesi istenen op sayısıyla eşleşmeli. `validation_ok` true olmalı. Değilse teslim etme, sebebi bildir.

6. **Teslim et.** Kullanıcıya: proje adı, önizleme yolu, uygulanan işlemler listesi, süre değişimi.

## İşlem Sözlüğü

| Kullanıcı der ki | Op |
|---|---|
| "3-5 arası zoom" | `{"op":"zoom","at":[3,5],"mode":"static","scale":1.12}` |
| "adama yaklaş / kişiye zoom" | `zoom` + `"focus":[x,y]` (dikeyde yüz için y negatif) |
| "yavaşça yaklaşsın" | `{"op":"zoom","mode":"dynamic","ramp":0.4}` |
| "zoom'u kaldır" | `{"op":"zoom","mode":"none"}` |
| "8-11 arasını at / sıkıcı" | `{"op":"cut","at":[8,11]}` |
| "60-63'ü geri koy" | `{"op":"insert","source":[60,63],"at":<timeline>}` |
| "burayı hızlandır" | `{"op":"speed","at":[..],"value":1.5}` |
| "sesi kıs" | `{"op":"volume","at":[..],"value":0.2}` |
| "şu altyazı yanlış" | `{"op":"caption","at":<t>,"text":"doğrusu"}` |
| "altyazıyı sil" | `{"op":"caption","at":<t>,"delete":true}` |
| "buraya başlık" | `{"op":"text","text":"...","at":<t>,"duration":2.5}` |
| "buraya meme gelecek" | `{"op":"marker","at":<t>,"note":"..."}` |
| "şurayı böl" | `{"op":"split","at":<t>}` |

Zamanlar **saniye**. Varsayılan uzay timeline (önizlemede görülen an).

## Outputs
- `outputs/<proje>/patch_rNN.json` — istek kaydı
- `outputs/<proje>/roughcut.vNNN.json` — yeni sürüm
- `outputs/<proje>/roughcut.vNNN_preview.mp4` — izlenebilir önizleme
- Jianying projesi `<slug>_vNNN_<zaman>`
- Doğrulama sonucu

## Quality Bar
- `applied` listesindeki işlem sayısı = istenen işlem sayısı
- `validation_ok: true`
- Emredilmemiş hiçbir segment/metin/marker değişmemiş olmalı
- Belirsiz istek tahminle doldurulmamış olmalı — sorulmuş olmalı

## Tools
`roughcut-agent revise` — patch motoru. Aralık segment ortasına düşerse otomatik böler; kesimde altyazı/marker'lar otomatik kayar; bir op hata verirse hiçbiri uygulanmaz (yarım revizyon olmaz).

## Integration
`PROJECT_INIT` çıktısı üzerine çalışır. Sonuç `DELIVER_QC`'ye gider. Tekrar eden tercihler (ör. kullanıcı hep %112 yerine %118 istiyor) `MEMORY.md`'ye yazılır ve varsayılan olur.
