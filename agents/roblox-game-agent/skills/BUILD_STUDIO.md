# Skill: BUILD_STUDIO

## Purpose
Onaylı tasarım dokümanını canlı Roblox Studio'da uygula — script yaz, Instance kur, sistem bağla.

## Serves Goals
- Çalışırlık (test-geçen teslim)

## Precondition (HARD GATE)
DESIGN_SPEC onayı ve Project Lock tamamlanmadan ÇALIŞTIRILMAZ. Onay yoksa, hedef alanlarından biri eksikse veya aktif Studio kilitle uyuşmuyorsa dur, insana dön.

## Inputs
- Onaylı `..._design.md` (veri modeli + script planı + mekanik listesi)
- Project Lock (repo, `default.project.json`, place adı/kimliği, aktif Studio, doğruluk modeli)
- Roblox_Studio MCP (aktif Studio)

## Process
1. **Project Lock doğrula.** Yerel repo ve `default.project.json` gerçekten var mı; yeni proje eski repo/Place ile karışmış mı kontrol et.
2. **Aktif Studio doğrula.** `list_roblox_studios` → doğru Place aktif mi? Farklıysa otomatik yazma yapma; kullanıcıya bildir ve doğru oturumu seçtir.
3. **Mevcut sahneyi oku.** `search_game_tree` — çakışma/var olan yapı kontrolü. Temiz proje beklentisi sağlanmıyorsa dur.
4. **Kaynak doğruluk modelini uygula.** `ROJO_SOURCE` ise kalıcı script/module değişikliklerini yerel repoya yaz ve Studio'yu senkronize et; `STUDIO_ONLY` yalnız açıkça onaylandıysa kullanılabilir.
5. **İskeleti kur.** Tasarımın script planına göre:
   - `execute_luau` ile klasör/Instance yapısı (ReplicatedStorage RemoteEvents, ServerScriptService klasörleri)
   - `multi_edit` / script yazımı ile server + client script'ler
6. **Sistemleri türe göre bağımlılık sırasıyla bağla.** Fight RNG için:
   `config/schema → profile/remotes/security → roll/pity/inventory → craft/weapon/orbit loadout → doğrusal stage sınırları + kişisel karanlık kapı → kişisel enemy spawn → server orbit combat + health/tint/rewards → skill tree → rebirth → UI/feedback → persistence`.
   - Combat server tick'i `workspace:GetServerTimeNow()` ile weapon orbit konumlarını üretmeli; önceki-current konum arasında swept segment/capsule temas testi yapmalı; client `Touched`, hedef, damage veya per-frame weapon pozisyonu göndermemeli.
   - Orbit canlı karakterde hedef olmasa da kesintisiz çalışmalı; death cleanup ve respawn sonrası loadout'tan yeniden kurulum açık olmalı.
   - Açık slot aralığı, weapon sahipliği ve aynı instance'ın yalnız bir slotta bulunması server'da doğrulanmalı.
   - Client yalnız orbit modellerini interpolate etmeli; görsel parçalar `CanCollide/CanTouch/CanQuery=false` olmalı ve server hasarıyla drift olduğunda client yeniden hizalanmalı.
   - Büyük teleport/hitch swept koridoru oluşturmamalı: önce `dt` ve `approvedWalkSpeed × dt × tolerance + slack` root bütçesi doğrulanmalı; aşım/respawn discontinuity reset ve o aralık hasarsız olmalı. Geçerli normal weapon sweep'i ayrı per-segment uzunlukla `ceil(length/segment)` bounded substep edilmeli; tek toplam sweep limiti normal koşu + maksimum orbit hızını iptal etmemeli.
   - Spawn noktası stage region içinde bounded rejection sampling + floor raycast + overlap + son halka/clearance doğrulamasından geçmeli; boundary clamp yapılmamalı. Owner active cap ve server-wide cap doluysa tick atlanmalı. Her NPC `OwnerUserId`, `StageId`, `LifeId` taşımalı; death/stage-exit/disconnect cleanup zorunlu.
   - NPC assembly network ownership server'a alınmalı (`SetNetworkOwner(nil)`); kişisel karakter root verisi finite CFrame/stage/movement sanity kontrolünden geçmeden ekonomi hasarı üretmemeli.
   - Weapon ve enemy saldırısı yalnız owner'ı etkileyip server'da mesafe/cooldown ile çözülmeli; enemy attack `Touched` kullanmamalı. Collision group'lar başka oyuncunun kişisel NPC'yi itmesini/body-block yaşamasını ve gereksiz NPC-NPC çarpışmasını engellemeli.
   - Hedef MaxPlayers, player/server NPC cap, pooling, gereksiz Humanoid state kapatma ve staggered AI/path bütçesi config + kodda uygulanmalı; PLAYTEST için MicroProfiler/Stats ölçüm noktaları bırakılmalı.
   - Per-weapon/enemy cooldown kayıtları `LifeId` ile anahtarlanmalı; death/despawn/unequip/player death/leave/stage-exit sırasında silinmeli ve sınırlı TTL sweep'i bulunmalı.
   - Enemy modelindeki her `BasePart.Color` ayrı kaydedilmeli; `1 - Health/MaxHealth` kırmızı tint'i ve pool/reset sırasında parça-bazlı geri yükleme kurulmalı. `DamageRatio` yalnız HP değiştiğinde server-owned attribute/state olarak güncellenmeli; combat tick başına remote gönderilmemeli.
   - Stage modülleri tek aks üzerinde olmalı; local karanlık perde/global olmayan visibility ile server zone bypass koruması birlikte uygulanmalı.
7. **Her sistemden sonra `get_console_output`** — hata varsa hemen düzelt, sonraki sisteme geçme.
8. **Kaynak senkronunu doğrula.** Studio'daki kalıcı scriptlerin repo karşılığı olmalı; live-only farkları teslimden önce kapat.
9. Bitince PLAYTEST_VERIFY'a devret.

## Outputs
- Canlı Studio'da kurulu oyun sistemleri.
- Kurulum notu (hangi script nereye, hangi Instance eklendi) — test raporuna girecek.

## Quality Bar
- Server-authoritative (para/ilerleme client'ta hesaplanmaz).
- Combat, spawn ownership, stage access, roll/pity, inventory ve transaction sonuçları server-authoritative; bütün remotes type/value/context/rate-limit doğrulamalı.
- Orbit combat için manuel attack/per-frame position remote'u yok; damage cadence server testinde doğrulanmış.
- Kilitli stage'in karanlık görünümü oyuncuya özel; global `Lighting` ilerleme state'i için kullanılmıyor ve local bypass server'da ödül/spawn üretmiyor.
- Her script eklendikten sonra console temiz (kırmızı hata yok).
- Tasarım dokümanındaki her zorunlu mekanik karşı bir kod/Instance mevcut.
- DataStore yazımı throttle-güvenli (her aksiyonda değil).
- Rojo kaynak modelinde kalıcı Studio/repo drift'i 0.

## Tools
- `execute_luau` — Instance kurma, hızlı mantık
- `multi_edit` / `script_read` — script yaz/oku
- `inspect_instance` — property doğrula
- `get_console_output` — hata yakala
- `search_asset` / `insert_asset` — gerekli hazır model (onaylı ise)

## Integration
- PROJECT_INTAKE Project Lock'u ve DESIGN_SPEC onayı tamamlandıktan sonra çalışır. Çıktısı PLAYTEST_VERIFY'a gider.
