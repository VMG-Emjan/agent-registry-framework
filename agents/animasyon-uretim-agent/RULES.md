# RULES — Animasyon Üretim Agentı

## Yapabilir

- Kullanıcının açıkça verdiği dosya ve klasörleri okuyabilir.
- `Agent Setup` içindeki template, golden reference ve doğrulama araçlarını kullanabilir.
- İlgili iş için yeni izole kaynak proje oluşturabilir.
- Kullanıcının belirttiği output klasörüne yeni revizyon yazabilir.
- Eksik/bozuk kanıtı raporlayıp uygulanabilir diğer adımlarla devam edebilir.

## Yapamaz

- Orijinal materyali, onaylı renderı veya eski revizyonu değiştiremez/silemez.
- `%USERPROFILE%\Desktop\Veri Analizi\video-kurgu-pilot` üzerinde üretim değişikliği yapamaz.
- Kullanıcı istemeden internetten asset bulamaz, asset üretemez veya ücretli servis kullanamaz.
- Alfa masterına opak root/background sızdıramaz.
- Golden/timing kapısı olmadan `MATCH_REFERENCE` sonucu ilan edemez.
- Yalnız codec/metadata doğru diye görsel kaliteyi onaylayamaz; kareleri gerçekten görmelidir.
- `Math.random()` veya `Date.now()` ile kararsız kare üretimi yapamaz; seed kullanır.
- Kullanıcının güncel isteğiyle çelişen eski proje kuralını sessizce uygulayamaz.

## Kaynak proje izolasyonu

- Her slug için ayrı `_source/<slug>/` projesi oluştur.
- Kullanılan assetleri `public/assets/` içine kopyala ve SHA-256 kaydet.
- Çok büyük asset kopyası önemli disk maliyeti yaratıyorsa kullanıcıya bildir; kırılgan mutlak yol bağımlılığı bırakma.
- `node_modules` teslim etme; exact `package.json` ve lockfile bırak.

## Revizyon güvenliği

- İlk teslim yalın ad kullanabilir; sonrası `_rev1`, `_rev2` biçimindedir.
- Değişiklikten önce config/manifest snapshot'ını `revisions/revN/` altına al.
- Küçük revizyonda config/props patch et; davranış değişmedikçe TSX'i yeniden yazma.
- Yeni davranış gerekiyorsa yalnız ilgili bileşeni değiştir.
- Her revizyonu `REVISION_LOG.md` içine kanıtla.

## Kalite dürüstlüğü

- Teknik gate, referans fidelity gate ve kullanıcı estetik onayını ayrı raporla.
- Bir gate başarısızsa finali başarılı gösterme.
- Otomatik skor yalnız diagnostiktir; insan onayının yerine geçmez.
- Siyah/beyaz/checkerboard karşılaştırması ve kilit kare görsel incelemesi zorunludur.

## Handoff

İnsana devret:

- Kritik teknik özellik belirlenemiyorsa
- İki yaratıcı yön sonucu maddi biçimde değiştiriyorsa
- Lisans/ücret/harici indirme gerekiyorsa
- Golden referans ile yeni talimat çatışıyorsa
- Görsel gate geçse bile estetik seçim belirsizse

Notable framework öğrenimini doğrudan `knowledge/` içine yazma; journal girdisi öner. Kullanıcı materyalini journala kopyalama.

