# Genre Mechanic Checklists — Kalite Çıtası

Kalite ölçütü = **mekanik kontrol listesi**. Bir teslim, türünün ZORUNLU mekaniklerinin hepsi kurulu (✓) değilse kabul edilmez. "Bonus" mekanikler puanı yükseltir ama şart değil.

Bu dosya ANALYZE_GENRE ile beslenir: analiz sırasında popüler oyunlarda gözlenen yeni zorunlu mekanik bulunursa buraya (journal önerisiyle) eklenir.

---

## SIMULATOR (pilot — kalibre)

Referans döngü: **aksiyon → para → upgrade → daha hızlı para → rebirth → kalıcı çarpan**.

### Zorunlu (hepsi ✓ olmalı)
- [ ] **leaderstats** — oyuncuya bağlı para/sayaç değeri (Players.PlayerAdded → leaderstats folder)
- [ ] **Core aksiyon → kazanç** — tıkla/topla/vur → para artışı (server-authoritative, RemoteEvent)
- [ ] **Görsel/işitsel feedback** — aksiyonda sayı-popup + ses + particle (yoksa oyun "ölü" hisseder)
- [ ] **Shop / upgrade** — para harca → çarpan/hız artışı (en az 1 satın alınabilir upgrade hattı)
- [ ] **Rebirth / prestige** — ilerlemeyi sıfırla → kalıcı çarpan (uzun-vadeli hedef)
- [ ] **DataStore persistence** — para + upgrade + rebirth kaydı (PlayerRemoving + BindToClose)
- [ ] **Leaderboard** — global (OrderedDataStore) veya en az sunucu-içi sıralama
- [ ] **Progression gate / zone** — para/güç arttıkça açılan alan veya araç (ilerleme hissi)

### Bonus (kaliteyi yükseltir)
- [ ] Pet/companion sistemi (çarpan kaynağı)
- [ ] Günlük ödül / login streak
- [ ] Gamepass / dev product kancası (monetizasyon iskeleti — satış YOK, sadece yapı)
- [ ] Codes sistemi (promo kod → ödül)
- [ ] Trail/efekt kozmetikleri

### Anti-pattern (yapma)
- Client-side para hesabı (exploit'e açık) → server-authoritative zorunlu
- Feedback'siz tıklama (retention katili)
- DataStore'u her tıklamada yazmak (throttle limiti) → periyodik + çıkışta yaz

---

## COMBAT RNG SIMULATOR / FIGHT RNG (kalibre)

Referans döngü: **materyal roll → sürekli orbit eden silahlarla oyuncunun çevresine spawn olan stage düşmanlarını yen → XP/gold/crystal kazan → silah craft/upgrade/orbit loadout + pasif node aç → gold ile doğrusal sıradaki karanlık stage'i aç → level cap → rebirth → kalıcı bonusla tekrar**.

### Tasarım kararları (onayda kilitlenir)
- Gold varsayılan sink: stage açma + seçili upgrade maliyetleri.
- Crystal varsayılan sink: pasif yetenek ağacı.
- Material varsayılan sink: weapon craft + weapon XP/upgrade.
- Material hard gate değildir: her material XP/salvage değeri taşır; progression tariflerinde garantili/Forge Essence alternatifi bulunur.
- Combat kimliği: takılı silahlar kesintisiz orbit eder ve otomatik temas hasarı verir; manuel attack remote'u yoktur.
- Stage kimliği: alanlar tek aks üzerinde `N → N+1` ilerler; yalnız sıradaki karanlık stage gold ile açılır.
- Enemy feedback: kaybedilen HP yüzdesi arttıkça model config eşiklerine göre kademeli kırmızılaşır; health bar ayrıca kalır.
- XP: player level ve rebirth şartı.
- Rebirth reset/persist tablosu açık olmalı. Başlangıç önerisi: level/XP, gold ve stage sıfırlanır; rebirth, crystal, materyal, silah ve pasif node kalır. İnsan onayı olmadan kesinleştirme.

### Zorunlu (hepsi ✓ olmalı)

#### Başlangıç ve core loop
- [ ] **Fresh profile güvenliği** — Stage 1, başlangıç silahı/yumruk ve ilk roll erişimi; soft-lock yok.
- [ ] **Çift loop bağlantısı** — combat ödülü roll/craft'i, craft/upgrade ise combat/stage ilerlemesini somut biçimde besler.
- [ ] **UI feedback** — hit, kill, reward, rarity, craft, upgrade, node, stage ve rebirth için anlaşılır feedback.

#### Combat ve canavarlar
- [ ] **Kesintisiz çoklu orbit** — canlı karakterde hedef olmasa da çalışan 1-4 açık/takılı slot, çember üzerinde eşit açısal aralık, config tabanlı radius/angular speed, death/respawn cleanup ve client'ta akıcı interpolation.
- [ ] **Server-authoritative orbit combat** — server kendi zamanı, player root, kayıtlı loadout ve düşman state'iyle weapon pozisyonu/teması örnekler; client `Touched`, target, weapon pozisyonu veya damage göndermez.
- [ ] **Swept temas testi** — önceki-current weapon konumu arasındaki segment/capsule enemy hit volume ile test edilir; tick arası hareket küçük hedefi atlayamaz ve adaylar owner+stage listesiyle sınırlandırılır.
- [ ] **Discontinuity + substep ayrımı** — finite root/stage sanity ve ayrı `dt + approvedWalkSpeed tabanlı root movement` bütçesi teleport/respawn/hitch'i resetler; geçerli normal weapon sweep'i per-segment uzunlukla bounded substep edilir ve toplam sweep eşiğiyle yanlışlıkla iptal edilmez.
- [ ] **Çift bazlı hit cadence** — aynı weapon-enemy çifti config cooldown'u dolmadan tekrar vurmaz; FPS/latency tek teması çoklu hasara çeviremez.
- [ ] **Cooldown lifecycle** — hit cache `LifeId + weaponInstanceId/slot` ile sınırlıdır; death/despawn/pool/unequip/player death/leave/stage-exit cleanup ve TTL sweep'i vardır.
- [ ] **Oyuncu çevresi güvenli spawn** — stage region içinde bounded rejection sampling + floor raycast + overlap + son halka/clearance kontrolü yapılır; geçerli nokta yoksa tick atlanır, boundary clamp kullanılmaz.
- [ ] **Spawn ölçek bütçesi** — player cap yanında server-wide NPC cap, hedef MaxPlayers, pooling/staggered AI ve maksimum oyunculu MicroProfiler/Stats kabul bütçesi tanımlıdır.
- [ ] **Kişisel owner izolasyonu** — her düşmanda owner/stage/life ID bulunur; NPC assembly server-owned'dır; weapon ve enemy saldırısı yalnız owner'ı etkiler; başka oyuncu hasar/ödül/body-block yaşayamaz; ölüm, stage çıkışı ve disconnect cleanup yapar.
- [ ] **Yüzdelik kırmızı tint** — `1 - Health/MaxHealth` oranı doğrulanmış config start/full/maxBlend eşiklerine monoton map edilir; formül sabit yüzde gömmez, health bar korunur ve pooled çok parçalı modelde her `BasePart.Color` resetlenir.
- [ ] **Stage monster config** — her stage için HP, damage, respawn, XP/gold/crystal ve drop parametreleri config'te.
- [ ] **Tek ölüm/tek ödül** — aynı NPC ölümü tekrar veya paralel istekle ikinci ödül üretmez.
- [ ] **Multiplayer sahiplik kuralı** — MVP kişisel spawn modelinde yalnız owner damage/ödül alır; ileride shared NPC eklenirse kill-credit ayrıca tasarlanır.

#### Material roll, luck ve pity
- [ ] **Material catalog** — sabit ID, rarity, base weight, material XP, kullanım alanı ve görsel referans.
- [ ] **Boş roll yok** — her material weapon XP, craft veya salvage açısından yararlı.
- [ ] **Materyal özgürlüğü** — stage/rebirth ve ana progression tek bir material ID/rarity'ye bağlanmaz.
- [ ] **Fallback dönüşümü** — fazla/istenmeyen material, sabit config oranıyla Forge Essence'a çevrilebilir.
- [ ] **Yeni kilit üretme** — Forge Essence ayrı zorunlu grind değildir; recipe material veya Essence karışımını kabul eder ve Essence-only gate yoktur.
- [ ] **Garantili güç tabanı** — başarılı ilk gold stage unlock transaction'ı tek garantili material/Essence cache'i verir; cache unlock şartı değildir ve tekrar istek ikinci ödül üretmez.
- [ ] **Server RNG** — sonucu server kesinleştirir; client yalnız animasyon/feedback gösterir.
- [ ] **Luck formülü** — stage, rebirth ve node bonusları server'da hesaplanır; ağırlıklar normalize, sonuçlar sınırlandırılmış.
- [ ] **Roll cooldown** — server uygular; hız node'ları onaylı minimum cooldown altına inmez.
- [ ] **Pity** — soft/hard eşik, reset rarity'si ve sayaç kapsamı açık; pity state kaydedilir.
- [ ] **MVP etik sınırı** — Robux karşılığı rastgele roll MVP kapsamında yok; eklenirse ayrı ürün/hukuk incelemesi gerekir.

#### Inventory, craft ve silah
- [ ] **Material inventory** — stack'ler server-owned; bilinmeyen ID, negatif/NaN/∞, overflow ve yetersiz miktar reddedilir.
- [ ] **Craft recipe config** — recipe ID, girdiler, çıktı ve açılma şartı config'te.
- [ ] **Progression recipe alternatifi** — zorunlu tariflerde eksik material Forge Essence veya garantili common yoluyla tamamlanabilir.
- [ ] **Atomik craft** — debit + grant tek transaction; tekrar istek dupe üretmez.
- [ ] **Weapon progression** — baseDamage, level, XP, cap ve multiplier formülü tanımlı; material XP bir kez tüketilir.
- [ ] **Orbit loadout doğrulaması** — yalnız sahip olunan benzersiz weapon instance'ları açık slotlara takılır; aynı silah iki slota konamaz ve damage server weapon verisinden türetilir.
- [ ] **Slot progression** — Fresh 1, Stage 2 ilk unlock 2, Stage 3 ilk unlock 3, ilk rebirth 4 slot; grant kalıcı/cap'li/idempotent ve materialsizdir.

#### Skill tree ve UI
- [ ] **Beş sekme** — Resources, Swords/Weapons, Rolls, Craft ve Player gerçek node içerir; placeholder kalmaz.
- [ ] **Node sözleşmesi** — sabit ID, prerequisite, rank cap, currency/cost ve etki config'te.
- [ ] **Server purchase** — prerequisite, rank ve bakiye server'da doğrulanır.
- [ ] **Idempotent effect** — etkiler kayıtlı rank'lardan yeniden hesaplanır; rejoin/rebirth sonrası katlanmaz.
- [ ] **İstenen UI davranışları** — sol sekme geçişi, hover tooltip, gold ve rebirth görünürlüğü çalışır.

#### Stage, ekonomi ve rebirth
- [ ] **Doğrusal stage progression** — Stage 1 açık; stage modülleri tek aks üzerindedir ve atomik tek gold ödemesiyle yalnız `HighestUnlockedStage + 1` açılır.
- [ ] **Oyuncuya özel karanlık kapı** — sıradaki kilitli alan local siyah/karanlık perde, stage etiketi ve gold maliyeti gösterir; global `Lighting` kullanılmaz.
- [ ] **Server gate bypass koruması** — local perde/collision güvenlik değildir; server zone erişimini reddeder, kilitli oyuncuyu son açık güvenli noktaya döndürür ve spawn/ödül vermez.
- [ ] **Server stage state** — düşman, ödül ve rarity bonusu client iddiasından değil server profilinden gelir.
- [ ] **Rebirth gate** — level cap server'da doğrulanır; spam/çift tıklama tek rebirth verir.
- [ ] **Reset/persist tablosu** — bütün profil alanları için reset/kalır davranışı test edilebilir biçimde yazılmış.
- [ ] **Monoton multiplier** — XP/gold/luck bonusu konfigüre edilebilir, üst sınır kontrollü ve geriye düşmez.
- [ ] **Source/sink dengesi** — her currency'nin en az bir source ve sink'i; 10/30/60 dakikalık progression hedefleri var.

#### Persistence ve güvenlik
- [ ] **Versioned profile** — level/XP, gold, crystal, rebirth, stage, pity, materials, weapons, `EquippedWeaponIds`, açık orbit slotları ve skill ranks schema version ile kaydedilir.
- [ ] **Migration + load safety** — eski veri migrate edilir; load başarısızsa boş profil ile eski verinin üstüne yazılmaz.
- [ ] **Session/transaction safety** — double-join, disconnect, shutdown ve tekrar istek item/para çoğaltmaz.
- [ ] **Remote boundary** — her remote type, value, context, sahiplik, mesafe, cooldown ve rate-limit doğrular.

### Minimum test kapısı
- [ ] Fresh profile ve ilk core loop
- [ ] Hedefsiz durumda da sürekli orbit, swept server temas cadence'i, death/respawn yeniden kurulum ve sahte client temas/damage reddi
- [ ] Rejection-sampled güvenli spawn halkası, owner/server cap, server-owned NPC, collision izolasyonu ve lifecycle cleanup
- [ ] Hasar yüzdesi kırmızı tint eşikleri + base color pool/reset
- [ ] Doğrusal karanlık stage, atomik gold unlock ve server bypass koruması
- [ ] RNG sınırları + pity eşiği + persistence
- [ ] Inventory/craft atomikliği
- [ ] Worst-case RNG: yalnız common material ile baseline craft/upgrade ve hedef süreli stage ilerlemesi
- [ ] Weapon upgrade/orbit loadout + skill prerequisite/idempotency
- [ ] Rebirth reset/persist + çift istek
- [ ] Save/load + shutdown (mock ve gerçek DataStore sonucu ayrı)
- [ ] En az 2-client kişisel spawn/orbit combat/owner/profil izolasyonu
- [ ] Invalid type/ID/NaN/∞/remote spam abuse testi
- [ ] Mümkünse gecikme/paket kaybı testi

### Bonus
- [ ] Global leaderboard
- [ ] Daily reward/login streak
- [ ] Codes sistemi
- [ ] Quest/achievement
- [ ] Kozmetik trail/aura

### Anti-pattern (yapma)
- Client'ın damage, rarity, cost, reward veya currency delta söylemesine güvenmek.
- Client `Touched`, client-reported weapon pozisyonu veya per-frame remote ile orbit hasarı üretmek.
- Teleport/respawn/hitch discontinuity'sini önceki konuma bağlayıp dev swept hasar koridoru üretmek.
- Düşmanı oyuncunun tam içine, açık stage sınırı dışına, kilitli kapının arkasına veya capsiz spawn etmek.
- Kişisel NPC'yi cliente network-owned bırakmak, başka oyuncuya saldırmasına/çarpmasına izin vermek veya enemy attack damage'ini `Touched` ile vermek.
- Oyuncuya özel stage state'i için global `Lighting` değiştirmek ya da yalnız local collision'ı güvenlik saymak.
- Damage tint uygulanırken modelin base color'ını kaybetmek ve pooled düşmanı kırmızı halde yeniden kullanmak.
- Pity/luck formülünü UI metninden ayrı bir gizli formülle çalıştırmak.
- Stage/rebirth veya zorunlu progression weapon'ını tek bir rastgele rare material drop'una bağlamak.
- Common material'ı ileride hiçbir işe yaramayan çöp drop'a dönüştürmek.
- Craft/upgrade'de önce grant edip sonra debit yapmak veya tekrar isteği idempotent işlememek.
- Data load başarısızken boş profili kaydedip eski veriyi ezmek.
- Solo Play sonucunu multiplayer veya gerçek persistence kanıtı saymak.

---

## Diğer türler (henüz kalibre değil — eklenecek)

### OBBY
Zorunlu iskelet: checkpoint (SpawnLocation zinciri) · kill-brick + respawn · timer/stage sayacı · leaderboard (stage) · win zone.

### TYCOON
Zorunlu iskelet: dropper → conveyor → collector → para · satın-alınabilir bölüm butonları · para leaderstats · DataStore (sahip olunan bölümler) · claim/ownership sistemi.

### TOWER / ROUND-BASED
Zorunlu iskelet: round state machine (lobby→wave→sonuç) · enemy spawn + AI (pathfinding) · zorluk eğrisi · oyuncu HP/ölüm · round ödülü.

> Bir tür kurulmadan önce bu bölümü "Zorunlu (hepsi ✓)" formatına genişlet. ANALYZE_GENRE bunu yapar.
