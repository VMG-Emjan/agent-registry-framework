# Skill: Clip Intake

**Serves:** Havuz beslemesi — kullanıcının inceleyeceği ham klipleri indirmek.

**Golden rule:** Bu skill İNDİRİR, İÇERİĞE BAKARAK ELEMEZ. Neyin iyi olduğuna kullanıcı karar verir.

**İNDİRME kapısı (yalnız `/vault-discover`):** Sesi olmayan veya neredeyse sessiz kaynak (`mean ≤ -50 dB`) diske yazılmaz. Bu kapı **yalnız indirmeye** aittir; `_vault/videos/` havuzuna dokunmaz. **Havuzda ikincil eleme YOKTUR** (kural 6e, 2026-09-08): kullanıcı bir klibi havuza koyduysa, sesi ne olursa olsun build'e girer.

## When to run
- Kullanıcı yeni klip istedi
- `inbox/` havuzu inceliyor ve kullanıcı havuz beslemesi onayladı
- Kullanıcı elinde YouTube linkleri var

## Steps

### 1. Runner sağlık kontrolü
```bash
docker exec n8n wget -q -T 10 -O- http://ffmpeg-runner:3939/health
```
Ayakta değilse: `docker start ffmpeg-runner` (kullanıcı onayı ile).

### 2. İndir
İki giriş yolu aynı endpoint'te birleşir — ikisi de aynı çağrıda verilebilir.

```bash
MSYS_NO_PATHCONV=1 docker exec ffmpeg-runner sh -c 'cat > /tmp/d.json <<EOF
{"target_count": 10, "per_query": 3, "allow_standard": false,
 "urls": ["https://www.youtube.com/watch?v=XXXX", "https://youtu.be/YYYY"]}
EOF
wget -q -T 600 -O- --post-file=/tmp/d.json --header="Content-Type: application/json" http://localhost:3939/vault-discover'
```

| Alan | Anlamı |
|---|---|
| `urls[]` | Kullanıcının verdiği linkler. Arama kotasından bağımsız, hepsi indirilir. |
| `target_count` | Otomatik aramadan istenen yeni klip sayısı (max 60) |
| `per_query` | Sorgu başına max klip (havuz çeşitliliği için düşük tut) |
| `allow_standard` | `true` = CC-BY olmayan sonuçlar da taransın. Lisans kararı kullanıcıya ait. |
| `species` | Hangi arama listesi: `"owl"` (varsayılan), `"cat"`, `"mixed"` (ikisini dönüşümlü tarar). Kural 10 |
| `queries` | Elle arama terimleri listesi — verilirse `species`'i ezer |

Yanıttaki ses alanları:

| Alan | Anlamı |
|---|---|
| `rejected_silent` | Sessiz olduğu için silinen klip sayısı (indirildi, ölçüldü, atıldı) |
| `own_sound_gate` | Uygulanan eşiğin metni |
| `added_clips[].audio_mean_db` | Ölçülen `mean_volume` |
| `added_clips[].audio_note` | `own ambient sound` veya `loud — ... /build will mute it` |

`audio_note` "loud" diyen klipler indirilir ama **build onları reddeder** (bindirilmiş müzik/anlatım). Kullanıcıya havuza kopyalarken bunu söyle.

Süre: ≤120sn video tam iner; daha uzunsa %25 noktasından 30sn'lik pencere (kullanıcı kendi keseceği için gerçek malzeme lazım).

`/vault-discover` 9 dakikada kendini keser (HTTP timeout koruması) — daha derin havuz için tekrar çağır.

### 3. Kullanıcıya devret
Çıktıdaki `added_clips` listesini özetle (başlık, kanal, lisans, süre, dikey mi) ve şunu söyle:

> `Desktop\Veri Analizi\n8n\animal-rescue\_vault\inbox\` klasörünü aç,
> beğenmediklerini SİL, tutacaklarını **`_vault\videos\` köküne taşı** — havuz orasıdır.

inbox onaylı havuz DEĞİLDİR (kural 8): inbox'ta bırakılan klip build'e giremez. Taşıma kullanıcının eylemidir, agent taşımaz.
Taşınan dosyaları `_vault/USED_CLIPS.md` Kalanlar listesine eklemek AGENT'ın işidir (kural 6f) — havuza giren HER dosya Kalanlar'a yazılır, ses seviyesine göre ayrılmaz.

**Burada dur.** Kullanıcı incelemesini yapmadan bir sonraki adıma geçme.

### 4. Durum raporla
```bash
docker exec n8n wget -q -T 20 -O- --post-data='{}' --header='Content-Type: application/json' http://ffmpeg-runner:3939/vault-list
```
`inbox` sayısını, yeni gelenleri ve lisans dağılımını bildir.

## Notes / Tuzaklar
- **`download-failed` yığını = eski yt-dlp, arama sorunu DEĞİL.** 2026-09-03: 32 adayın 22'si `HTTP Error 403: Forbidden` ile indirme ortasında düştü. Sebep 3 ay eski binary (2026.06.09); YouTube tarafı kırmıştı. Güncelleyince aynı id sorunsuz indi.
- **Runner Alpine (musl) — doğru asset `yt-dlp_musllinux`.** glibc `yt-dlp_linux` build'i `Failed to load Python shared library ... Error relocating libpython3.14.so.1.0: dladdr1: symbol not found` ile ölür. Güncelleme:
```bash
docker exec ffmpeg-runner sh -c 'wget -q -O /tmp/y https://github.com/yt-dlp/yt-dlp/releases/latest/download/yt-dlp_musllinux && chmod +x /tmp/y && cp /tmp/y /app/yt-dlp && /app/yt-dlp --version'
```
`/app` bind-mount olduğu için host'taki `n8n/ffmpeg-runner/yt-dlp` de değişir; eskisini `yt-dlp.backup-<sürüm>` olarak sakla.
- Başarısız id'ler vault'a yazılmadığı için **sonraki sweep onları tekrar dener** — kota boşa gitmez.
- Arama filtresizdir: kedi turunda yaban hayvanı (`Jaguar belly rubs ... wildlife sanctuary`) sızdı. Tür ayıklaması kullanıcıda.
- Dosya adları YouTube video id'sidir (`hGZHwGE44Cs.mp4`). Kullanıcı bunları video klasörüne kopyalarken caption'a çevirir — kaynak bilgisi kaybolmaz, id mp4 `comment` metadata etiketine yazılır ve `/build` attribution için oradan okur.
- Zaten `vault.json`'da veya `inbox/`'ta olan id tekrar indirilmez.
- Ses kapısı yüzünden `added` sayısı `target_count`'ın altında kalabilir — sessiz klipler kotayı doldurmaz. Daha derin havuz için tekrar çağır.
- yt-dlp format seçimi artık sessiz akışı reddeder (`-f 'bv*[height<=1920]+ba/b[acodec!=none]'`) — hiç sesli format sunmayan video `download-failed` olur, bu beklenen davranış.
- CC-BY baykuş havuzu sonludur (geçmiş ölçüm: plato ~25-45 klip) — kedi hattı (kural 10) bu yüzden açıldı, CC kedi havuzu belirgin daha derin. Japonca terimler iki hatta da en verimli (`フクロウ ペット`, `コキンメフクロウ`, `猫 かわいい`, `子猫 かわいい`).
- `allow_standard: true` daha çok sonuç getirir ama lisans standart olur — yayın kararı kullanıcının.
