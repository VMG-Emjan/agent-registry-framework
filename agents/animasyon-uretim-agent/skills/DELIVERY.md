# Skill — DELIVERY

## Purpose

Safely deliver the QA-passed render together with its source and evidence; do not overwrite the canonical name prematurely.

## Procedure

1. First produce the render with the name `<slug>_revN_staging.*`.
2. Do not touch the canonical file until `verify_render.py`, the fidelity/regression gate and the contact sheet are complete.
3. Write the source tree, props, asset manifest and toolchain hashes into `render-fingerprint.json`.
4. Verify the following in the delivery folder:
   - the requested WebM/ProRes;
   - the editable `_source/<slug>/` project;
   - job/assets/scene/render manifests;
   - `REVISION_LOG.md`;
   - still/diff/contact sheet;
   - `QA_REPORT.md` + JSON.
5. If the technical and fidelity gates passed, say `VISUAL_QA_READY`. If user approval has arrived, add the `HUMAN_APPROVED` record and copy the staging file to the canonical name.
6. Do not delete the previous canonical/revision; if needed, use a new revision suffix.

## Handoff

The delivery message contains the output paths, reproduction commands, passed/remaining gates and the single visual decision expected from the user.
