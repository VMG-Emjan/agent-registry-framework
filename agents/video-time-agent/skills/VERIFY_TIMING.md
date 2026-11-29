# Skill: VERIFY_TIMING

## Purpose
Üretilen videoyu ölçerek hedefi tutturup tutturmadığını kanıtlamak ve sonucun zayıf yanını dürüstçe raporlamak.

## Serves Goals
- Teslim ölçülmüş olsun (doğrulama atlanmış teslim 0 — mutlak)

## Inputs
- `RETIME_BUILD` çıktı videosu
- Hedef toplam süre + hedef sahne sınırları
- `TIME_BUDGET` onaylı tablosu

## Process

### 1. Süre ve kare
```bash
ffprobe -v error -count_frames -select_streams v \
  -show_entries stream=nb_read_frames,r_frame_rate,width,height:format=duration \
  -of default=nw=1 "OUT.mp4"
```
Kare sayısı bütçe toplamına eşit mi, süre hedeften ne kadar sapıyor — ikisini de yaz.

### 2. Sınırları yeniden ölç
Çıktıda scene-detect tekrar çalıştırılır (aynı kademeli eşikler):
```bash
ffmpeg -i "OUT.mp4" -filter:v "select='gt(scene,0.03)',showinfo" -f null - 2>&1 | grep -oE "pts_time:[0-9.]+" | tr '\n' ' '
```
Ölçüleni hedefle yan yana koy:

| sınır | ölçülen (s) | hedef (s) | sapma |
|---|---|---|---|

**Dissolve okuma notu:** detect, dissolve'un *başladığı* anda tetiklenir; sahne sınırı pencerenin **bittiği** yerdir. İkisini karıştırma — yoksa olmayan bir sapma raporlarsın.

### 3. Gözle kontrol
Çıktıdan contact sheet (`scripts/contact_sheet.py`) ve **oku**:
- Geçişler bozulmamış mı
- Hold beklenen yerde ve beklenen kareyi mi tutuyor
- Hızlandırılan sahnelerde atlama/seam var mı

### 4. Ses akışı
Sessiz teslim istendiyse:
```bash
ffprobe -v error -select_streams a -show_entries stream=index -of csv=p=0 "OUT.mp4"
```
Boş dönmeli.

### 5. Zayıf yanı yaz
Rapora zorunlu bölüm. En az şunlar taranır:
- Uzun statik bölge var mı (kaç saniye, hangi sahnede, sebebi retime mi yoksa kaynakta zaten statik miydi)
- Gözle fark edilir yavaşlama/hızlanma
- Kaynakta karşılığı olmayıp doldurulan içerik

Zayıf yan bulunmadıysa **"zayıf yan görülmedi"** diye açıkça yazılır. Bölümün boş bırakılması eksik teslimdir.

### 6. Rapor
`outputs/YYYY-MM-DD_video-time-agent_<video>.md`:
1. Çıktı yolu, kare sayısı, süre, hedef sapması
2. Sahne sahne kaynak → çıktı → uygulanan işlem tablosu
3. Ölçülen sınır vs hedef sapma tablosu
4. Kullanılan / atılan kaynak kare sayısı
5. Zayıf yan
6. Devredilen kısım varsa hangi agenta

## Outputs
- Teslim raporu (`outputs/`)
- Journal entry
- Hedef tutmadıysa: sapma sayısı + escalation

## Quality Bar
- Dört ölçüm de (süre/kare, sınırlar, contact sheet, ses) yapılmış
- Süre sapması ≤1 kare, en büyük sınır sapması ≤2 kare — değilse escalate
- Sapmalar yuvarlanmamış, sayıyla yazılı
- Zayıf yan bölümü dolu

## Tools
- `ffprobe -count_frames`
- `ffmpeg` scenedetect
- `scripts/contact_sheet.py`

## Integration
Akışın son adımı. Hedef tutmadıysa `TIME_BUDGET`'a geri dönülür; **iki denemede de tutmuyorsa** dur, sayıyı göster, insana devret (`HEARTBEAT.md` escalation).
