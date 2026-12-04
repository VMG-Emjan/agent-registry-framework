# STYLE_GATE

## Purpose
Score candidates against the style references; present the human with a clean choice. Serves: Style consistency + 0 unapproved store entries.

## Steps
1. Produce a comparison page: candidates + 3 existing assets from the same category side by side in a single PNG (ffmpeg hstack/vstack).
2. Score (per candidate, out of 10):
   - Palette match (color family vs. existing assets) — 3
   - Pixel density (same grid feel; 256px detail sticks out next to a 32px character) — 3
   - Line language (consistency of 1px outline present/absent) — 2
   - Identity (if a variant: does it read as the same character) — 2
3. Present candidates scoring ≥7 to the human (with the comparison page); if none is ≥7, a new prompt round (max 2) → then escalation.
4. Human picked → copy the file with the category-rule name into `../video-kurgu-agent/materials/<kategori>/` (category) + a delivery note in the journal.
5. Human rejected → rejection reason into MEMORY.md (update the prompt pattern).

## Absolute rule
NO file ENTERS materials/ without a human selection. No matter what the score is.
