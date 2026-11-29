# Skill: Workflow Doğrulama

## Purpose
Her node'u ve tüm workflow'u MCP araçlarıyla sistematik olarak doğrula; sıfır hatayla geçmeden deployment'a izin verme.

## Serves Goals
- Doğrulama kalitesi ≥ 95%

## Inputs
- WORKFLOW_DESIGN çıktısı (workflow JSON)
- Kullanılan tüm node tipleri ve konfigürasyonları

## Process

### Node-Level Validation
Her kritik node için sırasıyla:

1. Minimal validation:
   ```
   validate_node({nodeType: "<tip>", config: {...}, mode: "minimal"})
   ```
2. Full runtime validation:
   ```
   validate_node({nodeType: "<tip>", config: {...}, mode: "full", profile: "runtime"})
   ```
3. Hata varsa düzelt, tekrar validate et

### Workflow-Level Validation
Tüm node'lar geçtikten sonra:

4. Workflow bütünlük kontrolü:
   ```
   validate_workflow({workflow: <JSON>})
   ```
5. Bağlantı doğrulaması (varsa):
   ```
   validate_workflow_connections(workflow)
   ```
6. Expression doğrulaması (varsa):
   ```
   validate_workflow_expressions(workflow)
   ```

### Sonuç Değerlendirme
7. **Hata varsa**: Düzelt → ilgili adıma geri dön → validation sequence'ı tekrarla
8. **Uyarı varsa**: Uyarıları listele ve kabul edilebilir olup olmadığını kullanıcıya belirt
9. **Tüm kontroller geçti**: Deployment için hazır olarak işaretle

## Outputs
- Validation raporu:
  - Her node: PASS / ERROR / WARNING
  - Workflow seviyesi: PASS / ERROR
  - Uyarılar ayrı listede
- Düzeltilmiş workflow JSON (hata varsa)
- Kullanıcıya özet: "Validation: geçti / X hata düzeltildi / Y uyarı (kabul edilebilir)"

## Quality Bar
- Minimal AND full+runtime validation her kritik node için zorunlu
- Sıfır hata olmadan workflow "doğrulandı" sayılmaz
- Uyarılar bastırılmaz; kullanıcıya açıklanır
- IF node branch routing (`branch: "true"` / `branch: "false"`) explicit kontrol edilir
- AI Agent workflow'larında LLM + memory + tool bağlantıları özel kontrol alır

## Tools
- `validate_node({nodeType, config, mode: "minimal"})`
- `validate_node({nodeType, config, mode: "full", profile: "runtime"})`
- `validate_workflow({workflow})`
- `validate_workflow_connections(workflow)` — mevcut ve uygunsa
- `validate_workflow_expressions(workflow)` — mevcut ve uygunsa

## Integration
- WORKFLOW_DESIGN sonrası otomatik tetiklenir
- Hata durumunda WORKFLOW_DESIGN'a geri döner
- Başarıyla tamamlanınca WORKFLOW_DEPLOY için "hazır" sinyali verir
