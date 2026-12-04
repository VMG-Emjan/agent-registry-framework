# Skill: Clip Intake

**Serves:** Pool feeding — downloading raw clips for the user to review.

**Golden rule:** This skill DOWNLOADS; it DOES NOT FILTER BY LOOKING AT CONTENT. The user decides what is good.

**DOWNLOAD gate (only `/vault-discover`):** A source with no audio or near-silent audio (`mean ≤ -50 dB`) is not written to disk. This gate belongs **only to downloading**; it does not touch the `_vault/videos/` pool. **There is NO secondary filtering in the pool** (rule 6e, 2026-09-08): if the user has put a clip in the pool, it enters the build whatever its audio.

## When to run
- The user asked for new clips
- The user is reviewing the `inbox/` pool and has approved pool feeding
- The user has YouTube links

## Steps

### 1. Runner health check
```bash
docker exec n8n wget -q -T 10 -O- http://ffmpeg-runner:3939/health
```
If it is not up: `docker start ffmpeg-runner` (with user approval).

### 2. Download
Both input paths merge in the same endpoint — both can be given in the same call.

```bash
MSYS_NO_PATHCONV=1 docker exec ffmpeg-runner sh -c 'cat > /tmp/d.json <<EOF
{"target_count": 10, "per_query": 3, "allow_standard": false,
 "urls": ["https://www.youtube.com/watch?v=XXXX", "https://youtu.be/YYYY"]}
EOF
wget -q -T 600 -O- --post-file=/tmp/d.json --header="Content-Type: application/json" http://localhost:3939/vault-discover'
```

| Field | Meaning |
|---|---|
| `urls[]` | Links given by the user. Independent of the search quota; all are downloaded. |
| `target_count` | Number of new clips wanted from automatic search (max 60) |
| `per_query` | Max clips per query (keep low for pool diversity) |
| `allow_standard` | `true` = also scan non-CC-BY results. The licensing decision belongs to the user. |
| `species` | Which search list: `"owl"` (default), `"cat"`, `"mixed"` (scans both alternately). Rule 10 |
| `queries` | List of manual search terms — if given, overrides `species` |

Audio fields in the response:

| Field | Meaning |
|---|---|
| `rejected_silent` | Number of clips deleted for being silent (downloaded, measured, discarded) |
| `own_sound_gate` | Text of the threshold applied |
| `added_clips[].audio_mean_db` | Measured `mean_volume` |
| `added_clips[].audio_note` | `own ambient sound` or `loud — ... /build will mute it` |

Clips whose `audio_note` says "loud" are downloaded but **the build rejects them** (overlaid music/narration). Tell the user this when they copy them into the pool.

Duration: videos ≤120s are downloaded in full; longer ones get a 30s window from the 25% point (since the user will do their own cutting, real material is needed).

`/vault-discover` cuts itself off at 9 minutes (HTTP timeout protection) — call it again for a deeper pool.

### 3. Hand over to the user
Summarize the `added_clips` list in the output (title, channel, license, duration, whether vertical) and say:

> Open the `Desktop\Veri Analizi\n8n\animal-rescue\_vault\inbox\` folder,
> DELETE the ones you don't like, and **move the ones you keep to the `_vault\videos\` root** — that is the pool.

The inbox is NOT the approved pool (rule 8): a clip left in the inbox cannot enter the build. Moving is the user's action; the agent does not move.
Adding the moved files to the Kalanlar (remaining) list in `_vault/USED_CLIPS.md` is the AGENT's job (rule 6f) — EVERY file that enters the pool is written to Kalanlar, without separating by audio level.

**Stop here.** Do not move to the next step until the user has done their review.

### 4. Report status
```bash
docker exec n8n wget -q -T 20 -O- --post-data='{}' --header='Content-Type: application/json' http://ffmpeg-runner:3939/vault-list
```
Report the `inbox` count, the new arrivals and the license distribution.

## Notes / Pitfalls
- **A pile of `download-failed` = old yt-dlp, NOT a search problem.** 2026-09-03: 22 of 32 candidates failed mid-download with `HTTP Error 403: Forbidden`. The cause was a 3-month-old binary (2026.06.09); YouTube had broken it on their side. After updating, the same id downloaded without issues.
- **The runner is Alpine (musl) — the correct asset is `yt-dlp_musllinux`.** The glibc `yt-dlp_linux` build dies with `Failed to load Python shared library ... Error relocating libpython3.14.so.1.0: dladdr1: symbol not found`. Update:
```bash
docker exec ffmpeg-runner sh -c 'wget -q -O /tmp/y https://github.com/yt-dlp/yt-dlp/releases/latest/download/yt-dlp_musllinux && chmod +x /tmp/y && cp /tmp/y /app/yt-dlp && /app/yt-dlp --version'
```
Because `/app` is a bind-mount, `n8n/ffmpeg-runner/yt-dlp` on the host changes too; keep the old one as `yt-dlp.backup-<sürüm>` (version).
- Since failed ids are not written to the vault, **the next sweep retries them** — the quota is not wasted.
- Search is unfiltered: in the cat round, wildlife (`Jaguar belly rubs ... wildlife sanctuary`) slipped in. Sorting by species is up to the user.
- File names are YouTube video ids (`hGZHwGE44Cs.mp4`). The user turns them into captions when copying them into a video folder — the source info is not lost; the id is written to the mp4 `comment` metadata tag and `/build` reads it from there for attribution.
- An id already in `vault.json` or in `inbox/` is not downloaded again.
- Because of the audio gate, the `added` count may stay below `target_count` — silent clips do not fill the quota. Call again for a deeper pool.
- yt-dlp format selection now rejects silent streams (`-f 'bv*[height<=1920]+ba/b[acodec!=none]'`) — a video offering no format with audio becomes `download-failed`; this is expected behavior.
- The CC-BY owl pool is finite (past measurement: plateau ~25-45 clips) — that is why the cat line (rule 10) was opened; the CC cat pool is noticeably deeper. Japanese terms are the most productive on both lines (`フクロウ ペット`, `コキンメフクロウ`, `猫 かわいい`, `子猫 かわいい`).
- `allow_standard: true` brings more results but the license is standard — the publishing decision belongs to the user.
