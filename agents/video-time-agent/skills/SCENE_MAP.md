# Skill: SCENE_MAP

## Purpose
Kaynak videodaki sahne sınırlarını ve geçiş pencerelerini kare hassasiyetinde bulup, her bloğun ekranda ne gösterdiğini hedef zaman tablosundaki sahneyle eşlemek.

## Serves Goals
- Sahne sınırları tabloya otursun (sınır sapması ≤2 kare)
- Geçişler bozulmasın (geçiş pencerelerini önce doğru tespit etmek şart)

## Inputs
- Kaynak video yolu
- Hedef zaman tablosu (TimeTable md/pdf/json) — sahne adı, metin, başlangıç/bitiş/süre
- `MEMORY.md` → bilinen tuzaklar

## Process

### 1. Teknik künye
```bash
ffprobe -v error -show_entries stream=index,codec_type,codec_name,r_frame_rate,nb_frames,width,height:format=duration -of default=nw=1 "SRC.mp4"
```
fps, toplam kare, süre, ses akışı var mı — hepsini not et. Kare süresi = 1/fps; bundan sonra her şey kare cinsinden.

### 2. Hedef tabloyu oku
PDF ise `pypdf` ile metin çıkar (`pdftoppm` bu makinede **kurulu değil**, Read tool PDF'i açamaz):
```python
from pypdf import PdfReader
print("\n".join(p.extract_text() for p in PdfReader(PATH).pages))
```
Birden çok kopya varsa kullanıcının verdiği yol otoriterdir. Yereldeki eş dosyayla karşılaştır, fark varsa raporla.

Tablodan çıkar: sahne grupları ve her grubun mutlak başlangıç/bitiş zamanı. Gruplar arası boşlukları (bir sahnenin bitişi ile sonrakinin başlangıcı arasındaki fark) önceki sahneye kat — toplam hedefe eşitlenmeli.

### 3. Sınırları kademeli tara
**Tek eşikle yetinme.** Üç eşik de çalıştırılır:
```bash
ffmpeg -i "SRC.mp4" -filter:v "select='gt(scene,0.2)',showinfo"  -f null - 2>&1 | grep -oE "pts_time:[0-9.]+" | tr '\n' ' '
ffmpeg -i "SRC.mp4" -filter:v "select='gt(scene,0.06)',showinfo" -f null - 2>&1 | grep -oE "pts_time:[0-9.]+" | tr '\n' ' '
ffmpeg -i "SRC.mp4" -filter:v "select='gt(scene,0.02)',showinfo" -f null - 2>&1 | grep -oE "pts_time:[0-9.]+" | tr '\n' ' '
```
- 0.2 → sert kesmeler
- 0.06 → flash / hızlı geçiş
- 0.02 → yavaş dissolve

Ardışık pts kümesi **tek bir geçiş penceresidir**, ayrı sahne değil. Pencerenin başlangıcını ve bitişini ayrı ayrı not et; ikisi de kare bütçesinde lazım.

Belirli bir aralığa odaklanmak için `-ss <t> -t <d>` ekle — dönen pts değerleri **`-ss` offsetine görelidir**, üstüne offseti ekle.

Sahne sayısı hâlâ tabloyla tutmuyorsa 0.01'e in. Orada da yoksa escalate et — sınırı uydurma.

### 4. İçeriği gözle eşle
Sınır zamanları sadece sayı. Hangi bloğun hangi metne ait olduğu görülmeden eşleme yapılmaz.

Her bloğun içinden 2-4 kare örnekle:
```bash
ffmpeg -v error -ss <t> -i "SRC.mp4" -frames:v 1 -vf scale=180:-1 "fr/t<t>.png" -y
```
Contact sheet birleştir (PIL, `scripts/contact_sheet.py`) ve **oku**.

### 5. Haritayı yaz
| video aralığı (s) | kare aralığı | ekranda ne var | hedef sahne | hedef süre |
|---|---|---|---|---|

Ayrıca geçiş pencereleri tablosu:
| pencere (s) | kare aralığı | tip (kesme/dissolve/flash) | hangi sahneye ait |
|---|---|---|---|

## Outputs
- Sahne haritası + geçiş penceresi tablosu (kullanıcıya gösterilir, `TIME_BUDGET`'a girdi)
- Contact sheet görüntüsü (scratchpad)
- Not: harita journal'a yazılır, aynı videonun sonraki revizyonu tekrar ölçmesin

## Quality Bar
- Her hedef sahnenin videoda bir karşılığı var **veya** yok olduğu açıkça yazılı
- Her geçiş penceresinin başlangıç ve bitiş karesi belirli
- Blok kare aralıklarının toplamı kaynak kare sayısına eşit
- Eşleme contact sheet'e bakılarak yapıldı, zaman yakınlığına göre tahmin edilmedi

## Tools
- `ffprobe`, `ffmpeg` (scenedetect + showinfo)
- `pypdf` (PDF tablo okuma)
- `scripts/contact_sheet.py`
- Bash tool zorunlu — PowerShell'de `movie=` lavfi Windows yolunda sessizce boş döner

## Integration
Çıktısı doğrudan `TIME_BUDGET`'ın girdisidir. Sahne sayısı tabloyla tutmuyorsa `TIME_BUDGET` çalıştırılmaz, escalate edilir.
