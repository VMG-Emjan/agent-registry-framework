# COMPOSE_RENDER — Remotion Kompozisyonu ve Render

## Amaç

Hedef videoyu Remotion içinde kompozisyon kaynağı olarak kullan; kullanıcı isteğine göre benzersiz bir kompozisyon veya revizyon üret.

## Temel yaklaşım

- Her hedefin farklı olabileceğini kabul et.
- Sabit layout kütüphanesi, sabit `scenes.json` veya hazır şablon zorunluluğu koyma.
- Önce hedef videonun süresini, çözünürlüğünü, FPS’ini, sesini ve klasördeki materyalleri incele.
- Gerekiyorsa hedefe özel TSX kompozisyonu oluştur veya mevcut kompozisyonu düzenle.
- Remotion dışı proje düzenlemesine yalnız kullanıcı açıkça isterse geç.

## Teknik varsayımlar

### Yeni kompozisyon

- Çözünürlük: 1080×1920
- FPS: 30
- Ses: kullanıcı ses vermediyse sessiz

### Mevcut video revizyonu

- Kullanıcı aksini istemedikçe kaynak çözünürlüğünü koru.
- Kullanıcı aksini istemedikçe kaynak FPS’ini koru; 30 FPS uygundur.
- Kullanıcı aksini istemedikçe mevcut sesi koru.

## Kompozisyon adımları

1. Hedef videoyu `OffthreadVideo` veya uygun Remotion bileşeniyle kompozisyona al.
2. Revizyonları kullanıcının verdiği saniye aralıklarına göre `Sequence` katmanlarıyla uygula.
3. Kullanıcının korumak istediği geçiş, hareket ve kadrajı değiştirme.
4. Yeni hareketlerde `ANIMATION_QUALITY.md` yumuşaklık rejimini uygula.
5. Arkası boş kalacak aralıklara `RANDOM_BACKGROUND.md` kuralıyla rasgele arka plan koy: kaynak `Rasgele Arkaplan.mp4`, aralık başına farklı rasgele ofset, `muted`, dikey `cover` kırpma, bulanıklık. Arka plan katmanı en altta durur.
6. Metin, caption, altyazı veya typewriter ekleme.
7. Başlangıç logosu ekleme.
8. Köşe kristali veya köşe logosu ekleme.
9. Finalde şu videoyu yalnız bir kez outro olarak kullan:
   `%USERPROFILE%\Desktop\Veri Analizi\video-kurgu-output\Outro.mp4`
10. Outro dosyası erişilemiyorsa final renderı tamamlanmış gibi sunma; kullanıcıya bildir.
11. Orijinal hedefin üzerine yazmadan `_revN` çıktı oluştur.

## Maliyet ve internet

- İnternet bağlantısı kullanılabilir.
- Ücretsiz paket, font veya araç indirmek mümkündür.
- Ücretli API veya servis kullanmadan önce kullanıcı onayı al.

## Teslim

- Çıktı video yolu
- Korunan kaynak özellikleri
- Uygulanan zaman aralıkları
- Rasgele arka plan alan aralıklar ve kullanılan kaynak ofsetleri
- Atlanan zaman aralıkları
- Eksik materyaller
