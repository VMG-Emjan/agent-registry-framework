# Skill: RETIME_BUILD

## Purpose
Onaylanmış kare bütçesini çalıştırılabilir bir retime scriptine çevirip, parça parça render edip birleştirerek çıktı videoyu üretmek.

## Serves Goals
- Toplam süre hedefe otursun
- Geçişler bozulmasın

## Inputs
- `TIME_BUDGET` onaylı kare bütçesi
- Kaynak video
- Kaynak encoding künyesi (çözünürlük, pix_fmt, profile)
- `scripts/retime_template.py`

**Önkoşul:** açık insan onayı. Onay yoksa bu skill çalışmaz.

## Process

### 1. `PIECES` tablosunu yaz
Her satır: `(isim, src_başlangıç_kare, src_bitiş_kare, çıktı_kare, mod)`

- `"speed"` → kaynak aralığı çıktı kare sayısına retime et (1× için çıktı = kaynak)
- `"freeze"` → tek kareyi çıktı kare sayısı kadar dondur

İsimlendirme okunur olsun: `s3_fill`, `s3_hold`, `s3_tail`, `s3_trans`.

### 2. Encoding'i kaynağa göre ayarla
```
-c:v libx264 -preset slow -crf 16 -pix_fmt yuv420p -profile:v main -r <fps>
```
CRF 16 = görsel olarak kayıpsıza yakın; zincirleme revizyonda birikimli bozulmayı önler.

### 3. Parça parça render
**Tek dev `filter_complex` kullanma** — hata hangi parçada, göremezsin.

`speed` modu:
```
trim=start_frame=A:end_frame=B,setpts=(PTS-STARTPTS)*<faktör>,fps=<FPS>,tpad=stop_mode=clone:stop=4
```
`tpad` şart: `setpts`+`fps` yuvarlamadan **bir kare eksik** verebilir. Klonlanan fazla kareleri `-frames:v N` keser.

`freeze` modu:
```
trim=start_frame=A:end_frame=A+1,setpts=N/<FPS>/TB,loop=loop=<N-1>:size=1:start=0,setpts=N/<FPS>/TB
```

Her parça `-frames:v <çıktı_kare>` ile kesilir.

### 4. Her parçayı doğrula
```bash
ffprobe -v error -count_frames -select_streams v -show_entries stream=nb_read_frames -of csv=p=0 piece.mp4
```
Kare sayısı hedefle eşit değilse **dur ve çık** — bozuk parçayı concat'e sokma.

### 5. Birleştir
```bash
ffmpeg -f concat -safe 0 -i concat.txt -an <ENC> OUT.mp4
```
`concat.txt` yolları POSIX ayraçla, UTF-8 yazılır (Türkçe karakterli klasör adları var).

Ses istenmiyorsa `-an`. İsteniyorsa ayrı bir mux adımı — retime edilmiş sesi videoya bindirmek ayrı karardır, varsayma.

### 6. Adlandır ve teslim et
- Çıktı kaynağın yanına, **mevcut isimlendirmeyi sürdürerek** yeni adla (`1-FİNAL2.mp4` → `1-FİNAL3.mp4`)
- Var olan bir ada asla yazma
- Üretim scriptini video ile aynı klasöre kalıcı kopyala (`retime_<ad>.py`) — süre değişirse tablo düzenlenip yeniden çalıştırılır

## Outputs
- Retime edilmiş video (kaynağın yanında, yeni ad)
- `retime_<ad>.py` üretim scripti
- Parça parça kare doğrulama logu

## Quality Bar
- Her parçanın kare sayısı hedefiyle **birebir** eşit (log'da `OK` satırı)
- Concat çıktısının kare sayısı bütçe toplamına eşit
- Kaynak dosya değişmemiş
- Script idempotent: `pieces/` baştan temizlenir, aynı girdi aynı çıktıyı verir
- Kullanılan kaynak kare sayısı raporlanmış (atılan varsa gerekçeli)

## Tools
- `ffmpeg` (trim, setpts, fps, tpad, loop, concat)
- `ffprobe -count_frames`
- `scripts/retime_template.py`
- Python: raw string yollar + `subprocess(..., encoding="utf-8", errors="replace")` — Türkçe karakterli yollar için

## Integration
`TIME_BUDGET`'tan onaylı bütçe alır, `VERIFY_TIMING`'e çıktı videoyu devreder. Doğrulama çalışmadan teslim yok.
