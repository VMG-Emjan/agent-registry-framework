# Skill: SECTION_TIME

## Purpose
Measure how much time users spend in which page section. Find the points of interest and the exit points.

## KPI Link
- Average time in the Products section — target: 120s+
- Scroll depth — target: 60%+

## Data Source
`data/imports/fgb_analytics_YYYY-MM-DD.json` → `sectionTotals` and the `sections` array

## Section Inventory
| Section ID | Section Name | Content |
|-----------|-----------|--------|
| anasayfa | Ana Sayfa (Home) | Hero + CTA |
| urunler | Ürünler (Products) | 6 product cards + filters |
| kampanyalar | Kampanyalar (Campaigns) | 4 campaign ads |
| hakkimizda | Hakkımızda (About Us) | Company information |
| iletisim | İletişim (Contact) | Form + contact information |

## Execution Steps

### 1. Read the Total Times
```
sectionTotals = data.sectionTotals  # {anasayfa: ms, urunler: ms, ...}
totalMs = sum(sectionTotals.values())
```

### 2. Calculate for Each Section
```
for each section:
  ms = sectionTotals[section] || 0
  pct = totalMs > 0 ? (ms / totalMs * 100).toFixed(1) : 0
  formatted = ms < 1000 ? ms+'ms' : (ms/1000).toFixed(1)+'s'
```

### 3. Calculate the Average From Enter/Leave Events
```
sections_log = data.sections.filter(s => s.type === 'section_leave')
for each section:
  events = sections_log.filter(s => s.section === section)
  avg = events.length > 0 ? avg(events.map(e => e.durationMs)) : null
  visits = sections_log.filter(s => s.section === section).length
```

### 4. Scroll Data
```
scroll = data.scroll.filter(s => s.type === 'scroll_depth')
maxScroll = max(scroll.map(s => s.maxPct))
avgScroll = avg(scroll.map(s => s.avgPct))
```

### 5. Interpret
- More than 50% of the total in one section → point of interest
- Section time < 5s → quick pass-through (lack of interest or a technical problem)
- Scroll < 30% → the user never reaches Kampanyalar/Hakkımızda (Campaigns/About Us)

## Output Format

```markdown
## Section Time Analysis — YYYY-MM-DD

### Time Distribution
| Section | Total Time | Share | Avg. Visit Time | Visit Count |
|-------|-------------|------|---------------------|----------------|
| Ürünler | X | X% | Xs | X |
| Ana Sayfa | X | X% | Xs | X |
| ... | | | | |

### Scroll Depth
- Maximum: X%
- Average: X%
- [Status: target 60%+]

### Findings
1. **Most time:** [section] — the user [comment]
2. **Least time:** [section] — [comment]
3. **Scroll status:** [comment]

### Actionable Recommendations
> [recommendation 1]
> [recommendation 2]
```

## Interpretation Guide
- Urunler > 120s: ✅ Target achieved
- Urunler 60-120s: ⚠️ Good but room for improvement — add more product images
- Urunler < 60s: 🔴 Problem — the page loads slowly or the products are not engaging
- Scroll < 30%: The page is too long or the hero does not contain a strong enough CTA
