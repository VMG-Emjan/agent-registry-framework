# Skill: WEEKLY_REPORT

## Purpose
Combine all the weekly data to produce a weekly report containing an executive summary and actionable recommendations.

## KPI Link
- All goals: ad CTR, section times, add to cart, tab abandonment, scroll

## Data Source
- The `outputs/YYYY-MM-DD_site-analitik-agent_*.md` files from the last 7 days
- All weekly JSON exports in the `data/imports/` folder

## Execution Steps

### 1. Combine the Weekly Data
```
outputs = glob('outputs/*hafta*') + glob('outputs/*gunluk*')  # last 7 days
json_files = glob('data/imports/fgb_analytics_*.json')  # the whole week
```

### 2. Fill In the KPI Table
Pull the metrics from each daily report and calculate the weekly average.

### 3. Trend Analysis
- Ad CTR: is it rising / falling?
- Section times: stable / fluctuating?
- Add to cart: which product gets consistent interest?

### 4. Top 3 Findings
Pick the 3 most important insights. Each must be paired with an action recommendation.

### 5. Update MEMORY.md
Every verified pattern is added to MEMORY.md.

## Output Format

```markdown
# FrigoBest Weekly Analytics Report
**Week:** YYYY-MM-DD → YYYY-MM-DD
**Agent:** site-analitik-agent

---

## Executive Summary
[2-3 sentences: what we learned, what changed, what should be done]

## KPI Performance
| Metric | Target | This Week | Status | Trend |
|--------|-------|----------|-------|-------|
| Ad CTR | 5%+ | X% | ✅/⚠️/🔴 | ↑/↓/→ |
| Products section time | 120s+ | Xs | ✅/⚠️/🔴 | ↑/↓/→ |
| Add to cart | 10+ | X | ✅/⚠️/🔴 | ↑/↓/→ |
| Tab abandonment rate | <40% | X% | ✅/⚠️/🔴 | ↑/↓/→ |
| Scroll depth | 60%+ | X% | ✅/⚠️/🔴 | ↑/↓/→ |

## Top 3 Findings

### 1. [Title]
- **What:** [observation]
- **Why it matters:** [context]
- **Action:** [concrete step]

### 2. [Title]
...

### 3. [Title]
...

## Ad Recommendations
1. [Specific improvement for the worst ad]
2. [Pattern learned from the best ad]

## Priorities for Next Week
1. [ ] [action 1]
2. [ ] [action 2]
3. [ ] [action 3]

---
*Report: site-analitik-agent | WEEKLY_REPORT skill | 2026-05-23*
```
