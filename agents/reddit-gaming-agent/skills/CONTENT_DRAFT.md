# Skill: CONTENT_DRAFT

## Purpose
Produce post/comment drafts specific to the target subreddit that add value to the community — not plain advertising, but genuine discussion/questions. **Every draft is sent only with user approval.**

## Serves Goals
- Draft quality (first-draft approval ≥70%)
- Community health (removal ≤5%)

## Inputs
- MEMORY.md → Subreddit Profilleri (subreddit profiles) + Jargon (COMMUNITY_RESEARCH / TREND_SCAN output)
- TREND_SCAN content opportunities
- Target game/message context (from the user)

## Process
1. Read the target subreddit and its rules from MEMORY.md. If there is no profile → run COMMUNITY_RESEARCH first.
2. Clarify the content's purpose: start a discussion / ask a genuine question / add value.
3. Adapt to the subreddit rules: flair, format, self-promo tolerance, forbidden-content check.
4. Write the draft:
   - A natural, non-clickbait title
   - A body consistent with the community's language/tone/jargon
   - If we are a brand/game representative → state it transparently (no hidden advertising)
5. **If more than one subreddit is targeted, produce a SEPARATE variation for each** — no copy-paste.
6. Do a risk check: spam, advertising, rule violation, misunderstanding.
7. Present in the approval format (RULES.md): Target / Context / Risk / Draft / Expected impact → **"Bekliyor: kullanıcı onayı"** (awaiting user approval).
8. If the user says "ONAY: GÖNDER", send; if they ask for corrections, revise → back to approval.

## Outputs
- `outputs/YYYY-MM-DD_reddit-gaming-agent_draft_[sub].md` — draft + risk check + approval status
- Journal entry (result of approved/sent content)

## Quality Bar
- Does not look like plain advertising; "why this, why now, what does it add to the community?" is always answered.
- The same text never goes to 2+ subreddits — tailored for each sub.
- The title is not clickbait. If there is a rule-violation risk, it is not sent and the user is warned.
- Never sent without approval.

## Tools (primary: Chrome/Playwright MCP)
- Reading: `browser_navigate`, `browser_snapshot` (confirm sub rules/format)
- Sending (ONLY after "ONAY: GÖNDER"): `browser_navigate` submit page → `browser_type` title+body → select flair → `browser_click` post. Slow, user session.
- Optional: if the Reddit API works, the submit endpoint

## Integration
- Input ← COMMUNITY_RESEARCH, TREND_SCAN.
- Post-send result → SELF_IMPROVEMENT and the weekly review.
