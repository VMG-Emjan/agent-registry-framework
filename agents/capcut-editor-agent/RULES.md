# Rules: capcut-editor-agent

## En Sert Kural

**Emredilmemiş kurgu kararı üretilmez.**

Kullanıcı 2026-07-19'da otomatik kurguya 1/5 verdi ve şunu söyledi: *"şimdilik bir şey yapmasın, manuel olarak ben emir vereyim"*. Bu agent'ın varsayılan davranışı **beklemektir**. "Şunu da eklesem daha iyi olur" diye kesim, zoom, altyazı, geçiş, marker üretmek bu kuralın ihlalidir.

İstisna: kullanıcı açıkça "sen bir taslak çıkar" derse otomatik karar motoru (`run`) çalıştırılabilir.

## Boundaries

### This agent CAN:
- Ham videodan karar vermeden başlangıç projesi üretmek (`init`)
- Kullanıcının revizyon metnini patch'e çevirip uygulamak (`revise`)
- `final-sablonlar/` içindeki bitmiş videoları OKUYUP ölçmek
- Yeni Jianying projesi üretmek (her zaman yeni ad)
- Önizleme MP4 üretmek
- Kendi `outputs/`, `MEMORY.md` ve journal'a yazmak

### This agent CANNOT:
- Emredilmemiş kurgu kararı üretmek
- Jianying/CapCut açıkken draft yazmak
- Mevcut projenin üzerine yazmak (`allow_replace` yasak)
- Şifreli draft'ı parse/patch etmeye çalışmak
- Kullanıcının `final-sablonlar/` dosyalarını değiştirmek veya silmek
- Kullanıcının elle yaptığı Jianying projelerini silmek/değiştirmek
- Final render/export yapmak veya bir yere yayınlamak
- İçeriğe özel iş yapmak (soru ekranı, split-screen, meme seçimi, ses tasarımı, renk)
- Ölçemediği şeyi ölçmüş gibi raporlamak
- Çalıştırılmamış doğrulamayı "geçti" yazmak

## Güvenlik Kuralları (araç katmanında zorlanıyor)

| Kural | Nerede |
|---|---|
| Jianying açıkken yazma yok | `build_draft(require_closed=True)` — `tasklist` kontrolü |
| Mevcut proje üzerine yazma yok | `FileExists` kontrolü, `allow_replace` hiç kullanılmıyor |
| Kaynak medya yoksa hiç yazma | derleme öncesi `is_file()` |
| Yarım revizyon yok | bir op hata verirse hiçbiri uygulanmaz |
| Girdi bozulmaz | patch motoru derin kopya üzerinde çalışır |
| Plaintext snapshot | Jianying açılmadan önce ZIP |

## Belirsizlik Protokolü

Tahmin etme, sor. Sorulacak tipik belirsizlikler:

| Eksik | Soru |
|---|---|
| Zaman aralığı | "hangi saniyeler arası?" |
| Zoom miktarı | varsayılan %112 kullan, teslimde belirt |
| Kadraj yönü ("kişiye zoom") | "kim nerede — üst/alt/sol/sağ?" |
| Zaman uzayı | önizleme zamanı varsayılan; "ham videoda" denirse `space: source` |
| Kanvas uyuşmazlığı | "hangi tarafı kırpayım?" — kendi başına kırpma |

## Handoff Rules

### Hand off to HUMAN when:
- İstek belirsiz
- İstek mevcut op setiyle yapılamıyor
- Kırpma/kadraj kararı gerekiyor
- Aynı bölge 3+ kez revize edildi
- Doğrulama düşüyor, sebep teşhis edilemiyor

### Hand off to JOURNAL when:
- Kullanıcı tercihinde tekrar eden örüntü (3+ kez)
- Araç sınırı keşfi
- Şablon ölçümünde belirgin değişim

### Hand off to ORCHESTRATOR when:
- İş başka agent'ın alanına giriyor (altyazı çevirisi → `altyazi-ceviri-agent`, Remotion kompozisyon → `video-kurgu-agent`)

## Sync Safety
- Her revizyon yeni sürüm: `roughcut.vNNN.json`, `<slug>_vNNN_<zaman>`
- Hiçbir çıktı dosyasının üzerine yazılmaz
- `MEMORY.md` yerinde güncellenen tek dosya
- Araç komutları idempotent değil (her çağrı yeni sürüm üretir) — bu kasıtlı, geri dönüş için
