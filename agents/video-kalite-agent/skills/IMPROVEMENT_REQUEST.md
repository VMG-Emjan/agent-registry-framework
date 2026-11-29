# Skill: İyileştirme Talebi Oluşturma

## Purpose
VIDEO_QUALITY_AUDIT'te tespit edilen tekrarlayan/önemli sorunları, n8n-workflow-agent'ın workflow'u güncellemesi için somut, uygulanabilir bir talebe dönüştür ve journal'a yaz.

## Serves Goals
- İyileştirme döngüsü ≤ 1 döngü/hafta
- Kullanılabilir video oranı ≥ 80%

## Inputs
- Son VIDEO_QUALITY_AUDIT raporu/raporları (`outputs/`)
- MEMORY.md > "Açık İyileştirme Talepleri" (mükerrer talep açmamak için)

## Process
1. Audit raporlarından eşik altı (< 7) ve **tekrarlayan** (en az 2 videoda görülen) sorunları çıkar
2. Her sorun için, mümkünse workflow tarafında hangi node/adımın etkili olabileceğini tahmin et (örn: "altyazı zamanlaması kayıyor → caption generation node'unun timing parametresi", "ses çok kısık → audio normalization adımı eksik/yanlış konfigüre")
   - Workflow'un iç yapısını bilmiyorsan node ismi tahmin etme; sorunu işlevsel olarak tarif et (n8n-workflow-agent kendi workflow'unu bilir)
3. MEMORY.md > "Açık İyileştirme Talepleri" listesini kontrol et — aynı sorun zaten açık taleplerdeyse, yeni talep AÇMA; bunun yerine journal'a "hâlâ devam ediyor" notu düş
4. Yeni/farklı sorunlar için `journal/entries/YYYY-MM-DD_HHMM.md` dosyasını TASK_INTAKE formatında oluştur:
   - **Agent:** n8n-workflow-agent
   - **What:** Sorunun işlevsel tanımı + somut örnek (hangi video, hangi kriter, hangi skor)
   - **Why:** Hangi KPI'yı etkiliyor (kullanılabilir video oranı / ortalama skor)
   - **Priority:** Kaç videoyu etkilediğine göre High/Medium/Low
   - **Expected Output:** Beklenen sonuç (örn: "altyazı-ses senkronu ±0.3sn içinde olmalı")
5. Açılan talebi MEMORY.md > "Açık İyileştirme Talepleri"ne ekle (tarih + kısa özet + journal dosya adı)

## Outputs
- `journal/entries/YYYY-MM-DD_HHMM.md` (Tags: `improvement-request`, `n8n-workflow-agent`, ilgili kriter adı)
- MEMORY.md güncellemesi (açık talep listesi)

## Quality Bar
- Talep, n8n-workflow-agent'ın WORKFLOW_DESIGN/VALIDATE/DEPLOY akışına doğrudan girebilecek netlikte olmalı — "videolar kötü" gibi belirsiz talep yasak
- Her talep en az 1 somut video örneğine referans verir
- Mükerrer açık talep yok (önce MEMORY.md kontrol edilir)

## Tools
- Yok (dosya yazımı)

## Integration
- Girdi: VIDEO_QUALITY_AUDIT çıktıları
- Çıktı: n8n-workflow-agent journal'ı okuyarak ilgili talebi WORKFLOW_DESIGN skill'ine girdi olarak alır
- Sonraki WEEKLY_QUALITY_REVIEW, talebin sonuçlanıp sonuçlanmadığını (skor değişimiyle) değerlendirir
