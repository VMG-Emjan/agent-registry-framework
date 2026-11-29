# Skill: Video Build

**Serves:** 4 edit ekseni (ritim/overlay/kadraj/ses) + teslim bütünlüğü.

**Golden rule:** Klasörde ne varsa o videoya girer. Agent metin yazmaz, klip kesmez. Yalnız EDİT.

**Havuz kuralı — İKİNCİL ELEME YOK (kural 6e, 2026-09-08):** `_vault/videos/` kökündeki **her** klasörlenmemiş `.mp4` build'e girebilir. Ses seviyesi yüzünden reddedilen klip YOKTUR; motor klip susturmaz. `mean_db` yalnız bilgidir, seçim ölçütü değildir.

## Girdi: kullanıcının kurduğu klasör

```
_vault/videos/216 - AUTO/
    Kafasini 360 dondurdu.mp4      ← dosya adı = ekran caption'ı
    Parmakta uyuyakaldi.mp4
    Boop the beak.mp4
    Tuy topu esniyor.mp4
```

- Klasör adı: `<row> - AUTO` (başlık `TITLE_POOL`'dan rasgele) veya `<row> - <SABİT BAŞLIK>`. **Alt etiket parçası yazılmaz** (kural 5)
- Dosya adı (uzantısız) = caption. Baştaki `01_` gibi bir sıra öneki varsa atılır (sırayı agent belirler).
- Caption ekranda ~28 karakter sığar; uzunu kırpılır → kullanıcıya söyle, kendin kısaltma.

## Steps

### 0. Rotasyon: `_vault/USED_CLIPS.md` (ZORUNLU — kural 6f)

**Video yapmadan önce oku.** Klipleri **Kalanlar** listesinden seç. Kullanılanlar'daki bir klibi alma.

**Video kurulduktan sonra yaz:** kullandığın dosya adlarını Kalanlar'dan Kullanılanlar'a taşı ve sayacı güncelle (`Kullanılan: N / 35`).

Kalanlar boşalınca (bütün dosyalar Kullanılanlar'da) listeyi sıfırla: Kullanılanlar boşalır, bütün dosyalar Kalanlar'a döner.

Havuz = `_vault/videos` kökündeki **tüm klasörlenmemiş** `.mp4`'ler (kural 6e). Hepsi rotasyona girer. Dosya taşınmaz/silinmez — sadece bu metin okunup yazılır.

### 1. Ön kontrol
```bash
docker exec n8n wget -q -T 20 -O- --post-data='{}' --header='Content-Type: application/json' http://ffmpeg-runner:3939/vault-list
```
`video_folders` içinde klasör görünüyor mu, `clips` sayısı ≥3 mü? Değilse dur ve sor.

Aynı yanıt havuzun ses durumunu da verir — **klip seçmeden önce buna bak:**

| Alan | Anlamı |
|---|---|
| `pool_clips_total` / `pool_clips_buildable` | Havuz büyüklüğü — ikisi eşittir, hepsi seçilebilir |
| `pool_clips[].mean_db` | Bilgi amaçlı ses seviyesi — eleme ölçütü DEĞİL |
| `pool_clips[].mean_db` / `.note` | Ölçüm ve sebep (`near-silent`, `loud overlaid ...`) |

### 2. Build
```bash
MSYS_NO_PATHCONV=1 docker exec ffmpeg-runner sh -c 'cat > /tmp/b.json <<EOF
{"folder": "216 - AUTO"}
EOF
wget -q -T 900 -O- --post-file=/tmp/b.json --header="Content-Type: application/json" http://localhost:3939/build'
```

Opsiyonel alanlar:

| Alan | Etki |
|---|---|
| `music` | **Normalde VERİLMEZ** — müzik kapalı (kural 6b, 2026-09-03). Yalnız kullanıcı açıkça isterse `_assets/music/` içindeki dosya adı geçilir. |
| `highlight` | Başlıkta sarıya boyanacak kelime (ör. `"CUTEST"`). |
| `overwrite` | `true` = mevcut `{row}/output.mp4` üzerine yaz. **Yalnız kullanıcı açıkça isterse.** |
| `allow_silent_clips` | `true` = kendi-sesi kapısını atla. **Yalnız kullanıcı açıkça isterse**; agent kendiliğinden vermez. |

### 3. Motorun kendiliğinden yaptıkları
| Adım | Kural |
|---|---|
| Sıra | Hareket ölçülür (`tblend=difference`); en hareketli AÇILIŞ, ikinci en hareketli SON klip (slotu **#3**, #1 hiç açılmaz) |
| Numaralar | Slotlar **#2 → #4 → #5 → #3** sırasıyla dolar (`REVEAL_ORDER`), #1 hiç açılmaz. Hepsi t=0'da numaralı ama captionsız görünür |
| Kadraj | 1080×1920; yatay klip bulanık-büyütülmüş kendi karesinin üstüne ortalanır, hiçbir yeri kesilmez |
| Süre | Klip süresine DOKUNULMAZ; toplam = kliplerin toplamı |
| **Müzik** | **KAPALI** (kural 6b). `build.json.music: null`, `music_bed_volume: null`. Bed yalnız `music:"<dosya>"` ile bilerek istenirse eklenir |
| Ses | Klip başına ölçülmüş kazanç → -20 LUFS, klip 0.9 (bed yok), bitişte -14 LUFS ikinci geçiş |
| **Eleme kapısı** | YOK (kural 6e, 2026-09-08). Ses akışı olmayan klip sessiz oynar ve `silent_spans` ile raporlanır — build durmaz |
| **Başlık** | **Arkasında siyah bant/kutu YOK.** Başlık serbest yazı: kalın siyah kontur + yumuşak gölge (`BorderStyle=1`), liste satırlarıyla aynı dil |
| Mute | YOK (2026-09-08). Ses akışı olan her klip kendi sesini çalar, -20 LUFS'a çekilir |

### 4. Doğrula
```bash
MSYS_NO_PATHCONV=1 docker exec ffmpeg-runner sh -c '
ffprobe -v error -show_entries format=duration:stream=codec_type,width,height -of default=nw=1 /data/animal-rescue/216/output.mp4
ffmpeg -hide_banner -i /data/animal-rescue/216/output.mp4 -af volumedetect -f null - 2>&1 | grep mean_volume'
```
Beklenen: 1080×1920, aac ses var, mean_volume ≈ -22 dB.

Sessiz aralık kontrolü (kapı sayesinde artık boş çıkmalı; `allow_silent_clips` kullanıldıysa zorunlu):
```bash
MSYS_NO_PATHCONV=1 docker exec ffmpeg-runner sh -c '
ffmpeg -hide_banner -i /data/animal-rescue/216/output.mp4 -af silencedetect=noise=-50dB:d=0.8 -f null - 2>&1 | grep silence_'
```
Motorun bildirdiği aralıklarla eşleşmeli. Sürpriz bir sessizlik çıkarsa klip sesi build sırasında değil kaynakta bozuktur.

**Dead air kontrolü (müzik kapalı olduğu için ZORUNLU):** kliplerin kendi içindeki duraklamalar artık örtülmüyor. `silencedetect=noise=-50dB:d=0.5` ile ölç; çıkan aralığı klip sınırlarıyla eşleştirip hangi klipte olduğunu söyle. Çözüm klip değiştirmek/kullanıcının kesimi — bed geri getirmek değil (kural 6b).

Müzik girişi kontrolü (yalnız bilerek `music` verildiyse):
```bash
MSYS_NO_PATHCONV=1 docker exec ffmpeg-runner sh -c '
ffmpeg -hide_banner -t 1.5 -i /data/animal-rescue/216/output.mp4 -af volumedetect -f null - 2>&1 | grep mean_volume'
```
İlk 1.5s `mean_volume` ≈ -30 dB veya üstü olmalı. -60 dB civarı = bed gecikmeli girmiş, `build.json.audio.music_lead_trimmed_s` değerine bak.

Kare kontrolü (açılış + kapanış yeterli):
```bash
MSYS_NO_PATHCONV=1 docker exec ffmpeg-runner sh -c 'ffmpeg -y -loglevel error -ss 1 -i /data/animal-rescue/216/output.mp4 -frames:v 1 -vf scale=405:-1 /tmp/f1.jpg'
docker cp ffmpeg-runner:/tmp/f1.jpg <scratchpad>/f1.jpg     # docker cp'de MSYS_NO_PATHCONV KAPALI
```
Açılışta yalnız **#2** dolu; kapanışta #2/#3/#4/#5 dolu ve **#1 boş** olmalı.

### 5. Teslim
Üretilen dosyalar (`{row}/` altında):
- `output.mp4`
- `attribution.txt` — kaynak kanal/lisans (mp4 comment etiketinden)
- `build.json` — sıra, caption, süre, motion, müzik (neyin neden orada olduğunun kaydı)
- `edit_score.md` — **boş form, kullanıcı doldurur**
- `_vault/USED_CLIPS.md` — **agent elle günceller** (motor yazmaz)

Host yolu: `%USERPROFILE%\Desktop\Veri Analizi\n8n\animal-rescue\{row}\output.mp4`

Kullanıcıya: videoyu izlemesini ve `edit_score.md`'i doldurmasını iste. **Kendi puanını verme.**

## Tuzaklar
- `output.mp4` varsa build hata verir — bu kasıtlı (eski teslim korunur). Yeni sürüm için yeni row veya `overwrite:true`.
- Klasör adında ` - ` ayracı şart; `216-TOP 5` çalışmaz.
- Türkçe karakterli klasör/dosya adları çalışır, ama `docker exec` argümanlarında `MSYS_NO_PATHCONV=1` gerekir (`docker cp` host tarafında KAPALI olmalı).
- Yatay klipte bulanık bant büyük görünür — bu bir hata değil, kaynak yatay. Dikey klip bulunması "Kadraj" ekseninin çözümüdür, kod değişikliği değil.
- **İndirilen müzik dosyası sessiz başlayabilir.** `music_bed.m4a`'nın ilk **5.28 saniyesi** dijital sessizdi (-91 dB) → test219'da müzik videonun üçte birinde giriyordu. Bug bed'i t=0'dan çalmakta değil, dosyanın kendisindeydi. Motor artık kafadaki sessizliği ölçüp atıyor; `_assets/music/` klasörüne yeni parça atarken bunu ayrıca kırpmaya gerek yok, ama parça **fade-in ile** başlıyorsa (sessiz değil, yavaş yükselen) ölçüm onu yakalamaz — o parçayı elle kırp.
