# SCRIPT_INGEST — Target and Request Analysis

## Purpose

Turn the target video, project, or folder the user points to, and the revision request given with time ranges, into an actionable work plan.

This skill does not write script text and does not add text to the video.

## Inputs

- Target video, project, or folder path
- The user's revision request
- Second ranges such as `t1-t2`, `t3-t6`
- Materials the user has moved into the target folder
- If needed, as an animation reference:
  `%USERPROFILE%\Downloads\Örnek Kurgu (remotion) .mp4`

## Steps

1. Examine the target path and the folder contents.
2. Determine whether the target is an existing video revision or a first composition.
3. Do not assume a fixed template or an old project structure.
4. Convert the user's time ranges into start and end values in seconds.
5. For each range, extract:
   - The change to make
   - The required material
   - The elements to keep
   - Any missing or ambiguous point
6. Mark the ranges whose background would stay empty, solid color, or neutral; these get a random background per the `RANDOM_BACKGROUND.md` rule. The logo opening and the outro are not included in this list.
7. Do not add text, captions, speech text, or font work to the plan.
8. If there is more than one reasonable interpretation, ask the user only about the ambiguous part.

## First composition

If the user gives only a general direction, define a simple starting composition in order to make progress:

- Use the existing materials.
- If there is no final asset, use an empty frame or a neutral/temporary visual area.
- Leave the temporary areas ready for the next revision.
- Do not present the initial layout as the final script or final design.

## Output

Produce a short work list:

```text
t1-t3: mevcut üst paneli yeni video ile değiştir
t3-t6: materyal eksik — atlanacak
t6-t8: geçiş yumuşatılacak
final: Outro.mp4 eklenecek
```
