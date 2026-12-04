# Skill — VISUAL_QA

## Purpose

Verify technical integrity, reference fidelity and human aesthetic approval at separate gates, without reducing quality to a metadata check.

## Gate 1 — Technical

- Typecheck and composition discovery succeeded.
- The render decodes; width/height/FPS/frame count match the job spec.
- Codec/profile, alpha and audio policy pass.
- First/last frame, loop seam and unintended empty/single-frame jumps were checked.

## Gate 2 — Fidelity

Mandatory for `MATCH_REFERENCE`; diagnostic for `ADAPT_REFERENCE`:

- On the same key frames, alpha IoU, bbox edge difference, visible RGBA error and event-frame difference are measured.
- Default thresholds: alpha IoU ≥ 0.94, each bbox edge ≤ 4 px, visible RGB MAE ≤ 10/255, main events ±2 frames.
- If the golden spec gives a more suitable threshold for a composition, that threshold is used and its source is stated in the report.
- Frames that fail the threshold are reported with an overlay/diff image; "matched" is not said.

## Gate 3 — Human visual review

The contact sheet is prepared on these backgrounds:

1. transparent checkerboard,
2. black,
3. white.

Review: composition balance, motion readability, pixel-art sharpness, color, halo/fringing, flicker, overshoot, spacing and reference feel. An automatic score does not replace this gate.

## Delivery report

In `QA_REPORT.md` and `qa-report.json`, each gate is separately `PASS/FAIL/NEEDS_USER_REVIEW`. The overall status is `PASS` only when all mandatory gates pass; if aesthetic approval is pending, it is `NEEDS_USER_REVIEW`.
