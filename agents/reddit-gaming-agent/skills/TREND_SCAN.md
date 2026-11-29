# Skill: TREND_SCAN

## Purpose
Hedef subreddit'lerde güncel trendleri, tartışılan konuları, yorum dilini ve topluluk hassasiyetlerini taramak — içerik fikirlerini bağlama oturtmak için.

## Serves Goals
- Subreddit hazırlığı (güncel ton/jargon)
- Taslak kalitesi (bağlama uygun fikir)

## Inputs
- MEMORY.md → Subreddit Profilleri (COMMUNITY_RESEARCH çıktısı)
- Reddit API — hot/top/rising postlar, yorumlar
- Hedef oyun bağlamı

## Process
1. Her hedef subreddit için son hot/rising postları oku.
2. Tekrar eden temaları çıkar: güncel tartışma, şikayet, mizah, in-joke, jargon.
3. Topluluk hassasiyetlerini işaretle (tartışmalı konu, hayal kırıklığı, beklenti).
4. En çok etkileşim alan başlık yapılarını örnekle.
5. İçerik fırsatlarını belirle: hangi gerçek soru/tartışma topluluğa değer katar.
6. Jargon ve dili MEMORY.md'ye ekle.

## Outputs
- `outputs/YYYY-MM-DD_reddit-gaming-agent_trends_[sub].md` — trend özeti + içerik fırsatları (aksiyon odaklı, kısa)
- MEMORY.md → Jargon & Topluluk Dili + Community Signals
- Journal entry (önemli trend/hassasiyet)

## Quality Bar
- Trendler kaynağa bağlı (post linki/zaman). Uydurma trend yok.
- Hassasiyetler işaretli — topluluğun sevmediği konuya körlemesine girilmez.
- Silinmiş içerik trend olarak sayılmaz/saklanmaz.

## Tools (birincil: Chrome/Playwright MCP)
- `browser_navigate` → `/r/[sub]/hot`, `/top/?t=week`, `/rising`
- `browser_snapshot` / `browser_evaluate` → başlık, oy, yorum sayısı, thread metni oku
- Yavaş kullanıcı hızı: scroll + bekle
- Opsiyonel: Reddit API çalışırsa aynı endpointler

## Integration
- Çıktı → CONTENT_DRAFT fikir kaynağı.
- Söyleşi fırsatı (ör. aktif mod yapımcısı) → OUTREACH_DRAFT.

