# Skill Pointer: web-recon

This agent's only skill is `web-recon`. The actual definition lives as a Claude Code skill here:

**`~/.claude/skills/web-recon/SKILL.md`**
(backup/synced copy: `Chrome/SKILL.md`)

## Serves Goals
- Complete data (≥70% filled cells)
- Correct website (≥85% accuracy)
- Correct AI label (≥90%)

## How to invoke
- Slash: `/web-recon` (active after a session restart)
- Natural language: "web-recon ile şu listedeki şirketleri tara" (scan the companies in this list with web-recon)

## Output contract (Excel layout)
```
Marka Ismi,Kisi Ismi,Kisi Ismi 2,Telefon no,Telefon no 2,E-Mail,E-Mail 2,WebSitesi,AI Prodducts yes/no,Calisan Sayisi,LinkedIn
```

## Improvement rule
If recurring gaps/errors are seen in the skill: first write the reason to the journal, then
edit `~/.claude/skills/web-recon/SKILL.md`, and note the change in the journal.
Keep the two copies (skills + Chrome) in sync.
