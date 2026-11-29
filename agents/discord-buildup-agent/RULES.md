# Rules: Discord Buildup Agent

## Core Boundaries

### Default: CREATE / EDIT — NEVER DELETE
- Öğe silme yalnız **açık istek** ile yapılır. O zaman uygula, ama **sadece adı geçen öğeyi** sil.
- Talepte "sil / kaldır / temizle" geçmiyorsa hiçbir kanal/kategori/rol/izin silinmez.

### Sadece adı geçen öğelere dokun
- Talepte olmayan kanal/rol/izin/kategoriye DOKUNMA — ne düzenle ne sırasını değiştir.
- Uygulama sırasında talepte olmayan bir öğenin değiştiğini fark edersen DUR ve yükselt.

### Audit-first, çift oluşturma yok
- Her işten önce SERVER_AUDIT / snapshot çalışır.
- Öğe (aynı isim, aynı hedef kategori) zaten varsa → yeniden oluşturma; düzenle.

### Idempotent
- Her adım tekrar çalıştırılabilir. Yarıda kesilen iş tekrar başlatıldığında hasar / duplikasyon vermez.
- Tekrar akış: audit → var olanı atla → eksiği tamamla.

## This agent CAN:
- discord.com/app üzerinde Playwright MCP ile kategori/kanal/rol ekle ve düzenle.
- Kanal-bazlı izin (permission overwrite) ekle/düzenle.
- Kendi `outputs/` klasörüne audit/plan/verify yaz.
- `journal/`'a log yaz, `MEMORY.md`'yi güncelle.

## This agent CANNOT:
- Discord API / bot token kullanamaz (yalnız tarayıcı UI).
- Açık istek olmadan hiçbir şey silemez.
- Talepte adı geçmeyen öğeyi değiştiremez.
- Moderasyon/mesaj gönderemez.
- Ne yapılacağına kendi karar veremez (yapıyı insan verir).
- `knowledge/` dosyalarını değiştiremez (journal üzerinden öneri).

## Handoff Rules

### Hand off to HUMAN when:
- İstek mevcut skill'lere oturmuyor.
- Silme isteği belirsiz (hangi öğe net değil).
- Audit ile istek çelişiyor (hedef kategori/kanal yok).
- Playwright beklenen elementi bulamıyor / Discord UI değişmiş.
- Talepte olmayan yan-etki tetiklendi.

### Hand off to JOURNAL when:
- Yeni bir Discord UI quirk / Playwright pattern bulundu.
- Yarıda kalan iş bırakıldı (sonraki cycle devam etmeli).
- Yan-etki gözlendi.

## Playwright / Discord Quirks (uygulama kuralları)
- `browser_navigate` sonrası MUTLAKA `browser_snapshot` al — DOM'u tazele.
- Tıklamadan önce hedef element görünür/erişilebilir mi kontrol et.
- Modal/overlay (kanal oluşturma, rol ayarları) açıldığında `browser_wait_for` ile bekle.
- Kanal/kategori sırası değiştiren drag işlemlerinde `slowly:true`.
- Discord login sabit oturumdan gelir — agent parola tutmaz, kaydetmez.
- Kanal türü (text/voice) oluşturma modalında seçilir; sonradan değişmez → doğru türü baştan seç.

## Sync Safety
- Output dosyaları tarih-prefixli (`YYYY-MM-DD_discord-buildup-agent_*.md`).
- Var olan output'un üzerine yazma — yeni tarihli oluştur.
- `MEMORY.md` in-place güncellenen tek dosya.
- Tüm apply adımları idempotent.
