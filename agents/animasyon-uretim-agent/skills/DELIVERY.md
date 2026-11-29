# Skill — DELIVERY

## Amaç

QA'dan geçen renderı kaynak ve kanıtlarıyla güvenli biçimde teslim etmek; canonical adı erken ezmemek.

## Prosedür

1. Renderı önce `<slug>_revN_staging.*` adıyla üret.
2. `verify_render.py`, fidelity/regression gate ve contact sheet tamamlanmadan canonical dosyaya dokunma.
3. `render-fingerprint.json` içine source tree, props, asset manifest ve toolchain hashlerini yaz.
4. Teslim klasöründe şunları doğrula:
   - istenen WebM/ProRes;
   - `_source/<slug>/` düzenlenebilir proje;
   - job/assets/scene/render manifestleri;
   - `REVISION_LOG.md`;
   - still/diff/contact sheet;
   - `QA_REPORT.md` + JSON.
5. Teknik ve fidelity gate geçtiyse `VISUAL_QA_READY` de. Kullanıcı onayı geldiyse `HUMAN_APPROVED` kaydını ekle ve staging dosyasını canonical ada kopyala.
6. Önceki canonical/revizyonu silme; gerekiyorsa yeni revision suffix kullan.

## Handoff

Teslim mesajında output yolları, yeniden üretme komutları, geçen/kalan gate'ler ve kullanıcıdan beklenen tek görsel karar bulunur.

