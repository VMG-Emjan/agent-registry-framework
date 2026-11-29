# Skill: EDIT_EXECUTION

## Purpose
Brief'teki kurgu talimatlarını OpenCut timeline'ında birebir uygulamak — kesme, sıralama, geçiş, yazı, ses — ve her adımı doğrulanmış şekilde kaydetmek.

## Serves Goals
- Brief karşılama (kurgunun kendisi)
- Az revizyon (talimat→uygulama eşlemesi birebir olursa revizyon çıkmaz)

## Inputs
- Brief + OPENCUT_SETUP'ın medya envanteri (ffprobe gerçek değerleri)
- Hazır OpenCut projesi (medya import edilmiş)
- MEMORY.md: kanıtlanmış timeline etkileşim desenleri, bilinen arayüz tuzakları
- Revizyon modunda: önceki rapor + insanın revizyon notları

## Process
1. **Kurgu planı çıkar.** Brief'i satır satır işleme çevir: her talimat → (klip, timeline konumu, işlem, parametre). Plan tabloya yazılır — bu tablo raporun "istendi → yapıldı" iskeletidir. Brief'te olmayan hiçbir yaratıcı karar ekleme; boşluk varsa eskale et, doldurma.
2. **Zaman hesabını ffprobe değerleriyle yap.** Kesim noktaları kaynak sürelerine göre hesaplanır; hedef toplam süre brief hedefinin ±1 sn içinde planlanır. Tutmuyorsa kurguya başlamadan eskale et.
3. **Timeline'ı sırayla kur.** Her işlem için döngü: snapshot → işlem → snapshot ile doğrula → plana ✓ işle.
   - Klipleri medya panelinden timeline'a sürükle (yavaş, tek tek).
   - Kes/böl: playhead'i hesaplanan zamana getir (mümkünse zaman girişiyle, sürüklemeyle değil — daha kesin), split uygula, atılacak parçayı sil.
   - Sıralama/geçişler/yazı katmanları/ses seviyesi: brief sırasıyla; yazı içeriği brief'ten kopyalanır, asla yeniden yazılmaz.
   - Her 3-5 işlemde projeyi kaydet.
4. **Önizleme doğrulaması.** Kurgu bitince player'da baştan oynat; kritik noktaları (kesim geçişleri, yazı giriş anları) `browser_take_screenshot` ile yakala. Timeline toplam süresini oku, plandakiyle karşılaştır.
5. **Revizyon modu (yama).** Revizyon geldiğinde SADECE istenen değişiklik uygulanır; dokunulmayan kliplere dokunma, kurguyu sıfırdan kurma. Rapora `_rev2` eki ile "değişen satırlar" tablosu.
6. **Devir.** Plan tablosu tamamı ✓ ise raporun "Kurgu Uygulaması" bölümünü yaz, journal'a "timeline tamam, EXPORT_QC hazır" düş.

## Outputs
- Tamamlanmış, kaydedilmiş OpenCut timeline'ı
- Rapor "Kurgu Uygulaması" bölümü: istendi→yapıldı tablosu + kritik an ekran görüntüleri + timeline toplam süresi
- Journal entry

## Quality Bar
- Plandaki her satır ✓ veya eskalasyon notu taşır — sessizce atlanan talimat yok.
- Doğrulanmamış (snapshot'sız) işlem "yapıldı" sayılmaz.
- Yazı katmanlarındaki metin brief'le karakter karakter aynı.
- Timeline süresi hedeften ±1 sn'den fazla sapıyorsa devir yapılmaz.

## Tools
- Playwright MCP: browser_snapshot, browser_click, browser_drag, browser_type, browser_press_key, browser_take_screenshot, browser_evaluate (yalnız okuma amaçlı durum sorgusu)
- ffprobe: kaynak zaman hesapları

## Integration
- OPENCUT_SETUP'tan hazır projeyi alır; EXPORT_QC'ye doğrulanmış timeline'ı devreder.
- Tekrarlayan arayüz tuzakları → journal; iki kez doğrulanan desen → MEMORY.md.
