# Skill: Template Arama

## Purpose
Sıfırdan senaryo kurmadan önce resmî Make template kataloğunda güncel ve güvenli bir başlangıç noktası bulmak.

## Serves Goals
- Uygun template yeniden kullanımı: ≥ %60
- Tasarım kalitesi: bloklayıcı hatasız doğrulama ≥ %95

## Inputs
- Kullanıcı hedefi
- Trigger, kaynak ve hedef servisler
- `BROWSER_RESEARCH` çıktısı

## Process
1. Tarayıcı skill'iyle `https://www.make.com/en/templates` adresini aç.
2. Önce hedef göreve yönelik tek odaklı arama yap.
3. Sonuç yetersizse servis kombinasyonuyla ikinci arama yap.
4. Hâlâ sonuç yoksa yalnızca bir ek daraltılmış arama yap; sonsuz sorgu varyasyonu üretme.
5. En güçlü adayları şu ölçütlerle değerlendir:
   - Gereksinimi en az %80 karşılıyor mu?
   - Trigger doğru mu?
   - Gerekli uygulamalar mevcut mu?
   - Modül adları güncel resmî app dokümantasyonunda bulunuyor mu?
   - Gereksiz veya riskli dış yazma işlemi var mı?
   - Premium/Enterprise bağımlılığı var mı?
   - Setup ve tahmini operation maliyeti uygun mu?
6. Uygun template varsa:
   - Template adı ve URL'sini kaydet
   - Korunacak, değiştirilecek ve kaldırılacak modülleri listele
   - Import etmeden önce kullanıcıya uyarlama planını göster
7. Uygun template yoksa gerekçeyi yaz ve `MODULE_RESEARCH` skill'ine geç.

## Outputs
- Seçilen template adı ve resmî URL
- Uygunluk yüzdesi ve gerekçesi
- Uyarlama listesi
- Plan/feature bağımlılıkları
- Template yoksa from-scratch gerekçesi

## Quality Bar
- Template yalnızca başlık benzerliğiyle seçilmez; modül zinciri incelenir.
- Eski veya doğrulanamayan modüller aynen kullanılmaz.
- Template import'u Gate 1 onayı olmadan yapılmaz.
- Template uygun değilse yeniden kullanım KPI'ı uğruna zorla seçilmez.

## Integration
- `BROWSER_RESEARCH` sonrasında çalışır.
- Seçilen template `MODULE_RESEARCH` ile güncellik kontrolünden ve `SCENARIO_VALIDATE` ile doğrulamadan geçer.
