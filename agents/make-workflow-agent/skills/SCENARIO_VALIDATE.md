# Skill: Senaryo Doğrulama

## Purpose
Tasarlanan veya inactive oluşturulan Make senaryosunu statik yapı, canlı UI ve onaylı `Run once` katmanlarında doğrulamak.

## Serves Goals
- Tasarım kalitesi: bloklayıcı hatasız doğrulama ≥ %95
- Güvenli çalışma: onaysız dış değişiklik 0

## Inputs
- `SCENARIO_DESIGN` çıktısı
- Modül araştırma kanıtları
- Varsa inactive canlı senaryo veya blueprint
- Kullanıcının test onayı ve test verisi

## Process

### Layer 1 — Static Design Validation
1. Her app/modül adı resmî kanıtla eşleşiyor mu?
2. Trigger tek ve doğru mu?
3. Modül bağlantıları kopuksuz mu?
4. Router/filter koşulları tüm gerekli branch'leri kapsıyor mu?
5. Mapping kaynak alanları gerçekten upstream çıktıda var mı?
6. Connection placeholder'ları var; secret değerleri yok mu?
7. Pagination, limit, rate limit, retry ve timeout değerlendirildi mi?
8. Duplicate/idempotency ve boş veri yolları var mı?
9. Error handler ve sonuç/bildirim davranışı tanımlı mı?
10. Schedule, timezone, webhook ve operation maliyeti açık mı?

### Layer 2 — Browser UI Validation
11. Tarayıcı skill'iyle inactive senaryoyu aç.
12. Modül sırası, bağlantılar, filtreler ve router'ları görünür UI üzerinden kontrol et.
13. Eksik connection, zorunlu alan veya warning işaretlerini kaydet.
14. Blueprint import edilmişse Make'in kabul ettiği yapı ile tasarımın eşleştiğini doğrula.
15. Bu katmanda `Run once` çalıştırma.

### Layer 3 — Controlled Run Once
16. Gate 2 onayı yoksa bu katmanda dur.
17. Test payload'ını ve oluşabilecek yan etkileri tekrar belirt.
18. Mümkünse sandbox, mock veya yalnız test hedefi kullan.
19. `Run once` çalıştır.
20. Her modülün input/output bundle sonucunu ve error handler davranışını kontrol et.
21. Hedef sistemde beklenen kaydın oluştuğunu/değişmediğini doğrula.
22. Aynı input ikinci kez işlenebiliyorsa idempotency testini yap.

## Result Rules
- **PASS:** Bloklayıcı hata 0; onaylı test beklenen sonucu verdi.
- **PASS WITH WARNINGS:** Bloklayıcı hata 0; kabul edilebilir uyarılar açıkça listelendi.
- **DESIGN VALIDATED:** Statik + UI kontrol geçti fakat `Run once` onayı verilmedi.
- **BLOCKED:** Eksik connection, doğrulanamayan alan, UI uyarısı veya başarısız test var.
- Bir uyarı kanıtsız biçimde “validator quirk” denilerek kabul edilemez.

## Outputs
- Her modül: PASS / WARNING / ERROR / NOT TESTED
- Static validation sonucu
- Browser UI validation sonucu
- `Run once` sonucu veya neden çalıştırılmadığı
- Düzeltilen sorunlar
- Kalan uyarılar ve etkileri
- Aktivasyona hazır / hazır değil verdict'i

## Quality Bar
- “Tamamlandı” için bloklayıcı hata sıfırdır.
- `Run once` yapılmadıysa sonuç production-ready olarak sunulmaz.
- Uyarılar bastırılmaz.
- Test onayı taslak oluşturma onayından ayrı tutulur.

## Integration
- Gate 1 ile oluşturulan inactive taslaktan sonra çalışır.
- Başarılı kontrollü testten sonra `SCENARIO_DEPLOY` Gate 3 aktivasyon aşamasına sinyal verir.
