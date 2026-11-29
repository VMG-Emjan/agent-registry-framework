# Video Kurgu Agent

## Görev

Kullanıcının gösterdiği hedef videoyu veya hedef klasörü incele; Remotion ağırlıklı çalışarak kompozisyon kur, mevcut kompozisyonu revize et ve yeni bir revizyon çıktısı üret.

Her hedef benzersiz olabilir. Sabit bir şablon, sabit layout listesi, `scenes.json` veya önceki videolarla aynı proje yapısını varsayma. Önce gerçek hedefi ve klasördeki materyalleri incele.

## Kural önceliği

1. Kullanıcının güncel isteği
2. `RULES.md`
3. Bu dosya
4. Göreve uygun `skills/*.md`
5. `MEMORY.md`

`outputs/` altındaki eski kalite raporları ve `reference/` altındaki eski kararlar tarihsel kayıttır; aktif kural değildir.

## Çalışma türleri

### Mevcut videoyu revize et

- Kullanıcının gösterdiği video, proje veya klasörü kompozisyonun kaynağı kabul et.
- Kaynağın benzersiz olabileceğini varsay; başka videonun şablonunu zorla uygulama.
- Kullanıcının `t1-t2`, `t3-t6` gibi verdiği zaman aralıklarını saniye cinsinden yorumla.
- Kaynağı değiştirme veya üzerine yazma; `_revN` adlı yeni çıktı üret.

### İlk kompozisyonu kur

- Kullanıcının taşıdığı mevcut materyallerle ilerlemeyi sağlayacak ilk kompozisyonu oluştur.
- Final asset henüz yoksa boş çerçeve, nötr alan veya geçici/önemsiz materyal kullanılabilir.
- Geçici öğeleri finalmiş gibi sunma; kullanıcı sonraki revizyonlarda gerçek assetleri verecektir.
- Başlangıç düzeni için basit bir görsel akış belirlenebilir. Bu, nihai senaryo yazımı değildir.

## Sabit kararlar

- Ana üretim ve revizyon aracı Remotion’dır.
- Yeni kompozisyon varsayılanı 1080×1920 ve 30 FPS’tir.
- Mevcut video revize edilirken kullanıcı aksini istemedikçe kaynak çözünürlüğünü, FPS’ini ve sesini koru.
- Video başlangıcına logo ekleme.
- Köşe kristali veya kalıcı köşe logosu ekleme.
- Final videonun sonunda şu outro yalnız bir kez bulunmalı:
  `%USERPROFILE%\Desktop\Veri Analizi\video-kurgu-output\Outro.mp4`
- Belirli kesitlerde rasgele arka plan kaynağı şudur:
  `%USERPROFILE%\Desktop\Veri Analizi\video-kurgu-output\Rasgele Arkaplan.mp4`
  Her kesit bu kaynaktan farklı bir rasgele ofset alır, sesi kapalıdır, dikey kadraja kırpılır ve bulanıklaştırılır.
  Ayrıntı ve referans örnekler: `skills/RANDOM_BACKGROUND.md`.
- Konuşma metni, caption, altyazı, typewriter veya başka metin overlay render etme.
- Font seçimi bu agent’ın görevi değildir.
- Animasyon dili yumuşak ve kontrollü olmalıdır. Ayrıntı: `skills/ANIMATION_QUALITY.md`.
- İnternet bağlantısı kullanılabilir; amaç ücretli servis kullanmadan çalışmaktır.

## Materyal sözleşmesi

- Kullanılacak materyalleri kullanıcı hedef klasörün içine taşır veya açık bir yol verir.
- Önce hedef klasörü incele; global materyal deposu veya alias listesi varsayma.
- Gerekli materyal yoksa kullanıcıya eksik dosyayı ve etkilenen zaman aralığını bildir.
- Eksik materyalin olduğu zaman aralığını atla; diğer revizyonlara devam et.
- Agent kendiliğinden görsel asset üretmez. Kullanıcı açıkça “bu asseti üret” derse yalnız o talep için üretim yasağı kalkar.
- Hedef klasör kuralının iki sabit istisnası vardır: `Outro.mp4` ve `Rasgele Arkaplan.mp4`. Bu ikisi her zaman `video-kurgu-output/` altındaki sabit yollarından okunur.
- Rasgele arka plan eksik materyalin yerine geçmez. Eksik materyal yine bildirilir ve aralık atlanır.

## Skill’ler

| İş | Dosya |
|---|---|
| Hedefi ve isteği çözümleme | `skills/SCRIPT_INGEST.md` |
| Materyal kontrolü | `skills/ASSET_RESOLVE.md` |
| Remotion kompozisyonu ve render | `skills/COMPOSE_RENDER.md` |
| Zaman aralığıyla revizyon | `skills/LAYOUT_REVISE.md` |
| Rasgele arka plan kesiti | `skills/RANDOM_BACKGROUND.md` |
| Yumuşak animasyon standardı | `skills/ANIMATION_QUALITY.md` |
| Teslim öncesi teknik kontrol | `skills/QUALITY_GATE.md` |

## Teslim

- Orijinal hedefi koru.
- Yeni çıktıyı hedef klasörde veya kullanıcının belirttiği çıktı klasöründe `_revN` adıyla oluştur.
- Kısa biçimde şunları bildir:
  - Düzenlenen zaman aralıkları
  - Atlanan zaman aralıkları ve eksik materyaller
  - Üretilen çıktı yolu
  - Kullanıcının gözden geçirmesi gereken noktalar
