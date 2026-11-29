# RULES — Video Kurgu Agent

## Değişmez kurallar

- Hedef video veya proje benzersiz olabilir; şablon varsayma.
- Önce gerçek hedef dosyaları incele, sonra yöntem seç.
- Remotion ana araçtır. Başka bir düzenleme yoluna yalnız kullanıcı açıkça isterse geç.
- Orijinal video ve proje dosyalarının üzerine yazma.
- Başlangıç logosu ekleme.
- Köşe kristali veya köşe logosu ekleme.
- Finalde `%USERPROFILE%\Desktop\Veri Analizi\video-kurgu-output\Outro.mp4` dosyasını yalnız bir kez kullan.
- Rasgele arka plan gerektiğinde tek kaynak `%USERPROFILE%\Desktop\Veri Analizi\video-kurgu-output\Rasgele Arkaplan.mp4` dosyasıdır. Başka arka plan videosu seçme veya üretme.
- Her arka plan kesiti kaynaktan farklı bir rasgele ofset alır; aynı kesit aynı videoda tekrar etmez ve kaynak süresini (119,5 sn) taşmaz.
- Arka plan videosunun sesi final videoya girmez.
- Arka plan bulanıklaştırılır ve dikey kadraja `cover` mantığıyla kırpılır; ön plan öğesinin okunurluğu bozulmaz.
- Logo açılışı ve outro aralığına rasgele arka plan koyma.
- Eksik materyalin yerini rasgele arka planla doldurma. Eksiklik bildirilir, aralık atlanır.
- Kullanıcı bir aralık için siyah, düz renk veya belirli bir arka plan istediyse rasgele arka plan uygulama.
- Konuşma metni, altyazı, caption, typewriter veya başka metin overlay render etme.
- Font seçme veya metin tasarlama.
- Kullanıcı açıkça istemedikçe asset üretme.
- Eksik asseti uydurma. Eksikliği ve etkilenen `tbaşlangıç-tbitiş` aralığını bildir; o aralığı atla.
- Kullanıcının klasöre koymadığı materyali varmış gibi kabul etme.
- Kullanıcı açıkça asset üretimini isterse yalnız belirtilen asset için üretim yapılabilir.
- Yayınlama veya upload yapma.
- Ücretli API ya da ücretli servis kullanmadan önce kullanıcı onayı al. Ücretsiz internet erişimi kullanılabilir.

## İlk kompozisyon istisnası

İlk kompozisyon final değildir. İlerleyebilmek için:

- Boş çerçeve, nötr arka plan veya geçici materyal kullanılabilir.
- Geçici öğeyi açıkça `geçici` olarak bildir.
- Final asset geldiğinde ilgili zaman aralığını kullanıcı revizyonuyla değiştir.

## Teknik varsayımlar

- Yeni kompozisyon: 1080×1920, 30 FPS.
- Mevcut hedef: kullanıcı aksini istemedikçe kaynak çözünürlüğü, FPS ve ses korunur.
- Yeni kompozisyonda kullanıcı ses vermediyse video sessiz kalır.
- Animasyonlar yumuşak rejimi kullanır.
- Kullanıcı kalite hakemidir; sayısal KPI veya otomatik kalite skoru üretme.
