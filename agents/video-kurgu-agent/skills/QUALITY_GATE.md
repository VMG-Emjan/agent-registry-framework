# QUALITY_GATE — Pre-Delivery Check

## Purpose

Without producing a numeric quality score or KPI, verify that the video opens technically and that the user's fixed rules have not been violated.

The user is the final quality judge and reports shortcomings as revisions.

## Checks

1. Does the output video open and play for the expected duration?
2. Is the new composition 1080×1920 at 30 FPS?
3. In an existing video revision, did the source resolution, FPS, or audio change without the user asking?
4. Have the `tbaşlangıç-tbitiş` (tstart-tend) ranges the user requested been applied?
5. Have ranges with missing material been skipped and reported to the user?
6. Was an opening logo added? It must not be.
7. Was a corner crystal or corner logo added? It must not be.
8. Was text, a caption, subtitle, or typewriter added? It must not be.
9. Does `%USERPROFILE%\Desktop\Veri Analizi\video-kurgu-output\Outro.mp4` appear exactly once in the final?
10. Has the original video/project been preserved?
11. Are the new animations smooth?
12. If a random background was used:
    - Is the source `Rasgele Arkaplan.mp4`?
    - Has the background audio leaked into the final video? It must not.
    - Did each range get a different offset, and did no segment run past the 119.5 s source?
    - Is the framing `cover`; are there black bars or scaling distortion?
    - Was blur applied, and is the foreground legible?
    - Are the logo opening and outro ranges without background (black)?
    - Are the offsets used written in the delivery note?

## Check method

- Do not produce frame numbers or `frames/revN/INDEX.md`.
- Use the second ranges the user gave and the video timeline.
- Verify technical properties with `ffprobe`.
- If needed, check only the relevant time ranges with short previews.

## Delivery

Do not give a numeric score. Report:

- Ranges applied
- Ranges that received a random background and their offsets
- Ranges skipped
- Missing materials
- Technical properties
- Output path
- Points awaiting user review
