# Skill: Senaryo Uygulama

## Purpose
Kullanıcı onaylarına bağlı olarak Make.com'da inactive taslak oluşturmak/düzenlemek, kontrollü test çalıştırmak ve ayrı onayla aktifleştirmek.

## Serves Goals
- Güvenli çalışma: onaysız dış değişiklik 0
- Tasarım kalitesi: bloklayıcı hatasız doğrulama ≥ %95

## Inputs
- Onaylanmış `SCENARIO_DESIGN` çıktısı
- `SCENARIO_VALIDATE` sonucu
- İlgili approval gate için açık kullanıcı onayı
- Playwright MCP tarayıcı araçları (tek uygulama mekanizması; Make API/MCP yok)
- `skills/CANVAS_AUTOMATION.md` — canvas sürme mekaniği (slowly:true, overlay, ref, drag kuralları)

## Pre-Action Rule
Her dış değişiklikten hemen önce:
1. Yapılacak işlemi belirt.
2. Hangi Make hesabı/senaryosunun etkileneceğini belirt.
3. Verinin başka sisteme gönderilip gönderilmeyeceğini belirt.
4. Yalnızca ilgili gate onayı mevcutsa devam et.

## Process

### A. Inactive Draft Build — Gate 1
1. Kullanıcıya senaryo adı, mimari, mapping ve varsayımları göster.
2. Açık build onayını doğrula.
3. Playwright tarayıcı araçlarıyla canlı Make canvas'ında yeni senaryoyu oluştur.
4. Senaryoyu inactive bırak.
5. Modülleri, bağlantıları, filtreleri, router'ları ve error handler'ları onaylanan kapsamda ekle.
6. Connection gerektiren yerde dur; kullanıcı connection'ı Make içinde kendisi seçer/oluşturur.
7. Canlı UI durumunu tekrar okuyarak oluşturulan taslağı doğrula.

### B. Existing Scenario Update — Gate 1 + gerekirse Gate 4
1. Önce mevcut senaryoyu read-only incele ve değişiklik listesini çıkar.
2. Yalnızca onaylanan modülleri/alanları değiştir.
3. Overwrite, silme veya geniş kapsamlı değişiklik varsa Gate 4 onayı al.
4. Senaryonun başlangıçtaki active/inactive durumunu izinsiz değiştirme.

### C. Run Once — Gate 2
1. `SCENARIO_VALIDATE` Layer 1 ve 2 bloklayıcı hatasız olmalı.
2. Test girdisi ve yan etkiler kullanıcıya gösterilmiş olmalı.
3. Açık test onayını doğrula.
4. `Run once` çalıştır ve görünür execution sonucunu kontrol et.
5. Hedef sistem sonucunu doğrula.
6. Test sonucunu kaydet; otomatik aktivasyon yapma.

### D. Activation — Gate 3
1. Başarılı kontrollü test raporunu göster.
2. Schedule/timezone/webhook ve tahmini operation etkisini göster.
3. Ayrı aktivasyon onayını doğrula.
4. Senaryoyu aktifleştir.
5. Active durumu ve bir sonraki çalışma zamanını/webhook durumunu tarayıcıda doğrula.

## Outputs
```text
Uygulama sonucu
- Scenario adı:
- Scenario ID/URL:
- İşlem:
- Durum: inactive / tested / active / blocked
- Browser UI doğrulaması:
- Run once:
- Kalan manuel connection adımları:
- Uyarılar:
```

## Quality Bar
- Her işlem doğru gate onayına dayanır.
- Connection secret'ı agent tarafından yazılmaz.
- Taslak oluşturulduktan sonra inactive durum doğrulanır.
- Aktivasyon yalnız başarılı kontrollü test ve ayrı onaydan sonra yapılır.
- İşlem sonrası görünür Make durumu yeniden kontrol edilir.

## Integration
- Gate 1'de `SCENARIO_DESIGN` sonrasında inactive build için çalışır.
- Gate 2 testinde `SCENARIO_VALIDATE` ile birlikte çalışır.
- Gate 3'te başarılı testten sonra aktivasyon yapar.
