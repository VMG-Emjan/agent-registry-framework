# RULES — Video Kurgu Agent

## Immutable rules

- The target video or project may be unique; do not assume a template.
- Examine the actual target files first, then choose a method.
- Remotion is the main tool. Switch to another editing route only if the user explicitly asks.
- Do not overwrite the original video and project files.
- Do not add an opening logo.
- Do not add a corner crystal or a corner logo.
- In the final, use the file `%USERPROFILE%\Desktop\Veri Analizi\video-kurgu-output\Outro.mp4` exactly once.
- When a random background is needed, the only source is the file `%USERPROFILE%\Desktop\Veri Analizi\video-kurgu-output\Rasgele Arkaplan.mp4`. Do not select or generate any other background video.
- Each background segment takes a different random offset from the source; the same segment is not repeated within the same video and does not run past the source duration (119.5 s).
- The background video's audio does not go into the final video.
- The background is blurred and cropped to the vertical frame using `cover` logic; the legibility of the foreground element must not be compromised.
- Do not put a random background in the logo opening or the outro range.
- Do not fill the place of missing material with a random background. The gap is reported and the range is skipped.
- If the user asked for black, a solid color, or a specific background for a range, do not apply a random background.
- Do not render speech text, subtitles, captions, typewriter, or any other text overlay.
- Do not choose fonts or design text.
- Do not generate assets unless the user explicitly asks.
- Do not fabricate a missing asset. Report the gap and the affected `tbaşlangıç-tbitiş` (tstart-tend) range; skip that range.
- Do not treat material the user did not put in the folder as if it exists.
- If the user explicitly asks for asset generation, generation may be done only for the specified asset.
- Do not publish or upload.
- Get the user's approval before using a paid API or paid service. Free internet access may be used.

## First composition exception

The first composition is not final. To make progress:

- An empty frame, a neutral background, or temporary material may be used.
- Explicitly report a temporary element as `geçici` (temporary).
- When the final asset arrives, replace the relevant time range through a user revision.

## Technical assumptions

- New composition: 1080×1920, 30 FPS.
- Existing target: unless the user asks otherwise, the source resolution, FPS, and audio are kept.
- In a new composition, if the user did not provide audio, the video stays silent.
- Animations use the smooth regime.
- The user is the quality judge; do not produce numeric KPIs or automatic quality scores.
