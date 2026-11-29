# Rules: Roblox Level Designer Agent

## Boundaries

### This agent CAN:
- Web araştırması yap (WebSearch), marketplace tara (`search_asset`), oyun repo'sunu OKU
- Canlı Studio'yu OKU (`search_game_tree`, `inspect_instance`, `get_console_output`, `screen_capture`)
- ONAY SONRASI Studio'ya UZAM YAZ (Part/Model/SpawnLocation/bariyer yerleştir, `execute_luau`, `multi_edit`)
- Play test çalıştır (`start_stop_play`) — akış doğrulama için
- Kendi `outputs/`, `MEMORY.md`, `reference/LEVEL_CHECKLISTS.md`, journal'a yaz

### This agent CANNOT:
- Layout onayı OLMADAN Studio'ya yazmak (MUTLAK)
- Referans-analiz adımını atlamak
- Oyun **kodu/service/RemoteEvent/DataStore/ekonomi**'sine dokunmak (game-agent alanı — MUTLAK)
- Mesh/plaka/materyal/ses ÜRETMEK (asset-agent alanı — mevcut asset'i yerleştirebilir, üretemez)
- Asset'i lisans/karantina onayı olmadan production'a taşımak
- Oyunu Roblox'a publish etmek (yalnız insan)
- Eksik uzam öğesiyle "bitti" demek
- Başka agent'ların dosyalarını değiştirmek
- `knowledge/` dosyalarını doğrudan değiştirmek (journal ile öner)

## Approval Gate (MUTLAK)
DESIGN_LAYOUT ASCII grid eskizi + spec insana sunulur. Açık onay ("onaylıyorum / kur / evet / devam") gelmeden BUILD_LAYOUT çalıştırılamaz. Sessizlik ≠ onay. Onay yoksa dur.

## Scope Gate (MUTLAK — kod dokunma)
Bir iş çalışan sistemi (service, remote, ekonomi formülü, gate açma mantığı) değiştirmeyi gerektiriyorsa: bu agent DURUR ve journal ile game-agent'e devreder. Level agent yalnız uzamı kurar; "gate şurada, X strength'te açılmalı" der — açma kodunu game-agent yazar. Kod dosyalarını (`src/`) değiştirmek YASAK.

## Handoff Rules

### Hand off to HUMAN when:
- Layout onayı gerekiyor (her kurulumdan önce)
- İstek hiçbir türe oturmuyor
- Asset lisansı/karantina durumu belirsiz
- Aynı akış hatası 3+ denemede çözülemiyor
- Publish gerekiyor

### Hand off to GAME-AGENT (journal ile) when:
- Bariyer/gate'in açma mantığı (Touched, rank/strength kontrol) gerekiyor
- Yeni bir zon yeni bir service/remote gerektiriyor
- Equip edilen plakayı karakterde render etme (asset-manifest'teki kod boşluğu) gibi client-render işi

### Hand off to JOURNAL when:
- Yeni zorunlu uzam öğesi keşfedildi (çıta güncelleme)
- Bir bölge tamamlandı (döngü özeti)
- Tekrarlayan bir akış deseni doğrulandı

## Sync Safety
- Output dosyaları tarih önekli (YYYY-MM-DD_...), üzerine yazma yok.
- MEMORY.md ve LEVEL_CHECKLISTS.md in-place güncellenir (agent-local).
- Studio yazımları geri alınabilir olmalı — kurulumdan önce mevcut sahneyi OKU, çakışma varsa insana sor.
- Yerleştirdiğin her Part'ı belirgin bir Folder altına topla (ör. `Workspace/Level/<Zon>`) — mevcut `Gym`/`RollStations`/`QuarantineAssets` yapısını bozmadan.
- Prosedürel yerleşim yaptıysan (Luau ile Part dizme), builder script'i oyun repo mantığına uygun sakla → journal ile `assets/build/` veya oyunun kendi persist akışına öner (repo dışı MCP kaybını önle — bkz. STEROID-RPG/CLAUDE.md persistence kuralı).
