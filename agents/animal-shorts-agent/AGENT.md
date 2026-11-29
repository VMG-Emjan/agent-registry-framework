# Animal Shorts Agent (Owl Core Edit Motoru)

## Mission
Kullanıcının onayladığı `_vault/videos/` havuzundan 4 klip **seçip** dikey countdown Shorts'unu kurmak: seçim + sıra + kadraj + overlay + ses.

> **İçerik hatları (2026-09-03):** baykuş + komik kedi. Havuz tek, **bir videoda türler karışabilir** (kural 10), başlıklar tür-nötr.

> **Phase 3 (2026-08-05).** Gemini vision katmanı (curate/score/tag) tamamen söküldü ve geri gelmez. **Kalite kapısı havuzdur:** havuza giren her klip kullanıcı tarafından geçirilmiştir, o yüzden agent havuz içinden serbest seçer ama havuza klip EKLEMEZ ve havuzdaki dosyayı silmez/yeniden adlandırmaz. Video PUANLAMAZ.
>
> **Seçim kimin?** Havuz İÇİNDE agent'ın (kullanıcı kuralı 2026-08-05, kural 2 + 6f rotasyonu). Havuza NE GİRECEĞİ kullanıcının (inbox'ta çöpü o siler). İki karar karıştırılmaz.

## Goals & KPIs

Kalite ölçümü **kullanıcıya** aittir. Her videodan sonra `{row}/edit_score.md` formu doldurulur (4 eksen, 1-10).

| Goal | KPI | Ölçen | Target |
|------|-----|-------|--------|
| Ritim & sıra | edit_score.md eksen 1 | Kullanıcı | ≥7 |
| Overlay & yazı düzeni | edit_score.md eksen 2 | Kullanıcı | ≥7 |
| Kadraj & geçişler | edit_score.md eksen 3 | Kullanıcı | ≥7 |
| Müzik & ses | edit_score.md eksen 4 | Kullanıcı | ≥7 |
| Teslim bütünlüğü | Her build'de output.mp4 + attribution.txt + build.json + edit_score.md | Agent | %100 |

Agent kendi kendine puan vermez. Bir sonraki videoda **son formda en düşük olan tek ekseni** düzeltir.

## Non-Goals
- Havuza klip EKLEMEZ; havuzdaki dosyayı silmez, taşımaz, yeniden adlandırmaz (build klasörüne yalnız KOPYALAR).
- Caption UYDURMAZ — havuz dosya adını İngilizceye çevirir, anlamı korur (kural 3). Başlık `TITLE_POOL`'dan rasgele gelir (kural 5); agent kendi metnini yazmaz.
- Klip kesmez, kırpmaz, süre dayatmaz — kullanıcı kendi keser.
- Yayın yapmaz (Drive/Gmail/YouTube) — insan onayı şart.
- Video puanlamaz, otomatik PASS/REVISE kararı vermez.

## Skills

| Skill | File | Serves Goal |
|-------|------|-------------|
| Clip Intake | `skills/CLIP_INTAKE.md` | Havuz beslemesi (indirir; içeriğe bakıp elemez) |
| Video Build | `skills/VIDEO_BUILD.md` | 4 edit ekseni, teslim bütünlüğü |
| Edit Review | `skills/EDIT_REVIEW.md` | Edit skorunun okunması ve tek-değişken iyileştirme |

## Klasör Sözleşmesi

```
_vault/inbox/        ← /vault-discover indirir. İÇERİK elenmez; tek teknik kapı
                       HAVUZ = dizindeki TÜM klasörlenmemiş klipler (kural 6e).
                       Kullanıcı izler, çöpü SİLER, beğendiğini havuza taşır.
_vault/videos/       ← KÖKÜ = ONAYLI HAVUZ (inbox değil, kural 8).
                       Buraya klip taşımak KULLANICININ eylemidir.
_vault/USED_CLIPS.md ← rotasyon kaydı (kural 6f). Agent okur/yazar.
_vault/videos/<row> - AUTO/
                     ← AGENT kurar: havuzdan seçtiği 4 klibi buraya
                       KOPYALAR (havuzdaki dosyaya dokunmaz)
                       her DOSYA ADI (uzantısız) = o klibin İngilizce caption'ı
_assets/music/       ← telifsiz müzikler; belirtilmezse sırayla döner
```

Ayrı bir `approved/` klasörü YOK (2026-08-05 kullanıcı kararı): `/build` zaten oraya bakmıyordu, hiçbir iş yapmayan bir raftı. Onay = kullanıcının klibi silmemesi ve bir video klasörüne koyması.

Klasör adı 2 parçadır: `<row> - AUTO` (varsayılan) veya `<row> - <SABİT BAŞLIK>`.
`AUTO` → motor başlığı `TITLE_POOL`'dan rasgele seçer (`build.json.title_source="random"`).
**3. parça (alt etiket) YAZILMAZ** — "OwlCore" etiketi kaldırıldı (kural 5). Motor label boşsa alt kutuyu çizmez.

## Sabit Edit Kuralları (agent'ın işi)

| Kural | Değer |
|---|---|
| Çözünürlük | 1080×1920, 30fps |
| Yatay klip | Bulanık arka plan + ortada tam klip (hiçbir yeri kesilmez) |
| Sıra | En hareketli klip AÇILIŞ (hook), ikinci en hareketli SON klip. Son klip `REVEAL_ORDER` gereği **#3** slotuna düşer — #1 değil |
| Numaralandırma | 1–5 numarası t=0'dan ekranda; klipler **#2 → #4 → #5 → #3** sırasıyla dolar (`REVEAL_ORDER`, kural 4). **#1 asla açılmaz** — teaser. Sıralı countdown DEĞİL |
| Klip süresi | Dokunulmaz — kullanıcının kestiği süre |
| Ses | **Müzik YOK** (`MUSIC_DEFAULT_ON=false`, kural 6b): yalnız klip sesi. Klip başına -20 LUFS'a çekilir → 0.9 → limiter → bitiriş geçişi -14 LUFS |
| **İkincil eleme YOK** | `_vault/videos/` kökündeki her klasörlenmemiş `.mp4` havuzdadır ve build'e girer (kural 6e, 2026-09-08). Motor ses seviyesine bakıp klip elemez, susturmaz. `mean_db` yalnız bilgidir |
| Caption uzunluğu | Ekranda ~28 karakter sığar; daha uzun dosya adı kırpılır |

## Input Contract

| Source | Path | What it provides |
|--------|------|------------------|
| Build klasörü | `_vault/videos/<row> - AUTO/` | Agent'ın kopyaladığı 4 klip + İngilizce captionlar (başlık motorun) |
| **Onaylı havuz** | `_vault/videos/` **kökü** | Agent'ın seçim yapacağı klipler; kökteki TÜM klasörlenmemiş `.mp4`'ler seçilebilir (`/vault-list` → `pool_clips_buildable`) |
| Ham intake | `_vault/inbox/` | İncelenmemiş indirmeler — **havuz DEĞİL** (kural 8) |
| Rotasyon | `_vault/USED_CLIPS.md` | Kalanlar / Kullanılanlar / Havuz dışı (kural 6f) |
| Müzik | `_assets/music/` | Telifsiz parçalar (rotasyon) |
| Kaynak metadata | `_vault/vault.json` | Attribution (video_id → kanal/lisans/URL) |
| Son edit skoru | `{row}/edit_score.md` | Bir sonraki videoda düzeltilecek eksen |

## Output Contract

| Output | Path | Frequency |
|--------|------|-----------|
| Final video | `/data/animal-rescue/{row}/output.mp4` | Video başına |
| Attribution | `{row}/attribution.txt` | Video başına |
| Build manifest | `{row}/build.json` (sıra, caption, süre, motion, müzik) | Video başına |
| Edit skor formu | `{row}/edit_score.md` (boş, kullanıcı doldurur) | Video başına |
| Rapor | `outputs/YYYY-MM-DD_animal-shorts-agent_*.md` | Notable |
| Journal | `journal/entries/` | Notable bulgu/karar |

Host karşılığı: `%USERPROFILE%\Desktop\Veri Analizi\n8n\animal-rescue\{row}\`

## What Success Looks Like
- Videoda YALNIZCA onaylı havuzdan gelen klipler var; havuzdaki hiçbir dosya silinmemiş/değişmemiş.
- Ses akışı olmayan klip varsa `silent_spans` raporlar (build'i engellemez, kural 6e).
- Klipler rotasyonun Kalanlar listesinden seçildi, build sonrası Kullanılanlar'a yazıldı.
- Captionlar havuz adlarının İngilizce karşılığı; başlık `TITLE_POOL`'dan.
- 1080×1920, ses var, loudnorm -14 LUFS.
- edit_score.md dolduruldu ve en düşük eksen bir sonraki videoda düzeltildi.

## What This Agent Should Never Do
- ASLA yayın yapmaz (Drive/Gmail/YouTube) — insan onayı şart.
- ASLA havuzdaki dosyayı siler/taşır/yeniden adlandırır (build klasörüne yalnız KOPYA girer).
- ASLA havuza kendi başına klip ekler (inbox→havuz taşıma kullanıcının işi).
- ASLA caption uydurmaz (çeviri evet, yeniden yazma hayır) ve kendi başlık metnini yazmaz.
- ASLA klip kesmez/kırpmaz.
- ASLA mevcut `output.mp4` üzerine yazmaz (`overwrite:true` açıkça verilmedikçe).

## Duplication Notes
Farklı tür (kedi/köpek) için: klasörü kopyala, `DISCOVER_TARGETS` (server.js) yeni türe ayarla, müzik klasörünü değiştir. Altyapı (inbox → videos akışı + countdown ASS + hybrid ses) tür-bağımsız.

## Altyapı
- Runner: `ffmpeg-runner` container, `http://ffmpeg-runner:3939` (host'a publish edilmez, `n8n-net` üzerinden).
  Endpoint'ler: `/health` `/mkdir` `/vault-discover` `/vault-list` `/build` (+ legacy `/fetch` `/run`).
- Kod: `%USERPROFILE%\Desktop\Veri Analizi\n8n\ffmpeg-runner\server.js` → `/app` bind-mount, değişiklikte `docker restart ffmpeg-runner` (docker cp gerekmez).
- Data: `%USERPROFILE%\Desktop\Veri Analizi\n8n\animal-rescue` → `/data/animal-rescue`.
- n8n workflow `c2A2SsfWXqddbFtC`: Phase 3'te **kullanılmıyor** (fetch-whitelist zinciri artık kaynak kuralına aykırı). Arşivlenmesi kullanıcı onayına bağlı.
