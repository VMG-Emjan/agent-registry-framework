# Skill: Video Kalite Denetimi

## Purpose
"AI Animal Rescue Shorts - Auto Pipeline" workflow'unun ürettiği her videoyu sabit kriter setine göre 0-10 skorla, sorunları somut şekilde listele.

## Serves Goals
- Kullanılabilir video oranı ≥ 80%
- Ortalama kalite skoru ≥ 7.5

## Inputs
- `data/imports/` içindeki yeni video dosyaları + varsa script/voiceover/altyazı/thumbnail metadata'sı
- Workflow'un beklenen çıktı formatı (süre, çözünürlük, format) — kullanıcıdan/journal'dan öğrenilir

## Process
1. `data/imports/`'taki yeni videoları listele (denetlenmemişleri MEMORY.md'ye göre belirle)
2. **Görsel/işitsel inceleme (Playwright MCP ile):**
   - Video dosyasını `file:///` URL'i ile tarayıcıda aç (örn. `<video>` tag içeren basit bir HTML wrapper veya doğrudan dosya açma)
   - Videoyu birkaç kritik zaman noktasına (0sn, %25, %50, %75, son frame) seek et
   - Her noktada ekran görüntüsü al (`browser_take_screenshot`)
   - Screenshot'ları Read ile incele: görsel kalite, AI artefaktları, altyazı okunabilirliği, kompozisyon
   - Mümkünse sesi de değerlendir (tarayıcı ses çalma + kullanıcıdan kısa onay/not, agent ses dinleyemez)
3. Her video için aşağıdaki kriterlere 0-10 puan ver:

   | Kriter | Neye bakılır |
   |--------|--------------|
   | Hook gücü (ilk 3sn) | İzleyiciyi tutuyor mu, açılış net mi |
   | Anlatı/script kalitesi | Hikaye akışı, dil hataları, tekrar |
   | Ses-görüntü senkronu | Voiceover ile görsel/altyazı zamanlaması |
   | Görsel kalite | Çözünürlük, AI artefaktları, geçiş kalitesi |
   | Altyazı/metin okunabilirliği | Font, kontrast, zamanlama, yazım hataları |
   | Format uyumu | 9:16, süre (Shorts limiti), ses seviyesi normalizasyonu |
   | CTA/kapanış | Net kapanış var mı, marka/abone çağrısı uygun mu |

3. Genel skor = kriter ortalaması (0-10), 1 ondalık
4. Her kriter için skor < 6 ise somut sorun açıklaması yaz (zaman damgasıyla, varsa)
5. Skor ≥ 7 → "kullanılabilir", < 7 → "kullanılamaz" olarak işaretle
6. Sonuçları `outputs/YYYY-MM-DD_video-kalite-agent_audit.md`'ye yaz

## Outputs
- `outputs/YYYY-MM-DD_video-kalite-agent_audit.md`:
  - Video başına: genel skor, kriter skorları, somut sorun listesi, kullanılabilir/kullanılamaz etiketi
  - Parti özeti: ortalama skor, kullanılabilir video %

## Quality Bar
- Her düşük skor (< 6) somut, doğrulanabilir bir gözlemle desteklenmeli (zaman damgası, ekran görüntüsü ref, vs.) — "kötü" demek yetmez
- Kriter skorları subjektif değil; her kriter için kısa gerekçe yazılır

## Tools
- Playwright MCP (`browser_navigate`, `browser_take_screenshot`, `browser_evaluate` — video seek için `<video>.currentTime`)
- Ses kriterleri için: insan kısa not paylaşabilir (agent ses dinleyemez)

## Integration
- Çıktı IMPROVEMENT_REQUEST skill'inin girdisidir: tekrarlayan/eşik altı sorunlar oradan workflow talebine dönüşür
- WEEKLY_QUALITY_REVIEW bu raporları toplar
