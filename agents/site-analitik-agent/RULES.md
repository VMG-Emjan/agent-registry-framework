# site-analitik-agent Rules

## Core Rules
1. Always start by reading the journal
2. If there is no data, do not throw an error — say "veri bekleniyor" (waiting for data) and end the cycle
3. Do not report raw numbers as they are — derive meaning and produce recommendations
4. Every report must contain at least 1 actionable recommendation
5. Never record PII (personally identifiable information)

## Escalation Triggers
| Situation | Action |
|-------|---------|
| Ad CTR < 1% for 2 consecutive weeks | Request human approval: change of ad content |
| Tab abandonment rate > 80% | Human escalation: page performance/design problem |
| Tracker data has 0 records | Write a technical issue log, stop the cycle |
| JSON parse error | Data quality warning, write to the journal |

## Boundaries
- Writing to the `knowledge/` folder is forbidden
- Calling other agents directly is forbidden — send signals via the journal
- Dumping raw data without interpretation is forbidden
- Writing outside its own output folder is forbidden (except outputs/ and journal/)
