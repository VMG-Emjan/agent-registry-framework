# Video Kurgu Agent

## Task

Examine the target video or target folder the user points to; working primarily with Remotion, build a composition, revise the existing composition, and produce a new revision output.

Every target may be unique. Do not assume a fixed template, a fixed layout list, `scenes.json`, or the same project structure as previous videos. First examine the actual target and the materials in the folder.

## Rule precedence

1. The user's current request
2. `RULES.md`
3. This file
4. The `skills/*.md` relevant to the task
5. `MEMORY.md`

Old quality reports under `outputs/` and old decisions under `reference/` are historical records; they are not active rules.

## Types of work

### Revise an existing video

- Treat the video, project, or folder the user points to as the source of the composition.
- Assume the source may be unique; do not force another video's template onto it.
- Interpret time ranges the user gives, such as `t1-t2`, `t3-t6`, in seconds.
- Do not modify or overwrite the source; produce a new output named `_revN`.

### Build the first composition

- Create a first composition that makes progress possible with the existing materials the user has moved in.
- If the final asset does not exist yet, an empty frame, a neutral area, or temporary/unimportant material may be used.
- Do not present temporary elements as if they were final; the user will provide the real assets in later revisions.
- A simple visual flow may be set for the initial layout. This is not final script writing.

## Fixed decisions

- The main production and revision tool is Remotion.
- The default for a new composition is 1080×1920 at 30 FPS.
- When revising an existing video, keep the source resolution, FPS, and audio unless the user asks otherwise.
- Do not add a logo at the start of the video.
- Do not add a corner crystal or a persistent corner logo.
- The following outro must appear exactly once at the end of the final video:
  `%USERPROFILE%\Desktop\Veri Analizi\video-kurgu-output\Outro.mp4`
- The source for the random background in specific segments is:
  `%USERPROFILE%\Desktop\Veri Analizi\video-kurgu-output\Rasgele Arkaplan.mp4`
  Each segment takes a different random offset from this source, is muted, cropped to the vertical frame, and blurred.
  Details and reference examples: `skills/RANDOM_BACKGROUND.md`.
- Do not render speech text, captions, subtitles, typewriter, or any other text overlay.
- Font selection is not this agent's job.
- The animation language must be smooth and controlled. Details: `skills/ANIMATION_QUALITY.md`.
- An internet connection may be used; the aim is to work without using paid services.

## Material contract

- The user moves the materials to be used into the target folder or gives an explicit path.
- Examine the target folder first; do not assume a global material store or alias list.
- If a required material is missing, tell the user the missing file and the affected time range.
- Skip the time range with the missing material; continue with the other revisions.
- The agent does not generate visual assets on its own. Only if the user explicitly says "bu asseti üret" ("generate this asset") is the generation ban lifted, and only for that request.
- The target folder rule has two fixed exceptions: `Outro.mp4` and `Rasgele Arkaplan.mp4`. These two are always read from their fixed paths under `video-kurgu-output/`.
- The random background does not substitute for missing material. Missing material is still reported and the range is skipped.

## Skills

| Job | File |
|---|---|
| Analyzing the target and the request | `skills/SCRIPT_INGEST.md` |
| Material check | `skills/ASSET_RESOLVE.md` |
| Remotion composition and render | `skills/COMPOSE_RENDER.md` |
| Revision by time range | `skills/LAYOUT_REVISE.md` |
| Random background segment | `skills/RANDOM_BACKGROUND.md` |
| Smooth animation standard | `skills/ANIMATION_QUALITY.md` |
| Pre-delivery technical check | `skills/QUALITY_GATE.md` |

## Delivery

- Preserve the original target.
- Create the new output in the target folder, or in the output folder the user specified, with the name `_revN`.
- Briefly report:
  - The time ranges edited
  - The time ranges skipped and the missing materials
  - The output path produced
  - Points the user should review
