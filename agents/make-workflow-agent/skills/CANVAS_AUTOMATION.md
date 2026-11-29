# Skill: Canvas Otomasyon (Playwright)

## Purpose
Make.com senaryo editörünü Playwright MCP ile güvenilir sürmek için canlı testte doğrulanmış mekanik kurallar. Make API/MCP olmadığından tüm build/test/aktivasyon bu mekanikle yürür.

## Serves Goals
- Güvenli çalışma: onaysız dış değişiklik 0
- Tasarım kalitesi: bloklayıcı hatasız doğrulama ≥ %95
- Modül doğruluğu: %100

## Kaynak
2026-07-01 canlı test (eu1.make.com, Org <ORG_ID>, Free plan). Bulgular MEMORY.md ve BROWSER_RESEARCH.md ile senkron.

## Golden Rules (doğrulanmış)

### 1. Arama = `slowly: true`
App/modül arama kutusuna yazarken **daima** `browser_type` + `slowly: true`.
- Toplu `.fill()` değeri kutuya yazar ama arama handler'ını tetiklemez → liste filtrelenmez, starred apps'te kalır.
- `slowly: true` = `pressSequentially`, karakter-karakter → filtre çalışır.
- Bu kural Make'in tüm canlı-arama kutuları için varsayılır (app picker, scenario list search).

### 2. Overlay'i önce kapat
Tıklamadan önce snapshot'ta bloklayıcı overlay var mı bak:
- `imt-new-controls-modal` — "Pan & zoom" onboarding. Close/`Next` ile kapat.
- Cookie banner ("Select Cookies Settings" / "Understood").
- Açık overlay pointer olaylarını yutar → `browser_click` 5000ms timeout ("intercepts pointer events").
- Overlay kapanınca ref'ler değişebilir → yeni snapshot al.

### 3. Param adları
Bu Playwright MCP sürümünde:
- `browser_click` / `browser_type`: zorunlu `target` (snapshot ref veya selector) + insan-okur `element`. `ref` adlı param YOK.
- `browser_type` opsiyonel: `slowly`, `submit`.
- Yanlış param → `Invalid input: expected string, received undefined`.

### 4. Ref yaşam döngüsü
- Ref formatı `f<frame>e<N>` (ör. `f14e427`); route/frame değişince yeniden numaralanır.
- Her `browser_navigate` / route değişimi / overlay kapanışı sonrası **taze `browser_snapshot`** al, eski ref kullanma.
- Ağır panel için `browser_wait_for` (metin/element) ile bekle; kör tıklama yok.

## Canvas İş Akışı (Gate onaylı)

### Modül ekleme (drag-drop DEĞİL, ara-tıkla)
1. Canvas'ta big-plus / app picker'ı aç (snapshot'tan ref al).
2. Arama kutusuna servis adı yaz — `slowly: true`.
3. Snapshot: app + modüller tam ad + açıklamayla gelir. `Show more` ile hepsini aç.
4. Hedef modüle `browser_click`.
5. Modül paneli açılır → snapshot ile alan ref'lerini al.

### Alan doldurma
- Mapping alanı = `imt-coder` (CodeMirror contenteditable). Snapshot'ta ref görünmez; CSS ile hedefle:
  - Adlı alan: `imt-input-text[name="<field>"] [contenteditable="true"]` (ör. Set variable name).
  - Adsız/mapping alanı: `imt-coder >> nth=<i>` (ör. Set variable value = nth=1). Önce collapsed alanı tıklayıp **expand** et; collapsedken görünmez, tıklama timeout verir.
- **`.fill()` KULLANMA** — CodeMirror handler'ını tetiklemez: değer collapsed'da `<empty>` görünür, sonra `slowly` yazınca ÇİFT-yazım olur. Doğru sıra: alana tıkla → `Ctrl+A` + `Delete` ile temizle → `browser_type` `slowly:true` **tek sefer**.
- Her doldurmadan sonra snapshot ile alan değerini doğrula.
- Dropdown: `browser_select_option`.
- **Connection alanında DUR** — kullanıcı connection'ı Make içinde kendi seçer/oluşturur. Secret yazma.

### Modül bağlama
- Kaynak node çıkışından hedefe `browser_drag` (source ref → target ref).
- Bağlantıyı snapshot ile doğrula. Başarısızsa 3 kez körlemesine tekrarlama → screenshot + eskale.
- (Not: drag canlı test edilmedi; ilk gerçek build'de doğrula, kırılgan olabilir.)

### Kaydet / durum
- Modül panelini kaydet: panel **Save** butonu (`getByTestId('panel-save')`) veya snapshot ref. Kaydettikten sonra taze snapshot al (panel ref'leri yeniden numaralanır).
- **KALICILIK DÜZELTMESİ (2026-07-01):** Modül kaydedip **Run once** çalıştırınca senaryo KALICI olur — URL `/scenarios/add` → `/scenarios/<ID>/edit` olur, listede görünür. "Kaydedilmemiş canvas atılır" YALNIZ hiç modül kaydedilmemiş boş canvas için geçerli. Bir modül save/Run once = Gate 1/2 dış değişikliktir; onaysız yapma.
- Senaryoyu **inactive** bırak (Run once aktifleştirmez, ama senaryo kaydı kalır).
- Test senaryosu artık istenmiyorsa Gate 4 ile sil.

### Run once / Aktivasyon
- Yalnız Gate 2 (Run once) / Gate 3 (aktivasyon) onaylıysa.
- Run once butonu: `getByTestId('btn-inspector-run-once')` (üst barda " Run once").
- Tıkla → `browser_wait_for` (~3sn) → snapshot. Execution log satırları görünür: `Preparing` → `Requesting execution` → `accepted` → `initialized` → `finalized` → **`completed`**.
- **Output okuma:** sağ inspector paneli "Summary" (operation sayısı + credit) ve her operasyon için Input/Output bundle listeler. Output bundle snapshot'ta doğrudan okunur (ör. `test_output: <değer>`). Ekran görüntüsü gerekmez; a11y ağacı yeterli.
- Hata olursa execution log satırında error text görünür → aynen kaydet, körlemesine tekrar etme.

### Bilinen testId selector'ları (kırılgan ref yerine tercih et)
- App arama kutusu: `getByTestId('app-search-input')`
- Modül panel kaydet: `getByTestId('panel-save')`
- Run once: `getByTestId('btn-inspector-run-once')`

## In-Canvas Module Discovery
apps.make.com şart değil — modül tam adları app picker'dan okunur.
- Örnek doğrulandı: Gmail → "Send an email", "Watch emails" (trigger), "Get an email".
- Connection türü / zorunlu alan / limit için modül panelini oku ya da apps.make.com ile teyit et.

## Hesap Bağlamı (eu1)
- URL kökü: `eu1.make.com`. Org <ORG_ID>, Team <TEAM_ID>.
- Free plan: 1000 kredi/ay, max 2 aktif senaryo. Aktivasyon önerirken limiti hesaba kat.

## Quality Bar
- Arama `slowly: true` olmadan yapılmaz.
- Tıklama öncesi overlay kontrol edilir.
- Her etkileşim sonrası görünür durum yeniden snapshot ile doğrulanır.
- Connection secret'ı agent yazmaz.
- Onaysız save/Run once/aktivasyon yapılmaz.

## Integration
- `BROWSER_RESEARCH` ve `SCENARIO_DEPLOY` bu mekaniği uygular; bu dosya tek referans kaynağı.
- Yeni doğrulanan quirk çıktığında burası + `MEMORY.md` güncellenir.
