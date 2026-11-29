# Skill: SIM_TEST

## Purpose
Bir Reddit etkileşimini (post + yorumlar + cevaplar) İNTERNETE DOKUNMADAN lokal sanal ortamda canlandırmak — onay akışını, ton/format ve cevap kalitesini güvenle prova etmek.

## Serves Goals
- Taslak kalitesi (gönderim öncesi güvenli prova)
- Onaysız gönderim olmaması (canlı risk = 0, sandbox)

## When to Use
- Kullanıcı "test", "prova", "simülasyon", "canlandır", "internete gitmesin" dediğinde
- Yeni konu/ton denemesi yapılırken — canlı subreddit'e dokunmadan önce

## Process
1. Hedef subreddit'i ve konuyu belirle (MEMORY profili varsa ton/jargon kullan).
2. Tek dosyalık HTML mock üret (Reddit thread görünümü):
   - Üstte **kırmızı SİMÜLASYON barı** + altta not: "test, Reddit'e bağlı değil, yorumlar temsilî (scrape değil)".
   - Post: flair + clickbait olmayan başlık + gövde (CONTENT_DRAFT mantığı).
   - Temsilî yorumlar: oyuna özgü jargonla, GERÇEK kullanıcı/scrape DEĞİL — test için üretilmiş.
   - Her yoruma OP rozetli cevap (OUTREACH_DRAFT/CONTENT_DRAFT tonu): saygılı, soru-soran, satış yok.
3. Tarayıcıda aç (aşağıdaki kritik adım).
4. Screenshot al, kullanıcıya göster.
5. Çıktıyı outputs'a kaydet; öğrenilen ton/patern → MEMORY.

## ⚠ Kritik Teknik Not (öğrenildi 2026-06-25)
- Playwright MCP **`file://` protokolünü engelliyor**: `Error: Access to "file:" protocol is blocked`.
- Çözüm: lokal HTTP server kur, `http://localhost:PORT/` üzerinden aç.
  ```bash
  cd "<outputs klasörü>" && python -m http.server 8731 &   # veya: py -m http.server 8731
  # sonra: browser_navigate http://localhost:8731/<dosya>.html
  ```
- Windows'ta `python` yoksa `py` dene. Port boşsa 8731 kullan, doluysa değiştir.
- İş bitince server'ı kapat (port serbest bırak).

## Outputs
- `outputs/YYYY-MM-DD_reddit-gaming-agent_sim_[konu].html` — lokal mock
- `outputs/..._screenshot.png` — render kanıtı
- MEMORY → işe yarayan başlık/ton paterni

## Quality Bar
- Mock'ta her zaman görünür SİMÜLASYON uyarısı; canlı sanılma riski sıfır.
- Yorumlar temsilî olarak işaretli — gerçek/scrape veri kullanılmaz, saklanmaz.
- Hiçbir şey internete gönderilmez (sandbox kuralı).

## Tools
- `browser_navigate` (localhost), `browser_take_screenshot`, `browser_snapshot`
- Bash: `python -m http.server` lokal serve

## Integration
- Girdi ← COMMUNITY_RESEARCH / TREND_SCAN (ton, jargon).
- Prova onaylanırsa → CONTENT_DRAFT / OUTREACH_DRAFT canlı taslağa dönüştürür (yine onay kapısıyla).

