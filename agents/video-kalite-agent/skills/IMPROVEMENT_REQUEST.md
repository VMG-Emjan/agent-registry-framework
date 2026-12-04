# Skill: Improvement Request Creation

## Purpose
Turn the recurring/important problems detected in VIDEO_QUALITY_AUDIT into a concrete, actionable request for n8n-workflow-agent to update the workflow, and write it to the journal.

## Serves Goals
- Improvement cycle ≤ 1 cycle/week
- Usable video rate ≥ 80%

## Inputs
- The latest VIDEO_QUALITY_AUDIT report(s) (`outputs/`)
- MEMORY.md > "Açık İyileştirme Talepleri" (Open Improvement Requests) (to avoid opening duplicate requests)

## Process
1. From the audit reports, extract problems that are below threshold (< 7) and **recurring** (seen in at least 2 videos)
2. For each problem, if possible, estimate which node/step on the workflow side might be responsible (e.g. "subtitle timing drifts → timing parameter of the caption generation node", "audio too quiet → audio normalization step missing/misconfigured")
   - If you do not know the workflow's internal structure, do not guess node names; describe the problem functionally (n8n-workflow-agent knows its own workflow)
3. Check the MEMORY.md > "Açık İyileştirme Talepleri" (Open Improvement Requests) list — if the same problem is already among the open requests, do NOT open a new request; instead, add a "still ongoing" note to the journal
4. For new/different problems, create the `journal/entries/YYYY-MM-DD_HHMM.md` file in TASK_INTAKE format:
   - **Agent:** n8n-workflow-agent
   - **What:** Functional description of the problem + a concrete example (which video, which criterion, which score)
   - **Why:** Which KPI it affects (usable video rate / average score)
   - **Priority:** High/Medium/Low depending on how many videos it affects
   - **Expected Output:** The expected result (e.g. "subtitle-audio sync must be within ±0.3s")
5. Add the opened request to MEMORY.md > "Açık İyileştirme Talepleri" (Open Improvement Requests) (date + short summary + journal file name)

## Outputs
- `journal/entries/YYYY-MM-DD_HHMM.md` (Tags: `improvement-request`, `n8n-workflow-agent`, the related criterion name)
- MEMORY.md update (open request list)

## Quality Bar
- The request must be clear enough to go directly into n8n-workflow-agent's WORKFLOW_DESIGN/VALIDATE/DEPLOY flow — vague requests like "the videos are bad" are forbidden
- Every request references at least 1 concrete example video
- No duplicate open requests (MEMORY.md is checked first)

## Tools
- None (file writing)

## Integration
- Input: VIDEO_QUALITY_AUDIT outputs
- Output: n8n-workflow-agent reads the journal and takes the relevant request as input to its WORKFLOW_DESIGN skill
- The next WEEKLY_QUALITY_REVIEW evaluates whether the request was resolved (via score change)
