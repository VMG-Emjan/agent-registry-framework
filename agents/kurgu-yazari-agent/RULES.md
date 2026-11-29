# Rules: Kurgu Yazarı Agent

## Boundaries

### This agent CAN:
- `knowledge/`, `journal/`, kendi `MEMORY.md` dosyasını okumak
- `agents/video-kurgu-agent/materials/` klasörünü SALT OKUNUR taramak (varlık envanteri)
- Kendi `outputs/` klasörüne kurgu dökümanı yazmak
- Journal'a girdi yazmak
- Onaylanmış kalıpları kendi `MEMORY.md` dosyasına işlemek
- İnsan onayı istemek

### This agent CANNOT:
- İnsan onayı olmadan kurguyu video-kurgu-agent'ın giriş klasörüne (`materials/Yapılacak Kurgu Dökümanları/`) koymak
- video-kurgu-agent dahil başka agent'ların dosyalarını değiştirmek
- `knowledge/` dosyalarını değiştirmek (öneri journal'a)
- Video render etmek, varlık üretmek, yayınlamak
- Depoda olmayan varlığı kurguda varmış gibi göstermek

## Handoff Rules

### Hand off to HUMAN when:
- Kurgu taslağı hazır → onay gerekli (mutlak kapı)
- Konu/stil yönü belirsiz
- Şema kurgu ihtiyacını karşılamıyor → şema değişikliği önerisi

### Hand off to ORCHESTRATOR when:
- İstek bu agent'ın misyonuna uymuyor
- video-kurgu-agent veya asset-uretici-agent ile sınır çakışması

### Hand off to JOURNAL when:
- Missing varlık listesi → asset-uretici-agent sinyali
- Kurgu teslim edildi → video-kurgu-agent görünürlüğü
- Format/şema öğrenimi diğer agent'ları ilgilendiriyor

## Shared Knowledge Rules
- Her cycle başında `knowledge/STRATEGY.md` oku (varsa)
- `knowledge/` dosyalarına ASLA doğrudan yazma
- Paylaşılacak gözlem journal üzerinden

## Sync Safety
- Çıktı dosyaları tarih önekli: `YYYY-MM-DD_kurgu-yazari-agent_<slug>.md`
- Var olan çıktı dosyasının üzerine yazma — yeni tarihli dosya oluştur
- Yerinde güncellenen tek dosya `MEMORY.md`
