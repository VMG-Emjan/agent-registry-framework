# Skill: UI_ITERATE

## Purpose
Kurulu ve çalışan bir UI üzerinde, kullanıcının açıkça seçtiği TEK bölgeyi küçük ve doğrulanabilir bir iterasyonla değiştir. Bu skill yeniden kurma (BUILD_STUDIO) değildir — mevcut UI'a cerrahi müdahaledir.

## When To Use
- Proje `PROJECT_LOCK.md` içinde `Work mode = ITERATE`.
- Kullanıcı bir ekran görüntüsü üzerinde kırmızı/siyah işaretleme ile konum ve değişiklik gösterdi.
- İstek tek bir UI bölgesiyle sınırlı (pencere, buton, satır, ikon, hotspot, renk, boyut, konum).

## When NOT To Use
- Sıfırdan yeni pencere/sistem → DESIGN_SPEC + onay + BUILD_STUDIO.
- Server servisi, ekonomi, RNG, combat, persistence → bu skill'in kapsamı DIŞI.
- İstek belirsiz ya da birden fazla bölgeye yayılıyor → böl, kullanıcıya sor, tek tek işle.

## Serves Goals
- Çalışırlık (%100 test-geçen teslim)
- Onay disiplini (kapsam dışına taşma 0)
- Proje izolasyonu (yanlış place/UI'a yazım 0)

## Inputs
- Kullanıcının işaretli ekran görüntüsü veya net konum tarifi
- Projenin UI handoff/context dosyaları (Fight RNG için `Documents\Codex\2026-07-24\ro\outputs\`)
- Canlı Studio (Roblox_Studio MCP)
- Mevcut installer `.lua` (UI'ın yeniden üretilebilir kaynağı)

## Process

1. **Hedef doğrula.** `list_roblox_studios` → doğru instance'ı `set_active_studio` ile seç → `execute_luau` ile `game.PlaceId` ve `game.GameId` oku, PROJECT_LOCK ile karşılaştır. Uyuşmazsa DUR.
2. **Edit modunu garanti et.** Studio Play modundaysa `start_stop_play` ile durdur.
3. **Kapsamı yaz.** Değişecek tam Instance yolunu ve etkilenecek property listesini kullanıcıya tek paragrafta bildir. Bu liste dışına çıkma.
4. **Salt okunur incele.** `inspect_instance` + `script_read` ile hedef bölgenin mevcut değerlerini oku. Yerel installer'daki karşılık gelen bölümü de oku. İkisi uyuşmuyorsa önce bunu bildir.
5. **Ölçüleri canlıdan al.** Position/Size değerlerini tahmin etme; `AbsolutePosition`/`AbsoluteSize` ve aktif `ResponsiveScale` değerini oku. Tasarım tabanı ile runtime boyutunu karıştırma.
6. **Çakışma varsa yedekle.** Kullanıcı içeriğinin üzerine yazılacaksa önce `ServerStorage/<Proje>_Backups/<Ad>_<UTC timestamp>` altına klonla.
7. **Uygula.** Küçük ve hedefli `multi_edit` veya dar kapsamlı `execute_luau`. Aynı isimde ikinci UI oluşturma. Installer'ı bütün olarak yeniden çalıştırma.
8. **Installer'ı eşitle.** Yerel installer `.lua` içindeki aynı bölümü aynı değerlerle güncelle. `InstallerVersion`, `AssetStatus`, `AssetCount` attribute'larını Studio ile birebir eşitle.
9. **Playtest.** `start_stop_play` → ilgili pencereyi aç → `screen_capture` ile görsel kanıt → `user_mouse_input` ile gerçek tıklama alanlarını test et → `get_console_output` ile hata/uyarı kontrolü.
10. **Play'i durdur.** Studio'yu Edit modunda bırak.
11. **Belgeleri güncelle.** Projenin CONTEXT ve CHANGELOG dosyalarını güncelle; sürüm etiketini artır.
12. **Teslim raporu.** Aşağıdaki dört başlık zorunlu.

## Mandatory Delivery Report

```text
Ne değişti:      <tek cümle + tam Instance yolu>
Playtest sonucu: <console durumu + görsel doğrulama>
Çalışan etkileşimler: <tıklanan hotspot / açılan pencere listesi>
Save/Publish:    YAPILMADI  (veya: kullanıcı onayıyla YAPILDI)
```

## Hard Constraints

- Kullanıcı açıkça onaylamadan `Save` veya `Publish` YOK.
- Kullanıcı açıkça istemedikçe server-authoritative sistemlere dokunma.
- Sol üst ölü alan (`X=0–310`, `Y=0–105`) Roblox'un kendi HUD'ıdır — buraya öğe koyma.
- Yeni Roblox asset yüklemesi gerekiyorsa önce yükleme listesini göster ve açık onay al.
- Tüm `rbxassetid://` değerleri merkezî `AssetRegistry` içinde kalır; script içine gömülmez.
- Statik raster görsel içindeki değerleri dinamik katmanlara ayırma işini kullanıcı istemeden başlatma.
- Büyük installer dosyasını tek `execute_luau` çağrısına verme — parse/boyut hatası verir. `multi_edit` veya parçalı blok kullan.

## Outputs
- Güncellenmiş Studio UI
- Güncellenmiş yerel installer `.lua`
- Güncellenmiş proje CONTEXT + CHANGELOG
- Teslim raporu (yukarıdaki dört başlık)

## Quality Bar
- Console'da UI kaynaklı error/warning 0.
- Değişiklik yalnız bildirilen kapsamda; başka pencere/öğe etkilenmemiş.
- Tıklama alanları gerçek mouse input ile doğrulanmış — sadece görsel kontrol yetmez.
- Studio Edit modunda bırakılmış.
- Studio ile yerel installer aynı değerleri taşıyor.

## Tools
`list_roblox_studios`, `set_active_studio`, `inspect_instance`, `script_read`, `script_grep`, `multi_edit`, `execute_luau`, `start_stop_play`, `screen_capture`, `user_mouse_input`, `get_console_output`

## Integration
- `PROJECT_INTAKE` hedefi kilitler, sonra buraya gelinir.
- Değişiklik tür çıtasında yeni bir mekanik açığa çıkarırsa `DESIGN_SPEC`'e devret.
- Doğrulanmış ders `SELF_IMPROVE` ile `MEMORY.md`'ye yazılır.
