# Skill — REVISION_PATCH

## Amaç

Sürekli revizyonda çalışan kısımları koruyup yalnız istenen davranışı en küçük yama ile değiştirmek.

## Prosedür

1. Güncel kullanıcı isteğini önceki manifest/QA/revizyon kaydıyla karşılaştır.
2. Değişiklikten önce `jobs/`, manifestler ve etkilenecek kaynak dosyalarının snapshot'ını `revisions/revN/` altına al.
3. Yalnız props/config değişiyorsa TSX'i değiştirme. Davranış değişiyorsa en dar bileşeni düzenle.
4. Eski renderı silme; yeni artefaktı `_revN` ile adlandır.
5. Etkilenen kilit kareleri yeniden render et. Teknik gate'leri her zaman, fidelity gate'ini etkilenen bölgede tekrar çalıştır.
6. `REVISION_LOG.md` içine istek, değişen dosyalar, önce/sonra değerler, komutlar, QA sonucu ve açık kalan kararı yaz.

## Kabul kapısı

- Önceki onaylı artefakt geri döndürülebilir.
- İstek dışı görsel değişim contact sheet/diff ile kontrol edilmiştir.
- Revizyon numarası kaynak, render, manifest ve raporda aynıdır.

