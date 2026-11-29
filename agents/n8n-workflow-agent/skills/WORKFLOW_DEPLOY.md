# Skill: Workflow Deploy

## Purpose
Kullanıcı açık onayı sonrası doğrulanmış workflow'u n8n instance'ına deploy et ve sonucu raporla.

## Serves Goals
- Doğrulama kalitesi ≥ 95% (deploy sonrası instance validation)

## Inputs
- WORKFLOW_VALIDATE'ten geçmiş, sıfır hatalı workflow JSON
- Kullanıcının açık deploy onayı
- n8n API konfigürasyonu (instance URL + API key — n8n Credential olarak)

## Pre-Deploy Gate
Bu koşulların TAMAMI sağlanmadan deploy adımı çalışmaz:

1. ✅ `validate_workflow` sıfır hatayla geçmiş
2. ✅ Kullanıcı workflow mimarisini ve varsayımları incelemiş
3. ✅ Kullanıcı açık onay vermiş ("deploy et", "dağıt", "evet devam et" veya benzeri)
4. ✅ n8n API konfigüre edilmiş

## Process

### Yeni Workflow Deploy
1. Kullanıcıya göster (onay öncesi):
   - Workflow mimarisi özeti
   - Varsayımlar listesi
   - "Bu workflow deploy edilecek. Onaylıyor musunuz?" sorusu
2. Onay alındıktan sonra:
   ```
   n8n_create_workflow(workflow)
   ```
3. Instance'ta doğrula:
   ```
   n8n_validate_workflow({id: <yeni-id>})
   ```
4. Test (kullanıcı açıkça onaylamışsa ve güvenliyse):
   ```
   n8n_test_workflow({workflowId: <id>})
   ```

### Mevcut Workflow Güncelleme
- Küçük değişiklikler için partial update:
  ```
  n8n_update_partial_workflow({id, operations: [...]})
  ```
- Node rename/remove sonrası stale bağlantıları temizle:
  ```
  cleanStaleConnections
  ```
- IF node branch routing her zaman explicit belirt:
  ```json
  {"type": "addConnection", "source": "<id>", "target": "<id>",
   "sourcePort": "main", "targetPort": "main", "branch": "true"}
  ```

### Sonuç Raporlama
5. Deploy sonucunu raporla:
   ```
   Deploy tamamlandı:
   - Workflow ID: ...
   - Workflow adı: ...
   - Instance validation: geçti / hata
   - Durum: active / inactive
   ```

## Outputs
- Deploy sonuç raporu (workflow ID, adı, durum)
- Hata varsa: hata mesajı ve önerilen düzeltme
- Journal entry: deploy kararı, tarih, workflow adı

## Quality Bar
- Onay olmadan deploy adımı hiçbir koşulda çalışmaz
- Deploy sonrası instance'ta `n8n_validate_workflow` zorunlu
- Test yalnızca kullanıcı açıkça onaylarsa ve güvenli ortamsa çalışır
- Hata durumunda rollback veya manual düzeltme önerilir

## Safety Rules
- Mevcut workflow overwrite: kullanıcıya ayrıca belirt ve onay al
- Workflow aktivasyon/deaktivasyon: ayrı onay gerektirir
- Production instance'ta test: kullanıcı "production test onayı" açıkça vermeli
- Credentials raw değeri hiçbir log veya raporda görünmez

## Tools
- `n8n_create_workflow(workflow)`
- `n8n_validate_workflow({id})`
- `n8n_test_workflow({workflowId})` — onay alındıktan sonra
- `n8n_update_partial_workflow({id, operations})` — küçük değişiklikler için
- `cleanStaleConnections` — rename/remove sonrası

## Integration
- WORKFLOW_VALIDATE başarıyla tamamlandıktan ve kullanıcı onayı alındıktan sonra çalışır
- Deploy sonucu journal'a loglanır
- Hata durumunda WORKFLOW_VALIDATE + WORKFLOW_DESIGN döngüsüne geri döner
