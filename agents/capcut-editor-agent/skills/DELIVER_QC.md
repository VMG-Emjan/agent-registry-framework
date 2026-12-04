# Skill: DELIVER_QC

## Purpose
Measure, before delivery, that the output really works — measurement, not claims.

## Serves Goals
- Deliveries passing validation 100%
- Unrequested changes 0

## Inputs
- The produced `roughcut.vNNN.json`
- The Jianying project folder
- The preview MP4

## Process

1. **Read the automatic validation.** `revise`/`run` already run it:
   | Check | Pass condition |
   |---|---|
   | Jianying draft duration | µs-exact match with the roughcut duration |
   | Draft segment count | same as the roughcut segment count |
   | Preview duration | within tolerance |
   | Preview decode | exit 0, clean stderr |

2. **Scan for unrequested changes.** Compare with the previous version: has any uncommanded segment/text/marker changed? If so, do not deliver; find the cause.

3. **Verify the plaintext snapshot.** The `draft_content.json` inside the ZIP must be parseable. After Jianying is opened, the live file is encrypted; this is the only readable copy.

4. **Openability in Jianying.** The project must appear in the list. When the user opens it, segments, texts and keyframes must be editable by hand.

5. **Write the delivery text.** It must include:
   - Project name (the name to search for in Jianying)
   - Preview file path
   - Applied operations (matched to the user's own sentence)
   - Duration change
   - Validation result
   - Places where a default was used ("zoom miktarı söylemedin, %112 aldım" — "you didn't say the zoom amount, I used 112%")

6. **Do not deliver on a failed check.** Write which check failed and why. Writing "passed" for a check that did not pass is forbidden.

## Outputs
- `outputs/<proje>/validation.md`
- Delivery message to the user

## Quality Bar
- No delivery without all checks ✅
- Every number must come from a command that was actually run
- Defaults must be stated explicitly — no silently filled-in decisions

## Tools
`roughcut-agent validate` (contract) and the validation layer inside `revise --preview --build` (`validator.py`): duration equality + `ffmpeg -f null` decode test.

## Integration
Runs on every delivery after `REVISION_APPLY` and `PROJECT_INIT`. A recurring failure pattern is written to `MEMORY.md` and the journal.
