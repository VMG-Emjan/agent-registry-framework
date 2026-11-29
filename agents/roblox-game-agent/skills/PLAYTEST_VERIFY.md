# Skill: PLAYTEST_VERIFY

## Purpose
Kurulan oyunu canlı test et, zorunlu mekaniklerin gerçekten çalıştığını doğrula, mekanik kontrol listesini işaretle.

## Serves Goals
- Çalışırlık (%100 test-geçen)
- Kalite çıtası (%100 mekanik tamlığı)

## Inputs
- BUILD_STUDIO çıktısı (kurulu oyun)
- Onaylı tasarımın mekanik kontrol listesi
- Roblox_Studio MCP

## Process
1. **Play başlat.** `start_stop_play` (Play/Run modu).
2. **Console izle.** `get_console_output` — runtime error 0 olmalı. Varsa BUILD_STUDIO'ya geri dön, düzelt, tekrar test.
3. **Mekanikleri tek tek doğrula** (kontrol listesi):
   - Her zorunlu mekanik için: gerçekten çalışıyor mu? (ör. aksiyon → para artıyor mu, shop satın alma çarpanı uyguluyor mu, rebirth sıfırlayıp çarpan veriyor mu, DataStore save/load tutuyor mu)
   - Gerekirse `execute_luau` ile simüle et (oyuncu aksiyonunu tetikle, sonucu oku)
   - `screen_capture` ile görsel kanıt al
4. **Save/load döngüsü test et.** Değer set et → çıkış simüle → tekrar gir → değer korunuyor mu.
5. **Deterministik sistem testleri çalıştır.** RNG ağırlık sınırları, pity eşiği, craft/upgrade atomikliği, orbit açısı/çift-bazlı hit cadence, spawn sınırı/cap/owner, damage-tint eşikleri/reset, doğrusal stage unlock, rebirth reset-persist tablosu ve schema migration testleri.
6. **Abuse testleri çalıştır.** Yanlış type, NaN/∞, bilinmeyen ID, kapalı/sahte slot, sahte client temas/target/weapon pozisyonu/damage, kilitli stage zone bypass, cooldown bypass, paralel/tekrar istek ve RemoteEvent spam state'i değiştirmemeli; console error üretmemeli.
7. **Çoklu oyuncu ve kapasite testi çalıştır.** En az 2 client ile kişisel enemy spawn bütçesi/owner izolasyonu, eşzamanlı orbit combat, farklı stage unlock/görünürlük state'leri, craft/roll/rebirth ve profil izolasyonu. Başka oyuncunun düşmanı saldırı/weapon hasarı/ödül/body-block üretememeli. Ayrıca design spec'teki hedef MaxPlayers/NPC cap altında MicroProfiler/Stats bütçesini ölç. Solo Play bunu karşılamaz.
8. **Persistence seviyesini kaydet.** Mock test ile gerçek DataStore save/load testini ayır. Gerçek DataStore testi için ayrı test experience + Studio API erişimi hazır değilse ilgili kabul maddesini `BLOCKED_EXTERNAL` olarak işaretle; geçmiş sayma.
9. **Ağ koşullarını test et.** Mümkünse gecikme/paket kaybı altında combat, roll ve transaction tekrarlarını kontrol et.
10. **Play durdur.** `start_stop_play`.
11. **Kontrol listesini işaretle.** Her madde ✓ / ✗ / BLOCKED_EXTERNAL. Kritik ✗ varsa teslim YOK — BUILD_STUDIO'ya dön. BLOCKED_EXTERNAL varsa kullanıcıya gereken dış adımı açıkça ver.
12. **Test raporu yaz** → `agents/roblox-game-agent/outputs/`.
13. SELF_IMPROVE'a devret.

## Minimum Fight RNG Test Matrix

| ID | Test | Geçiş ölçütü |
|---|---|---|
| T01 | Fresh profile → ilk roll → ilk savaş | Başlangıç state'i doğru, soft-lock yok |
| T02A | Sürekli orbit ve server temas hasarı | Hedef yokken 1-4 silah eşit aralıklı döner; maksimum orbit hızı + izinli koşu per-segment substep ile vuruş kaybetmez; teleport/hitch root bütçesini aşınca koridor hasarı yok; death/respawn geri kurulur; cooldown map temiz; client temas/damage etkisiz |
| T02B | Oyuncu çevresi stage enemy spawn'ı | Bounded rejection sampling + floor raycast + overlap sonrası config halkası/clearance/stage sınırı korunur; owner+server cap aşılmaz, kilitli alana spawn yok; geçerli nokta yoksa tick atlanır; owner death/stage-exit/disconnect sonrası NPC ve cap state'i temizlenir |
| T02C | HP yüzdesine bağlı enemy kırmızı tonu | Aktif config start/full/maxBlend değerleri monoton ve formülde sabit gömülü değil; health bar kalır; çok parçalı NPC'nin her özgün `BasePart.Color` değeri pool/reuse sonrası geri gelir |
| T02D | Doğrusal karanlık stage → gold unlock | Yetersiz gold ve doğrudan N+2 sıfır mutasyon; yalnız N+1 tek atomik debit/cache ile açılır; eşzamanlı/tekrar istek tek debit; kişi-özel perde ve reconnect persistence doğru; server zone bypass ödül/spawn üretmez |
| T03 | Seed'li RNG sınırları + pity | Ağırlıklar geçerli, pity tam eşikte çalışır ve kaydolur |
| T04 | Inventory/craft yeterli-yetersiz-tekrar istek | Başarılı işlem tam debit+grant; başarısız işlem sıfır mutasyon |
| T04B | Yalnız common material veren worst-case RNG | Common XP + salvage/Forge Essence ile baseline upgrade/craft ve hedef süreli stage ilerlemesi mümkün |
| T05 | Weapon XP/cap/orbit slot+loadout + skill prerequisite | Fresh/Stage 2/Stage 3/ilk rebirth slot grant'leri doğru, kalıcı ve tekil; yalnız açık slotlarda sahip olunan benzersiz weapon'lar; damage doğru, etki rejoin'de katlanmaz |
| T06 | Rebirth cap altı/üstü + çift istek | Reset-persist tablosuyla birebir, bonus bir kez |
| T07 | Save → çıkış → tekrar giriş + shutdown | Tüm alanlar korunur, kayıp/dupe yok |
| T08 | 2 client kişisel spawn/orbit/farklı stage state'i + eşzamanlı işlem | Owner/spawn cap/profiller/görünürlük karışmaz; cross-player weapon/enemy damage, body-block, ödül veya çift ödül yok; bir client çıkınca ona ait NPC/cooldown bütçesi temizlenir |
| T08B | Hedef MaxPlayers + server NPC cap yük testi | Cap aşılmaz; AI/path tick'leri staggered; MicroProfiler/Stats design spec CPU/physics/network hedefini geçmez; cooldown/pool state uzun testte büyümez |
| T09 | Invalid type/ID/NaN/∞, sahte slot/temas/konum, teleport delta, gate bypass, remote spam | Console error 0; state/ödül değişmez; swept koridor hasarı yok; server ayakta |
| T10 | Gecikme/paket kaybı/server hitch | Server hit cadence doğru; ayrı root/dt discontinuity bütçesi ve per-segment bounded substep güvenli; orbit görseli yeniden hizalanır; çift işlem, kalıcı UI kilidi veya stage desync yok |

## Outputs
- `outputs/YYYY-MM-DD_roblox-game-agent_<oyun>_test.md` — kontrol listesi sonucu + console durumu + screenshot referansı.
- Geçti/kaldı kararı.

## Quality Bar
- Console runtime error 0.
- Zorunlu mekanik listesinde ✗ yok (hepsi canlı doğrulandı — "kod var" yetmez, "çalışıyor" lazım).
- Kritik abuse ve en az 2-client testleri geçti.
- Hedef MaxPlayers/NPC cap yük testinin MicroProfiler/Stats kanıtı design spec performans bütçesiyle karşılaştırıldı.
- T02A-T02D ekran/runtime kanıtları orbit sürekliliği, spawn güvenliği, tint eşikleri ve oyuncuya özel stage kilidini ayrı ayrı gösteriyor.
- Save/load gerçek DataStore ile doğrulanmadıysa mock sonucu gerçek persistence kanıtı gibi sunulmadı.

## Tools
- `start_stop_play`, `get_console_output`, `execute_luau`, `screen_capture`, `inspect_instance`

## Integration
- BUILD_STUDIO'dan gelir; hata varsa ona geri döner. Geçince SELF_IMPROVE'a gider.
