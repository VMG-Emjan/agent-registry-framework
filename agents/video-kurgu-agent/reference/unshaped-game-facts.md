# Unshaped — Game Facts (editing reference)

Source: https://game.example.com/ (fetched 2026-07-10). Match the tone + message in every new video/edit.

## Identity
- **Genre:** 2D top-down ARPG, Unity, PC, Alpha.
- **Art:** hand-drawn pixel art.
- **Core hook:** "Two characters. One battlefield. Every spell has weight."
- **Tagline:** "A fully interactable elemental war focusing on dual-character management and physics-based projectile clashing."

## Signature mechanics (feature them in the video)
1. **Dual-character management** — switching between 2 independent characters OR synchronized formation movement. The MOST distinctive feature: "No other 2D ARPG asks you to think in pairs."
2. **Projectile physics / The Clash** — projectiles have a hidden power level; equal power destroys both, the stronger one passes through. "Projectiles have weight." NO NUMBERS on screen — the player learns weight by feel.
3. **30+ skills / 12 slots, no fixed class** — "No Classes. Only Choices."
4. **3 dash types** — Souls Dash (i-frame), Normal Dash (uninterrupted), Blink (teleport).
5. **3 stances** — Attack (default), Defense (−20% damage, −80% speed), Focus (+15% scaling).
6. **7 elements** — status-chaining reactions.

## Tone
Strategic, physics-focused combat; player skill + discovery; no hand-holding tooltips. Punchy: "No Classes. Only Choices." / "Projectiles have weight."

## CTA
Discord: discord.gg/your-invite

## Web gif/image mapping (overlaps with existing sprites)
- image-009 Warrior offense → `w_off_6`
- image-010 Mage offense → `m_cast_6`
- **skillshot-collision (The Clash)** → signature; in the edit it can be built as `fireball_4` + `iceshot_5` colliding from opposite directions (asset exists).
- image-022 Souls Dash / normal-dash-clean / image-025 Blink → `w_dash_4` (dash.tsx already built it)
- image-026 Defense / image-027 Focus → stance.tsx already built it
- image-035/036/037 mascot pose, image-038 animated → güven busts (in public)

## Editing note
The current `unshaped-tanitim-short_rev1` cut shows attack/spell/dash/final but **does not show the dual-character + The Clash SIGNATURE mechanics**. For the "Güzel olan her şeyi koyduk" ("we put in everything good") claim, these two are strong candidates.
