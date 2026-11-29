# Skill: STRUCTURE_APPLY

## Purpose
Kategori ve kanal ekle veya düzenle (isim, sıra, tür text/voice). Planı canlı sunucuya direkt uygular.

## Serves Goals
- İstek tamlığı (her yapı maddesi uygulanır)
- Doğruluk (doğru kategori altında, doğru isim/tür)

## Inputs
- REQUEST_PARSE planı — yapı maddeleri (kategori/kanal, create/edit)
- SERVER_AUDIT envanteri — duplikasyon kontrolü
- Canlı sunucu: discord.com/app (Playwright MCP)

## Process
1. Plandaki yapı maddelerini sırayla al (önce kategoriler, sonra kanallar).
2. Her madde için audit'e bak: **öğe zaten var mı?**
   - Var → **edit** yolu (yeniden oluşturma).
   - Yok → **create** yolu.
3. **Kategori ekle:** kanal listesinde "+" / sağ-tık → Create Category → isim yaz → oluştur. Modal açılınca `browser_wait_for`.
4. **Kanal ekle:** hedef kategoride "+" → Create Channel → **tür seç (Text/Voice — modalda, sonradan değişmez)** → isim yaz → oluştur.
5. **Düzenle:** öğeye hover → dişli (Edit) → isim/ayar değiştir → Save.
6. **Sıra:** gerekiyorsa drag-drop ile taşı — `browser_drag` + `slowly:true`, drop'u snapshot ile doğrula.
7. Her madde sonrası `browser_snapshot` → uygulandığını gör, sonrakine geç.
8. Yalnız plandaki öğelere dokun. Başka kategori/kanal sırasını bozma.

## Doğrulanmış Kanal-Oluşturma Recipe (2026-07-01, Example Studio)
Adım adım, gerçek UI'da test edildi:
1. **Audit'i `filename`+grep ile al** — full snapshot 50KB+, context taşırır. `browser_snapshot(filename:"audit.md")` → `grep` ile ref bul.
2. Hedef kategorinin `button "Kanal Oluştur"` (+) elemanına `browser_click`.
3. `dialog "Kanal Oluştur"` açılır; başlıkta hedef doğrulanır: `"-= <Kategori> =- kategorisinde"`. Yanlış kategori yazıyorsa DUR.
4. Tür: `radiogroup "Metin Kanal Türü"` — **Metin default checked**. Ses/Forum/Duyuru/Sahne gerekiyorsa ilgili `radio`'ya tıkla.
5. `textbox "Kanal Adı"`ya `browser_type` ile isim.
6. **Taze snapshot al** — alt `button "Kanal Oluştur"` isim boşken `[disabled]`, isim girilince aktif olur ve **ref değişir**. Yeni ref'e `browser_click`.
7. Başarı doğrulaması: URL yeni kanal id'sine döner, sayfa başlığı `#<isim>` olur.

## Doğrulanmış Mesaj-Gönderme Recipe (yalnız açık istekle)
1. Kanal açık; `textbox "#<kanal> kanalına mesaj gönder"` bul.
2. `browser_type(text, submit:true)` → Enter ile gönder.
3. Doğrula: snapshot'ta `article` içinde mesaj metni + gönderim saati.
Not: mesajlaşma agent non-goal'u; yalnız kullanıcı açıkça isteyince (ör. test mesajı) yapılır.

## Outputs
- Canlı sunucuda uygulanmış kategori/kanal yapısı
- Uygulama notları journal + verify için (hangi madde create/edit)

## Quality Bar
- Her yapı maddesi doğru hedef kategori altında, doğru isim + doğru tür.
- Var olan öğe düzenlendi, çift oluşturulmadı.
- Talepte olmayan hiçbir kanal/kategori sırası değişmedi.
- Yarıda kesilse tekrar çalıştırıldığında duplikasyon yok (idempotent).

## Tools
- Playwright MCP: `browser_navigate`, `browser_snapshot`, `browser_click`, `browser_type`, `browser_wait_for`, `browser_drag` (slowly:true), `browser_select_option`

## Integration
- REQUEST_PARSE'tan yapı maddelerini alır.
- ROLE_PERMISSION_APPLY ile aynı cycle'da çalışabilir (önce yapı, sonra izin).
- CHANGE_VERIFY uygulananı planla karşılaştırır.
