# Skill: OPENCUT_SETUP

## Purpose
Lokal OpenCut instance'ını ayağa kaldırmak, hangi entegrasyon katmanının mevcut olduğunu saptamak ve kurgu projesini medya import edilmiş hâlde hazır etmek.

## Serves Goals
- Brief karşılama (araç ayakta olmadan hiçbir kurgu başlayamaz)

## Inputs
- Brief (`data/imports/`): kaynak medya yolları, hedef format
- MEMORY.md: hangi sürümün (rewrite/classic) bu makinede en son stabil çalıştığı
- Lokal repo klonları: rewrite `opencut-app/opencut`, gerekirse `opencut-app/opencut-classic`

## Process
1. **Katman sondası.** Repo README + releases kontrol et: MCP server / Editor API / headless mode yayınlanmış mı?
   - Yayınlanmışsa: journal'a `#strategy` yaz, insana bildir — bu döngüde yine katman 2 (Playwright) ile devam et; geçiş insan onaylı.
   - Yayınlanmamışsa (2026-07 durumu): katman 2.
2. **Instance başlat.** MEMORY.md'de stabil not düşülmüş sürümle başla; yoksa rewrite'ı dene:
   - Rewrite: repo klonu yoksa klonla → `proto use` → `moon run api:dev` (localhost:8787) → `moon run web:dev` (localhost:5173).
   - Rewrite 2 denemede kalkmazsa classic'e düş: `bun install` → `.env.example`'ı `.env.local` yap → `docker compose up -d` (db/redis) → `bun dev:web` (localhost:3000). Hangi sürüme düşüldüğünü journal'a yaz.
3. **Sağlık kontrolü.** Playwright ile editör sayfasına git, snapshot al: timeline + medya paneli render oluyor mu? Konsol hatası var mı (`browser_console_messages`)? Ölü sayfa = ayakta sayılmaz.
4. **Medya ön-incelemesi.** Brief'teki her kaynak dosyayı ffprobe ile oku: süre, çözünürlük, fps, ses akışı. Tabloyu rapora yaz — kurgu kararları bu gerçek değerlere dayanır, tahmine değil. Eksik/bozuk dosya varsa burada dur, eskale et.
5. **Proje kur + import.** Editörde yeni proje aç, brief'in hedef formatını (çözünürlük/oran) proje ayarına yaz, kaynak medyayı `browser_file_upload` ile import et. Her dosyanın medya panelinde göründüğünü snapshot ile doğrula.
6. **Kayıt + devir.** Projeyi kaydet; proje adı `YYYY-MM-DD_<iş-adı>`. Journal'a "setup tamam, EDIT_EXECUTION hazır" yaz.

## Outputs
- Ayakta ve doğrulanmış OpenCut projesi (medya import edilmiş)
- Rapor taslağının "Ortam + Medya Envanteri" bölümü (`outputs/YYYY-MM-DD_opencut-editor-agent_<iş-adı>_rapor.md` başlangıcı): kullanılan sürüm+port, katman sondası sonucu, ffprobe tablosu
- Journal entry

## Quality Bar
- "Ayakta" iddiası snapshot kanıtına dayanır; port açık olması yetmez, timeline görünür olmalı.
- Medya envanteri tablosuz setup tamamlanmış sayılmaz.
- Import edilen dosya sayısı = brief'teki kaynak sayısı, birebir.

## Tools
- Bash/PowerShell: git clone, proto, moon, bun, docker compose, ffprobe
- Playwright MCP: browser_navigate, browser_snapshot, browser_console_messages, browser_file_upload, browser_take_screenshot
- WebFetch: repo README/releases katman sondası

## Integration
- EDIT_EXECUTION'a devreder: hazır proje + medya envanteri.
- Katman sondası bulguları HEARTBEAT'in "OpenCut Rewrite İzleme" bölümünü besler.
