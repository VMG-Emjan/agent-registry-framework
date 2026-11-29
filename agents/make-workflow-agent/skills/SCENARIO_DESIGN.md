# Skill: Senaryo Tasarım

## Purpose
Doğrulanmış app/modül bilgileri ve varsa template üzerinde eksiksiz, güvenli ve operation-verimli bir Make.com senaryo mimarisi tasarlamak.

## Serves Goals
- Tasarım kalitesi: bloklayıcı hatasız doğrulama ≥ %95
- Uygun template yeniden kullanımı: ≥ %60

## Inputs
- Kullanıcı hedefi ve başarı kriteri
- `BROWSER_RESEARCH` çıktısı
- `TEMPLATE_SEARCH` çıktısı
- `MODULE_RESEARCH` çıktısı
- Örnek payload veya veri şeması

## Process
1. JSON/blueprint üretmeden önce mimariyi yaz:
   ```text
   Trigger → Normalize/Parse → Filter/Router → İşlem → Aggregation → Error handling → Sonuç
   ```
2. Her modül için belirt:
   - App ve tam modül adı
   - Amaç
   - Connection placeholder
   - Kritik ayarlar
   - Beklenen input/output
3. Mapping tablosunu oluştur:
   ```text
   Kaynak modül.alan → Hedef modül.alan → dönüşüm/fallback
   ```
4. Router ve filter koşullarını açık ve test edilebilir biçimde yaz.
5. Şunları zorunlu değerlendir:
   - Pagination ve maksimum kayıt
   - Rate limit ve retry/backoff
   - Boş/null/bozuk veri
   - Duplicate ve idempotency
   - Iterator/aggregator bundle davranışı
   - Schedule, timezone ve webhook modu
   - Error handler, incomplete execution ve bildirim
   - Operation/credit tüketimi
   - Kişisel veri ve log görünürlüğü
6. Native modül standart işi karşılıyorsa gereksiz Code/HTTP kullanma.
7. Blueprint yalnızca:
   - Make'den export edilmiş doğrulanmış bir temel varsa veya
   - Güncel blueprint şeması araçla doğrulanabiliyorsa hazırlanır.
8. Aksi durumda sahte JSON üretme; modül-modül uygulama planı sun.
9. Mimari, varsayımlar, riskler ve test planını kullanıcıya göster; Gate 1 onayı bekle.

## Outputs
- Senaryo adı
- Mimari akış
- Modül tablosu
- Mapping tablosu
- Router/filter kuralları
- Error handling ve idempotency planı
- Operation/credit değerlendirmesi
- Varsayımlar ve açık noktalar
- Güvenli test planı
- Doğrulanmışsa blueprint taslağı

## Quality Bar
- Her modül `MODULE_RESEARCH` kanıtına dayanır.
- Davranış-kritik alanlar açıkça belirtilir.
- Dış yazma işlemlerinde idempotency ve hata yolu değerlendirilir.
- Blueprint uydurulmaz.
- Kullanıcı onayı olmadan canlı arayüzde değişiklik yapılmaz.

## Integration
- Araştırma skill'lerinden sonra çalışır.
- Çıktı kullanıcı Gate 1 onayından sonra `SCENARIO_DEPLOY`, ardından `SCENARIO_VALIDATE` için kullanılır.
