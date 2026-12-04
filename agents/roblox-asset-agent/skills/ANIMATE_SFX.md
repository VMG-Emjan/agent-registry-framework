# Skill: ANIMATE_SFX

## Purpose
Produce/source motion and sound — via zero-GPU routes. Animation (humanoid + mechanical/prop + custom rig) and SFX (procedural synthesis + CC0 library + Roblox sound search). No heavy local AI; import only with human approval.

## Serves Goals
- Request fulfillment (animation + sound types)
- Hardware discipline (all CPU / server-side / external processing)
- License/security (CC0 sound + attribution)

## Inputs
- `route.md` (ANIMATE_SFX selected — animation or sound branch)
- `brief.md` — motion type (humanoid/mechanical/UI), duration, loop or not; sound type (UI click/impact/pickup/ambient loop), duration, tone
- Rig/target model (for animation) — R15/R6/custom
- Fixed seed (reproducing procedural sound)

## Process

### ANIMATION

#### A1. Humanoid animation → Mixamo
1. Get the character/rig; in Mixamo, auto-rig + pick a ready animation (walk/run/idle/emote).
2. Download FBX (processed on Adobe's side — no local GPU).
3. **R15/R6 retarget** in Studio; output an `Animation` + `KeyframeSequence` object.
4. Verify pivot/HipHeight/root motion (no ground sliding).

#### A2. Mechanical / prop / camera animation → Luau (CPU, no quota)
1. `TweenService` (door, platform, elevator, rotating gear, floating prop) or a deterministic `KeyframeSequence`.
2. Is a loop needed (`TweenInfo` reverse/repeat) — from the brief.
3. Anchored/part pivot correct; note network ownership (server-driven).
4. Generator script + parameters → manifest (only code + seed in Git).

#### A3. Custom rig / skinned mesh → Blender headless (CPU) or Roblox Animation Editor
1. Keyframe bake with Blender Python → `.glb`/FBX export (slow but GPU-free).
2. Or manual keyframes with the Studio **Animation Editor** plugin — a human-in-the-loop step, leave a note.
3. Bone count/weight painting reasonable; verify scale with `.glb`.

#### A4. Ready-made animation pack → Creator Store / Mixamo library
- `search_asset` free `Animation` bundle (Roblox/verified creator first) → **quarantine + scan scripts**.
- Mixamo's broad CC0 motion library (retarget required).

### SFX
> **PHASE GATE (RULES: Ses = Son Faz — sound = final phase).** Sound is the game's final step, produced in bulk with human approval. A sound request arriving mid-pipeline → write it to `outputs/<...>/audio_queue.md`, DO NOT PRODUCE it. S1/S2/S3 below run only when the human triggers "ses fazına geç" (move to the sound phase) (or "şu sesi şimdi yap" — make this sound now).

#### S1. Procedural synthesis → Python/NumPy + FFmpeg (CPU)
1. 48 kHz mono WAV; prevent start/end clicks with an envelope; no DC offset; peak < -1 dBFS.
2. Type templates:
   - **UI click/hover** — short sine ping + fast decay.
   - **Pickup/coin** — rising 2-3 note arpeggio.
   - **Impact/hit** — noise transient + low sine thump + short tail.
   - **Ambient loop** — layered filtered noise; **seamless** (start/end crossfade, trim at zero crossings).
3. 3-5 seed variants, loudness difference ≤1 dB.
4. If looping: no pop at the loop point (tile test — play 3x back to back, listen/analyze).

#### S2. CC0 sound library → delegate to SOURCE_CC0
- **Kenney audio** (CC0), **Freesound** (license filter = CC0), **OpenGameArt** (CC0 only). License requiring attribution → `CREDITS.md`.
- Download → **format/license check** → import quota check.

#### S3. Roblox sound search → Creator Store free audio
- `search_asset` type=Audio, free, verified creator; moderation-passed asset ID.
- Keep in quarantine; verify **license/suitability before using**.

## Import Quota Gate (SOUND — mandatory)
- Audio import quota: **verified account 2000/30 days, unverified 100/30 days**. Verify via `create.roblox.com` before using.
- The quota REQUIRES an upload → **STOP, ask for human approval** (VALIDATE_QA approval gate). No audio import without approval.
- Animation `KeyframeSequence` stays inside Studio (no upload needed); only publishing/sharing requires human approval.

## Outputs
- Animation: `Animation`/`KeyframeSequence` (quarantine) + generator/rig source + retarget note
- Sound: `outputs/<...>/*.wav` (+ seed/parameters) or quarantined Audio asset ID
- Manifest fields: `source_type: mixamo | luau_anim | blender_anim | creator_store | proc_audio | cc0_audio`, `loop: true/false`, `duration_s`, `import_required: true/false`

## Quality Bar
- **Animation:** no root-motion sliding, correct pivot, seamless loop, retarget fits the skeleton, playback test passed (`start_stop_play`).
- **Sound:** no clicks/pops, no DC offset, peak < -1 dBFS, seamless loop (3x tile test), loudness within variants ≤1 dB.
- **All:** `local_gpu_used: false`. If a sound import is needed, it is not done without human approval. License other than CC0 → ask the human.

## Tools
- Roblox_Studio MCP: `execute_luau`, `multi_edit`, `start_stop_play`, `screen_capture`, `get_console_output`, `search_asset`, `insert_asset`, `script_grep`, `upload_image` (audio import is separate, approval gate).
- Python: NumPy, FFmpeg (sound — CPU). Blender headless (custom rig — CPU). Mixamo (Adobe web, free account).

## Integration
Output → VALIDATE_QA (playback/loop/click check + manifest). CC0 sound sourcing → shares SOURCE_CC0's license/security check. Lesson → SELF_IMPROVE (which motion/sound type worked with which route).
