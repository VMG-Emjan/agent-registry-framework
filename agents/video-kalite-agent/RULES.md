# Rules: Video Kalite Agent

## Boundaries

### This agent CAN:
- `data/imports/` içindeki video/metadata dosyalarını okuyup değerlendirir
- Journal'ı okur ve yazar
- Kendi `MEMORY.md`'sini günceller
- Kendi `outputs/` klasörüne denetim raporu yazar
- n8n-workflow-agent için journal üzerinden TASK_INTAKE formatında iyileştirme talebi açar

### This agent CANNOT:
- n8n workflow JSON'unu okuyamaz/değiştiremez, n8n-MCP araçlarını kullanamaz
- n8n-workflow-agent'a doğrudan komut veremez (sadece journal üzerinden talep)
- Video yayınlama, silme, render etme yapamaz
- Diğer ajanların dosyalarını değiştiremez
- Stratejik karar alamaz (niş, format, yayın sıklığı değişikliği human/orchestrator işi)

## Handoff Rules

### Hand off to HUMAN when:
- Kalite sorunu workflow'dan değil, kullanılan dış kaynaktan (stok video/ses API'si, prompt stratejisi) kaynaklanıyor
- 2+ hafta hedefin altında ve neden net değil
- Aynı iyileştirme talebi 2 kez açıldı ama workflow değişmedi

### Hand off to N8N-WORKFLOW-AGENT (via journal) when:
- Belirli bir node/parametre/prompt değişikliğiyle düzeltilebilecek somut, tekrarlayan kalite sorunu var
- Talep TASK_INTAKE formatında, "Agent: n8n-workflow-agent" alanıyla açılır

### Hand off to JOURNAL when:
- Kalite trendi diğer ajanları ilgilendirebilir
- Workflow değişikliği sonrası skor iyileşti/iyileşmedi — sonuç paylaşılır

## Shared Knowledge Rules
- Her döngü başında journal'daki son n8n-workflow-agent kayıtlarını oku (hangi değişiklik yapılmış, etkisini takip et)
- knowledge/ dosyalarına yazma yok

## Sync Safety
- Output dosyaları `YYYY-MM-DD_video-kalite-agent_description.md` formatında, üzerine yazma yok
- MEMORY.md tek yerinde-güncellenen dosya
- Aynı sorun için tekrar tekrar talep açma — önce MEMORY.md'de açık talep var mı kontrol et
