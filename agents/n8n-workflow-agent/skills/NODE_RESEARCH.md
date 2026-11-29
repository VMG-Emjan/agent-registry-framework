# Skill: Node Araştırma

## Purpose
MCP araçlarıyla node şemalarını keşfet, konfigürasyon parametrelerini doğrula ve workflow tasarımı için doğru node tiplerini belirle.

## Serves Goals
- Doğrulama kalitesi ≥ 95% (doğru şema = az hata)

## Inputs
- Kullanıcı talebindeki servis adları (Slack, Gmail, HTTP, vb.)
- Gerekli işlem tipleri (trigger, transform, API call, vb.)

## Process
1. Her bilinmeyen servis/node için ara:
   ```
   search_nodes({query: "<servis adı>", includeExamples: true})
   ```
2. Dönen node listesinden doğru tipi seç (prefix'i bellekten tahmin etme)
3. Standard detayla node bilgisi al:
   ```
   get_node({nodeType: "<tam tip adı>", detail: "standard"})
   ```
4. Gerekirse auth, operation, resource, filter veya pagination için:
   ```
   get_node({nodeType: "<tam tip adı>", mode: "search_properties", query: "authentication"})
   ```
5. Yalnızca zorunluysa full detail kullan:
   ```
   get_node({nodeType: "<tam tip adı>", detail: "full"})
   ```
6. Her node için kaydet:
   - Tam tip adı
   - Zorunlu parametreler
   - Credentials gereksinimleri
   - Örnek konfigürasyon (varsa)

## Outputs
- Doğrulanmış node tip adları listesi
- Her node için kritik parametreler ve açıklamalar
- Credentials gereksinimleri (placeholder ile)
- WORKFLOW_DESIGN skillinde kullanılacak konfigürasyon şablonları

## Quality Bar
- Hiçbir node tipi bellekten tahmin edilmez; `search_nodes` dönüşü kullanılır
- Her kritik node için en az `standard` detail seviyesinde bilgi alınır
- `full` detail yalnızca `standard` yetersiz kaldığında kullanılır (context tasarrufu)
- Credentials için placeholder format: `{{CREDENTIAL_NAME}}`

## Tools
- `search_nodes({query, includeExamples})`
- `get_node({nodeType, detail})` — `standard` öncelikli
- `get_node({nodeType, mode: "search_properties", query})` — spesifik parametre araması

## Integration
- TEMPLATE_SEARCH başarısız olduğunda çalışır
- Çıktılar WORKFLOW_DESIGN'a girdi sağlar
- WORKFLOW_VALIDATE adımında tekrar doğrulanır
