# Skill: ANALYZE_LAYOUT

## Purpose
İstenen bölge/dünya için, aynı türdeki popüler Roblox oyunlarının dünya yerleşimini analiz edip zorunlu uzamsal kalite çıtasını çıkarmak (veya mevcut çıtayı doğrulamak).

## Serves Goals
- Uzamsal kalite çıtası (%100 öğe tamlığı)
- Analiz zorunluluğu (analiz atlanmış kurulum = 0)

## Inputs
- İnsan isteği (hangi bölge: tüm hub / tek zon / gate zinciri)
- `reference/LEVEL_CHECKLISTS.md` — tür çıtası + mevcut teardown'lar
- Oyun repo `STEROID-RPG`: mevcut dünya, config'ten zon/rank sayısı, `docs/ASSET_MANIFEST.md`
- WebSearch — popüler tür-oyunlarının dünya turu (dev blog, wiki, gameplay video)
- Studio (canlı) — mevcut Part'lar, ölçekler (`search_game_tree`, `inspect_instance`)

## Process
1. İsteği türe ve kapsama oturt (tycoon/sim/RNG · tam hub mı, tek zon mu?). Belirsizse insana sor, devam etme.
2. `LEVEL_CHECKLISTS.md`'de bu türün çıtası "hepsi ✓" formatında mı bak. Değilse/eksikse genişlet.
3. En az 2 tür-eşleşen popüler oyunun dünya desenini araştır (Weight Lifting Sim, Muscle Legends, Pet Sim öncelik — zaten teardown'da; yeni istekte 1-2 taze örnek). Şunları çıkar: spawn→ilk-aksiyon akışı, gate/zon düzeni, RNG/ödül vitrini, tema eskalasyonu, dolaşım/teleport, leaderboard konumu.
4. Yeni zorunlu uzam öğesi gözlemlediysen → `LEVEL_CHECKLISTS.md`'ye ekle + journal notu.
5. Mevcut Studio dünyasını OKU: hangi Part'lar var, ölçekleri ne, yeni bölge nereye oturur, çakışma var mı.
6. Çıktı: bu istek için geçerli **zorunlu uzam öğeleri listesi** + **ölçü referansı** (stud cinsinden) + **2+ referans oyundan alınan desen notu**.

## Outputs
- DESIGN_LAYOUT'a giden analiz bloğu: zorunlu öğe listesi (✓ takip edilecek), ölçek referansı, referans-oyun desenleri.
- `LEVEL_CHECKLISTS.md` güncellemesi (yeni öğe bulunduysa) + journal.

## Quality Bar
- En az 2 tür-eşleşen oyun deseni referans alınmış (kanıt: hangi oyun, hangi desen).
- Zorunlu öğe listesi `LEVEL_CHECKLISTS.md`'nin ilgili tür bloğunun tamamını kapsıyor.
- Ölçü referansı gerçek — mevcut dünyadan `inspect_instance` ile okunmuş, uydurma değil.

## Tools
- WebSearch (dünya turu araştırma)
- Roblox_Studio MCP: `search_game_tree`, `inspect_instance` (mevcut ölçek okuma)
- Repo okuma (config'ten zon/rank sayısı)

## Integration
- DESIGN_LAYOUT'u besler: çıkardığı zorunlu öğe listesi ASCII eskizin kontrol listesi olur.
- Analiz olmadan DESIGN_LAYOUT çalışmaz (HEARTBEAT sıra zorunlu).
