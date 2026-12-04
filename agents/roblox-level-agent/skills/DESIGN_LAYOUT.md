# Skill: DESIGN_LAYOUT

## Purpose
Turn the mandatory elements from the analysis into an **ASCII grid sketch + coordinate/scale spec** that can be approved by the human. This is the only output in front of the approval gate.

## Serves Goals
- Approval discipline (unapproved Studio writes = 0)
- Spatial quality bar

## Inputs
- ANALYZE_LAYOUT output: mandatory element list + measurement reference + reference patterns
- Current Studio world (where it will fit)
- `MEMORY.md` — past layout lessons

## Process
1. Place every item on the mandatory element list — none is skipped (if one is skipped, the design is incomplete).
2. Draw a **bird's-eye ASCII grid sketch** (top-down). Use boxes + labels + flow arrows. State the scale (1 cell = how many studs). Example template:
```
   ┌─────────────────── STEROID SIM HUB (top-down, 1 hücre≈15 stud) ───────────────────┐
   │  [LEADERBOARD]              ┌──────────────┐              [APEX VITRIN 19-21]      │
   │      duvar                  │   GYM/LIFT   │                  podyum ↑ görünür     │
   │                             │   16×16 ●    │◄── merkez, spawn buraya bakar         │
   │  [ROLL PLATE]  [ROLL STER]  └──────┬───────┘                                       │
   │   x=-14         x=+14        SPAWN ▲ (yüz→lift)                                     │
   │                                    │ funnel                                        │
   │  ═══ GATE A (250 STR) ═══► [ZON 2: daha iyi lift]  ═══ GATE B (rank5) ═══► [ZON 3] │
   │            ▲ etiket+ödül görünür         │ geri-dönüş yolu ◄────────────────────── │
   │  [PLAKA GALERİ 1-18 sırası, z=60] ◄── mevcut karantina sırası buraya               │
   └──────────────────────────────────────────────────────────────────────────────────┘
```
3. Write a **spec line** for each element: name · approximate coordinate/area · size (studs) · which mandatory item it satisfies · where it will come from (new Part / existing / quarantine asset / marketplace).
4. Add a **flow narrative**: "the player spawns → sees the lift → walks → money → roll → gate A → ..." — no dead-ends, every zone's exit is clear.
5. **Boundary work list:** which elements require code (gate opening, teleport script, leaderboard data) → mark them as "to be handed off to game-agent"; do not write them yourself.
6. Add a **mandatory element check table** (each item: ✓ present in the design / position). If anything is missing, the design is not complete.
7. Write to file + **present to the human, wait for explicit approval.** Silence ≠ approval.

## Outputs
- `outputs/YYYY-MM-DD_roblox-level-agent_<bolge>_design.md`: ASCII grid + spec table + flow narrative + mandatory element check table + boundary work list.
- [ONAY KAPISI] (approval gate) — BUILD_LAYOUT does not run until approval arrives.

## Quality Bar
- Every item in the mandatory element check table is ✓ (do not present with anything missing).
- The ASCII sketch is scaled and labeled (the user prefers ASCII box sketches — clear box + label + arrow).
- Real stud sizes on every spec line (not made up, based on the ANALYZE measurement reference).
- Boundary work clearly marked (code = game-agent).
- No dead-ends: the flow narrative shows every zone's entry + exit.

## Tools
- (Design only — NO Studio writes in this step.)

## Integration
- Takes the element list from ANALYZE_LAYOUT; gives the approved spec to BUILD_LAYOUT.
- The approval gate is at this skill's exit (RULES.md Approval Gate).
