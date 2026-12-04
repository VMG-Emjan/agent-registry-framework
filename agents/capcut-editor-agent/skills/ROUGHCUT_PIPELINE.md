# Skill: ROUGHCUT_PIPELINE

## Purpose
This skill is a pointer. All the working logic, commands and pitfalls are in the Claude Code skill:

**`.claude/skills/capcut-jianying-roughcut/SKILL.md`**

## Serves Goals
All of them — that skill is this agent's technical foundation.

## Contents (summary)

| Section | What it covers |
|---|---|
| Encryption lifecycle | Write while Jianying is closed / it encrypts when closed → the draft is a one-way artifact |
| Manual mode | Automatic editing got 1/5; default is `init` + `revise` |
| Patch dictionary | Turkish sentence → op mapping (zoom/cut/insert/speed/caption/text/marker) |
| roughcut.json contract | µs time base, frame snap, duration-speed consistency |
| Measurable/unmeasurable | Cut rhythm is measured; **zoom ratio cannot be measured** |
| Pitfalls | 8 items — deepcopy, frame alignment, invisible cut, AAC drift, PowerShell quoting |
| Safety | Prohibitions on writing while Jianying is open, overwriting, half revisions |
| Architectural separation | models (contract) / decision (decision) / builder (editor) |

## Command summary

```powershell
$RC = '...\c-users-user-desktop-capcut-pro\work\.venv\Scripts\roughcut-agent.exe'

& $RC init '<video>' -o 'roughcut.v001.json' --canvas 1080x1920
& $RC revise 'roughcut.vNNN.json' 'patch_rNN.json' --build --preview --slug <SLUG>
& $RC learn-style --folder 'final-sablonlar' -o 'outputs\style_report.json'
```

## Quality Bar
Read SKILL.md for details. Short version: Jianying must be closed, every revision is a new version, no delivery unless validation is entirely green, no unmeasured number is written.

## Integration
`PROJECT_INIT`, `REVISION_APPLY`, `STYLE_EXTRACT`, `DELIVER_QC` — all four use the commands and rules in this skill.
