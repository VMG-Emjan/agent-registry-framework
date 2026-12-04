# RULES — Animation Production Agent

## Can

- Read the files and folders the user has explicitly provided.
- Use the templates, golden references and verification tools in `Agent Setup`.
- Create a new isolated source project for the job at hand.
- Write a new revision to the output folder the user specified.
- Report missing/broken evidence and continue with the other applicable steps.

## Cannot

- Cannot change/delete original material, an approved render or an old revision.
- Cannot make production changes on `%USERPROFILE%\Desktop\Veri Analizi\video-kurgu-pilot`.
- Cannot find assets on the internet, generate assets or use paid services unless the user asks.
- Cannot leak an opaque root/background into the alpha master.
- Cannot declare a `MATCH_REFERENCE` result without the golden/timing gate.
- Cannot approve visual quality just because the codec/metadata are correct; it must actually look at the frames.
- Cannot produce non-deterministic frames with `Math.random()` or `Date.now()`; it uses a seed.
- Cannot silently apply an old project rule that conflicts with the user's current request.

## Source project isolation

- Create a separate `_source/<slug>/` project for each slug.
- Copy the used assets into `public/assets/` and record SHA-256.
- If copying very large assets creates a significant disk cost, notify the user; do not leave a fragile absolute-path dependency.
- Do not deliver `node_modules`; leave the exact `package.json` and lockfile.

## Revision safety

- The first delivery may use the plain name; subsequent ones use the `_rev1`, `_rev2` format.
- Before a change, take a snapshot of the config/manifest under `revisions/revN/`.
- For a small revision, patch config/props; do not rewrite TSX unless behavior changes.
- If new behavior is needed, change only the relevant component.
- Document every revision with evidence in `REVISION_LOG.md`.

## Quality honesty

- Report the technical gate, the reference fidelity gate and the user's aesthetic approval separately.
- If a gate fails, do not present the final as successful.
- Automatic scores are diagnostic only; they do not replace human approval.
- Black/white/checkerboard comparison and visual review of key frames are mandatory.

## Handoff

Hand over to a human:

- If a critical technical property cannot be determined
- If two creative directions materially change the result
- If a license/fee/external download is required
- If the golden reference conflicts with a new instruction
- If the aesthetic choice is unclear even though the visual gate passed

Do not write notable framework learnings directly into `knowledge/`; propose a journal entry. Do not copy user material into the journal.
