# Skill: CHANGE_VERIFY

## Purpose
Uygulanan değişiklikleri istek (plan) ile karşılaştırmak, canlı snapshot almak, eksik madde ve yan-etki raporu çıkarmak.

## Serves Goals
- İstek tamlığı (her madde gerçekten uygulandı mı doğrula)
- Bozmama (talepte olmayan değişiklik oldu mu tespit et)

## Inputs
- REQUEST_PARSE planı — beklenen durum (madde listesi)
- APPLY öncesi SERVER_AUDIT — başlangıç durumu (yan-etki karşılaştırması için)
- Canlı sunucu: discord.com/app (Playwright MCP) — güncel durum

## Process
1. `browser_navigate` → sunucu, `browser_snapshot` al (uygulama sonrası taze durum).
2. Sunucuyu yeniden gez (SERVER_AUDIT gibi): güncel kategori/kanal/rol/izin envanteri çıkar.
3. **Tamlık kontrolü:** plandaki her madde canlıda var mı? Her madde → ✅ uygulandı / ❌ eksik.
4. **Doğruluk kontrolü:** uygulanan öğeler doğru hedef + doğru isim/tür/renk mi?
5. **Yan-etki kontrolü:** APPLY-öncesi audit ile güncel durumu diff'le. Planda OLMAYAN her fark = yan-etki (❌ bozma).
6. Eksik veya yan-etki varsa: düzeltilebilir mi? → ilgili APPLY skill'ini tekrar çalıştır (idempotent). Değilse ESKALE.
7. Raporu yaz: madde-madde durum + snapshot + eksik/yan-etki özeti + KPI (tamlık %, yanlış öğe sayısı, istenmeyen değişiklik sayısı).

## Outputs
- `outputs/YYYY-MM-DD_discord-buildup-agent_verify.md` — madde durum tablosu + snapshot + KPI özeti
- Journal entry — eksik/yan-etki varsa yükselt

## Quality Bar
- Plandaki HER madde tek tek doğrulandı (✅/❌).
- Yan-etki taraması APPLY-öncesi audit ile karşılaştırmalı yapıldı.
- KPI'lar rapora yazıldı: tamlık %, yanlış öğe = ?, istenmeyen değişiklik = ?.
- Eksik/yan-etki varsa net eylem (retry ya da eskale) belirtildi.

## Tools
- Playwright MCP: `browser_navigate`, `browser_snapshot`, `browser_click`, `browser_wait_for`, `browser_take_screenshot`

## Integration
- REQUEST_PARSE planını "beklenen" olarak, APPLY-öncesi SERVER_AUDIT'i "başlangıç" olarak kullanır.
- Eksik bulursa STRUCTURE_APPLY / ROLE_PERMISSION_APPLY'ı tekrar tetikler.
- Akışın son adımı: audit → parse → apply → **verify**.
