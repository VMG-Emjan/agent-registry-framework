# Reference Repo Evaluation — whats-new-in-remotion

> **HISTORICAL RECORD — NOT AN ACTIVE RULE.**
> For current behavior, use, in order: the user request, `RULES.md`, `AGENT.md`,
> the task-relevant `skills/*.md`, and `MEMORY.md`.

**Date:** 2026-07-08
**Repo:** JonnyBurger/whats-new-in-remotion (Remotion founder; a real promo video edited with Claude Code)
**Clone:** `reference/whats-new-in-remotion/` (sparse checkout — only `src/`, media skipped)

## Empirical test
Scenario-4 (Dash system: "3 dash alt alta belirir" — "3 dashes appear one below another") was rendered in two styles → `out/compare.mp4`:
- **OLD (ours):** damping-12 bouncy spring, 3 boxes pop AT THE SAME TIME.
- **REFERENCE:** damping-200 hard snap + stagger (one by one) + a real light-leak wipe transition.

## Result: THE REFERENCE STYLE WON
1. **Script fit:** the text says "her yetenek söylendiğinde alt alta belirir" ("appears one below another as each ability is mentioned") → stagger is CORRECT, all-at-once is WRONG. The old style violated the script.
2. **Professionalism:** damping-200 = sharp, game-UI feel; damping-12 = toy/rubber bounce.
3. **Transition:** the light-leak wipe (real footage from materials, screen blend) gave a clean cut between scenes — we did not have this.

## BUT the repo is NOT SWAPPED — the architectural difference is critical
| | Our repo (video-kurgu-pilot) | Reference repo |
|---|---|---|
| Structure | scenes.json DATA-driven | Scene1..11.tsx HAND-written, fixed frame numbers |
| Purpose | The agent processes many scripts AUTOMATICALLY | Human + Claude build a single video interactively |
| Timing | audio cue → beat | `SILENCES[FILE]` automatic cutting on audio silence |

Making the reference repo the BASE = kills agent automation (every scene hand-written TSX). Our data-driven structure is superior.

## DECISION: Our repo + their techniques
- Our architecture (scenes.json → blocks → Remotion) remains the BASE.
- Their PATTERNS are absorbed:
  1. **Spring setting:** default damping 12 → **200** (hard snap). Bouncy only in fun moments like the "abone ol" ("subscribe") pop.
  2. **Stagger:** list items `appearFrame + i*stagger`, translateY 40→0 + opacity — the AnimatedList pattern.
  3. **Light-leak wipe:** real footage (screen blend) in scene transitions — the `LightLeakWipe` block.
  4. **Audio timing:** `SILENCES` pattern → beat extraction via whisper silence detection (into SCRIPT_INGEST).
  5. **SlideInOverlay** easing technique (cubic in/out) — into CaptionBox.
- The reference repo stays under `reference/` as a read-only pattern source (CODE IS NOT COPIED — Remotion license; only the technique is learned).

## Implementation status
- The comparison prototype worked (`Compare.tsx`, `out/compare.mp4`).
- damping-200 + stagger + LightLeakWipe have NOT YET been MOVED into blocks2.tsx — next task.
