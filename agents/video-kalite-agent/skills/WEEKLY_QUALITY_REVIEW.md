# Skill: Weekly Quality Report

## Purpose
Summarize the quality trend of the videos produced during the week, compare it against the goals, and evaluate the effect of open requests to n8n-workflow-agent.

## Serves Goals
- Usable video rate ≥ 80%
- Average quality score ≥ 7.5
- Improvement cycle ≤ 1 cycle/week

## Inputs
- All of the week's `outputs/*_audit.md` reports
- MEMORY.md > "Açık İyileştirme Talepleri" (Open Improvement Requests)
- Journal: workflow changes made by n8n-workflow-agent this week

## Process
1. Collect all video scores from the week's audit reports
2. Calculate: average score, usable video % (≥7), average per criterion (which criterion is the weakest)
3. Compare against the AGENT.md goals
4. Among the open requests in MEMORY.md, check which ones had a workflow change this week (look at the journal):
   - Did the score improve after the change? → write it to "What Works", close the request in the open list
   - No change was made, or the score did not improve? → mark it as "What Doesn't Work" or "still open"
5. If there is a new recurring problem, flag it for IMPROVEMENT_REQUEST (run separately)
6. Update MEMORY.md (including Last Updated)
7. Write a weekly summary to the journal

## Outputs
- `outputs/YYYY-MM-DD_video-kalite-agent_weekly-review.md`
- Journal entry (Tags: `weekly-review`, `quality`)
- Updated MEMORY.md

## Quality Bar
- A numerical comparison table is mandatory (target vs actual)
- Every "What Works"/"What Doesn't Work" entry must be based on at least 2 data points

## Tools
- None

## Integration
- Consumes VIDEO_QUALITY_AUDIT outputs
- Can trigger IMPROVEMENT_REQUEST
- Below target 2+ weeks in a row → escalate to the human according to the HEARTBEAT.md escalation rule
