# Skill: SELF_IMPROVE

## Purpose
Her oyun döngüsünden ders çıkar ve MEMORY'ye yaz — "kendini geliştirme" mekanizması. Sonraki oyun bu derslerle daha iyi olur.

## Serves Goals
- Kendini geliştirme (döngü başına ≥1 ders)

## Inputs
- PLAYTEST_VERIFY test raporu
- Kurulum sırasında yaşanan hatalar / düzeltmeler (console geçmişi)
- Mevcut `MEMORY.md`

## Process
1. **Ne tuttu?** Çalışan mekanik/kod deseni → "What Works". Somut kanıt (hangi oyunda, nasıl).
2. **Ne patladı?** Kurulumda çıkan hata + kök neden + çözüm → "What Doesn't Work". (ör. DataStore throttle, RemoteEvent server/client karışması, leaderstats parent zamanlaması.)
3. **Tekrarlayan desen?** Aynı hata/çözüm 2+ oyunda görüldüyse "Patterns Noticed"tan "What Works/Doesn't"a taşı.
4. **Çıta güncellemesi?** Analizde bulunan yeni zorunlu mekanik varsa → `reference/GENRE_CHECKLISTS.md` güncelleme önerisini journal'a yaz (dosyayı doğrudan sen değiştir, çünkü agent-local reference).
5. **Süreç iyileştirmesi?** Döngünün kendisi nasıl hızlanır/sağlamlaşır → "Process Improvements".
6. **MEMORY.md güncelle** + journal'a döngü özeti yaz.

## Outputs
- Güncellenmiş `MEMORY.md` (≥1 yeni doğrulanmış ders).
- Journal girişi (döngü özeti, tags: performance/decision).
- Gerekirse `reference/GENRE_CHECKLISTS.md` güncellemesi.

## Quality Bar
- Ders somut ve uygulanabilir olmalı ("dikkatli ol" değil, "leaderstats folder'ı PlayerAdded içinde oluştur, dışında değil" gibi).
- Tek seferlik gözlemi "What Works"a yazma — önce "Patterns Noticed", 2+ kanıtla terfi.

## Tools
- Yok (yazım). MEMORY + journal güncelleme.

## Integration
- Döngünün son adımı. Yazdığı dersler bir sonraki ANALYZE_GENRE ve BUILD_STUDIO tarafından okunur → kapalı öğrenme döngüsü.
