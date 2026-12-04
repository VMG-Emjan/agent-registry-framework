# Skill: CLICK_ANALYSIS

## Purpose
Analyze user click data to find the elements with the most and least interaction, and measure add-to-cart conversion.

## KPI Link
- Add-to-cart clicks (target: 10+/cycle)
- Finding conversion opportunities

## Data Source
`data/imports/fgb_analytics_YYYY-MM-DD.json` → `clicks` and `nav` arrays

## Execution Steps

### 1. Load the Click Data
```
clicks = data.clicks  # [{trackId, product, tag, text, x, y, ts, sessionId}, ...]
```

### 2. Segment
- Count those whose `trackId` contains `-sepet` → **Add-to-Cart Count**
- Count those whose `trackId` contains `-incele` → **Product View Count**
- Count those whose `trackId` contains `filter-` → **Filter Usage**
- Count those whose `trackId` contains `hero-cta` → **Hero CTA Clicks**
- Count those whose `trackId` contains `contact-` → **Contact Interaction**

### 3. Rank by Product
Which product was added to the cart / viewed the most?
```
product_clicks = clicks.filter(c => c.product)
→ group by product, count
→ sort descending
```

### 4. Click Map (Heatmap Estimate)
```
x_bins = [0-400, 400-800, 800-1200, 1200+]  # pixels
y_bins = [0-300, 300-600, 600-900, 900+]
→ find the click count in each bin
→ report the densest area
```

### 5. Time Distribution
At what hour of the day do clicks concentrate?
```
saatlik_dagilim = ts.getHours() → group → count
```

## Output Format

```markdown
## Click Analysis — YYYY-MM-DD

### Summary
- Total clicks: X
- Add to cart: X (Y% rate)
- Product views: X
- Filter usage: X

### Most-Clicked Products
1. [product name] — X clicks (X cart + X view)
2. ...

### Products With the Least Interest
- [product name] — 0 clicks ⚠️

### Click Heat Zone
- Densest: [x, y area]

### Actionable Recommendation
> [1-2 sentence concrete recommendation]
```

## Minimum Data Threshold
- < 5 clicks: Write "Yetersiz veri" (insufficient data), do not analyze
- 5-20 clicks: Do a basic analysis, state the confidence interval
- > 20 clicks: Do a full analysis
