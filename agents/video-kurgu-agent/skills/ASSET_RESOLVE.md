# ASSET_RESOLVE — Material Check

## Purpose

Match the materials the user put in the target folder to the revision ranges; report the missing ones, and do not stop the other applicable revisions because of missing material.

## Source

- The primary source is the target folder the user points to.
- If the user also gave an explicit file path, use that path.
- Do not accept a global material store, `assets_map.json`, or old alias lists as a mandatory source.
- Two fixed exceptions are read from outside the target folder:
  - `%USERPROFILE%\Desktop\Veri Analizi\video-kurgu-output\Outro.mp4`
  - `%USERPROFILE%\Desktop\Veri Analizi\video-kurgu-output\Rasgele Arkaplan.mp4` (random background pool — `RANDOM_BACKGROUND.md`)

## Steps

1. Determine the material each revision range needs.
2. In the target folder, check file name, type, size, and usability.
3. If the material is found, bind it to the relevant time range.
4. If the material is not found:
   - Write what the missing file is.
   - Write the affected `tbaşlangıç-tbitiş` (tstart-tend) range.
   - Skip that range.
   - Continue with the other applicable ranges.
5. Do not silently select or generate another asset in place of the missing material. The random background does not substitute for missing material either.

## First composition exception

In the first composition, the final asset may not have arrived yet:

- An empty frame, a neutral background, or unimportant/temporary material may be used.
- Explicitly report the temporary element.
- This element is not a quality defect; it is a placeholder reserved for the next revision.

## Asset generation exception

By default, do not generate assets.

If the user explicitly says "bu asset yok, üret" ("this asset is missing, generate it"):

- Generate only the requested asset.
- Put the generated file inside the target folder.
- Report which range it is used in.
- Do not treat the user's explicit request as general permission for other missing assets.

## Output

- Materials used
- Temporary materials
- Missing materials
- Skipped time ranges
