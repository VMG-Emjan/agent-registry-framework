# Skill: Modül Araştırma

## Purpose
Make uygulamalarını, modüllerini, alanlarını, connection türlerini ve operasyon davranışlarını güncel resmî kaynaklar ile canlı arayüzden doğrulamak.

## Serves Goals
- Modül doğruluğu: %100
- Tasarım kalitesi: bloklayıcı hatasız doğrulama ≥ %95

## Inputs
- Kullanıcının servis ve işlem gereksinimleri
- `BROWSER_RESEARCH` çıktısı
- Varsa seçilmiş template

## Process
1. Her servis için modül adlarını doğrula. İki kaynak (2026-07-01'de doğrulandı):
   - **Hızlı:** Canlı senaryo editöründe app picker'a servis adını `slowly: true` ile yaz → modül tam ad + açıklama listelenir (bkz. BROWSER_RESEARCH → In-Canvas Module Discovery).
   - **Derin:** `apps.make.com` resmî app sayfası — connection türü, zorunlu alan, limit, plan kısıtı için.
2. Şunları kaydet:
   - Tam app adı
   - Tam modül/işlem adı
   - Trigger / action / search türü
   - Connection veya Credentials türü
   - Zorunlu alanlar
   - Beklenen input/output bundle yapısı
   - Pagination, limit, timeout ve hata davranışı
   - Plan veya Enterprise kısıtı
3. Alanlar dokümanda eksikse canlı Make scenario builder içinde modül panelini read-only incele.
4. Native modül gereksinimi karşılamıyorsa:
   - Hedef servisin resmî API dokümantasyonunu incele
   - Güncel Make HTTP modülünü resmî app dokümanından doğrula
   - Authentication bilgisini dedicated Credentials/connection alanına yönlendir
5. Modül değişmiş veya legacy ise güncel sürümü öner; mevcut yöntem geçerliyse kullanıcı onayı olmadan mimariyi değiştirme.
6. Araştırma sonuçlarını `SCENARIO_DESIGN` için yapılandır.

## Outputs

| App | Module | Type | Required fields | Connection | Limits | Evidence |
|-----|--------|------|-----------------|------------|--------|----------|
| | | | | | | |

- Native modül / HTTP tercihi ve gerekçesi
- Doğrulanamayan alanlar
- Plan/feature bağımlılıkları

## Quality Bar
- Modül adı veya alanı bellekten tahmin edilmez.
- Kritik alanlar resmî belge veya canlı UI ile doğrulanır.
- HTTP fallback yalnızca native modül yetersizse kullanılır.
- Secret hiçbir örnek config veya output içine yazılmaz.

## Integration
- Template yoksa veya template modülleri güncellik kontrolü gerektiriyorsa çalışır.
- Çıktı `SCENARIO_DESIGN` ve `SCENARIO_VALIDATE` için zorunlu girdidir.
