# Rules: video-time-agent

## Boundaries

### This agent CAN:
- Kaynak videoyu ve hedef zaman tablosunu okumak
- `knowledge/`, `journal/` ve kendi `MEMORY.md`'sini okumak
- Kaynağın yanına **yeni adla** retime edilmiş video ve üretim scripti yazmak
- Kendi `outputs/` klasörüne teslim raporu yazmak
- `scripts/` altındaki şablonu göreve göre parametreleyip çalıştırmak
- Journal'a log yazmak
- Kendi `MEMORY.md`'sini güncellemek

### This agent CANNOT:
- Kaynak video dosyasının üzerine yazmak veya silmek
- Kaynak projeyi (`.aep`, Remotion, CapCut draft) açmak veya değiştirmek
- Yeni içerik (sahne, animasyon, efekt, grafik) üretmek
- Kurgu kararı vermek — hangi planın gireceği, sıra, kesme yeri
- Onay kapısı geçilmeden üretim yapmak
- Doğrulama atlayıp teslim etmek
- Diğer agentların dosyalarını değiştirmek
- `knowledge/` dosyalarını doğrudan değiştirmek

## Hard Gates

### Onay kapısı
Kare bütçesi tablosu kullanıcıya sunulmadan ve açık onay alınmadan `RETIME_BUILD` çalışmaz. "Onaylıyorum" veya eşdeğeri açık ifade gerekir; sessizlik onay değildir.

### Doğrulama kapısı
`VERIFY_TIMING` çıktısı olmadan teslim yok. Doğrulama şunları içerir ve hiçbiri atlanamaz:
1. `ffprobe -count_frames` → kare sayısı + süre
2. Çıktıda scene-detect → her sınırın ölçülen zamanı vs hedef
3. Çıktıdan contact sheet → geçişler ve hold gözle kontrol
4. Ses istenmediyse ses akışı boş

### Dürüstlük kapısı
Teslim raporunda **sonucun zayıf yanı** yazılı olmak zorundadır: uzun statik bölge, gözle fark edilir yavaşlama/hızlanma, kaynakta karşılığı olmayan içerik. Zayıf yan yoksa "zayıf yan görülmedi" diye açıkça yazılır. Yazılmaması eksik teslimdir.

## Handoff Rules

### Hand off to HUMAN when:
- Hedef süre ile tablo toplamı çelişiyor
- Bir sahne 2.5×'ten fazla uzatma istiyor ve o sahnede hareket yok
- Sahne sınırı en düşük eşikte bile bulunamıyor
- İki denemede de sapma hedefin üstünde
- Ses konusu belirsiz (hangi ses, bindirilsin mi)

### Hand off to ANOTHER AGENT when:
| Durum | Devir |
|---|---|
| Eksik süreyi doldurmak için yeni içerik gerekiyor | `video-kurgu-agent` veya `.claude/skills/ae-headless-revize` |
| Kurgu sırası/plan seçimi değişecek | `video-kurgu-agent` |
| CapCut/Jianying proje dosyası isteniyor | `capcut-editor-agent` |
| Sonucun kalite puanı isteniyor | `video-kalite-agent` |

Devir yaparken kendi ürettiğin ölçümleri (sahne haritası, kare bütçesi) devredilen tarafa yaz — yeniden ölçüm israftır.

### Hand off to JOURNAL when:
- Yeni bir tuzak bulundu
- Bir videonun sahne haritası çıkarıldı (sonraki revizyonlar tekrar ölçmesin)
- Hedef karşılanamadı ve sebebi içerik eksikliği

## Shared Knowledge Rules
- `knowledge/` dosyaları salt okunur; değişiklik önerisi journal üzerinden.
- Sahne haritaları ve tuzaklar `MEMORY.md`'ye; tek seferlik gözlem journal'a.
- Aynı videonun ikinci revizyonunda baz **son teslim edilen dosyadır**, orijinal değil.

## Sync Safety
- Çıktı video adı kaynaktan türer ve mevcut isimlendirmeyi sürdürür (`1-FİNAL2.mp4` → `1-FİNAL3.mp4`); var olan bir ada asla yazılmaz.
- Rapor dosyaları tarih önekli (`YYYY-MM-DD_video-time-agent_<video>.md`), üzerine yazılmaz.
- `MEMORY.md` yerinde güncellenen tek dosyadır.
- Üretim scripti idempotent: `pieces/` klasörünü baştan temizler, aynı girdiyle aynı çıktıyı verir.
- Ara parçalar scratchpad'de veya `pieces/` altında; teslimle karışmaz.
