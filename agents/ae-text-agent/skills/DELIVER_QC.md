# Skill: DELIVER_QC

## Purpose
Verify that the build actually happened, diagnose and fix any errors, and make every
new pitfall that appears permanent **in the same round**.

## Serves Goals
- Script must build in one pass (100%, absolute)

## Inputs
- The result message the user sees in AE (`N / M yazi katmani kuruldu` (N / M text layers built) + the `HATA:` (error) block if any)
- If an error occurred, the full text shown by AE

## Process
1. Ask the user for the result message. If `N == M` and there are no warnings, the job is done; move on to the report.
2. `UYARI: "<font>" fontu uygulanamadi` (warning: font could not be applied) → the PostScript name is wrong. Get the
   correct one with `font_info.py`, fix `fontPS` in `captions.json`, regenerate.
3. If there is a `HATA:` block, it states which layer(s) are affected — take the error text **verbatim**.
   For known errors, check the `MEMORY.md > What Doesn't Work` table.
4. If the `Video baslangici` (video start) value differs from what was expected, either `sourceHint` matched wrongly
   or the video layer was shifted in the timeline — ask which one.
5. Apply the fix to `captions.json` or the generator, regenerate, and have the user
   run it again (the script is idempotent, nothing stacks up).
6. If the user manually corrected layer starts/ends and pointed to the open AE as a
   reference, take a read-only dump with `dump_caption_timing.jsx`. Write the human boundaries
   back into `chunkOverrides`; verify that `opacityFollowsLayer: true`.
7. In the texture/glow preset, verify that the main comp has as many `TXT_XX_ZONE` precomps as targeted
   captions, with the same number of texture-caption precomps inside. In the layout report,
   collisions/overflow are zero; the texture does not spill outside the matte; the active word follows the audio.
8. **If a new pitfall appeared, in the same round:**
   - add it to `.claude/skills/ae-text-caption/SKILL.md` → "ExtendScript tuzakları" (ExtendScript pitfalls section)
   - if possible, encode it in `gen_captions.py` (prevention, not description)
   - write it to `MEMORY.md > What Doesn't Work` with its evidence
9. Write the delivery report as `outputs/YYYY-MM-DD_ae-text-agent_<video>.md`.

## Outputs
- Delivery report: measured offset + verification, zones and the measurements they rely on, caption
  count, font size range, ASR corrections made, build result (`N / M`)
- If a new pitfall appeared: updated SKILL.md + MEMORY.md + (if any) generator patch

## Quality Bar
- The report does not say "built", it says **`N / M`**.
- Every number is measured; no guesses.
- The error text that appeared is recorded verbatim (not paraphrased).
- An error blowing up a **second time** is a failure for this agent — on the first occurrence it
  must already have gone into the skill and, if possible, into the code.
- In a preset job, the build count equals the fixture/plan caption count; the layout report
  shows zero collisions and zero overflow.

## Tools
- `.claude/skills/ae-text-caption/scripts/font_info.py`
- `.claude/skills/ae-text-caption/scripts/gen_captions.py`
- `.claude/skills/ae-text-caption/scripts/dump_caption_timing.jsx`

## Integration
Takes over from CAPTION_BUILD. By writing what it learned to SKILL.md + `MEMORY.md`, it feeds the
next job's CLOCK_ALIGN.

## Evidence
`1-FİNAL5.mp4`, round 1:
```
Unable to execute script at line 117. After Effects error: Unable to call
"setTemporalEaseAtKey" because of parameter 2. Value array does not have 1 elements.
```
It blew up on the 1st layer and the loop stopped → the user was left with **1/14** layers. Two fixes
(`easeKey()` wrapper + per-layer `try/catch`) went into the code and the skill in the same round.
The same error did not occur in `2-FİNAL-2.mp4`: **26/26**.
