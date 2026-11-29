# Skill: PROJECT_INTAKE

## Purpose
İnsan isteğini, yerel kaynak dosyalarını ve hedef Roblox projesini tek bir doğruluk paketine dönüştür; eski görevlerin repo/Place bilgisinin yanlışlıkla yeniden kullanılmasını engelle.

## Serves Goals
- Girdi sadakati (kaynakların %100 envanteri)
- Proje izolasyonu (yanlış repo/Place yazımı 0)
- Onay disiplini

## Inputs
- İnsan isteği ve açık kararları
- `data/imports/<proje>/` altındaki brief, DOCX/PDF/Markdown ve referans görselleri
- Varsa mevcut yerel repo ve `default.project.json`
- Canlı Studio listesi (yalnız kimlik okuma; yazma yok)
- `MEMORY.md` ve görevle ilgili journal girdileri (geçmiş bağlam, hedef seçimi değil)

## Process
1. **Kaynak envanteri çıkar.** Her dosyanın adını, rolünü ve okunabilirlik durumunu kaydet. Görselleri yalnız dosya adıyla değil içerikleriyle eşleştir.
2. **Gerçekleri ayır.** `CONFIRMED`, `ASSUMPTION`, `OPEN_DECISION`, `OUT_OF_SCOPE` başlıkları altında gereksinimleri sınıflandır.
3. **Çelişkileri listele.** Örneğin sword/axe adlandırması, para birimi, reset kapsamı veya eksik UI sekmesi gibi uyuşmazlıkları çözülmeden gizleme.
4. **Hedef proje kilidi oluştur.** Şu alanları doldur:
   - proje adı
   - yeni/mevcut proje durumu
   - yerel repo yolu
   - `default.project.json` yolu
   - place adı ve kimliği
   - aktif Studio oturumu
   - kaynak doğruluk modeli: `ROJO_SOURCE` veya açıkça onaylanmış `STUDIO_ONLY`
5. Hedef kilidi eksikse `PLAN_ONLY` durumunda kal; hiçbir repo/Studio yazımı yapma.
6. Normalize edilmiş intake özetini DESIGN_SPEC ve ANALYZE_GENRE'e devret.

## Outputs
- Tasarım dokümanının `Source Brief`, `Open Decisions` ve `Project Lock` bölümleri.
- Kaynak envanteri ve çelişki listesi.
- Çalışma modu: `PLAN_ONLY` veya `BUILD_APPROVED`.

## Quality Bar
- Girdi klasöründeki bütün dosyalar envantere girmiş olmalı.
- Eski MEMORY/journal hedefi güncel hedef olarak kabul edilmemeli.
- Hedef proje kilidi ve açık kullanıcı onayı olmadan yazma aracı çağrısı 0 olmalı.
- Kritik belirsizlikler varsayımla kapatılmamalı.

## Tools
- Yerel dosya okuma/arama araçları
- Roblox Studio MCP yalnız proje kimliğini salt okunur doğrulamak için

## Integration
Pipeline'ın ilk adımıdır. Çıktısı ANALYZE_GENRE ve DESIGN_SPEC'e gider; proje kilidi BUILD_STUDIO'nun hard gate'idir.
