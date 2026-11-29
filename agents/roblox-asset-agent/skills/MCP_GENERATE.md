# Skill: MCP_GENERATE

## Purpose
Roblox Studio MCP ile sunucu-taraflı asset üret — mesh, materyal, prosedürel model. Yerel GPU harcamaz (GenerationService Roblox'ta çalışır).

## Serves Goals
- Talep karşılama
- Donanım disiplini

## Inputs
- `route.md` (MCP_GENERATE seçilmiş)
- `brief.md` — boyut, poly bütçe, parça listesi, tema
- Açık Roblox Studio oturumu (Place1), MCP bağlı

## Process
1. **Kota doğrula:** procedural 24s penceresinde 50 sınırı, mesh ≤10k tris (bütçeye göre daha düşük iste), max 8 segment.
2. **Karantina konumu hazırla:** `Workspace/QuarantineAssets/<asset>` (production'a değil).
3. **Üret (yol tipine göre):**
   - `generate_procedural_model` — düzenlenebilir parçalı model (blok/küre/silindir/wedge). Boyut+parça+tema prompt'la.
   - `generate_material` — ahşap/kumaş/taş vb. materyal varyantı.
   - `generate_mesh` — stilize tek organik mesh; triangle bütçesini prompt'ta ver.
4. **Yerleştir:** karantina klasörüne koy, PrimaryPart/Pivot/Anchored/Collision ayarını yap.
5. **En fazla 3 aday üret** (kota + çöplük kontrolü); en iyisini bırak, kalanı `Review/`e taşı.
6. **screen_capture** ile iki açıdan görüntü al → VALIDATE_QA'ya ver.

## Outputs
- Studio'da `Workspace/QuarantineAssets/<asset>`
- `outputs/<...>/mcp_*.png` (screen_capture)
- Üretim parametreleri (prompt, model, seed varsa) → manifest taslağı

## Quality Bar
Asset karantinada, poly bütçesi içinde, doğru Pivot/PrimaryPart, script içermez. Kota aşımı → prosedürel/CC0 yola düş.

## Tools
- Roblox_Studio MCP: `generate_mesh`, `generate_material`, `generate_procedural_model`, `insert_asset`, `screen_capture`, `inspect_instance`, `multi_edit`.

## Integration
Çıktı → VALIDATE_QA (statik + görsel + işlevsel + manifest).
