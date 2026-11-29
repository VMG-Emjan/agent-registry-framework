# Skill: Workflow Tasarım

## Purpose
Araştırılan node şemaları ve/veya template üzerine, kullanıcı gereksinimlerini karşılayan eksiksiz n8n workflow JSON'ı oluştur.

## Serves Goals
- İlk taslak onayı ≥ 70%
- Doğrulama kalitesi ≥ 95%

## Inputs
- NODE_RESEARCH çıktısı (node tipleri ve konfigürasyon şablonları)
- TEMPLATE_SEARCH çıktısı (varsa uyarlanacak template)
- Kullanıcı workflow hedefi, trigger tipi, veri yapısı

## Process
1. Mimariyi planla (JSON build öncesi):
   ```
   Trigger → İşlem/Dönüşüm → Koşul/Branching → Dış API çağrıları → Hata yönetimi → Son yanıt/çıktı
   ```
2. Her node için explicit konfigürasyon yaz; varsayılanlara güvenme
3. n8n expression sözdizimini doğru kullan:
   - `$json` — mevcut node çıktısı
   - `$json.fieldName` — alan erişimi
   - `$node["Node Name"].json` — önceki node'a referans
4. Credentials için placeholder ekle: `{{CREDENTIAL_NAME}}`
5. Açıklayıcı node adları kullan (ör. "Parse Webhook Payload" > "Set")
6. Sticky Note node'ları ekle: mimari açıklamaları, önemli konfigürasyon notları
7. Hata yönetimi ekle: dış API çağrılarında error branch veya try/catch
8. Kenar durumları için node veya kontrol ekle:
   - Pagination (büyük veri setleri)
   - Rate limiting (dış API'ler)
   - Boş veri / null değerler
   - Yinelenen veri
   - Bozuk input
9. Workflow JSON'ını oluştur
10. WORKFLOW_VALIDATE skillini tetikle

## Outputs
- Tam workflow JSON (`outputs/YYYY-MM-DD_n8n-workflow-agent_<isim>.json`)
- Mimari özeti (trigger, ana akış, çıktı — kullanıcıya gösterilir)
- Varsayımlar listesi (kullanıcı onayı için)

## Quality Bar
- Her node davranış-kritik parametreler explicit set edilmiş
- Hiçbir hardcoded credential değeri yok
- Dış API çağrılarında hata yönetimi mevcut
- WORKFLOW_VALIDATE sıfır hatayla geçmeden workflow "tamamlandı" sayılmaz
- Kod node'u yalnızca standart node'lar gereksinimi karşılayamadığında kullanılır

## Tools
- NODE_RESEARCH ve TEMPLATE_SEARCH çıktıları (önceki skill'ler)
- `validate_node({nodeType, config, mode: "minimal"})` — erken kontrol
- WORKFLOW_VALIDATE skill'ini zincirleme tetikleme

## Integration
- NODE_RESEARCH veya TEMPLATE_SEARCH sonrası çalışır
- Çıktı her zaman WORKFLOW_VALIDATE'e aktarılır
- Kullanıcı onayı sonrası WORKFLOW_DEPLOY çalışır
