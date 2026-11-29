# Skill: ROUGHCUT_PIPELINE

## Purpose
Bu skill bir işaretçidir. Tüm çalışan mantık, komutlar ve tuzaklar Claude Code skill'inde:

**`.claude/skills/capcut-jianying-roughcut/SKILL.md`**

## Serves Goals
Hepsi — bu agent'ın teknik temeli o skill'dir.

## İçindekiler (özet)

| Bölüm | Ne var |
|---|---|
| Şifreleme yaşam döngüsü | Jianying kapalıyken yaz / kapanınca şifrelenir → draft tek yönlü artefakt |
| Manuel mod | Otomatik kurgu 1/5 aldı; varsayılan `init` + `revise` |
| Patch sözlüğü | Türkçe cümle → op eşlemesi (zoom/cut/insert/speed/caption/text/marker) |
| roughcut.json sözleşmesi | µs zaman tabanı, kare snap, süre-hız tutarlılığı |
| Ölçülebilen/ölçülemeyen | Kesim ritmi ölçülür; **zoom oranı ölçülemez** |
| Tuzaklar | 8 kalem — deepcopy, kare hizası, görünmez cut, AAC sapması, PowerShell tırnak |
| Güvenlik | Jianying açıkken yazma, üzerine yazma, yarım revizyon yasakları |
| Mimari ayrım | models (sözleşme) / decision (karar) / builder (editör) |

## Komut özeti

```powershell
$RC = '...\c-users-user-desktop-capcut-pro\work\.venv\Scripts\roughcut-agent.exe'

& $RC init '<video>' -o 'roughcut.v001.json' --canvas 1080x1920
& $RC revise 'roughcut.vNNN.json' 'patch_rNN.json' --build --preview --slug <SLUG>
& $RC learn-style --folder 'final-sablonlar' -o 'outputs\style_report.json'
```

## Quality Bar
Detay için SKILL.md oku. Kısa hali: Jianying kapalı olacak, her revizyon yeni sürüm, doğrulama tamamı yeşil olmadan teslim yok, ölçülmemiş sayı yazılmaz.

## Integration
`PROJECT_INIT`, `REVISION_APPLY`, `STYLE_EXTRACT`, `DELIVER_QC` — dördü de bu skill'deki komutları ve kuralları kullanır.
