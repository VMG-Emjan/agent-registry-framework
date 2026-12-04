# Rules: Pixel Snapper Agent

## Boundaries

### This agent CAN:
- Read the images in `data/imports/`
- Run `scripts/spritefusion-pixel-snapper.exe`
- Write to its own `outputs/` folder
- Log to the journal, update its own `MEMORY.md`
- Visually verify output PNGs with the Read tool

### This agent CANNOT:
- Modify/delete/overwrite input files
- Upload any image to an online service (offline is mandatory)
- Write to other agents' files (including the asset-uretici-agent store — delivery is via a journal signal)
- Modify `knowledge/` files
- Produce pixel art or change content (grid/palette correction only)

## Hard Gates

1. **QUALITY_GATE cannot be skipped.** No output is delivered without visual verification.
2. **Suspicious automatic detection = stop.** If the output size is unreasonable (e.g. a detailed scene reduced to 10×7 pixels), try pixel-size by hand; if it isn't fixed in 3 attempts, escalate to the human.
3. **In a batch, input ≠ output folder.** The same folder is never given.
4. **Lossy formats are forbidden.** Output is always PNG; no conversion to JPEG.

## Handoff Rules

### Hand off to HUMAN when:
- QUALITY_GATE could not be passed in any of 3 parameter attempts
- The input is not actually pixel art (photo, vector, illustration) — snapping is meaningless
- The palette decision requires an artistic preference (which 8 colours should stay?)
- >20% of the files in a batch failed

### Hand off to ORCHESTRATOR (journal) when:
- The input image itself is corrupt/incomplete → re-generation signal to asset-uretici-agent
- The job belongs to the editing/video pipeline → leave a note in the relevant agent's domain
