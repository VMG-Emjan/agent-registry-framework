# Skill: Template Arama

## Purpose
Sıfırdan build yapmadan önce n8n template kataloğunu arayarak uygun şablon bul ve uyarla.

## Serves Goals
- Template yeniden kullanım oranı ≥ 60%
- İlk taslak onayı ≥ 70% (hazır template daha az revision gerektirir)

## Inputs
- Kullanıcının workflow hedefi (trigger, servis adları, işlem tipi)
- Gerekli node tipleri (biliniyorsa)

## Process
1. `tools_documentation({topic: "overview"})` ile MCP araçlarını başlat (henüz başlatılmadıysa)
2. Hedefi task/görev olarak ara:
   ```
   search_templates({searchMode: "by_task", task: "<hedef>"})
   ```
3. Anahtar kelimeyle ara:
   ```
   search_templates({query: "<servis adı veya işlem>"})
   ```
4. Gerekiyorsa node tipine göre ara:
   ```
   search_templates({searchMode: "by_nodes", nodeTypes: [...]})
   ```
5. Metadata filtreleriyle daralt (isteğe bağlı):
   ```
   search_templates({searchMode: "by_metadata", complexity: "simple", maxSetupMinutes: 30})
   ```
6. Sonuçları değerlendir:
   - Template kullanıcı gereksinimini %80+ karşılıyor mu?
   - Node versiyonları güncel mi? (validate et)
   - Gereksiz node var mı, çıkarılabilir mi?
7. Uygun template varsa: konfigüre et ve attributionu ekle
8. Uygun template yoksa: NODE_RESEARCH skillini çalıştır

## Outputs
- Seçilen template adı, yazarı ve URL'i (attribution satırı dahil)
- Template uygunluk değerlendirmesi
- Gerekli adaptasyon listesi
- Alternatif yoksa: "Template bulunamadı, from-scratch build gerekiyor" notu

## Quality Bar
- En az 3 farklı arama sorgusu çalıştırılmadan "template yok" kararı verilmez
- Seçilen template mutlaka WORKFLOW_VALIDATE'ten geçirilir (eski node versiyonları olabilir)
- Attribution satırı her zaman eklenir:
  > "Based on template by **[author.name]** (@[username]). View at: [url]"

## Tools
- `tools_documentation()` — MCP araç listesi
- `search_templates({searchMode, query, task, nodeTypes, complexity, maxSetupMinutes})`

## Integration
- Bu skill her zaman WORKFLOW_DESIGN'dan önce çalışır
- Seçilen template WORKFLOW_VALIDATE'e aktarılır
- Sonuç journal'a loglanır (template kullanıldıysa veya bulunamadıysa)
