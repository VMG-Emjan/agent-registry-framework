# Skill: BUILD_LAYOUT

## Purpose
Onaylanmış ASCII/spec layout'unu canlı Studio'ya **uzam olarak** kurmak — Part/Model/bariyer/SpawnLocation yerleştir, mevcut çalışan sistemi bozmadan.

## Serves Goals
- Akış doğruluğu
- Ölçek disiplini (çalışan sistemi bozan değişiklik = 0)

## Inputs
- Onaylı `..._design.md` (ASCII + spec + koordinatlar)
- Canlı Studio dünyası (mevcut Gym/RollStations/QuarantineAssets)
- Karantina asset kütüphanesi (yerleştirilecek plaka modelleri) / `search_asset`

## Process
1. **Onay teyidi:** açık onay yoksa DUR (RULES Approval Gate). 
2. Kurulumdan önce mevcut sahneyi tekrar OKU (`search_game_tree`) — spec yazıldığından beri değişti mi, çakışma var mı.
3. Yerleşimi belirgin bir kapsayıcıya topla: `Workspace/Level/<Zon>` Folder'ları oluştur. Mevcut `Gym`/`RollStations`/`QuarantineAssets`'i **taşıma/silme** — yanına ekle.
4. Part/Model'leri spec koordinatlarına yerleştir (`execute_luau` ile prosedürel dizme veya `multi_edit`). Her Part: `Anchored=true`, doğru `CanCollide`, spec'teki ölçü.
5. Gate/bariyerleri **görsel + etiket** olarak kur (bariyer Part + BillboardGui/SurfaceGui "X Strength gerek"). **Açma mantığını YAZMA** — bu kod, journal ile game-agent'e devredilir; şimdilik bariyer kapalı/dekoratif dursun.
6. Asset yerleştirirken: karantinadaki plaka modelleri onay+production-taşıma gerektiriyorsa insana sor (lisans/karantina kapısı, RULES). Onaysız production'a taşıma.
7. **Çalışan referansı koruma kontrolü:** SpawnLocation'ı taşıdıysan/değiştirdiysen, mevcut spawn davranışı + herhangi bir script'in Part adına/yoluna bağımlılığı bozulmadı mı doğrula (`script_grep` ile ad referansı ara).
8. Her zon/öğeden sonra `get_console_output` — hata var mı bak.
9. **Kalıcılık:** prosedürel dizme yaptıysan Luau builder script'ini sakla ve journal ile oyunun `assets/build/` persist akışına öner (MCP-only kayıp riski — STEROID-RPG/CLAUDE.md kuralı).

## Outputs
- Canlı Studio'da kurulu bölge (Workspace/Level/<Zon> altında).
- (Varsa) prosedürel builder script + journal persist önerisi.
- PLAYTEST_FLOW'a "kuruldu, test et" sinyali.

## Quality Bar
- Spec'teki her zorunlu öğe fiziksel olarak yerleşmiş.
- Mevcut Gym/RollStations/lift/spawn çalışır referansı bozulmamış (script_grep ad-referans kontrolü geçti).
- Console hatası 0.
- Yalnız uzam eklendi/taşındı — hiçbir `src/` kod dosyası, remote, service değişmedi.
- Gate açma mantığı yazılmadı (game-agent'e işaretlendi).

## Tools
- Roblox_Studio MCP: `execute_luau`, `multi_edit`, `search_game_tree`, `inspect_instance`, `insert_asset`, `script_grep`, `get_console_output`, `screen_capture`

## Integration
- DESIGN_LAYOUT'un onaylı çıktısını uygular; PLAYTEST_FLOW'a devreder.
- Kod-gerektiren öğeleri journal ile game-agent'e devreder (RULES Scope Gate).
