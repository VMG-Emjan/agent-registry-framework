# Skill: SELF_IMPROVEMENT

## Purpose
Improve writing style, content construction, reply strength and gaming-community knowledge by studying community posts; record what is learned in MEMORY.md.

## Serves Goals
- Draft quality (approval rate increasing over time)

## Inputs
- Results of approved/sent content (votes, comments, removals)
- Reddit API — structure of high-quality/high-engagement posts
- MEMORY.md — existing patterns

## Process
1. Collect the results of recently approved content: what worked, what was rejected/removed.
2. Study high-engagement community posts: title structure, tone, length, opening.
3. Extract patterns — only those validated by multiple data points.
4. Update MEMORY.md:
   - **What Works / What Doesn't Work** — with evidence
   - **Jargon & Topluluk Dili** (jargon & community language) — new terms/humor
   - **Community Signals** — sensitivities
5. If there is a process improvement, write it to Process Improvements.

## Outputs
- MEMORY.md update (validated patterns)
- Journal entry (best insight)

## Quality Bar
- One-off observations are not written to MEMORY (→ journal). Only validated patterns.
- **Reddit content is not accumulated for training/datasets** — only a pattern summary is extracted; raw content is discarded.
- Deleted content is not stored.

## Tools (primary: Chrome/Playwright MCP)
- Reading: `browser_navigate`, `browser_snapshot` → high-engagement post/comment examples
- MEMORY.md (write)
- Optional: if the Reddit API works, reading

## Integration
- Output → CONTENT_DRAFT and OUTREACH_DRAFT draw their quality from here.
- The learning step of the weekly review uses this skill.
