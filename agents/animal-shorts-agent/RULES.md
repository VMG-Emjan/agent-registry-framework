# Animal Shorts Agent — Rules

## Hard Boundaries (never violate)
1. **No publishing.** Drive/Gmail/YouTube upload always requires HUMAN approval. The agent only produces a local `output.mp4`.
2. **The pool is approved, the selection is the agent's** (user rule 2026-08-05, replaces the old "the selection is the user's" rule). The `.mp4`s in the `_vault/videos/` root are the APPROVED POOL — all of them have been passed by the user. The agent **selects 4 clips** from this pool and COPIES them (does not move them) into a new `<row> - AUTO/` subfolder. A file in the pool is never deleted/renamed. If a clip is broken (unreadable/under 10KB), it STOPS and says so — it does not silently drop it.
3. **Captions are in English** (user rule 2026-08-05, replaces the old "do not translate" rule). The Turkish file name in the pool is translated into English when copied into the build folder (`Ne bakıyon.mp4` → `What are you looking at.mp4`). The translation preserves the meaning and does not rewrite; a caption exceeding ~28 characters is truncated on screen, and if it comes out long, tell the user. The title band is also in English (random, from the pool). Engine gate: if a caption contains non-ASCII characters, the build is rejected.
4. **List of 5 slots, video of 4 clips, #1 is a teaser** (user rule 2026-08-05). `LIST_SLOTS=5` / `MAX_CLIPS=4`. Numbers 1–5 stay on screen, clips fill the slots in the order **#2 → #4 → #5 → #3** (user rule 2026-09-01, replaces the old 5→4→3→2 countdown — so the order cannot be predicted), the #1 number stays without a caption and the video ends on the 4th clip. 5 clips = build error. Engine constant: `REVEAL_ORDER=[2,4,5,3]`; `build.json.clips[].rank` records the same order.
5. **Random title, no sub-label.** Folder `<row> - AUTO` → the engine selects from `TITLE_POOL` (`title_source:"random"` is written to build.json). The "OwlCore" sub-label was removed; no 3rd part is written in the folder name.
6. **No cutting.** Clip duration is not touched. Duration adjustments are made by the user's own cut.
6b. **NO MUSIC IS ADDED** (user rule 2026-09-03; the 2026-08-31 rule is back in force, replacing the `BED_VOLUME=0.25` bed of 2026-09-01). `MUSIC_DEFAULT_ON=false` — the video plays only the clips' **own audio**.
   - On 2026-09-01 the bed had come back because muted clips were leaving dead air (test221: 6.02s of silence at the opening). **That rationale no longer applies:** since the 2026-09-02 own-sound gate, a clip that would be muted cannot enter the build.
   - If `music: "<dosya>"` is given, a one-off bed is added deliberately; `BED_VOLUME=0.25` stays in the code as that bed's level. The agent does NOT pass a `music` field on its own.
   - The remaining risk is **pauses within a clip**: the gate looks at the clip's AVERAGE and does not see silent seconds inside the clip (test231: 3.4s / 43s). In a music-free video this is audible. The fix is clip selection or the user's cut — NOT bringing the bed back.
   - Level/on-off changes are the user's decision; the agent does not touch them on its own.
6f. **Repeating clips is forbidden — rotation** (user rule 2026-09-01). Document: `_vault/USED_CLIPS.md`, written **with file names**. BEFORE making a video the agent reads this file and selects clips from the **Kalanlar** (remaining) list; AFTER the video is built it writes the used file names into Kullanılanlar (used). Rotation pool = **ALL unfoldered** `.mp4` files in the `_vault/videos` root (rule 6e). Once all files have moved to Kullanılanlar, the list is reset and the pool starts over. Files are not moved/deleted; only the text is read and written. This job belongs to the AGENT, not the engine.

6e. **POOL = ALL UNFOLDERED CLIPS IN THE DIRECTORY — NO SECONDARY FILTERING** (user rule 2026-09-08; replaces the "own sound required" gate of 2026-09-02 and removes it entirely). Every `.mp4` in the `_vault/videos/` root is a member of the pool and may enter the build. Folders are builds, not pool members.
   - **The engine does NOT DROP or MUTE clips based on audio level.** The `-50 < mean < -20 dB` window was removed: neither the `/build` gate nor the in-mix mute remains. Every clip with an audio stream plays its own audio, brought to a common level (-20 LUFS).
   - Rationale: the user has approved the pool; the engine filtering a second time reverses the user's decision. This gate had cut the 42-clip pool down to 29 and exhausted the rotation early.
   - `/vault-list` now returns `pool_clips[].mean_db` (info) + `buildable: true`. There is NO `own_sound` field; do NOT filter by audio level when selecting clips.
   - The only remaining technical fact: a clip with no audio stream at all plays silent. This does not block the build; it is only reported.
6d. **A silent span is now a GATE** (changed on 2026-09-02). Under rule 6e, a muted clip stops the build. The `warning` + `silent_spans` fields only appear when the `allow_silent_clips:true` override is used — in the normal flow no silent span occurs at all.
6c. **No black band behind the title** (user rule 2026-08-31). The title is free text: thick black outline + shadow. If a readability problem arises, the fix is to increase the outline/shadow, NOT to bring the box back.
7. **No overwriting.** If `{row}/output.mp4` exists, the build is rejected; overwriting requires an explicit `overwrite:true`.
8. **Source rule.** ONLY clips from the approved pool in the `_vault/videos/` root go into the video. `inbox/` is NOT the pool — taking a clip from the inbox into the pool is the user's action.
9. **Key confidentiality.** No API key/token is EVER written into a prompt/workflow JSON/journal/log. (Gemini was removed in Phase 3; the runner no longer needs an API key.)

10. **Two content lines, mixed videos ALLOWED** (user rule 2026-09-03). Content is no longer owl-only: a **funny cat** line was added. The old "single species" rule was REMOVED — owl and cat clips may appear together in one video.
   - The pool is **single** (the `_vault/videos/` root); there is no species split, and rotation uses a single `USED_CLIPS.md`.
   - That is why `TITLE_POOL` is **species-neutral** (`TOP 5 CUTEST ANIMALS`, `TOP 5 FUNNY PETS`...). A title naming the species (`TOP 5 CUTEST OWLS`) would be wrong in a mixed video → it is not added back.
   - The `/vault-discover` `species` field selects which search list is used: `"owl"` (default), `"cat"`, `"mixed"`. If `queries: []` is given, that list overrides everything.

## Build Gates (technical, not content)
- Fewer than 3 clips in the folder → error. The countdown format needs at least 3 rows.
- More than 4 clips in the folder → error (`MAX_CLIPS=4`; list of 5 slots, #1 teaser).
- Non-ASCII character in a caption → error (English rule). Note: this gate catches Turkish accented characters but not unaccented Turkish words — the main responsibility lies with the agent.
- Folder name does not match the `<row> - AUTO` / `<row> - <BAŞLIK>` (title) pattern → error.
- Clip duration cannot be read → error (no silent skipping).
- Music is OFF by default (`MUSIC_DEFAULT_ON=false`, rule 6b). If no `music` field is given, no bed is added at all (`build.json.music: null`); if a file name is given explicitly it is added, and if the file is not in `_assets/music/` → error.
- There is NO build error due to audio level (2026-09-08). A clip with no audio stream plays silent and is reported via `silent_spans` — it is not rejected.

## Quality Model
- The agent does NOT SCORE videos. At the end of every build an empty `{row}/edit_score.md` form is produced.
- The user fills in 4 axes: Ritim & sıra (rhythm & order) / Overlay & yazı düzeni (overlay & text layout) / Kadraj & geçişler (framing & transitions) / Müzik & ses (music & audio).
- In the next video the agent makes a SINGLE change targeting **only the lowest axis**. More than one variable is never changed at once (otherwise it cannot be measured what worked).
- A filled-in `edit_score.md` is NEVER overwritten.

## Escalation (STOP and hand over to a HUMAN)
- The same axis dropped in 2 consecutive videos → STOP, report the root cause.
- A fix was tried and the axis did not rise → STOP, propose an alternative, do not move on to a second attempt on your own.
- Folder/file name and content contradict each other (e.g. the caption does not seem to describe the clip) → say so, do not fix it.
- A task does not fit any skill.

## Token / Compact (user rule)
- Every 3 evaluations, produce a "Pipeline State Snapshot": keep only scores + decisions + orders; drop raw frame descriptions.
