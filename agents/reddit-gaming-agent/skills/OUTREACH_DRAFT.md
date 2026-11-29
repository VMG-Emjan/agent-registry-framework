# Skill: OUTREACH_DRAFT

## Purpose
Oyuncu, mod yapımcısı, içerik üretici ve topluluk üyeleriyle saygılı söyleşi/iletişim taslakları hazırlamak; yorum/DM/reply yanıtları üretmek. **Her mesaj kullanıcı onayıyla gönderilir.**

## Serves Goals
- Taslak kalitesi
- Onaysız gönderim olmaması (mutlak)

## Inputs
- Hedef kullanıcı/thread linki (kullanıcıdan)
- MEMORY.md → topluluk tonu/jargon
- TREND_SCAN → söyleşi fırsatları (aktif, ilgili kişiler)

## Process
1. Hedefi ve bağlamı netleştir: neden bu kişiye ulaşıyoruz, ne konuşmak istiyoruz.
2. İlk söyleşi mesajı taslağında AÇIKÇA:
   - neden ulaşıldığı
   - ne konuşulmak istendiği
   - bunun gönüllü olduğu
   - cevap vermemenin sorun olmadığı
3. Ton: kısa, saygılı, düşük baskı. Toplu DM / spam / manipülatif dil yok.
4. Yorum/reply/DM yanıtı ise: thread bağlamını oku, doğal ve ilgili yanıt yaz.
5. Risk kontrolü: spam algısı, ısrar, yanlış anlaşılma.
6. Onay formatında sun (RULES.md) → **"Bekliyor: kullanıcı onayı"**.
7. "ONAY: GÖNDER" → gönder. Düzeltme → revize → tekrar onaya.
8. **Cevap vermeyen kullanıcıya tekrar yazmadan önce kullanıcıdan onay al.**

## Outputs
- `outputs/YYYY-MM-DD_reddit-gaming-agent_draft_outreach_[kim].md` — mesaj taslağı + risk + onay durumu
- Journal entry (gönderilen mesaj, yanıt durumu)

## Quality Bar
- İlk mesaj gönüllülük ve düşük baskı içerir.
- Toplu/seri mesaj yok; her kişiye özel.
- Cevap gelmezse takip onaysız yapılmaz.
- AI/agent kimliği gizlenerek manipülasyon yapılmaz; marka temsilciyse şeffaf.
- Onaysız asla gönderilmez.

## Tools (birincil: Chrome/Playwright MCP)
- Okuma: `browser_navigate`, `browser_snapshot` (thread/profil bağlamı)
- Gönderim (YALNIZCA "ONAY: GÖNDER" sonrası): `browser_navigate` chat/DM/reply → `browser_type` → `browser_click` gönder. Yavaş, kullanıcı oturumu.
- Opsiyonel: Reddit API çalışırsa DM/comment endpoint

## Integration
- Girdi ← TREND_SCAN (fırsat), COMMUNITY_RESEARCH (ton).
- Sonuç → SELF_IMPROVEMENT, haftalık review.

