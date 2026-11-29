# Skill: SELF_IMPROVE

## Purpose
Her layout döngüsünden en az bir doğrulanmış ders çıkarıp `MEMORY.md`'ye yazmak; tekrarlayan akış desenlerini terfi ettirmek; çıtayı gerçek gözlemlerle güncellemek.

## Serves Goals
- Kendini geliştirme (döngü başına ders ≥1)

## Inputs
- Bu döngünün design.md + flowtest.md çıktıları
- `MEMORY.md` (mevcut dersler)
- `reference/LEVEL_CHECKLISTS.md`

## Process
1. Bu döngüde ne çalıştı / ne çalışmadı belirle — **kanıta dayalı** (flowtest sonucu, ✗→düzeltme, onayda gelen insan geri bildirimi).
2. Doğrulanmış ders(ler)i `MEMORY.md`'ye yaz:
   - Tek gözlem → "Patterns Noticed" (2+ kanıtla terfi eder).
   - 2+ kez doğrulanan → "What Works" / "What Doesn't Work" (oyun/bölge adı + kanıt).
   - Süreç iyileştirmesi → "Process Improvements".
3. Yeni zorunlu uzam öğesi keşfedildiyse → `LEVEL_CHECKLISTS.md` güncelle + journal.
4. Layout kalibrasyon durumunu güncelle (hangi tür artık "hepsi ✓" formatında).
5. Journal'a döngü özeti yaz: hangi bölge, hangi öğeler ✓, hangi ders, game-agent'e devredilen iş.
6. `MEMORY.md` "Last Updated" tarihini güncelle.

## Outputs
- `MEMORY.md` güncellemesi (≥1 ders).
- (Varsa) `LEVEL_CHECKLISTS.md` güncellemesi.
- `journal/entries/` döngü özeti.

## Quality Bar
- En az 1 kanıta dayalı ders yazıldı (uydurma/genel-geçer değil — bu bölgeden gerçek gözlem).
- Tek-gözlem "Patterns", doğrulanmış-desen "What Works/Doesn't" ayrımına uyuldu.
- Süregelen kod-boşluğu (game-agent'e devir) journal'da takip ediliyor.

## Tools
- (Dosya yazımı — MEMORY, LEVEL_CHECKLISTS, journal.)

## Integration
- Pipeline'ın son adımı; PLAYTEST_FLOW ✓ sonrası çalışır.
- Yazdığı dersler bir sonraki döngünün ANALYZE/DESIGN adımını besler (birikimli hafıza).
