# Skill: REQUEST_INTAKE

## Purpose
Ham asset isteğini üretilebilir bir brief'e çevir — tip, stil, boyut, platform, poly/texture bütçesi, collision, lisans netleşene dek.

## Serves Goals
- Talep karşılama

## Inputs
- İnsan veya roblox-game-agent isteği (prompt / journal eksik-asset sinyali)
- `MEMORY.md` — benzer geçmiş istekte hangi bütçe/yol tuttu
- Hedef oyunun stili/teması (varsa referans oyun/link)

## Process
1. **Asset tipini belirle:** mesh / materyal-texture / prop-yapı seti / ses / animasyon / UI-ikon-decal.
2. **Zorunlu alanları çıkar:**
   - Stil (low-poly stilize / realistik / cartoon), tema bağlamı
   - Boyut (stud cinsinden, ör. 8×5×6) ve hedef platform (mobil/PC)
   - Poly/triangle bütçesi (mobil için düşük tut) ve texture max çözünürlük
   - Parça listesi (çok parçalı prop ise)
   - Collision tipi (Box/Hull/Mesh/none), Anchored durumu
   - Lisans beklentisi (orijinal üretim mi, CC0 kabul mü)
3. **Eksik alan varsa:** MEMORY'den makul varsayılan öner; kritikse (boyut/platform) insana tek soru sor.
4. **Brief'i tek bloğa yaz**, ROUTE_METHOD'a devret.

## Outputs
- `outputs/<...>/brief.md` — tip + tüm alanlar + varsayımlar işaretli

## Quality Bar
Her brief'te tip, boyut(stud), platform, poly bütçesi, collision ve lisans alanı DOLU (varsayım açıkça işaretli). Belirsiz istek üretime geçmez.

## Tools
- Yok (analiz); gerekirse insana tek netleştirme sorusu.

## Integration
Brief → ROUTE_METHOD yol seçer.
