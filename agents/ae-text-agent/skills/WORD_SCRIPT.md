# Skill: WORD_SCRIPT

## Purpose
ASR kelime zamanlarını, ekranda gösterilebilir doğru metne çevirmek: yanlış duymaları
düzeltmek, onset'leri sabitlemek, Türkçe büyük harfe geçirmek, cümleyi bozmadan
≤3 kelimelik gruplara bölmek.

## Serves Goals
- Yazı okunur kalsın
- (dolaylı) Script tek seferde kurulsun — geçersiz gruplama generator'ı durdurur

## Inputs
- `*_transcript.json` → `word_timestamps` (Whisper)
- `TimeTable.md` — satır metni, **onset düzeltmeleri**, ASR sapma notları
- Senaryo metni (varsa) — yanlış duymaların doğrusu
- CLOCK_ALIGN'dan gelen offset

## Process
1. Kelime listesini çıkar, her zamana offset'i ekle → **video saati**.
2. TimeTable notlarındaki onset düzeltmelerini uygula. Kelimenin **başlangıcı**
   TimeTable'dan, **bitişi** ASR'den kalır.
3. ASR hatalarını üç sınıfa ayır ve düzelt:
   | sınıf | örnek | işlem |
   |---|---|---|
   | yanlış duyma | `an çepli` → `UNSHAPED'İ`, `still` → `STİL` | metni düzelt, zamanı koru |
   | kelime bölme | `asla`+`satları` → `STATLAR`, `arena`+`'ya` → `ARENAYA` | slotları birleştir |
   | erken onset | `Usta` ASR 0.02 / gerçek 0.42 | TimeTable onset'i |
   TimeTable'ın "Sapmalar" notu bu düzeltmeleri genelde zaten listeler — önce oraya bak.
4. Türkçe büyük harfe çevir. **`.upper()` kullanma** — `i → İ`, `ı → I` elle.
5. Grupla: ekranda en fazla 3 kelime. Grupları **elle** ver, cümle/öbek sınırında böl.
   Otomatik sayaç `TEK LİMİTİ / İSE HAYAL` gibi anlamı kesen okumalar üretiyor.
6. `captions.json`'a `words` ve `groups` olarak yaz.
   Texture/glow presetinde her `words[]` kaydının kesin `start/end` zamanı zorunludur;
   aktif kelime parlaması bu saatleri doğrudan kullanır.
7. Kullanıcı AE'de ses önü/arkası hissine göre layer sınırlarını ince ayarladıysa
   ham `words` saatlerini değiştirme. Önce insanın gruplamasını `groups` ile eşle,
   sonra kesin `inPoint/outPoint` farklarını 1 tabanlı `chunkOverrides` içine yaz.

## Outputs
- `captions.json` içindeki `words` (video saatinde, CAPS) ve `groups` blokları
- Rapora: yapılan ASR düzeltmelerinin tek tek listesi

## Quality Bar
- Her grup ≤3 kelime (generator zorluyor).
- Hiçbir grup iki zone'a yayılmıyor.
- Her kelime tam bir kez gruplanmış (generator eksik/mükerrer indeksi isimle raporlar).
- Grup sınırları cümle/öbek sınırı — sayaç sınırı değil.
- Türkçe CAPS doğru: `İLK`, `BAŞLADIK`, `MANTIK`, `ÇIKIYORSUN`.
- Ekrandaki metin ile duyulan ses **aynı kelime** (ASR'nin yanlış duyduğu değil).
- İnsan timing referansı varsa tek global offset uygulanmamış; her fark ilgili
  caption'ın `chunkOverrides` kaydında tutulmuş.
- Texture/glow presetinde bütün görünür kelimeler `words[]` ile birebir eşleşiyor;
  highlight için tahmini/eşit bölünmüş zaman üretilmiyor.

## Tools
- `.claude/skills/ae-text-caption/scripts/gen_captions.py` — gruplama doğrulaması burada

## Integration
CLOCK_ALIGN'dan offset alır. ZONE_MAP ile birlikte `captions.json`'ı tamamlar.
Grup sınırları ZONE_MAP'in zone pencereleriyle uyumlu olmalı — aksi halde generator durur.
