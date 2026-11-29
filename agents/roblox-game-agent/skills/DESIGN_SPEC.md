# Skill: DESIGN_SPEC

## Purpose
Analiz + insan isteğini, onaya sunulacak somut oyun tasarım dokümanına çevir. **Onay kapısı burada.**

## Serves Goals
- Onay disiplini (onaysız Studio yazımı 0)
- Kalite çıtası

## Inputs
- ANALYZE_GENRE çıktısı (zorunlu mekanik listesi + core loop)
- PROJECT_INTAKE çıktısı (kaynak envanteri, Project Lock, çelişkiler ve açık kararlar)
- İnsan isteği (özel istekler, tema, isim)
- `MEMORY.md` (geçmiş tasarım dersleri)

## Process
1. **Source Brief + Project Lock.** Kaynakları, confirmed/assumption/open-decision ayrımını ve hedef repo/Place'i dokümanın başına yaz. Kilit eksikse `PLAN_ONLY` işaretle.
2. **Ürün vaadi ve oyuncu.** Hedef oyuncu, tek cümlelik oyun vaadi, referanslardan farkı ve MVP başarı sinyallerini tanımla.
3. **Core loop tanımı.** Oyuncunun ilk 30 saniyesi + ilk oturum + geri-dönüş kancası. Hibrit oyunlarda ana ve yan loop'ları ayrı göster. Fight RNG için saldırı butonu varsayma: çoklu weapon orbit'i, oyuncu çevresi spawn baskısı ve konumlanmayı ana combat loop'u yap.
4. **Sistem listesi.** Her zorunlu mekanik → davranış, edge case, sahip servis, istemci/sunucu sınırı ve kabul ölçütü. Fight RNG'de en az `OrbitCombatService`, `EnemySpawnService`, `CombatService`, `StageService`, `OrbitVisualController`, `EnemyFeedbackController` ve `StageVisibilityController` sorumluluklarını ayır. `OrbitCombatService` yalnız `workspace:GetServerTimeNow()` snapshot/swept aday/hit cadence üretir; `CombatService` doğrulanmış hit'i damage/death/tek-ödüle çevirir. Aynı damage veya reward kararının iki serviste birden sahipliği olamaz. Enemy attack de yalnız owner'a server kararıyla uygulanır; `Touched` yoktur.
5. **Ekonomi, combat tuning ve RNG modeli.** Currency source/sink, stage zorluk eğrisi, XP/gold/crystal, drop table, rarity ağırlıkları, pity, craft maliyeti, upgrade eğrisi ve rebirth formüllerini örnek değerlerle tanımla. Formül ile tuning değerini ayır. Ana progression'ın tek bir rastgele material ID/rarity ile kilitlenmediğini; any-material XP, salvage/Forge Essence, ilk gold stage unlock transaction'ında tek garantili cache ve worst-case RNG testiyle kanıtla. Cache unlock şartı değildir. Fight RNG için ayrıca orbit radius/angular speed/server tick/per-pair hit cooldown/slot cap; ayrı max dt + approvedWalkSpeed tabanlı root discontinuity bütçesi; per-segment sweep uzunluğu + max bounded substep; spawn min-max radius/player clearance/player+server cap/interval/rejection budget; hedef MaxPlayers; damage tint start/full/maxBlend; doğrusal stage geometry ve gold unlock config'lerini formül + tabloyla ver.
6. **Veri modeli.** leaderstats alanları, inventory/weapon/material kayıtları, `EquippedWeaponIds` ve kalıcı/cap'li/idempotent `UnlockedOrbitSlots`, DataStore şeması, schema version, migration ve session-lock stratejisi. Fight RNG v0.1 slot milestone'ları Fresh/ilk Stage 2 unlock/ilk Stage 3 unlock/ilk rebirth olarak açık yazılmalı. Orbit açısı, weapon world position ve aktif düşman listesi runtime state olarak kalmalı; profile yazılmamalı.
7. **Güvenlik modeli.** RemoteEvent sözleşmeleri, server-authoritative kontroller, cooldown/rate-limit, mesafe/sahiplik doğrulaması ve idempotent transaction yaklaşımı. Fight RNG orbit combat'ında `RequestAttack`, client `Touched`, client-reported damage/target/weapon position veya per-frame combat remote'u tasarlama; server kendi combat tick'inde teması üretmeli. NPC `SetNetworkOwner(nil)`, finite root/stage/movement sanity, discontinuity reset, owner-only enemy saldırısı ve collision group izolasyonu yazılmalı. Local stage perdesi tek güvenlik katmanı sayılmamalı, server zone bypass'ı engellemeli.
8. **Klasör/script planı.** Rojo `src/` eşlemesi veya onaylı Studio-only yerleşimi; ServerScriptService / ReplicatedStorage / StarterGui sınırları.
9. **MVP fazları.** Dikey dilim, içerik genişletme, polish ve yayın hazırlığını ayrı milestone'lara böl; her faz için bağımlılık, çıktı ve exit criteria yaz.
10. **Asset ve level devri.** Asset/animasyon/SFX taleplerini roblox-asset-agent'a; dünya/uzam brief'ini Fight RNG'ye uyarlanmış roblox-level-agent'a aktarılabilir paket olarak yaz. Orbit weapon pivot/hit hacmini, enemy base-color/tint uyumunu, tek akslı stage modüllerini ve oyuncuya özel karanlık kapı katmanını açık kabul ölçütleriyle aktar.
11. **Mekanik + test matrisi.** `GENRE_CHECKLISTS.md` zorunlularını tasarım karşılığı ve test kanıtıyla eşleştir. Fight RNG'de ayrı testler: sürekli/eşit aralıklı orbit + bounded swept server cadence/lifecycle, rejection-sampled spawn + owner/server cap/network/collision cleanup, yüzdelik parça-bazlı tint/reset, doğrusal karanlık gate + atomik gold + server bypass ve hedef MaxPlayers/MicroProfiler bütçesi.
12. **Kapsam sınırı.** MVP'de VAR, SONRA ve YOK alanlarını açıkça yaz.
13. **Dokümanı yaz** → `agents/roblox-game-agent/outputs/`.
14. **ONAY KAPISI:** dokümanı insana sun. Açık onay ("onaylıyorum / kur / evet") gelmeden BUILD_STUDIO çalıştırılamaz. Onay yoksa dur.

## Outputs
- `outputs/YYYY-MM-DD_roblox-game-agent_<oyun>_design.md` — analiz + tasarım tam doküman.
- Onay talebi (insana).

## Quality Bar
- Her zorunlu mekanik dokümanda nasıl karşılandığı açıkça yazılı.
- Veri modeli ve script planı, BUILD_STUDIO'nun ek karar vermeden uygulayabileceği netlikte.
- Formüller, tuning tabloları, güvenlik kontrolleri ve kabul testleri birbirine izlenebilir olmalı.
- Project Lock eksikse doküman açıkça `PLAN_ONLY` olmalı.
- Kapsam sınırı belirsizlik bırakmıyor.

## Tools
- Yok (planlama). Çıktı markdown.

## Integration
- PROJECT_INTAKE ve ANALYZE_GENRE'den beslenir. Project Lock tamamlanıp onay alınınca BUILD_STUDIO'ya geçer. Bu skill agent'ın MUTLAK onay kapısıdır — atlanamaz.
