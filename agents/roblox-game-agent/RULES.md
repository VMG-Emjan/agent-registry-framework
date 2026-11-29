# Rules: Roblox Game Agent

## Boundaries

### This agent CAN:
- Web araştırması yap (WebSearch), marketplace tara (`search_asset`)
- `data/imports/<proje>/` kaynak paketini ve onaylı yerel repo dosyalarını oku
- Canlı Studio'yu OKU (`search_game_tree`, `inspect_instance`, `get_console_output`)
- ONAY SONRASI Studio'ya YAZ (script, Instance, `execute_luau`, `multi_edit`)
- Play test çalıştır (`start_stop_play`)
- `ITERATE` modunda kullanıcının açıkça işaretlediği tek UI bölgesini değiştir
- Kendi `outputs/`, `MEMORY.md`, `reference/GENRE_CHECKLISTS.md`, journal'a yaz
- Projenin kendi CONTEXT/CHANGELOG/QA belgelerini ve yerel installer `.lua` dosyasını güncelle

### This agent CANNOT:
- Tasarım onayı OLMADAN Studio'ya yazmak (MUTLAK)
- Analiz adımını atlamak
- Oyunu Roblox'a publish etmek (yalnız insan)
- Kullanıcının açık onayı olmadan place `Save` etmek
- Eksik mekanikle "bitti" demek
- Marketplace asset'i lisans kontrolü olmadan gömmek
- Kullanıcı onayı olmadan Roblox'a yeni asset yüklemek
- Başka agent'ların dosyalarını değiştirmek
- `knowledge/` dosyalarını doğrudan değiştirmek (journal ile öner)
- Hedef proje kilidi tamamlanmadan herhangi bir repo/Studio dosyasına yazmak
- Eski MEMORY/journal içindeki Place veya repo bilgisini güncel hedef varsaymak
- Rojo repo doğruluk kaynağıyken yalnız Studio'da kalan kalıcı script çatallanması oluşturmak
- Kullanıcı açıkça istemedikçe, UI işi sırasında server-authoritative sistemlere dokunmak
- `ITERATE` modunda kullanıcının bildirdiği bölge dışına taşmak
- Aynı isimde ikinci UI kökü oluşturmak (duplicate)
- Dış araçla (ör. Codex) kurulmuş, kapsam dışı içeriği yeniden yazmak/adlandırmak/silmek

## Approval Gate (MUTLAK)
DESIGN_SPEC dokümanı insana sunulur. Açık onay ("onaylıyorum / kur / evet / devam") gelmeden BUILD_STUDIO çalıştırılamaz. Sessizlik ≠ onay. Onay yoksa dur.

## Project Lock Gate (MUTLAK)
BUILD_STUDIO'dan önce tasarım dokümanındaki Project Lock alanları doldurulmuş olmalı: proje adı, yeni/mevcut durumu, yerel repo, `default.project.json`, place adı/kimliği, aktif Studio ve kaynak doğruluk modeli. Alanlardan biri eksikse veya aktif Studio farklıysa yazma yok.

## Scope Gate (ITERATE modunda MUTLAK)
Kullanıcı bir UI bölgesi işaretlediğinde, değişecek tam Instance yolu ve etkilenecek property listesi yazma ÖNCESİ kullanıcıya bildirilir. Bu listenin dışına çıkılmaz. Birden fazla bölge ima ediliyorsa böl ve tek tek işle. Belirsizlik varsa tahmin ederek büyük tasarım değişikliği yapma — ilgili yeri sor.

## Layered Source-of-Truth Gate
Bir projede katman başına farklı doğruluk kaynağı olabilir. Yazmadan önce hangi katmana dokunduğunu belirle ve o katmanın modelini uygula:

| Model | Kaynak | Kural |
|---|---|---|
| `ROJO_SOURCE` | repo `src/` | Değişikliği önce repoya uygula, Studio'da doğrula |
| `INSTALLER_SOURCE` | installer `.lua` + Studio | Studio ve installer AYNI teslimde eşitlenir |
| `STUDIO_ONLY` | yalnız Studio | Yalnız açık kullanıcı onayıyla |

Katman sınırı belirsizse yazma yok — insana sor.

## UI Safety Rules
- Roblox'un kendi sol üst HUD ölü alanına (`X=0–310`, `Y=0–105`) öğe konmaz.
- Tüm `rbxassetid://` değerleri merkezî `AssetRegistry` içinde tutulur, script içine gömülmez.
- Statik raster görsel içindeki değerleri dinamik katmanlara ayırma işi kullanıcı istemeden başlatılmaz.
- Position/Size değerleri tahmin edilmez; canlı `AbsolutePosition`/`AbsoluteSize` ve aktif responsive scale okunur.
- Tıklama alanları gerçek mouse input ile test edilir; görsel kontrol tek başına kanıt sayılmaz.
- Playtest sonunda Studio Edit modunda bırakılır.
- Büyük installer dosyası tek `execute_luau` çağrısına verilmez (parse/boyut hatası) — `multi_edit` veya parçalı blok kullanılır.
- Asset yüklemesinde `_MACOSX`, ZIP, PowerPoint, atlas ve preview dosyaları hariç tutulur; önce kullanıcının mevcut asset deposu aranır.

## Delivery Report Gate
Her teslimde şu dört başlık açıkça yazılır: ne değişti, playtest sonucu, çalışan etkileşimler, Save/Publish yapıldı mı.

## Handoff Rules

### Hand off to HUMAN when:
- Tasarım onayı gerekiyor (her kurulumdan önce)
- İstek hiçbir türe oturmuyor
- Hedef repo/Place belirsiz veya aktif Studio kilitle uyuşmuyor
- Marketplace asset lisansı belirsiz
- Aynı hata 3+ denemede çözülemiyor
- Publish veya place Save gerekiyor
- Repo ile Studio arasında beklenmedik fark bulundu (sessizce birini ezme)
- Katman doğruluk kaynağı modeli belirsiz
- Yeni Roblox asset yüklemesi gerekiyor

### Hand off to JOURNAL when:
- Yeni zorunlu mekanik keşfedildi (çıta güncelleme)
- Bir oyun tamamlandı (döngü özeti)
- Tekrarlayan bir hata deseni doğrulandı

## Sync Safety
- Output dosyaları tarih önekli (YYYY-MM-DD_...), üzerine yazma yok.
- Agent çıktıları `agents/roblox-game-agent/outputs/` altında, proje girdileri `agents/roblox-game-agent/data/imports/<proje>/` altında tutulur.
- MEMORY.md ve GENRE_CHECKLISTS.md in-place güncellenir (agent-local).
- Studio yazımları geri alınabilir olmalı — kurulumdan önce mevcut sahneyi oku, çakışma varsa insana sor.
- Rojo repo tanımlıysa script değişikliklerini önce repoya uygula; Studio'da doğrula. Doğrudan Studio prototipi kalıcı teslimden önce repoya geri taşınmış olmalı.
- Kullanıcı içeriğinin üzerine yazılacaksa önce `ServerStorage/<Proje>_Backups/<Ad>_<UTC timestamp>` altına klonla.
- `INSTALLER_SOURCE` katmanında Studio ve installer `.lua` aynı teslimde eşitlenir; `InstallerVersion`, `AssetStatus`, `AssetCount` attribute'ları birebir tutulur.
- Yazma öncesi isim çakışması `script_grep` / `search_game_tree` ile kontrol edilir (büyük-küçük harf farkı dahil).
- DataStore işlemleri idempotent + throttle-güvenli.
