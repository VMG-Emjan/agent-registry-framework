# Skill: COMMUNITY_RESEARCH

## Purpose
Hedef oyun için ilgili subreddit'leri haritalamak ve her birinin kurallarını, formatını, tonunu ve self-promo toleransını belgelemek — gönderim öncesi zorunlu hazırlık.

## Serves Goals
- Subreddit hazırlığı (≥%100 kapsam)

## Inputs
- Hedef oyun/tür/platform (kullanıcıdan veya `data/imports/`)
- `MEMORY.md` — varsa mevcut subreddit profilleri
- Reddit API (OAuth) — subreddit about/rules/wiki okuma

## Process
1. Hedef oyunu, türü, platformu, rakip oyunları çıkar.
2. İlgili subreddit'leri listele: ana oyun sub, tür subleri, rakip subleri, genel oyun subleri (r/gaming, r/Games vb.).
3. Her subreddit için API'den oku ve belgele:
   - **Kurallar** (`/about/rules`) + wiki/sidebar kuralları
   - **Post formatları** (flair zorunlu mu, başlık şablonu, megathread'ler)
   - **Yasaklı içerik türleri** (self-promo, mem, low-effort, NSFW vb.)
   - **En çok etkileşim alan başlık yapıları** (top/hot örnekleri)
   - **Sevilen/sevilmeyen ton**
   - **Reklam / self-promo toleransı** (1:9 kuralı, sadece megathread vb.)
   - **Aktif saatler** (post zaman damgalarından)
   - **Sık şikayet, mizah, jargon**
4. Subreddit'leri uygunluğa göre sırala (içerik/söyleşi için en uygun).
5. Profilleri MEMORY.md'ye yaz; özet raporu outputs'a.

## Outputs
- `outputs/YYYY-MM-DD_reddit-gaming-agent_research_[oyun].md` — subreddit haritası + her sub için kural/ton/tolerans tablosu
- MEMORY.md → Subreddit Profilleri güncelle
- Journal entry (önemli kural/hassasiyet bulgusu)

## Quality Bar
- Her hedef subreddit için self-promo toleransı + yasak içerik mutlaka belgelenir (boşsa "-" değil, API'den teyit).
- Kaynak: kuralları subreddit'in kendi sayfasından oku, varsayma.
- Silinmiş içerik saklanmaz; analiz sonrası ham veri biriktirilmez.

## Tools (birincil: Chrome/Playwright MCP)
- `browser_navigate` → `reddit.com/r/[sub]/about/rules`, `/wiki/index`, sidebar
- `browser_snapshot` / `browser_evaluate` → kural metni, flair listesi, post örnekleri oku
- Yavaş kullanıcı hızı: her sayfada scroll + bekle, seri istek yok
- Opsiyonel: Reddit API çalışırsa `/r/[sub]/about`, `/about/rules`, `/hot`, `/top`

## Integration
- Çıktı → CONTENT_DRAFT ve OUTREACH_DRAFT bu profilleri kullanır.
- Trend gerekiyorsa → TREND_SCAN.

