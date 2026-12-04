# Skill: Video Build

**Serves:** 4 edit axes (rhythm/overlay/framing/audio) + delivery completeness.

**Golden rule:** Whatever is in the folder goes into the video. The agent does not write text, does not cut clips. EDITING only.

**Pool rule — NO SECONDARY FILTERING (rule 6e, 2026-09-08):** **every** unfoldered `.mp4` in the `_vault/videos/` root may enter the build. There are NO clips rejected because of audio level; the engine does not mute clips. `mean_db` is informational only, not a selection criterion.

## Input: the folder set up by the user

```
_vault/videos/216 - AUTO/
    Kafasini 360 dondurdu.mp4      ← file name = on-screen caption
    Parmakta uyuyakaldi.mp4
    Boop the beak.mp4
    Tuy topu esniyor.mp4
```

- Folder name: `<row> - AUTO` (title random from `TITLE_POOL`) or `<row> - <SABİT BAŞLIK>` (fixed title). **No sub-label part is written** (rule 5)
- File name (without extension) = caption. A leading order prefix like `01_` is dropped (the agent determines the order).
- ~28 characters of caption fit on screen; longer ones are truncated → tell the user, do not shorten it yourself.

## Steps

### 0. Rotation: `_vault/USED_CLIPS.md` (MANDATORY — rule 6f)

**Read it before making the video.** Select clips from the **Kalanlar** (remaining) list. Do not take a clip that is in Kullanılanlar (used).

**Write it after the video is built:** move the file names you used from Kalanlar to Kullanılanlar and update the counter (`Kullanılan: N / 35`).

When Kalanlar is empty (all files are in Kullanılanlar), reset the list: Kullanılanlar is emptied, all files return to Kalanlar.

Pool = **all unfoldered** `.mp4`s in the `_vault/videos` root (rule 6e). All of them enter the rotation. Files are not moved/deleted — only this text is read and written.

### 1. Pre-check
```bash
docker exec n8n wget -q -T 20 -O- --post-data='{}' --header='Content-Type: application/json' http://ffmpeg-runner:3939/vault-list
```
Does the folder appear in `video_folders`, is the `clips` count ≥3? If not, stop and ask.

The same response also gives the pool's audio status — **check it before selecting clips:**

| Field | Meaning |
|---|---|
| `pool_clips_total` / `pool_clips_buildable` | Pool size — the two are equal; all are selectable |
| `pool_clips[].mean_db` | Audio level for information — NOT a filtering criterion |
| `pool_clips[].mean_db` / `.note` | Measurement and reason (`near-silent`, `loud overlaid ...`) |

### 2. Build
```bash
MSYS_NO_PATHCONV=1 docker exec ffmpeg-runner sh -c 'cat > /tmp/b.json <<EOF
{"folder": "216 - AUTO"}
EOF
wget -q -T 900 -O- --post-file=/tmp/b.json --header="Content-Type: application/json" http://localhost:3939/build'
```

Optional fields:

| Field | Effect |
|---|---|
| `music` | **Normally NOT GIVEN** — music is off (rule 6b, 2026-09-03). Only if the user explicitly asks, pass a file name from `_assets/music/`. |
| `highlight` | Word in the title to color yellow (e.g. `"CUTEST"`). |
| `overwrite` | `true` = overwrite the existing `{row}/output.mp4`. **Only if the user explicitly asks.** |
| `allow_silent_clips` | `true` = skip the own-sound gate. **Only if the user explicitly asks**; the agent does not pass it on its own. |

### 3. What the engine does by itself
| Step | Rule |
|---|---|
| Order | Motion is measured (`tblend=difference`); the most dynamic is the OPENING, the second most dynamic is the LAST clip (slot **#3**; #1 is never revealed) |
| Numbers | Slots fill in the order **#2 → #4 → #5 → #3** (`REVEAL_ORDER`); #1 is never revealed. All appear at t=0 numbered but without captions |
| Framing | 1080×1920; a horizontal clip is centered over a blurred, enlarged copy of its own frame; nothing is cut off |
| Duration | Clip duration is NOT TOUCHED; total = sum of the clips |
| **Music** | **OFF** (rule 6b). `build.json.music: null`, `music_bed_volume: null`. A bed is only added if deliberately requested with `music:"<dosya>"` |
| Audio | Measured gain per clip → -20 LUFS, clip 0.9 (no bed), second pass at -14 LUFS at the end |
| **Filtering gate** | NONE (rule 6e, 2026-09-08). A clip with no audio stream plays silent and is reported via `silent_spans` — the build does not stop |
| **Title** | **NO black band/box behind it.** The title is free text: thick black outline + soft shadow (`BorderStyle=1`), the same style as the list rows |
| Mute | NONE (2026-09-08). Every clip with an audio stream plays its own audio, brought to -20 LUFS |

### 4. Verify
```bash
MSYS_NO_PATHCONV=1 docker exec ffmpeg-runner sh -c '
ffprobe -v error -show_entries format=duration:stream=codec_type,width,height -of default=nw=1 /data/animal-rescue/216/output.mp4
ffmpeg -hide_banner -i /data/animal-rescue/216/output.mp4 -af volumedetect -f null - 2>&1 | grep mean_volume'
```
Expected: 1080×1920, aac audio present, mean_volume ≈ -22 dB.

Silent span check (thanks to the gate it should now come out empty; mandatory if `allow_silent_clips` was used):
```bash
MSYS_NO_PATHCONV=1 docker exec ffmpeg-runner sh -c '
ffmpeg -hide_banner -i /data/animal-rescue/216/output.mp4 -af silencedetect=noise=-50dB:d=0.8 -f null - 2>&1 | grep silence_'
```
It must match the spans reported by the engine. If a surprise silence appears, the clip audio is broken at the source, not during the build.

**Dead air check (MANDATORY because music is off):** pauses within the clips themselves are no longer covered. Measure with `silencedetect=noise=-50dB:d=0.5`; match the resulting span against clip boundaries and say which clip it is in. The fix is changing the clip / the user's cut — not bringing the bed back (rule 6b).

Music entry check (only if `music` was given deliberately):
```bash
MSYS_NO_PATHCONV=1 docker exec ffmpeg-runner sh -c '
ffmpeg -hide_banner -t 1.5 -i /data/animal-rescue/216/output.mp4 -af volumedetect -f null - 2>&1 | grep mean_volume'
```
The first 1.5s `mean_volume` must be ≈ -30 dB or higher. Around -60 dB = the bed came in late; check the `build.json.audio.music_lead_trimmed_s` value.

Frame check (opening + ending is enough):
```bash
MSYS_NO_PATHCONV=1 docker exec ffmpeg-runner sh -c 'ffmpeg -y -loglevel error -ss 1 -i /data/animal-rescue/216/output.mp4 -frames:v 1 -vf scale=405:-1 /tmp/f1.jpg'
docker cp ffmpeg-runner:/tmp/f1.jpg <scratchpad>/f1.jpg     # MSYS_NO_PATHCONV OFF for docker cp
```
At the opening only **#2** is filled; at the ending #2/#3/#4/#5 are filled and **#1 is empty**.

### 5. Delivery
Generated files (under `{row}/`):
- `output.mp4`
- `attribution.txt` — source channel/license (from the mp4 comment tag)
- `build.json` — order, caption, duration, motion, music (the record of what is there and why)
- `edit_score.md` — **empty form, filled in by the user**
- `_vault/USED_CLIPS.md` — **updated manually by the agent** (the engine does not write it)

Host path: `%USERPROFILE%\Desktop\Veri Analizi\n8n\animal-rescue\{row}\output.mp4`

To the user: ask them to watch the video and fill in `edit_score.md`. **Do not give your own score.**

## Pitfalls
- If `output.mp4` exists, the build errors — this is intentional (the old delivery is preserved). For a new version use a new row or `overwrite:true`.
- The ` - ` separator is required in the folder name; `216-TOP 5` does not work.
- Folder/file names with Turkish characters work, but `docker exec` arguments need `MSYS_NO_PATHCONV=1` (it must be OFF for `docker cp` on the host side).
- On a horizontal clip the blurred band looks large — this is not a bug; the source is horizontal. Finding a vertical clip is the solution for the "Kadraj" (framing) axis, not a code change.
- **A downloaded music file may start silent.** The first **5.28 seconds** of `music_bed.m4a` were digital silence (-91 dB) → in test219 the music came in a third of the way into the video. The bug was not in playing the bed from t=0 but in the file itself. The engine now measures and strips leading silence; when dropping a new track into `_assets/music/` there is no need to trim this separately, but if the track starts **with a fade-in** (not silent, slowly rising) the measurement will not catch it — trim that track manually.
