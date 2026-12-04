# Skill — REVISION_PATCH

## Purpose

In continuous revision, preserve the parts that work and change only the requested behavior with the smallest patch.

## Procedure

1. Compare the current user request with the previous manifest/QA/revision record.
2. Before the change, take a snapshot of `jobs/`, the manifests and the source files to be affected under `revisions/revN/`.
3. If only props/config change, do not change TSX. If behavior changes, edit the narrowest component.
4. Do not delete the old render; name the new artifact with `_revN`.
5. Re-render the affected key frames. Always re-run the technical gates, and re-run the fidelity gate in the affected region.
6. Write the request, changed files, before/after values, commands, QA result and the decision left open into `REVISION_LOG.md`.

## Acceptance gate

- The previous approved artifact can be restored.
- Visual changes outside the request have been checked with a contact sheet/diff.
- The revision number is the same in the source, render, manifest and report.
