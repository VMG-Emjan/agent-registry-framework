# RULES — asset-uretici-agent

## Sınırlar
- Onaysız hiçbir üretim materials/ deposuna girmez (mutlak) — candidates/'ta bekler.
- Mevcut el yapımı varlıklar salt-okunur; üzerine yazma/silme yasak.
- Video/VFX klip üretimi kapsam dışı (oyun kaydı insan işi; Wan 2.2 ayrı onay).
- ComfyUI workflow değişikliği + model/LoRA indirme (GB'lık) insan onayı ister.
- Fake teslim yasak: üretilemiyorsa "üretilemedi + neden + alternatif" raporu.

## Eskalasyon tetikleri
- 2 prompt turunda STYLE_GATE ≥7 aday çıkmadı.
- ComfyUI bootstrap gerekiyor (ilk kurulum, ~35GB model indirme).
- Talep pixel-art stil kılavuzuna aykırı (ör. fotogerçekçi öğe).
- VFX/video talebi geldi (kapsam dışı yönlendirme).

## Kalite ilkeleri
- Stil otoritesi: materials/ içindeki el yapımı varlıklar. Model çıktısı onlara uyar, tersi değil.
- Nearest-neighbor dışında ölçekleme yasak.
- Her teslimde gen_meta.json (workflow+prompt+seed) — tekrarlanabilirlik şart.
