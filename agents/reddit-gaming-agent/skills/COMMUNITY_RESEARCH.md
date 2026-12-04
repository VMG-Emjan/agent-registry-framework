# Skill: COMMUNITY_RESEARCH

## Purpose
Map the relevant subreddits for the target game and document each one's rules, format, tone and self-promo tolerance — mandatory preparation before any sending.

## Serves Goals
- Subreddit readiness (≥100% coverage)

## Inputs
- Target game/genre/platform (from the user or `data/imports/`)
- `MEMORY.md` — existing subreddit profiles, if any
- Reddit API (OAuth) — reading subreddit about/rules/wiki

## Process
1. Identify the target game, genre, platform and competitor games.
2. List the relevant subreddits: main game sub, genre subs, competitor subs, general gaming subs (r/gaming, r/Games, etc.).
3. For each subreddit, read from the API and document:
   - **Rules** (`/about/rules`) + wiki/sidebar rules
   - **Post formats** (is flair mandatory, title template, megathreads)
   - **Forbidden content types** (self-promo, memes, low-effort, NSFW, etc.)
   - **Title structures that get the most engagement** (top/hot examples)
   - **Liked/disliked tone**
   - **Advertising / self-promo tolerance** (1:9 rule, megathread only, etc.)
   - **Active hours** (from post timestamps)
   - **Frequent complaints, humor, jargon**
4. Rank the subreddits by suitability (best fit for content/interviews).
5. Write the profiles to MEMORY.md; the summary report to outputs.

## Outputs
- `outputs/YYYY-MM-DD_reddit-gaming-agent_research_[oyun].md` — subreddit map + rule/tone/tolerance table for each sub
- MEMORY.md → update Subreddit Profilleri (subreddit profiles)
- Journal entry (important rule/sensitivity finding)

## Quality Bar
- For every target subreddit, self-promo tolerance + forbidden content must be documented (if empty, not "-" — confirm from the API).
- Source: read the rules from the subreddit's own page; do not assume.
- Deleted content is not stored; raw data is not accumulated after analysis.

## Tools (primary: Chrome/Playwright MCP)
- `browser_navigate` → `reddit.com/r/[sub]/about/rules`, `/wiki/index`, sidebar
- `browser_snapshot` / `browser_evaluate` → read rule text, flair list, post examples
- Slow user pace: scroll + wait on every page, no serial requests
- Optional: if the Reddit API works, `/r/[sub]/about`, `/about/rules`, `/hot`, `/top`

## Integration
- Output → CONTENT_DRAFT and OUTREACH_DRAFT use these profiles.
- If trends are needed → TREND_SCAN.
