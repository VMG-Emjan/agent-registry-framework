# Referans Repo Değerlendirmesi — whats-new-in-remotion

> **TARİHSEL KAYIT — AKTİF KURAL DEĞİLDİR.**
> Güncel davranış için sırasıyla kullanıcı isteği, `RULES.md`, `AGENT.md`,
> görevle ilgili `skills/*.md` ve `MEMORY.md` kullanılır.

**Tarih:** 2026-07-08
**Repo:** JonnyBurger/whats-new-in-remotion (Remotion kurucusu; Claude Code ile düzenlenmiş gerçek promo video)
**Klon:** `reference/whats-new-in-remotion/` (sparse checkout — sadece `src/`, medya atlandı)

## Ampirik test
Senaryo-4 (Dash sistemi: "3 dash alt alta belirir") iki stilde render edildi → `out/compare.mp4`:
- **ESKİ (bizim):** damping-12 zıpır yay, 3 kutu AYNI ANDA pop.
- **REFERANS:** damping-200 sert snap + stagger (teker teker) + gerçek light-leak wipe geçişi.

## Sonuç: REFERANS STİL KAZANDI
1. **Senaryo uyumu:** metin "her yetenek söylendiğinde alt alta belirir" diyor → stagger DOĞRU, hepsi-birden YANLIŞ. Eski stil senaryoyu ihlal ediyordu.
2. **Profesyonellik:** damping-200 = keskin, oyun-UI hissi; damping-12 = oyuncak/lastik sekme.
3. **Geçiş:** light-leak wipe (materials'taki gerçek footage, screen blend) sahne arası temiz kesme sağladı — bizde yoktu.

## AMA repo TAKAS EDİLMEZ — mimari fark kritik
| | Bizim repo (video-kurgu-pilot) | Referans repo |
|---|---|---|
| Yapı | scenes.json VERİ-güdümlü | Scene1..11.tsx ELLE-yazılmış, sabit frame no |
| Amaç | Agent çok senaryoyu OTOMATİK işler | İnsan+Claude tek videoyu interaktif kurar |
| Zamanlama | ses cue → beat | `SILENCES[FILE]` ses-sessizlik otomatik kesim |

Referans repo'yu TABAN yapmak = agent otomasyonunu öldürür (her sahne elle TSX). Bizim veri-güdümlü yapı üstün.

## KARAR: Bizim repo + onların teknikleri
- Bizim mimari (scenes.json → bloklar → Remotion) TABAN kalır.
- Onların DESENLERİ absorbe edilir:
  1. **Yay ayarı:** varsayılan damping 12 → **200** (sert snap). Zıpır sadece "abone ol" pop gibi eğlenceli anlarda.
  2. **Stagger:** liste öğeleri `appearFrame + i*stagger`, translateY 40→0 + opacity — AnimatedList deseni.
  3. **Light-leak wipe:** sahne geçişlerinde gerçek footage (screen blend) — `LightLeakWipe` blok.
  4. **Ses-zamanlama:** `SILENCES` deseni → whisper sessizlik tespiti ile beat çıkarımı (SCRIPT_INGEST'e).
  5. **SlideInOverlay** easing tekniği (cubic in/out) — CaptionBox'a.
- Referans repo `reference/` altında salt-okunur desen kaynağı olarak kalır (KOD KOPYALANMAZ — Remotion lisansı; sadece teknik öğrenilir).

## Uygulama durumu
- Kıyas prototipi çalıştı (`Compare.tsx`, `out/compare.mp4`).
- blocks2.tsx'e damping-200 + stagger + LightLeakWipe henüz TAŞINMADI — sonraki iş.
