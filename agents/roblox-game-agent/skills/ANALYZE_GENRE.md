# Skill: ANALYZE_GENRE

## Purpose
Kurmadan önce, istenen oyunun türündeki popüler oyunları analiz edip zorunlu mekanik kalite çıtasını netleştir.

## Serves Goals
- Kalite çıtası (%100 mekanik tamlığı)
- Analiz zorunluluğu (analiz olmadan tasarım yok)

## Inputs
- İnsan isteği (oyun konsepti) + varsa referans oyun adı/link
- PROJECT_INTAKE çıktısı (normalize edilmiş brief, çelişkiler, açık kararlar)
- `reference/GENRE_CHECKLISTS.md` — tür bazlı mevcut çıta
- WebSearch — dev blog, wiki, Roblox chart, gameplay video/analiz
- `search_asset` — marketplace'te ilgili kit/model referansı
- `MEMORY.md` — geçmiş analiz dersleri

## Process
1. **Türü belirle.** İstek hangi türe düşer (simulator/combat-RNG simulator/tycoon/obby/tower)? Hibritse birincil ve ikincil loop'u ayrı yaz; belirsizse insana sor.
2. **Referans oyunları topla.** 3 kaynaktan:
   - Web: türün en popüler 3-5 oyunu + core loop / retention / neden tuttuğu (WebSearch)
   - Marketplace: `search_asset` ile hazır kit/model (kalite referansı, lisans not et)
   - İnsan referansı: verilmişse önce onu incele
3. **Core loop çıkar.** Aksiyon → ödül → harcama → ilerleme döngüsünü tek diyagramda yaz. Combat-RNG için savaş loop'u ile roll/craft loop'unu ve birbirlerini nasıl beslediklerini ayrı göster.
4. **Zorunlu mekanikleri eşle.** `GENRE_CHECKLISTS.md`'deki listeyle karşılaştır. Popüler oyunlarda gözlenip listede olmayan zorunlu mekanik varsa → journal önerisiyle çıtaya ekle.
5. **Minimum kalite tanımını yaz.** "Bu oyun popüler kalitede sayılması için şu mekaniklerin hepsi ✓ olmalı" listesi.
6. Çıktıyı DESIGN_SPEC'e devret.

## Outputs
- Analiz bölümü (design dokümanının 1. yarısı): referans oyunlar, core loop, zorunlu mekanik listesi, boşluk analizi.
- Yeni zorunlu mekanik bulunduysa: journal girişi (çıta güncelleme önerisi).

## Quality Bar
- En az 3 referans kaynağı (web + marketplace + varsa insan ref).
- Kaynakların erişim tarihi ve kanıt seviyesi yazılmalı; popülerlik veya retention iddiası kanıtsız kesinlik gibi sunulmamalı.
- Core loop tek cümle/diyagramla ifade edilebilir olmalı.
- Zorunlu mekanik listesi somut ve doğrulanabilir (her madde Studio'da "var/yok" diye kontrol edilebilir).
- Decompile YOK — yalnız gözlemlenebilir/yayınlanmış bilgi.

## Tools
- WebSearch (dış araştırma)
- `search_asset` (marketplace referans)

## Integration
- PROJECT_INTAKE'tan beslenir; çıktısı DESIGN_SPEC'in girdisidir. Intake ve analiz olmadan DESIGN_SPEC çalışmaz (hard gate).
