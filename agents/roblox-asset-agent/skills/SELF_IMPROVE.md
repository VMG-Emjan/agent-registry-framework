# Skill: SELF_IMPROVE

## Purpose
Extract from every asset the lesson "which route gave good/bad output for which type", write it to MEMORY, and sharpen the next route selection.

## Serves Goals
- Self-improvement

## Inputs
- QA report (VALIDATE_QA)
- Selected route (ROUTE_METHOD) + actual result
- `MEMORY.md` existing route-selection map

## Process
1. **Compare:** did the selected route deliver the expected quality/speed? How many candidates/iterations were needed?
2. **Extract a lesson (≥1):**
   - If the output was good → add a row to "Yol Seçim Haritası" (route-selection map) + "What Works" (type → route).
   - If the output was bad → to "What Doesn't"; propose a correction to the ROUTE_METHOD decision tree (journal).
3. **Quota/license note:** quota used, API terms change, license trap → "Kota/API Notları" (quota/API notes).
4. **Quality trap:** a recurring fix (e.g. AI mesh pivot drift) → "Kalite Tuzakları" (quality traps).
5. **Update MEMORY** (in place), write a summary + delivery signal for the game agent to the **journal**.

## Outputs
- `MEMORY.md` update (≥1 lesson)
- `journal/entries/` — cycle summary + `asset-delivery` signal (RULES format)

## Quality Bar
At least 1 verified, actionable lesson per cycle. Not a vague note like "it went well" — a specific type→route mapping or decision-tree correction.

## Tools
- None (writing).

## Integration
MEMORY → feeds ROUTE_METHOD in the next cycle. Journal signal → roblox-game-agent picks up the asset.
