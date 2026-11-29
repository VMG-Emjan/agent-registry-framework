# Level Layout Checklists — Uzamsal Kalite Çıtası

Kalite ölçütü = **uzamsal kontrol listesi**. Bir teslim, türünün ZORUNLU uzam öğelerinin hepsi yerinde (✓) değilse kabul edilmez. "Bonus" öğeler kaliteyi yükseltir ama şart değil.

Bu dosya ANALYZE_LAYOUT ile beslenir: analiz sırasında popüler oyunlarda gözlenen yeni zorunlu uzam öğesi bulunursa buraya (journal önerisiyle) eklenir.

Uzam tasarımının altın kuralı: **oyuncu spawn'da doğduğunda ne yapacağını 3 saniyede anlamalı, ilerledikçe "bir sonraki hedef" hep görünür olmalı, hiçbir alan çıkışsız (dead-end) olmamalı.**

---

## TYCOON / SIMULATOR / RNG (pilot — Steroid Simulator RNG'ye kalibre)

Referans döngü: **spawn → ilk aksiyon (lift) → kazanç → roll → equip → daha güçlü → yeni zon açılır → tekrar**. Mekân bu döngüyü fiziksel olarak anlatmalı: ilerleme = mekânda ilerleme.

### Zorunlu (hepsi ✓ olmalı)
- [ ] **Net spawn noktası** — SpawnLocation, oyuncu doğar doğmaz ilk-aksiyon (lift platformu) görüş alanında. Sırtı duvara, yüzü hedefe.
- [ ] **Spawn → ilk-aksiyon yolu** — engelsiz, tek-yön belirsizliği yok; yeni oyuncu düşünmeden lift'e yürür. (funnel: geniş başla, hedefe daralt)
- [ ] **Merkezi aksiyon zonu (Gym / lift)** — dünyanın kalbi; en görünür, en erişilebilir yer. Diğer her şey buna göre konumlanır.
- [ ] **Roll zonu** — roll station'lar aksiyon zonundan görünür ve kısa yürüyüş mesafesinde (oyuncu para biriktirince "oraya gitmeliyim" belli olsun).
- [ ] **Rank-kapılı ilerleme (gate zinciri)** — güç/rank arttıkça açılan fiziksel bölgeler. Her gate: (a) görünür bariyer, (b) üstünde "X Strength/Rank gerek" etiketi, (c) arkasında görünür ödül/daha-iyi-zon (motivasyon). Gate açma **kodu game-agent'e devredilir**; level agent yalnız bariyer + etiket + zon yerleşimini kurar.
- [ ] **İlerleme ekseni (okunur yön)** — zonlar rastgele değil, artan güç yönünde sıralı dizilir (düz hat / spiral / yükselen kat). Oyuncu "ileri = daha güçlü" hissetmeli.
- [ ] **Plaka galeri / showcase** — 21-tier plaka kütüphanesinin sergilendiği alan (topladıkça/nadir buldukça görsel hedef). RNG oyununun vitrinini fiziksel gösterir.
- [ ] **Apex vitrin** — en nadir (Car/Truck/Mountain tier 19-21) için gösterişli, uzaktan görünen podyum/anıt (aspirasyonel hedef; "buna ulaşmak istiyorum").
- [ ] **Leaderboard konumu** — global sıralama board'u için görünür, uğrak bir duvar/direk (sosyal rekabet).
- [ ] **Geri-dönüş / dolaşım** — her zondan aksiyon zonuna dönüş yolu var; kimse sıkışmaz (dead-end 0). Uzaksa teleport pad.
- [ ] **Ölçek & çarpışma sağlığı** — yürüme yolları ≥8 stud geniş, tavan ≥15 stud (kamera sıkışmaz), gate/duvar CanCollide doğru, boşluğa düşülen delik yok.

### Bonus (kaliteyi yükseltir)
- [ ] Kamera-sightline anları — spawn'dan apex vitrin uzaktan görünür (aspirasyon kancası)
- [ ] Zon-bazlı görsel tema (renk/ışık) — ilerledikçe ortam "yükselir" (başlangıç sade → apex görkemli)
- [ ] Merkezi meydan / sosyal hub — oyuncuların toplandığı, boş-durma alanı
- [ ] Kısayol / teleport ağı — üst rank oyuncular hızlı dolaşır
- [ ] Codes/shop/daily NPC/stand konumları (kod game-agent'in; yeri bu agent'in)
- [ ] Dekoratif landmark'lar (yön bulma için görsel işaret noktaları)

### Anti-pattern (yapma)
- Spawn'da oyuncu ne yapacağını görmüyor (yön yok) → retention katili
- Dead-end zon (girdin, aksiyona dönüş yok) → sıkışma
- Gate arkası görünmüyor (ödül belli değil) → ilerleme motivasyonu ölür
- Dar/alçak koridor (kamera duvara girer) → ≥8 stud yol / ≥15 stud tavan
- Zonlar güç sırasına göre değil rastgele → "nereye gideceğim" kaybolur
- Apex ödül gizli/erişilmez görünür → aspirasyon yok
- Çalışan lift/roll/spawn'ı taşıyıp remote/kod referansını bozmak → **yalnız uzam ekle, mevcut çalışanı kırma**

### Ölçü referansı (Steroid Sim mevcut dünya)
- Zemin: 120×120 stud. Lift platformu: 16×16 (+neon kenar). Roll station: platform yanları x=∓14, z=−30. Plaka sırası: x-ekseni dizili, z=60. Oyuncu ~5 stud boy, walkspeed 16 → 120 stud'u ~7.5 sn'de geçer. Yeni zonları bu ölçekte planla (bir zon ~40-60 stud geniş rahat).

---

## POPÜLER OYUN TEARDOWN'LARI (tür eşleşen — dünya deseni)

> Teardown = kapalı-kaynak decompile DEĞİL; gözlemlenebilir dünya yerleşimi + dev blog/wiki/gameplay video turundan çıkarım. ANALYZE_LAYOUT bunları günceller.

### Weight Lifting Simulator (EN yakın eşleşme — aynı lift→strength→zon döngüsü)
- **Halka (ring) düzeni:** merkezde spawn/lift alanı, çevresinde **strength-gate'li konsantrik bölgeler** — her yeni ring daha yüksek strength ister, daha iyi lift objesi + daha görkemli tema.
- Gate = fiziksel bariyer + üstünde net "X Strength" etiketi; arkası görünür (bir sonraki ödül teşhirde).
- **Sat (sell) noktası** merkeze yakın, uğrak. Egg/pet zonu ayrı bölgede (bu oyunda = roll zonu karşılığı).
- **Ders:** ilerleme = merkezden dışa fiziksel yolculuk. "İleri = güçlü" mekânsal olarak apaçık.

### Muscle Legends
- **Kat/tema sıçramaları:** başlangıç sade gym → uzayda/altın adalarda üst zonlar. Görsel tema ilerledikçe dramatik yükselir (aspirasyon).
- **Arena/PvP alanı ayrı** — sosyal + güç-gösteri mekânı, ana grind'den izole ama görünür.
- Leaderboard direkleri spawn hub'ında merkezî.
- **Ders:** tema eskalasyonu = retention; üst zon görsel olarak "ödül" gibi hissettirir.

### Pet Simulator (RNG/egg mekaniği eşleşmesi)
- **Egg (roll) zonları güç-kapılı ve tema-kümeli** — her dünya bir tema, artan pahalı yumurtalar. RNG teşhiri = yumurta duvarları + nadir-pet vitrini.
- **Teleport hub** — dünyalar arası hızlı geçiş (büyük harita çözümü).
- Nadir/exclusive pet'ler görünür podyumda (aspirasyon).
- **Ders:** RNG oyununda **vitrin fiziksel olmalı** — nadir çıktıyı sergile, oyuncu "onu istiyorum" desin. → Steroid Sim'de apex plaka podyumu + galeri.

### Genel çıkarım (tür deseni)
1. **Merkez = ilk aksiyon** (lift/gym), her şey ona göre.
2. **İlerleme = mekânsal** — gate'li zonlar artan güç yönünde (halka veya hat).
3. **RNG vitrini fiziksel** — nadir ödül teşhirde = aspirasyon motoru.
4. **Tema eskalasyonu** — başlangıç sade, üst zon görkemli.
5. **Hub sosyaldir** — leaderboard + sat/roll + toplanma merkezî ve uğrak.
6. **Dolaşım akıcı** — teleport/geniş yol, dead-end yok.

---

## Diğer türler (henüz kalibre değil — eklenecek)

### OBBY / PARKOUR
Zorunlu iskelet: checkpoint zinciri (görünür, sıralı) · zorluk eğrisi (kolay→zor mekânsal) · kill-brick + net respawn · win zone (görkemli, uzaktan görünür) · yan-yol/kısayol dengesi.

### PvP / ARENA
Zorunlu iskelet: simetrik spawn dengesi · cover/sightline dengesi (tek taraf avantajı yok) · lane + choke point okunur · geri-spawn güvenli zon · harita merkezi çekim noktası (kaynak/objektif).
