# Skill: PROJECT_INIT

## Purpose
Produce a starting project from the raw video **without making decisions** — so that all editing comes by the user's command.

## Serves Goals
- Unrequested changes 0 (absolute)
- Deliveries passing validation 100%

## Inputs
- Raw video path (given by the user)
- Target canvas (default **1080x1920 vertical**; if the user says otherwise, use that)

## Process

1. **Validate the media.**
   ```powershell
   & '<venv>\Scripts\roughcut-agent.exe' init '<video>' `
       -o 'outputs\<proje>\roughcut.v001.json' --canvas 1080x1920
   ```
   The tool reads duration/resolution/fps/audio with ffprobe and takes a sha256.

2. **Check the output.** It must be `mode: "manual"`. One segment, zero texts, zero markers. No zoom.

3. **Report a canvas mismatch, don't resolve it.** If the source is 16:9 but the target is 9:16, cropping is needed — that is a decision; ask the user: "hangi tarafı kırpayım / kimi kadraja alayım?" ("which side should I crop / whom should I keep in frame?"). Do not crop on your own.

4. **Stop if there is no audio.** If the source has no audio, report it; speech-based editing cannot be done.

5. **Compile the first project (optional).** If the user says "önce bir görelim" ("let's see it first"), run `build`; the raw video goes into Jianying as a single piece.

6. **Wait for commands.** This skill stops here. Do NOT PRODUCE cuts/zooms/captions.

## Outputs
- `outputs/<proje>/roughcut.v001.json` — raw starting point
- If requested, Jianying project `<slug>_v001_<zaman>`

## Quality Bar
- `len(segments) == 1`, `texts == []`, `markers == []`
- `timeline_duration_us == source.duration_us` (nothing cut)
- `transform.base_scale == 1.0`, `keyframes == []`
- `generator.mode == "manual"`

## Tools
`roughcut-agent init` — ffprobe manifest + single segment. The decision engine (`decide`) is NOT CALLED in this flow.

## Integration
The output is the input of `REVISION_APPLY`. The automatic decision engine (`run` command) is not used in this agent's default flow — it kicks in only if the user explicitly says "sen bir taslak çıkar" ("you make a draft").
