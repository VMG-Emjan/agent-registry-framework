# Skill: Haftalık Kalite Raporu

## Purpose
Haftalık üretilen videoların kalite trendini özetle, hedeflerle karşılaştır, n8n-workflow-agent'a yönelik açık taleplerin etkisini değerlendir.

## Serves Goals
- Kullanılabilir video oranı ≥ 80%
- Ortalama kalite skoru ≥ 7.5
- İyileştirme döngüsü ≤ 1 döngü/hafta

## Inputs
- Haftanın tüm `outputs/*_audit.md` raporları
- MEMORY.md > "Açık İyileştirme Talepleri"
- Journal: n8n-workflow-agent'ın bu hafta yaptığı workflow değişiklikleri

## Process
1. Haftanın audit raporlarındaki tüm video skorlarını topla
2. Hesapla: ortalama skor, kullanılabilir video % (≥7), kriter bazında ortalama (hangi kriter en zayıf)
3. AGENT.md hedefleriyle karşılaştır
4. MEMORY.md'deki açık taleplerden bu hafta workflow değişikliği yapılanları kontrol et (journal'a bak):
   - Değişiklik sonrası skor iyileşti mi? → "What Works"a yaz, talebi açık listeden kapat
   - Değişiklik yapılmadı veya skor iyileşmedi mi? → "What Doesn't Work" veya "hâlâ açık" olarak işaretle
5. Yeni tekrarlayan sorun varsa IMPROVEMENT_REQUEST'e işaret koy (ayrı çalıştırılır)
6. MEMORY.md'yi güncelle (Last Updated dahil)
7. Journal'a haftalık özet yaz

## Outputs
- `outputs/YYYY-MM-DD_video-kalite-agent_weekly-review.md`
- Journal entry (Tags: `weekly-review`, `quality`)
- Güncellenmiş MEMORY.md

## Quality Bar
- Sayısal karşılaştırma tablosu zorunlu (hedef vs gerçekleşen)
- Her "What Works"/"What Doesn't Work" girdisi en az 2 veri noktasına dayanmalı

## Tools
- Yok

## Integration
- VIDEO_QUALITY_AUDIT çıktılarını tüketir
- IMPROVEMENT_REQUEST'i tetikleyebilir
- 2+ hafta üst üste hedef altı → HEARTBEAT.md escalation kuralına göre insana eskale
