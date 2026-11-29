# Skill: ROLE_PERMISSION_APPLY

## Purpose
Rol ekle/düzenle (renk, isim) ve kanal-bazlı izin (permission overwrite) ekle/düzenle. İstekte rol/izin maddesi varsa çalışır.

## Serves Goals
- İstek tamlığı (her rol/izin maddesi uygulanır)
- Doğruluk (doğru rol, doğru kanal, doğru izin)

## Inputs
- REQUEST_PARSE planı — rol/izin maddeleri (create/edit)
- SERVER_AUDIT envanteri — mevcut roller + izinler (duplikasyon kontrolü)
- Canlı sunucu: discord.com/app (Playwright MCP)

## Process
1. Plandaki rol/izin maddelerini al (yapı maddelerinden SONRA — kanal önce var olmalı).
2. Her madde için audit'e bak: **rol/izin zaten var mı?** Var → edit, yok → create.
3. **Rol ekle:** Server Settings → Roles → Create Role → isim yaz → renk seç → Save. Modal açılınca `browser_wait_for`.
4. **Rol düzenle:** Roles listesinde rolü seç → isim/renk değiştir → Save Changes.
5. **Kanal-bazlı izin:** hedef kanal → Edit Channel → Permissions → rol/üye ekle → izinleri aç/kapat (yalnız istenenleri) → Save.
6. Her madde sonrası `browser_snapshot` → uygulandığını doğrula.
7. Yalnız plandaki rol/izne dokun. Diğer rollerin izinlerini/sırasını değiştirme.
8. ASLA rol silme (açık istek hariç).

## Outputs
- Canlı sunucuda uygulanmış rol + izin yapısı
- Uygulama notları journal + verify için

## Quality Bar
- Her rol doğru isim + renk; her izin doğru kanalda doğru role.
- Var olan rol düzenlendi, çift oluşturulmadı.
- Talepte olmayan hiçbir rol/izin değişmedi.
- İzinlerde yalnız istenen toggle'lar değişti (fazladan izin açılmadı).

## Tools
- Playwright MCP: `browser_navigate`, `browser_snapshot`, `browser_click`, `browser_type`, `browser_wait_for`, `browser_select_option`

## Integration
- REQUEST_PARSE'tan rol/izin maddelerini alır.
- STRUCTURE_APPLY'dan SONRA çalışır (kanal önce var olmalı ki izin verilebilsin).
- CHANGE_VERIFY uygulanan rol/izni planla karşılaştırır.
