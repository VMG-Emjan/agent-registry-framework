# Skill: SIM_TEST

## Purpose
Re-enact a Reddit interaction (post + comments + replies) in a local virtual environment WITHOUT TOUCHING THE INTERNET — to safely rehearse the approval flow, tone/format and reply quality.

## Serves Goals
- Draft quality (safe rehearsal before sending)
- No unapproved sending (live risk = 0, sandbox)

## When to Use
- When the user says "test", "prova", "simülasyon", "canlandır", "internete gitmesin" (test, rehearsal, simulation, act it out, don't let it go to the internet)
- When trying a new topic/tone — before touching a live subreddit

## Process
1. Determine the target subreddit and topic (if a MEMORY profile exists, use its tone/jargon).
2. Produce a single-file HTML mock (Reddit thread view):
   - A **red SİMÜLASYON (simulation) bar** at the top + a note at the bottom: "test, Reddit'e bağlı değil, yorumlar temsilî (scrape değil)" (test, not connected to Reddit, comments are representative (not scraped)).
   - Post: flair + non-clickbait title + body (CONTENT_DRAFT logic).
   - Representative comments: with game-specific jargon, NOT REAL users/scraped — generated for testing.
   - An OP-badged reply to each comment (OUTREACH_DRAFT/CONTENT_DRAFT tone): respectful, question-asking, no selling.
3. Open it in the browser (critical step below).
4. Take a screenshot and show it to the user.
5. Save the output to outputs; learned tone/patterns → MEMORY.

## ⚠ Critical Technical Note (learned 2026-06-25)
- Playwright MCP **blocks the `file://` protocol**: `Error: Access to "file:" protocol is blocked`.
- Solution: start a local HTTP server and open via `http://localhost:PORT/`.
  ```bash
  cd "<outputs klasörü>" && python -m http.server 8731 &   # or: py -m http.server 8731
  # then: browser_navigate http://localhost:8731/<dosya>.html
  ```
- On Windows, if `python` is missing, try `py`. Use 8731 if the port is free; change it if taken.
- When done, shut down the server (free the port).

## Outputs
- `outputs/YYYY-MM-DD_reddit-gaming-agent_sim_[konu].html` — local mock
- `outputs/..._screenshot.png` — render evidence
- MEMORY → title/tone patterns that worked

## Quality Bar
- Always a visible SİMÜLASYON (simulation) warning in the mock; zero risk of it being mistaken for live.
- Comments are marked as representative — no real/scraped data is used or stored.
- Nothing is sent to the internet (sandbox rule).

## Tools
- `browser_navigate` (localhost), `browser_take_screenshot`, `browser_snapshot`
- Bash: `python -m http.server` local serve

## Integration
- Input ← COMMUNITY_RESEARCH / TREND_SCAN (tone, jargon).
- If the rehearsal is approved → CONTENT_DRAFT / OUTREACH_DRAFT turn it into a live draft (still through the approval gate).
