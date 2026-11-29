# Skill Pointer: web-recon

Bu agent'ın tek skill'i `web-recon`. Gerçek tanım Claude Code skill'i olarak şurada:

**`~/.claude/skills/web-recon/SKILL.md`**
(yedek/senkron kopya: `Chrome/SKILL.md`)

## Serves Goals
- Eksiksiz veri (≥%70 dolu hücre)
- Doğru website (≥%85 isabet)
- Doğru AI etiketi (≥%90)

## Nasıl çağrılır
- Slash: `/web-recon` (oturum restart sonrası aktif)
- Doğal dil: "web-recon ile şu listedeki şirketleri tara"

## Çıktı sözleşmesi (Excel düzeni)
```
Marka Ismi,Kisi Ismi,Kisi Ismi 2,Telefon no,Telefon no 2,E-Mail,E-Mail 2,WebSitesi,AI Prodducts yes/no,Calisan Sayisi,LinkedIn
```

## İyileştirme kuralı
Skill'de tekrarlayan boşluk/hata görülürse: önce journal'a gerekçe yaz, sonra
`~/.claude/skills/web-recon/SKILL.md`'yi düzenle, değişikliği journal'a not düş.
İki kopyayı (skills + Chrome) senkron tut.
