# Skill: REQUEST_PARSE

## Purpose
Serbest metin isteği (data/imports/ veya doğrudan prompt) somut, uygulanabilir değişiklik listesine çevirmek: her madde ekle/düzenle + hedef kategori/kanal/rol.

## Serves Goals
- İstek tamlığı (hiçbir madde kaçmasın)
- Doğruluk (her madde doğru hedefe eşlensin)

## Inputs
- Serbest metin istek: `data/imports/` veya doğrudan prompt
- SERVER_AUDIT çıktısı — mevcut envanter (hedef eşleme + duplikasyon kontrolü için)

## Process
1. İsteği maddelere böl — her cümle/talep bir atomik değişiklik.
2. Her madde için sınıflandır:
   - **Tür:** kategori / kanal / rol / izin
   - **Eylem:** ekle (create) veya düzenle (edit)
   - **Hedef:** hangi kategori altında / hangi kanal / hangi rol
   - **Özellik:** isim, tür (text/voice), sıra, renk, izin detayı
3. Audit envanteri ile eşle:
   - Öğe zaten var mı? → eylem = **edit** (create değil).
   - Hedef kategori/kanal var mı? → yoksa ESKALE (çelişki).
4. Silme talebi var mı ayrı işaretle → yalnız açık istekse, sadece adı geçen öğe.
5. Belirsiz maddeleri işaretle (eksik hedef, muğlak isim) → ESKALE.
6. Maddeleri uygulama sırasına diz: önce kategoriler, sonra kanallar, sonra roller/izinler (bağımlılık sırası).

## Outputs
- `outputs/YYYY-MM-DD_discord-buildup-agent_plan.md` — numaralı madde listesi: [tür | eylem | hedef | özellik | create/edit]

## Quality Bar
- İstekteki HER madde listede (hiçbiri atlanmamış).
- Her maddenin net hedefi ve create/edit kararı var.
- Audit'te var olan öğeler edit olarak işaretli (çift oluşturma yok).
- Belirsiz/çelişkili maddeler açıkça ESKALE damgalı.

## Tools
- Yok (metin analizi). Girdi olarak SERVER_AUDIT çıktısını kullanır.

## Integration
- SERVER_AUDIT'ten envanteri alır.
- STRUCTURE_APPLY (kategori/kanal) ve ROLE_PERMISSION_APPLY (rol/izin) maddelerini besler.
- CHANGE_VERIFY bu plan listesini "beklenen durum" olarak kullanır.
