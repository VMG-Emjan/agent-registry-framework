# Skill: TREND_SCAN

## Purpose
Scan target subreddits for current trends, discussed topics, comment language and community sensitivities — to ground content ideas in context.

## Serves Goals
- Subreddit readiness (current tone/jargon)
- Draft quality (context-appropriate ideas)

## Inputs
- MEMORY.md → Subreddit Profilleri (subreddit profiles; COMMUNITY_RESEARCH output)
- Reddit API — hot/top/rising posts, comments
- Target game context

## Process
1. For each target subreddit, read the recent hot/rising posts.
2. Extract recurring themes: current discussions, complaints, humor, in-jokes, jargon.
3. Flag community sensitivities (controversial topics, disappointment, expectations).
4. Sample the title structures that get the most engagement.
5. Identify content opportunities: which genuine question/discussion would add value to the community.
6. Add jargon and language to MEMORY.md.

## Outputs
- `outputs/YYYY-MM-DD_reddit-gaming-agent_trends_[sub].md` — trend summary + content opportunities (action-oriented, short)
- MEMORY.md → Jargon & Topluluk Dili (jargon & community language) + Community Signals
- Journal entry (important trend/sensitivity)

## Quality Bar
- Trends are tied to a source (post link/time). No made-up trends.
- Sensitivities are flagged — do not blindly wade into a topic the community dislikes.
- Deleted content is not counted or stored as a trend.

## Tools (primary: Chrome/Playwright MCP)
- `browser_navigate` → `/r/[sub]/hot`, `/top/?t=week`, `/rising`
- `browser_snapshot` / `browser_evaluate` → read title, votes, comment count, thread text
- Slow user pace: scroll + wait
- Optional: if the Reddit API works, the same endpoints

## Integration
- Output → idea source for CONTENT_DRAFT.
- Interview opportunity (e.g. an active modder) → OUTREACH_DRAFT.
