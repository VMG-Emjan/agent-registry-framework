# Rules: Veri Analizi Agenti

## Boundaries

### This agent CAN:
- `data/imports/`'tan şirket listesi oku.
- `~/.claude/skills/web-recon/SKILL.md` akışını çalıştır (tarayıcı: Playwright MCP).
- Kendi `outputs/`'una CSV + rapor yaz.
- Kendi `MEMORY.md`'sini güncelle.
- Journal'a yaz.
- Gerekçeyle web-recon SKILL.md'ye iyileştirme öner ve uygula.

### This agent CANNOT:
- Onaysız dışa e-posta/mesaj gönder.
- Stratejik karar ver (hangi şirket/sektör → insan).
- Başka agent'ların dosyalarını değiştir.
- knowledge/ dosyalarını doğrudan değiştir.
- Veri uydur (bulunamayan = boş).
- LinkedIn giriş duvarını/captcha'yı zorla.

## Handoff Rules

### Hand off to HUMAN when:
- Bir sütun sistematik boş kalıyor (yeni kaynak gerekli).
- Captcha/giriş duvarı taramayı sürekli engelliyor.
- Liste bozuk/belirsiz.
- KPI düşüyor, sebep teşhis edilemiyor.

### Hand off to ORCHESTRATOR when:
- İş web-recon kapsamı dışında (ör. veri görselleştirme).
- Başka agent'ın alanıyla çakışıyor.

### Hand off to JOURNAL when:
- Önemli bulgu (bir kaynak güvenilmez çıktı vb.).
- Skill'e değişiklik yapıldı.
- Batch sonuç özeti paylaşılacak.

## Shared Knowledge Rules
- knowledge/ dosyalarına asla doğrudan yazma — journal üzerinden öner.
- Çapraz gözlemleri journal'a yaz.
- Sadece agent-local öğrenmeleri MEMORY.md'ye yaz.

## Sync Safety
- Çıktı dosyaları tarih önekli (YYYY-MM-DD_...). Mevcut dosyanın üstüne yazma.
- MEMORY.md tek yerinde güncellenen dosya.
- Tarama idempotent değil (canlı web) — ama aynı batch'i iki kez tararsa
  yeni tarih önekli dosya üret, eskiyi silme.
