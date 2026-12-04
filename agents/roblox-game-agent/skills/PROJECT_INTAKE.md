# Skill: PROJECT_INTAKE

## Purpose
Turn the human request, the local source files and the target Roblox project into a single source-of-truth package; prevent repo/Place information from old tasks from being reused by mistake.

## Serves Goals
- Input fidelity (100% inventory of sources)
- Project isolation (wrong repo/Place writes = 0)
- Approval discipline

## Inputs
- The human request and explicit decisions
- Brief, DOCX/PDF/Markdown and reference images under `data/imports/<proje>/`
- The existing local repo and `default.project.json`, if any
- The live Studio list (identity reading only; no writing)
- `MEMORY.md` and task-related journal entries (past context, not target selection)

## Process
1. **Build the source inventory.** Record each file's name, role and readability status. Match images by their content, not only by file name.
2. **Separate the facts.** Classify the requirements under the headings `CONFIRMED`, `ASSUMPTION`, `OPEN_DECISION`, `OUT_OF_SCOPE`.
3. **List the contradictions.** Do not hide unresolved mismatches such as sword/axe naming, currency, reset scope or a missing UI tab.
4. **Create the target project lock.** Fill in these fields:
   - project name
   - new/existing project status
   - local repo path
   - `default.project.json` path
   - place name and ID
   - active Studio session
   - source-of-truth model: `ROJO_SOURCE` or an explicitly approved `STUDIO_ONLY`
5. If the target lock is incomplete, stay in the `PLAN_ONLY` state; do not make any repo/Studio writes.
6. Hand the normalized intake summary off to DESIGN_SPEC and ANALYZE_GENRE.

## Outputs
- The `Source Brief`, `Open Decisions` and `Project Lock` sections of the design document.
- Source inventory and contradiction list.
- Work mode: `PLAN_ONLY` or `BUILD_APPROVED`.

## Quality Bar
- All files in the input folder must be in the inventory.
- An old MEMORY/journal target must not be accepted as the current target.
- Write-tool calls without the target project lock and explicit user approval must be 0.
- Critical ambiguities must not be closed with assumptions.

## Tools
- Local file read/search tools
- Roblox Studio MCP only for read-only verification of the project identity

## Integration
The first step of the pipeline. Its output goes to ANALYZE_GENRE and DESIGN_SPEC; the project lock is BUILD_STUDIO's hard gate.
