# Skill: SELF_IMPROVE

## Purpose
Her asset'ten "hangi yol hangi tip için iyi/kötü çıktı" dersini çıkar, MEMORY'ye yaz, sonraki yol seçimini keskinleştir.

## Serves Goals
- Kendini geliştirme

## Inputs
- QA raporu (VALIDATE_QA)
- Seçilen yol (ROUTE_METHOD) + gerçek sonuç
- `MEMORY.md` mevcut yol-seçim haritası

## Process
1. **Karşılaştır:** seçilen yol beklenen kaliteyi/hızı verdi mi? Kaç aday/iterasyon gerekti?
2. **Ders çıkar (≥1):**
   - İyi çıktıysa → "Yol Seçim Haritası" + "What Works"a satır ekle (tip → yol).
   - Kötü çıktıysa → "What Doesn't"a; ROUTE_METHOD karar ağacına düzeltme öner (journal).
3. **Kota/lisans notu:** kullanılan kota, API şart değişimi, lisans tuzağı → "Kota/API Notları".
4. **Kalite tuzağı:** tekrar eden bir düzeltme (ör. AI mesh pivot kayması) → "Kalite Tuzakları".
5. **MEMORY güncelle** (yerinde), **journal'a** özet + oyun ajanına teslim sinyali yaz.

## Outputs
- `MEMORY.md` güncelleme (≥1 ders)
- `journal/entries/` — döngü özeti + `asset-delivery` sinyali (RULES formatı)

## Quality Bar
Her döngü en az 1 doğrulanmış, uygulanabilir ders. "İyi gitti" gibi belirsiz not değil — spesifik tip→yol eşlemesi veya karar ağacı düzeltmesi.

## Tools
- Yok (yazma).

## Integration
MEMORY → sonraki döngüde ROUTE_METHOD'u besler. Journal sinyali → roblox-game-agent asset'i alır.
