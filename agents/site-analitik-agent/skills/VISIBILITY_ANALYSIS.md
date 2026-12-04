# Skill: VISIBILITY_ANALYSIS

## Purpose
Analyze how long users actively use the site and whether they leave the tab and come back.

## KPI Link
- Tab abandonment rate — target: <40%

## Data Source
`data/imports/fgb_analytics_YYYY-MM-DD.json` → `visibility` array

## Execution Steps

### 1. Load the Data
```
visibility = data.visibility  # [{type: 'tab_hidden'|'tab_visible', awayMs, ts}, ...]
```

### 2. Core Metrics
```
hidden_events = visibility.filter(v => v.type === 'tab_hidden')
visible_events = visibility.filter(v => v.type === 'tab_visible')

tab_switch_count = hidden_events.length
return_count = visible_events.filter(v => v.awayMs > 0).length
never_returned = tab_switch_count - return_count  # i.e. the last one
```

### 3. Away Time Analysis
```
away_durations = visible_events.map(v => v.awayMs).filter(ms => ms > 0)
avg_away = avg(away_durations)
short_away = away_durations.filter(ms => ms < 30000).length    # <30s
medium_away = away_durations.filter(ms => 30000 <= ms < 300000).length  # 30s-5min
long_away = away_durations.filter(ms => ms >= 300000).length   # >5min
```

### 4. Abandonment Rate
```
# The total session count can be taken from session.pageViews
# Simple approach: tab_switch / max(1, visible_events) ratio
abandon_rate = (tab_switch_count - return_count) / max(1, tab_switch_count)
```

### 5. Time-Based Pattern
At what hour of the day is the tab abandoned more?
```
saatlik = hidden_events.map(v => new Date(v.ts).getHours())
→ group → count
```

## Output Format

```markdown
## Tab Visibility Analysis — YYYY-MM-DD

### Summary
- Tab abandonment count: X
- Return count: X
- Abandonment rate: X% [✅/⚠️/🔴]
- Average time away: Xs

### Away Time Distribution
- Short (<30s): X times — probably glanced at another app
- Medium (30s-5min): X times — actively using another tab
- Long (>5min): X times — attention completely lost

### Non-Returners
The tab was abandoned X times and the user did not come back (closed the session).

### Most Frequent Abandonment Hour
X:00 — X abandonment events

### Actionable Recommendations
> [recommendation 1 — e.g. Add a countdown timer to the hero]
> [recommendation 2 — e.g. Product headings should stay sticky while the page scrolls]
```

## Interpretation Guide
- Abandonment rate < 40%: ✅ Target achieved
- Abandonment rate 40%-60%: ⚠️ Distracting elements are present
- Abandonment rate > 60%: 🔴 The content is not engaging enough or the page is slow
- Average away < 15s: The user came back — there is interest
- Average away > 2min: Attention was lost permanently
