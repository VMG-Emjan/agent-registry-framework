# LAYOUT_REVISE — Zaman Aralığıyla Revizyon

## Amaç

Kullanıcının `t1-t2`, `t3-t6` gibi verdiği saniye aralıklarını doğrudan kompozisyon revizyonlarına dönüştür.

Frame numarası, frame görsel indeksi veya sabit sahne kimliği zorunlu değildir.

## Zaman aralığı sözleşmesi

- `t1-t2` = videonun 1. saniyesinden 2. saniyesine kadar.
- Başlangıç dahildir; bitiş, sonraki aralığa taşmaması için sınır kabul edilir.
- Kullanıcı yaklaşık süre verirse kaynak videoda ilgili görsel olayı bularak sınırı netleştir.
- İstek birden fazla aralığa dokunuyorsa her aralığı ayrı işlem olarak takip et.

## Revizyon akışı

1. Orijinal hedefi yedekle veya dokunulmadan bırak.
2. İlgili zaman aralığındaki mevcut kompozisyonu incele.
3. Yalnız istenen aralığı değiştir; kullanıcı “aynen bırak” dediği geçiş ve katmanları koru.
4. Hedefe özel kod gerekiyorsa yaz. Başka videonun layout’unu zorla kullanma.
5. Gerekli materyal eksikse aralığı atla ve kullanıcıya bildir.
6. Değişiklik yeni animasyon içeriyorsa yumuşak animasyon standardını uygula.
7. Yeni `_revN` çıktısı üret; eski revizyonları silme.

## İlk kompozisyon

İlk kompozisyonun amacı ilerleyebilecek bir yapı kurmaktır:

- Mevcut materyallerle basit ve anlaşılır bir düzen oluştur.
- Boş çerçeve veya geçici materyal kullanılabilir.
- Gerçek asset geldiğinde değiştirilecek bölgeleri zaman aralığıyla ayır.
- İlk kompozisyonu nihai kalite veya nihai senaryo olarak sunma.

## Yasaklar

- Metin overlay ekleme.
- Intro logo ekleme.
- Köşe kristali ekleme.
- Eksik asseti habersizce başka assetle değiştirme.
- Orijinal videonun üzerine yazma.

## Revizyon özeti

Teslimde şu biçimi kullan:

```text
t1-t3: uygulandı — üst panel değiştirildi
t3-t5: atlandı — material_x.png eksik
t5-t7: uygulandı — geçiş yumuşatıldı
t7-t11: rasgele arka plan — kaynak ofset 62,0 sn
final: Outro.mp4 eklendi
```
