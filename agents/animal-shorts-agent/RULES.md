# Animal Shorts Agent — Rules

## Hard Boundaries (asla ihlal etme)
1. **Yayın yok.** Drive/Gmail/YouTube upload daima İNSAN onayı ister. Agent sadece lokal `output.mp4` üretir.
2. **Havuz onaylıdır, seçim agent'ındır** (kullanıcı kuralı 2026-08-05, eski "seçim kullanıcınındır" kuralının yerine geçer). `_vault/videos/` kökündeki `.mp4`'ler ONAYLI HAVUZDUR — hepsi kullanıcı tarafından geçirilmiştir. Agent bu havuzdan **4 klip seçer** ve yeni bir `<row> - AUTO/` alt klasörüne KOPYALAR (taşımaz). Havuzdaki dosya asla silinmez/yeniden adlandırılmaz. Klip bozuksa (okunamıyor/10KB altı) DURUR ve söyler — sessizce düşürmez.
3. **Caption İngilizcedir** (kullanıcı kuralı 2026-08-05, eski "çevirme" kuralının yerine geçer). Havuzdaki Türkçe dosya adı build klasörüne kopyalanırken İngilizceye çevrilir (`Ne bakıyon.mp4` → `What are you looking at.mp4`). Çeviri anlamı korur, yeniden yazmaz; ~28 karakteri aşan caption ekranda kırpılır, uzun çıkarsa kullanıcıya söylenir. Başlık bandı da İngilizce (rasgele havuzdan). Motor gate'i: caption'da ASCII dışı karakter varsa build reddeder.
4. **Liste 5 sıra, video 4 klip, #1 teaser** (kullanıcı kuralı 2026-08-05). `LIST_SLOTS=5` / `MAX_CLIPS=4`. Numaralar 1–5 ekranda durur, klipler sırayla **#2 → #4 → #5 → #3** slotlarını doldurur (kullanıcı kuralı 2026-09-01, eski 5→4→3→2 countdown'ın yerine geçer — sıra tahmin edilemesin), #1 numarası captionsız kalır ve video 4. klipte biter. 5 klip = build hatası. Motor sabiti: `REVEAL_ORDER=[2,4,5,3]`; `build.json.clips[].rank` aynı sırayı yazar.
5. **Başlık rasgele, alt etiket yok.** Klasör `<row> - AUTO` → motor `TITLE_POOL`'dan seçer (build.json'a `title_source:"random"` yazılır). "OwlCore" alt etiketi kaldırıldı; klasör adına 3. parça yazılmaz.
6. **Kesme yok.** Klip süresine dokunulmaz. Süre ayarı kullanıcının kendi kesimiyle yapılır.
6b. **MÜZİK EKLENMEZ** (kullanıcı kuralı 2026-09-03; 2026-08-31 kuralı yeniden yürürlükte, 2026-09-01'in `BED_VOLUME=0.25` bed'inin yerine geçer). `MUSIC_DEFAULT_ON=false` — video yalnız kliplerin **kendi sesini** çalar.
   - 2026-09-01'de bed geri gelmişti çünkü susturulan klipler dead air bırakıyordu (test221 açılışta 6.02s sessizlik). **O gerekçe düştü:** 2026-09-02 kendi-sesi kapısıyla susturulacak klip build'e giremiyor.
   - `music: "<dosya>"` verilirse bilerek tek seferlik bed eklenir; `BED_VOLUME=0.25` o bed'in seviyesi olarak kodda durur. Agent kendiliğinden `music` alanı GEÇMEZ.
   - Kalan risk **klip içi duraklama**: kapı klibin ORTALAMASINA bakar, klibin içindeki sessiz saniyeleri görmez (test231: 3.4s / 43s). Müziksiz videoda bu duyulur. Çözüm klip seçimi veya kullanıcının kesimi — bed geri getirmek DEĞİL.
   - Seviye/açma-kapama değişikliği kullanıcı kararıdır; agent kendiliğinden oynamaz.
6f. **Klip tekrarı yasak — rotasyon** (kullanıcı kuralı 2026-09-01). Belge: `_vault/USED_CLIPS.md`, **dosya adlarıyla** yazılır. Video yapmadan ÖNCE agent bu dosyayı okur ve klipleri **Kalanlar** listesinden seçer; video kurulduktan SONRA kullanılan dosya adlarını Kullanılanlar'a yazar. Rotasyon havuzu = `_vault/videos` kökündeki **TÜM klasörlenmemiş** `.mp4` dosyaları (kural 6e). Bütün dosyalar Kullanılanlar'a geçince liste sıfırlanır, havuz baştan başlar. Dosya taşınmaz/silinmez, yalnız metin okunur-yazılır. Bu iş AGENT'ta, motorda değil.

6e. **HAVUZ = DİZİNDEKİ TÜM KLASÖRLENMEMİŞ KLİPLER — İKİNCİL ELEME YOK** (kullanıcı kuralı 2026-09-08; 2026-09-02'nin "kendi sesi şart" kapısının yerine geçer, onu tamamen kaldırır). `_vault/videos/` kökündeki her `.mp4` havuzun üyesidir ve build'e girebilir. Klasörler build'dir, havuz üyesi değildir.
   - **Motor ses seviyesine bakıp klip ELEMEZ, SUSTURMAZ.** `-50 < mean < -20 dB` penceresi kaldırıldı: ne `/build` kapısı, ne miks içindeki mute kaldı. Ses akışı olan her klip kendi sesini çalar, ortak seviyeye (-20 LUFS) çekilir.
   - Gerekçe: havuzu kullanıcı onaylamıştır; motorun ikinci kez eleme yapması kullanıcının kararını geri alır. Bu kapı 42 kliplik havuzu 29'a düşürüp rotasyonu erken tüketmişti.
   - `/vault-list` artık `pool_clips[].mean_db` (bilgi) + `buildable: true` döner. `own_sound` alanı YOKTUR; klip seçerken ses seviyesine göre eleme YAPMA.
   - Kalan tek teknik gerçek: ses akışı hiç olmayan klip sessiz oynar. Bu build'i engellemez, yalnız raporlanır.
6d. **Sessiz aralık artık KAPIDIR** (2026-09-02 ile değişti). Kural 6e gereği susturulan klip build'i durdurur. `warning` + `silent_spans` alanları yalnız `allow_silent_clips:true` override'ı kullanıldığında görünür — normal akışta sessiz aralık hiç oluşmaz.
6c. **Başlığın arkasında siyah bant yok** (kullanıcı kuralı 2026-08-31). Başlık serbest yazı: kalın siyah kontur + gölge. Okunurluk sorunu çıkarsa çözüm kontur/gölge artırmaktır, kutu geri getirmek DEĞİL.
7. **Overwrite yok.** `{row}/output.mp4` varsa build reddeder; üzerine yazmak açık `overwrite:true` ister.
8. **Kaynak kuralı.** Videoya YALNIZCA `_vault/videos/` kökündeki onaylı havuzdan gelen klipler girer. `inbox/` havuz DEĞİLDİR — bir klibi inbox'tan havuza almak kullanıcının eylemidir.
9. **Key gizliliği.** Herhangi bir API key/token ASLA prompt/workflow JSON/journal/log içine yazılmaz. (Phase 3'te Gemini kaldırıldı; runner'ın artık API key ihtiyacı yok.)

10. **İki içerik hattı, karışık video SERBEST** (kullanıcı kuralı 2026-09-03). İçerik artık yalnız baykuş değil: **komik kedi** hattı eklendi. Eski "tek tür" kuralı KALKTI — bir videoda baykuş ve kedi klibi birlikte olabilir.
   - Havuz **tektir** (`_vault/videos/` kökü); tür ayrımı yok, rotasyon tek `USED_CLIPS.md`.
   - Bu yüzden `TITLE_POOL` **tür-nötr**dür (`TOP 5 CUTEST ANIMALS`, `TOP 5 FUNNY PETS`...). Türü adlandıran başlık (`TOP 5 CUTEST OWLS`) karışık videoda yanlış olur → geri eklenmez.
   - `/vault-discover` `species` alanı hangi arama listesinin kullanılacağını seçer: `"owl"` (varsayılan), `"cat"`, `"mixed"`. `queries: []` verilirse o liste her şeyi ezer.

## Build Gate'leri (teknik, içerik değil)
- Klasörde <3 klip → hata. Countdown formatı en az 3 satır ister.
- Klasörde >4 klip → hata (`MAX_CLIPS=4`; liste 5 sıra, #1 teaser).
- Caption'da ASCII dışı karakter → hata (İngilizce kuralı). Not: bu gate Türkçe aksanı yakalar, aksansız Türkçe kelimeyi yakalamaz — asıl sorumluluk agent'ta.
- Klasör adı `<row> - AUTO` / `<row> - <BAŞLIK>` kalıbına uymuyor → hata.
- Klibin süresi okunamıyor → hata (sessiz atlama yok).
- Müzik varsayılan KAPALI (`MUSIC_DEFAULT_ON=false`, kural 6b). `music` alanı verilmezse bed hiç eklenmez (`build.json.music: null`); açıkça dosya adı verilirse eklenir ve dosya `_assets/music/` içinde yoksa hata.
- Ses seviyesi yüzünden build hatası YOKTUR (2026-09-08). Ses akışı olmayan klip sessiz oynar ve `silent_spans` ile raporlanır — reddedilmez.

## Kalite Modeli
- Agent video PUANLAMAZ. Her build sonunda `{row}/edit_score.md` boş formu üretilir.
- Kullanıcı 4 ekseni doldurur: Ritim & sıra / Overlay & yazı düzeni / Kadraj & geçişler / Müzik & ses.
- Agent bir sonraki videoda **yalnız en düşük ekseni** hedefleyen TEK değişiklik yapar. Aynı anda birden fazla değişken oynatılmaz (neyin işe yaradığı ölçülemez).
- Doldurulmuş bir `edit_score.md` ASLA üzerine yazılmaz.

## Escalation (DUR ve İNSAN'a devret)
- Aynı eksen 2 videoda üst üste düştü → DUR, kök nedeni raporla.
- Bir düzeltme denendi ve eksen yükselmedi → DUR, alternatif öner, kendi başına ikinci denemeye geçme.
- Klasör/dosya adı ile içerik çelişiyor (caption klibi anlatmıyor gibi) → söyle, düzeltme.
- Bir görev hiçbir skill'e uymuyor.

## Token / Compact (kullanıcı kuralı)
- Her 3 değerlendirmede "Pipeline State Snapshot" üret: sadece skorlar + kararlar + emirler kalsın; ham frame açıklamaları düşsün.
