# Skill: AD_PERFORMANCE

## Purpose
Calculate the impression, click and CTR data of the ads on the site. Find the best- and worst-performing ads.

## KPI Link
- Ad click-through rate — target: 5%+

## Data Source
`data/imports/fgb_analytics_YYYY-MM-DD.json` → `ads` array

## Ad Inventory
Tracked ads on the site:
| Ad ID | Location | Type |
|-------|-------|-----|
| hero-banner-yaz-kampanyasi | Hero section | Banner |
| sidebar-garanti | Products side | Sidebar |
| kampanya-taksit | Campaigns | Card |
| kampanya-ucretsiz-kargo | Campaigns | Card |
| kampanya-eski-al-yeni-al | Campaigns | Card |
| kampanya-energy-star | Campaigns | Card |
| about-servis | About Us | Banner |
| floating-indirim | Floating | Popup |

## Execution Steps

### 1. Segment the Data
```
impressions = ads.filter(a => a.type === 'ad_impression')
clicks = ads.filter(a => a.type === 'ad_click')
banner_clicks = ads.filter(a => a.type === 'ad_banner_click')
```

### 2. Calculate for Each Ad
```
for each adId:
  imp = impressions.filter(a => a.adId === adId).length
  clk = clicks.filter(a => a.adId === adId).length + banner_clicks.filter(...)
  ctr = imp > 0 ? (clk / imp * 100).toFixed(1) + '%' : 'N/A'
```

### 3. Sort
- Sort by CTR in descending order
- Flag ads that were viewed but never clicked ⚠️
- Flag ads that were never viewed 🔴

### 4. Time Analysis
- At what hour of the day are ads clicked more?
- Extract the hour from the `ts` field and group

## Output Format

```markdown
## Ad Performance Report — YYYY-MM-DD

### Overview
- Total ad impressions: X
- Total ad clicks: X
- Average CTR: X%

### Performance by Ad
| Ad | Impressions | Clicks | CTR | Status |
|--------|-------------|---------|-----|-------|
| [ad] | X | X | X% | ✅/⚠️/🔴 |

### Best-Performing Ad
**[Ad ID]** — X% CTR
Why it works: [comment]

### Worst-Performing Ad
**[Ad ID]** — X% CTR (or not viewed)
Recommendation: [concrete action]

### Actionable Recommendations
1. [recommendation 1]
2. [recommendation 2]
```

## Interpretation Guide
- CTR < 1% → The ad content or placement is problematic
- CTR 1%-3% → Medium — A/B test opportunity
- CTR 3%-5% → Good
- CTR > 5% → Target achieved ✅
- Impressions = 0 → The ad is outside the scroll reach area or the page is too heavy
