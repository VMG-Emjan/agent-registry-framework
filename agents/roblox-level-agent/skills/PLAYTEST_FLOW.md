# Skill: PLAYTEST_FLOW

## Purpose
Kurulan bölgeyi **akış** açısından doğrulamak — spawn→ilk-aksiyon yolu, gate erişimi, dolaşım, dead-end taraması, ölçek/çarpışma sağlığı. Mekanik/kod test etmez (o game-agent'in PLAYTEST_VERIFY'ı); bu skill uzamı test eder.

## Serves Goals
- Akış doğruluğu (%100 akış-test geçen teslim)

## Inputs
- Kurulu bölge (Workspace/Level/<Zon>)
- Onaylı design.md (beklenen akış anlatısı — kontrol referansı)
- Zorunlu uzam öğe listesi

## Process
1. `start_stop_play` ile Play'e gir (veya Studio kamera ile dolaş).
2. **Spawn testi:** oyuncu doğduğunda ilk-aksiyon (lift) görüş alanında mı? Yön belirsizliği var mı? `character_navigation`/kamera ile spawn→lift yürünür mü (engel yok)?
3. **Gate/zon erişim testi:** her gate görünür mü, etiketi okunur mu, arkasındaki ödül/zon görünür mü? (Açma kodu game-agent'te olduğu için burada "kod açılıyor mu" değil, "yerleşim doğru mu, oyuncu ne yapacağını anlıyor mu" test edilir.)
4. **Dead-end taraması:** her zona gir, aksiyon zonuna dönüş yolu var mı? Sıkışılan/çıkışsız yer var mı?
5. **Ölçek/çarpışma sağlığı:** yollar ≥8 stud geniş mi, tavan ≥15 stud mi (kamera duvara girmiyor), boşluğa düşülen delik yok, gate/duvar CanCollide doğru.
6. **Zorunlu öğe ✓/✗ tablosu** doldur — her madde fiziksel yerinde ve erişilebilir mi. ✗ varsa → BUILD_LAYOUT'a dön, düzelt, tekrar test.
7. `screen_capture` ile birkaç açı yakala (spawn görünümü, apex sightline, gate) — rapora ekle. (screen_capture timeout verirse: kullanıcıdan gözle doğrulama iste — asset-manifest'te bilinen tuzak.)
8. `get_console_output` — yerleşimden kaynaklı hata var mı.

## Outputs
- `outputs/YYYY-MM-DD_roblox-level-agent_<bolge>_flowtest.md`: akış-test tablosu (spawn/gate/dead-end/ölçek), zorunlu-öğe ✓/✗, ekran görüntüleri, bulunan sorunlar + düzeltmeler.
- ✗ varsa BUILD'e geri sinyal; hepsi ✓ ise SELF_IMPROVE'a teslim sinyali.

## Quality Bar
- Dead-end 0 (her zonun çıkışı doğrulandı).
- Spawn→ilk-aksiyon engelsiz ve yönü net.
- Her gate görünür + etiketli + ardılı görünür.
- Ölçek/çarpışma sağlıklı (yol/tavan/delik kontrol edildi).
- Zorunlu öğe tablosunda hepsi ✓ (✗ ile teslim yok).

## Tools
- Roblox_Studio MCP: `start_stop_play`, `character_navigation`, `screen_capture`, `inspect_instance`, `get_console_output`

## Integration
- BUILD_LAYOUT'tan gelir; ✗ varsa ona döner (döngü), ✓ ise SELF_IMPROVE'a gider.
