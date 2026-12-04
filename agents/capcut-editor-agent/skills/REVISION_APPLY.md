# Skill: REVISION_APPLY

## Purpose
Turn the user's free-form Turkish revision text into patch operations and produce a new project version.

## Serves Goals
- Instruction fulfilment 100%
- Unrequested changes 0
- User score ≥4

## Inputs
- The user's revision text (free-form Turkish, may contain multiple requests)
- The current `roughcut.json` (latest version)
- `MEMORY.md` — previously verified preferences

## Process

1. **Split the text into operations.** Turn each sentence/request into a separate op. If one sentence contains two jobs, write two ops.

2. **If anything is ambiguous, ASK — don't guess.** Ambiguity types and what to ask:
   - No time given ("şu kısmı kes" — "cut this part") → which second range?
   - Zoom amount not specified → use the default static 112%, state it at delivery
   - "Kişiye zoom" ("zoom on the person") but it is unclear who is where → what is the framing direction (top/bottom/left/right)?
   - Time space ambiguous → preview time is the default; if the user says "ham videoda" ("in the raw video"), `space: source`

3. **Write the patch file.** `outputs/<proje>/patch_rNN.json`:
   ```json
   {
     "revision": 3,
     "note": "kullanıcının orijinal cümlesi buraya",
     "ops": [ ... ]
   }
   ```
   Put the user's own sentence in the `note` field — later, the answer to "why did we do this?" is there.

4. **Apply.**
   ```powershell
   & '<venv>\Scripts\roughcut-agent.exe' revise `
       'outputs\<proje>\roughcut.vNNN.json' `
       'outputs\<proje>\patch_rNN.json' `
       --build --preview --slug <PROJE_SLUG>
   ```
   Jianying MUST be CLOSED — if it is open, the tool refuses anyway.

5. **Read the result, verify.** The `applied` list must match the number of requested ops. `validation_ok` must be true. If not, do not deliver; report the cause.

6. **Deliver.** To the user: project name, preview path, list of applied operations, duration change.

## Operation Dictionary

| The user says | Op |
|---|---|
| "3-5 arası zoom" (zoom between 3-5) | `{"op":"zoom","at":[3,5],"mode":"static","scale":1.12}` |
| "adama yaklaş / kişiye zoom" (move in on the man / zoom on the person) | `zoom` + `"focus":[x,y]` (for a face in vertical, y is negative) |
| "yavaşça yaklaşsın" (move in slowly) | `{"op":"zoom","mode":"dynamic","ramp":0.4}` |
| "zoom'u kaldır" (remove the zoom) | `{"op":"zoom","mode":"none"}` |
| "8-11 arasını at / sıkıcı" (drop 8-11 / boring) | `{"op":"cut","at":[8,11]}` |
| "60-63'ü geri koy" (put 60-63 back) | `{"op":"insert","source":[60,63],"at":<timeline>}` |
| "burayı hızlandır" (speed this up) | `{"op":"speed","at":[..],"value":1.5}` |
| "sesi kıs" (turn the volume down) | `{"op":"volume","at":[..],"value":0.2}` |
| "şu altyazı yanlış" (this caption is wrong) | `{"op":"caption","at":<t>,"text":"doğrusu"}` |
| "altyazıyı sil" (delete the caption) | `{"op":"caption","at":<t>,"delete":true}` |
| "buraya başlık" (a title here) | `{"op":"text","text":"...","at":<t>,"duration":2.5}` |
| "buraya meme gelecek" (a meme goes here) | `{"op":"marker","at":<t>,"note":"..."}` |
| "şurayı böl" (split here) | `{"op":"split","at":<t>}` |

Times are in **seconds**. The default space is the timeline (the moment seen in the preview).

## Outputs
- `outputs/<proje>/patch_rNN.json` — request record
- `outputs/<proje>/roughcut.vNNN.json` — new version
- `outputs/<proje>/roughcut.vNNN_preview.mp4` — watchable preview
- Jianying project `<slug>_vNNN_<zaman>`
- Validation result

## Quality Bar
- Number of operations in the `applied` list = number of requested operations
- `validation_ok: true`
- No uncommanded segment/text/marker may have changed
- An ambiguous request must not have been filled in by guessing — it must have been asked about

## Tools
`roughcut-agent revise` — the patch engine. If a range falls in the middle of a segment it splits automatically; on a cut, captions/markers shift automatically; if one op fails, none are applied (no half revision).

## Integration
Works on top of the `PROJECT_INIT` output. The result goes to `DELIVER_QC`. Recurring preferences (e.g. the user always wants 118% instead of 112%) are written to `MEMORY.md` and become the default.
