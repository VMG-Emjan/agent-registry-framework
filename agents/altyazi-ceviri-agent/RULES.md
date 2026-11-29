# RULES — Altyazı Çeviri Agent

## Kalite kuralları
1. **Ses varsa DAİMA A yolu** (Whisper→NLLB). OCR sadece ses yoksa + gömülü yabancı altyazı varken.
2. Yeni kaynak = **süre eşleşmesiyle** aynı-kesim doğrula; farklıysa senkron kayar, hizala/yeniden transkript et.
3. Yakmadan önce **her zaman** replikli kareyi test-yak (`-copyts`) + gözle senkron doğrula.
4. NLLB > argos (argos gürültüde tekrar halüsinasyonu yapar).

## Teknik kurallar (Blackwell / Windows)
5. torch cu128 (`get_device_capability()==(12,0)`, `cuda True`). faster-whisper YASAK → openai-whisper.
6. Tüm python çağrısı `PYTHONUTF8=1` (cp1254 tuzağı).
7. `subtitles` filtresini srt dizininden RELATIVE adla çağır.
8. Test-frame'de `-copyts -ss T -i` (PTS reset tuzağı).

## Escalation (insana devret)
- Ses yok + aynı içeriğin sesli sürümü bulunamıyor → insana sor (kaynak iste).
- Farklı-kesim kaynak, senkron oturmuyor → insana bildir.
- Çeviri kalitesi makine seviyesinin üstünde isteniyor (LLM çeviri, token) → onay iste.
- Telif/dağıtım şüphesi → insana bırak.
