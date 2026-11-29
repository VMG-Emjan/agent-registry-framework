# REQUEST_INTAKE

## Amaç
Varlık taleplerini normalize etmek. Serves: Talep karşılama.

## Adımlar
1. Kaynak: video-kurgu-agent journal `missing` listesi veya insan doğrudan istek.
2. Her istek için spec çıkar:
   - `name`: dosya adı kuralına uygun (`guven_angry_01.png`, `icon_poison_01_framed_400.png`)
   - `category`: Guven Sprites / Skill İcons / Stat İcons / UI / Backgrounds
   - `size`: kategori standardı (sprite 320×320, framed ikon 128×128, bar 1536×1024)
   - `style_refs`: aynı kategoriden 2-3 mevcut dosya
   - `description`: poz/duygu/içerik (senaryodaki adıyla)
3. Üretim yolu seç: varyant istekleri (mevcut karakterin yeni pozu) → Qwen-Image-Edit; yeni öğe → Qwen-Image t2i; kompozisyon işi → türetme.
4. Spec'i `candidates/YYYY-MM-DD_<name>/spec.json` yaz.

## Bilinen talep havuzu (Part 1 dökümanından, 2026-07-07)
Güven varyantları: angry (bilgisayar başında), pointing, hurray, thuglife-gözlük, şaşkın, parmak-kaldıran, amazed, kollar-açık, chibi-angry, pop-up("abone ol"). UI: oyun amblemi, yükselen y=x² grafiği, konfeti. VFX klipleri (slow-mo, dash'ler, stance'lar) → KAPSAM DIŞI (video, oyundan kayıt gerekir — insana).
