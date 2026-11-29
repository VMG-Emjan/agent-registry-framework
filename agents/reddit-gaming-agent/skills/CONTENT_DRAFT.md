# Skill: CONTENT_DRAFT

## Purpose
Hedef subreddit'e özgü, topluluğa değer katan post/yorum taslakları üretmek — düz reklam değil, gerçek tartışma/soru. **Her taslak kullanıcı onayıyla gönderilir.**

## Serves Goals
- Taslak kalitesi (ilk taslak onay ≥%70)
- Topluluk sağlığı (removal ≤%5)

## Inputs
- MEMORY.md → Subreddit Profilleri + Jargon (COMMUNITY_RESEARCH / TREND_SCAN çıktısı)
- TREND_SCAN içerik fırsatları
- Hedef oyun/mesaj bağlamı (kullanıcıdan)

## Process
1. Hedef subreddit'i ve kurallarını MEMORY.md'den oku. Profil yoksa → önce COMMUNITY_RESEARCH.
2. İçerik amacını netleştir: tartışma başlat / gerçek soru sor / değer kat.
3. Subreddit kurallarına uyarla: flair, format, self-promo toleransı, yasak içerik kontrolü.
4. Taslağı yaz:
   - Clickbait olmayan, doğal başlık
   - Topluluğun dili/tonu/jargonu ile uyumlu gövde
   - Marka/oyun temsilcisiysek → şeffaf belirt (gizli reklam yok)
5. **Birden fazla subreddit hedefleniyorsa her biri için AYRI varyasyon** üret — kopya-yapıştır yok.
6. Risk kontrolü yap: spam, reklam, kural ihlali, yanlış anlaşılma.
7. Onay formatında sun (RULES.md): Hedef / Bağlam / Risk / Taslak / Beklenen etki → **"Bekliyor: kullanıcı onayı"**.
8. Kullanıcı "ONAY: GÖNDER" derse gönder; düzeltme isterse revize → tekrar onaya.

## Outputs
- `outputs/YYYY-MM-DD_reddit-gaming-agent_draft_[sub].md` — taslak + risk kontrolü + onay durumu
- Journal entry (onaylanan/gönderilen içerik sonucu)

## Quality Bar
- Düz reklam gibi görünmez; her zaman "neden bu, neden şimdi, topluluğa ne katıyor?" yanıtlanır.
- Aynı metin 2+ subreddit'e gitmez — her sub için özel.
- Başlık clickbait değil. Kural ihlali riski varsa gönderilmez, kullanıcı uyarılır.
- Onaysız asla gönderilmez.

## Tools (birincil: Chrome/Playwright MCP)
- Okuma: `browser_navigate`, `browser_snapshot` (sub kuralları/format teyidi)
- Gönderim (YALNIZCA "ONAY: GÖNDER" sonrası): `browser_navigate` submit sayfası → `browser_type` başlık+gövde → flair seç → `browser_click` post. Yavaş, kullanıcı oturumu.
- Opsiyonel: Reddit API çalışırsa submit endpoint

## Integration
- Girdi ← COMMUNITY_RESEARCH, TREND_SCAN.
- Gönderim sonrası sonuç → SELF_IMPROVEMENT ve haftalık review.

