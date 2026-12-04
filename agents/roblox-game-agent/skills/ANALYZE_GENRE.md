# Skill: ANALYZE_GENRE

## Purpose
Before building, analyze popular games in the requested game's genre and pin down the mandatory mechanics quality bar.

## Serves Goals
- Quality bar (100% mechanics completeness)
- Mandatory analysis (no design without analysis)

## Inputs
- Human request (game concept) + reference game name/link, if any
- PROJECT_INTAKE output (normalized brief, contradictions, open decisions)
- `reference/GENRE_CHECKLISTS.md` — current per-genre bar
- WebSearch — dev blogs, wikis, Roblox charts, gameplay videos/analyses
- `search_asset` — related kit/model references on the marketplace
- `MEMORY.md` — past analysis lessons

## Process
1. **Determine the genre.** Which genre does the request fall into (simulator/combat-RNG simulator/tycoon/obby/tower)? If it is a hybrid, write the primary and secondary loops separately; if unclear, ask the human.
2. **Collect reference games.** From 3 sources:
   - Web: the 3–5 most popular games in the genre + core loop / retention / why it caught on (WebSearch)
   - Marketplace: ready-made kits/models via `search_asset` (quality reference, note the license)
   - Human reference: if provided, examine it first
3. **Extract the core loop.** Write the action → reward → spending → progression loop in a single diagram. For Combat-RNG, show the combat loop and the roll/craft loop separately, and how they feed each other.
4. **Map the mandatory mechanics.** Compare against the list in `GENRE_CHECKLISTS.md`. If there is a mandatory mechanic observed in popular games that is not on the list → add it to the bar via a journal proposal.
5. **Write the minimum quality definition.** A list stating "For this game to count as popular-quality, all of these mechanics must be ✓".
6. Hand the output off to DESIGN_SPEC.

## Outputs
- Analysis section (the first half of the design document): reference games, core loop, mandatory mechanics list, gap analysis.
- If a new mandatory mechanic was found: a journal entry (bar update proposal).

## Quality Bar
- At least 3 reference sources (web + marketplace + human ref, if any).
- Access dates and evidence level of sources must be written; popularity or retention claims must not be presented as certainty without evidence.
- The core loop must be expressible in a single sentence/diagram.
- The mandatory mechanics list is concrete and verifiable (each item can be checked in Studio as "present/absent").
- NO decompiling — only observable/published information.

## Tools
- WebSearch (external research)
- `search_asset` (marketplace reference)

## Integration
- Fed by PROJECT_INTAKE; its output is DESIGN_SPEC's input. DESIGN_SPEC does not run without intake and analysis (hard gate).
