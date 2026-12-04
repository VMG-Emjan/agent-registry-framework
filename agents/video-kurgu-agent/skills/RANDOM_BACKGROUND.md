# RANDOM_BACKGROUND — Random Background

## Purpose

In specific time segments, use a random segment from a single shared source video instead of an empty, solid, or neutral background.

## Source

`%USERPROFILE%\Desktop\Veri Analizi\video-kurgu-output\Rasgele Arkaplan.mp4`

Source properties (measured): 640×360, 24 FPS, 119.5 seconds, with audio.

This file is the background pool. Unless the user provides another background video, the random background is taken from this file.

## Reference

Examples of how this rule looks:

- `%USERPROFILE%\Desktop\AE TEXT KOYMA\SOSYAL MEDYA\1.mp4`
- `%USERPROFILE%\Desktop\AE TEXT KOYMA\SOSYAL MEDYA\2.mp4`

Behavior observed in the references:

- The background is blurred game-world footage cropped to the vertical frame.
- Foreground elements (character, panel, bar, mockup box) stay legible on top of the background.
- Different scenes use different segments of the source; the same footage does not repeat back to back.
- The logo opening and the outro get no background; they stay black.

## When to use

- If the scene's background would otherwise stay empty, solid color, or neutral.
- If there is a character, panel, or UI element in the foreground and the area behind it needs to be filled.
- When the user explicitly asks for a random background for a range.

## When not to use

- If the scene's background is already a material the user provided. The random background does not replace real material.
- In the logo opening and the outro range.
- If the user asked for black, a solid color, or a specific background for that range.
- To fill the place of missing material. Missing material is reported per the `ASSET_RESOLVE.md` rule and the range is skipped; it is not silently covered with a background.

## Segment selection

1. For each range that uses a background, pick an independent start offset from the source.
2. The offset must be between `0` and `119,5 − aralık süresi` (119.5 − range duration); do not run past the end of the source.
3. Do not reuse the same offset in the same video; segments must not overlap.
4. Offset selection is random but recorded: write in the delivery note which range got which offset. That way, if the user dislikes a segment, only that offset is changed.
5. If a range is longer than the source, do not loop the source; instead of slowing the segment down, split the range into two different offsets.

## Processing

- Audio: the source's audio is always muted. The background video's audio never goes into the final video.
- Framing: crop to the target resolution with `cover` logic; do not distort the scale, do not leave black bars.
- Blur is mandatory. The 640×360 source is upscaled about 5× in a 1080×1920 frame; the blur is not a style preference but upscale smoothing. As in the reference, background detail must be illegible and must not compete with the foreground element.
- For foreground legibility, the background may be slightly darkened or desaturated.
- Background motion is the source's own motion. If extra zoom or pan is wanted, the `ANIMATION_QUALITY.md` smoothness regime applies.
- Do not leave a hard edge between the foreground element and the background.

## Verification

Before delivery:

- Verify that the background audio has not leaked into the final video.
- Verify that no background segment runs past the source duration.
- Verify that the same segment is not repeated in two different ranges.
- Verify that there is no background in the logo and outro ranges.

## Delivery note format

```text
t4-t9:   rasgele arka plan — kaynak ofset 41,0 sn
t12-t16: rasgele arka plan — kaynak ofset 88,5 sn
t20-t24: arka plan yok — kullanıcı materyali kullanıldı
```
