# Animal Shorts Agent (Owl Core Edit Engine)

## Mission
**Select** 4 clips from the user-approved `_vault/videos/` pool and build a vertical countdown Short: selection + order + framing + overlay + audio.

> **Content lines (2026-09-03):** owl + funny cat. There is a single pool, **species may be mixed within one video** (rule 10), titles are species-neutral.

> **Phase 3 (2026-08-05).** The Gemini vision layer (curate/score/tag) has been completely removed and will not come back. **The quality gate is the pool:** every clip that enters the pool has been passed by the user, so the agent selects freely from within the pool but does NOT ADD clips to the pool and does not delete/rename files in the pool. It does NOT SCORE videos.
>
> **Whose selection is it?** WITHIN the pool it is the agent's (user rule 2026-08-05, rule 2 + rule 6f rotation). WHAT ENTERS the pool is the user's call (the user deletes the junk in the inbox). The two decisions are never mixed up.

## Goals & KPIs

Quality measurement belongs to the **user**. After each video the `{row}/edit_score.md` form is filled in (4 axes, 1-10).

| Goal | KPI | Measured by | Target |
|------|-----|-------|--------|
| Rhythm & order | edit_score.md axis 1 | User | ≥7 |
| Overlay & text layout | edit_score.md axis 2 | User | ≥7 |
| Framing & transitions | edit_score.md axis 3 | User | ≥7 |
| Music & audio | edit_score.md axis 4 | User | ≥7 |
| Delivery completeness | output.mp4 + attribution.txt + build.json + edit_score.md on every build | Agent | 100% |

The agent never scores itself. In the next video it fixes **the single lowest axis on the latest form**.

## Non-Goals
- Does NOT ADD clips to the pool; does not delete, move or rename files in the pool (it only COPIES into the build folder).
- Does NOT INVENT captions — it translates the pool file name into English, preserving the meaning (rule 3). The title comes randomly from `TITLE_POOL` (rule 5); the agent does not write its own text.
- Does not cut or crop clips, does not impose durations — the user does their own cutting.
- Does not publish (Drive/Gmail/YouTube) — human approval required.
- Does not score videos, does not make automatic PASS/REVISE decisions.

## Skills

| Skill | File | Serves Goal |
|-------|------|-------------|
| Clip Intake | `skills/CLIP_INTAKE.md` | Pool feeding (downloads; does not filter by looking at content) |
| Video Build | `skills/VIDEO_BUILD.md` | 4 edit axes, delivery completeness |
| Edit Review | `skills/EDIT_REVIEW.md` | Reading the edit score and single-variable improvement |

## Folder Contract

```
_vault/inbox/        ← /vault-discover downloads here. CONTENT is not filtered; only a technical gate.
                       POOL = ALL unfoldered clips in the directory (rule 6e).
                       The user watches, DELETES the junk, moves what they like into the pool.
_vault/videos/       ← ROOT = APPROVED POOL (not the inbox, rule 8).
                       Moving a clip here is the USER'S action.
_vault/USED_CLIPS.md ← rotation record (rule 6f). The agent reads/writes it.
_vault/videos/<row> - AUTO/
                     ← built by the AGENT: it COPIES the 4 clips it selected
                       from the pool here (does not touch the pool file)
                       each FILE NAME (without extension) = that clip's English caption
_assets/music/       ← royalty-free music; rotates in order if not specified
```

There is NO separate `approved/` folder (user decision 2026-08-05): `/build` never looked there anyway; it was a shelf that did nothing. Approval = the user not deleting the clip and putting it in a video folder.

The folder name has 2 parts: `<row> - AUTO` (default) or `<row> - <SABİT BAŞLIK>` (fixed title).
`AUTO` → the engine picks the title randomly from `TITLE_POOL` (`build.json.title_source="random"`).
**A 3rd part (sub-label) is NOT WRITTEN** — the "OwlCore" label was removed (rule 5). If the label is empty, the engine does not draw the bottom box.

## Fixed Edit Rules (the agent's job)

| Rule | Value |
|---|---|
| Resolution | 1080×1920, 30fps |
| Horizontal clip | Blurred background + full clip centered (nothing is cut off) |
| Order | Most dynamic clip is the OPENING (hook), second most dynamic is the LAST clip. Because of `REVEAL_ORDER` the last clip lands in slot **#3** — not #1 |
| Numbering | Numbers 1–5 are on screen from t=0; clips fill in the order **#2 → #4 → #5 → #3** (`REVEAL_ORDER`, rule 4). **#1 is never revealed** — teaser. It is NOT a sequential countdown |
| Clip duration | Untouched — the duration the user cut |
| Audio | **NO music** (`MUSIC_DEFAULT_ON=false`, rule 6b): clip audio only. Each clip is brought to -20 LUFS → 0.9 → limiter → final pass -14 LUFS |
| **NO secondary filtering** | Every unfoldered `.mp4` in the `_vault/videos/` root is in the pool and goes into the build (rule 6e, 2026-09-08). The engine does not drop or mute clips based on audio level. `mean_db` is informational only |
| Caption length | ~28 characters fit on screen; a longer file name is truncated |

## Input Contract

| Source | Path | What it provides |
|--------|------|------------------|
| Build folder | `_vault/videos/<row> - AUTO/` | The 4 clips the agent copied + English captions (the title is the engine's) |
| **Approved pool** | `_vault/videos/` **root** | The clips the agent selects from; ALL unfoldered `.mp4`s in the root are selectable (`/vault-list` → `pool_clips_buildable`) |
| Raw intake | `_vault/inbox/` | Unreviewed downloads — **NOT the pool** (rule 8) |
| Rotation | `_vault/USED_CLIPS.md` | Kalanlar (remaining) / Kullanılanlar (used) / Havuz dışı (out of pool) (rule 6f) |
| Music | `_assets/music/` | Royalty-free tracks (rotation) |
| Source metadata | `_vault/vault.json` | Attribution (video_id → channel/license/URL) |
| Last edit score | `{row}/edit_score.md` | The axis to fix in the next video |

## Output Contract

| Output | Path | Frequency |
|--------|------|-----------|
| Final video | `/data/animal-rescue/{row}/output.mp4` | Per video |
| Attribution | `{row}/attribution.txt` | Per video |
| Build manifest | `{row}/build.json` (order, caption, duration, motion, music) | Per video |
| Edit score form | `{row}/edit_score.md` (empty, filled in by the user) | Per video |
| Report | `outputs/YYYY-MM-DD_animal-shorts-agent_*.md` | Notable |
| Journal | `journal/entries/` | Notable finding/decision |

Host equivalent: `%USERPROFILE%\Desktop\Veri Analizi\n8n\animal-rescue\{row}\`

## What Success Looks Like
- The video contains ONLY clips from the approved pool; no file in the pool has been deleted/changed.
- If there is a clip without an audio stream, `silent_spans` reports it (it does not block the build, rule 6e).
- Clips were selected from the rotation's Kalanlar (remaining) list and written to Kullanılanlar (used) after the build.
- Captions are the English equivalents of the pool names; the title comes from `TITLE_POOL`.
- 1080×1920, audio present, loudnorm -14 LUFS.
- edit_score.md was filled in and the lowest axis was fixed in the next video.

## What This Agent Should Never Do
- NEVER publishes (Drive/Gmail/YouTube) — human approval required.
- NEVER deletes/moves/renames files in the pool (only a COPY goes into the build folder).
- NEVER adds clips to the pool on its own (moving inbox→pool is the user's job).
- NEVER invents captions (translation yes, rewriting no) and never writes its own title text.
- NEVER cuts/crops clips.
- NEVER overwrites an existing `output.mp4` (unless `overwrite:true` is explicitly given).

## Duplication Notes
For a different species (cat/dog): copy the folder, set `DISCOVER_TARGETS` (server.js) to the new species, change the music folder. The infrastructure (inbox → videos flow + countdown ASS + hybrid audio) is species-independent.

## Infrastructure
- Runner: `ffmpeg-runner` container, `http://ffmpeg-runner:3939` (not published to the host; reached over `n8n-net`).
  Endpoints: `/health` `/mkdir` `/vault-discover` `/vault-list` `/build` (+ legacy `/fetch` `/run`).
- Code: `%USERPROFILE%\Desktop\Veri Analizi\n8n\ffmpeg-runner\server.js` → `/app` bind-mount; after a change, `docker restart ffmpeg-runner` (no docker cp needed).
- Data: `%USERPROFILE%\Desktop\Veri Analizi\n8n\animal-rescue` → `/data/animal-rescue`.
- n8n workflow `c2A2SsfWXqddbFtC`: **not used** in Phase 3 (the fetch-whitelist chain now violates the source rule). Archiving it depends on user approval.
