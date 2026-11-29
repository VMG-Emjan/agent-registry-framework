# Skill: Vault Curation

## Purpose
Vault'taki standart-lisans (NA) candidate klipleri incele; final upload için İNSAN onayını topla/uygula. Lisans + kalite + overlay güvenliği denetle.

## Serves Goals
- Temiz kaynak (overlay/yanık ~0)
- Lisans güvenliği (sadece onaylı klip final'e girer)

## Inputs
- Vault: `/vault-list` → her klip metadata (license, approved_for_final, overlay, human_interaction, quality_score, use_count)

## Process
1. `/vault-list` → `approved_for_final=false` (standart/NA-lisans) candidate'ları listele.
2. Her candidate için İNSAN'a göster: source_url, channel, license, scene_type, quality_score.
3. İNSAN kararı:
   - Onay → `/vault-approve {video_ids:[...], approve:true}` → `approved_for_final=true`.
   - Ret → `approve:false` (final'e asla girmez).
4. Şüpheli lisans/telif belirsiz → final'e ALMA, candidate bırak.
5. Periyodik: curate'te tekrar tekrar düşen vault kliplerini (false-positive) işaretle/temizle.

## Outputs
- Güncel `approved_for_final` bayrakları
- İnsan onay kaydı (journal)

## Quality Bar
- CC BY = otomatik onaylı. Diğer her şey İNSAN onayı ister.
- İNSAN = final upload karar mercii (kullanıcı kuralı). Agent asla kendi onaylamaz.
- Onaysız klip vault-fetch `final_only=true`'da seçilmez.

## Tools
- `/vault-list`, `/vault-approve`

## Integration
- VAULT_DISCOVERY'nin standart-lisans çıktısını kapıda tutar.
- Onaylılar → VIDEO_ASSEMBLY'nin `final_only` havuzuna girer.
