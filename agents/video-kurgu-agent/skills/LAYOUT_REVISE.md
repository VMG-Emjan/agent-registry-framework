# LAYOUT_REVISE — Revision by Time Range

## Purpose

Turn the second ranges the user gives, such as `t1-t2`, `t3-t6`, directly into composition revisions.

A frame number, frame image index, or fixed scene ID is not required.

## Time range contract

- `t1-t2` = from second 1 to second 2 of the video.
- The start is inclusive; the end is treated as a boundary so it does not spill into the next range.
- If the user gives an approximate time, refine the boundary by finding the relevant visual event in the source video.
- If the request touches more than one range, track each range as a separate operation.

## Revision flow

1. Back up the original target or leave it untouched.
2. Examine the existing composition in the relevant time range.
3. Change only the requested range; keep the transitions and layers the user said to "aynen bırak" (leave as is).
4. If target-specific code is needed, write it. Do not force another video's layout.
5. If required material is missing, skip the range and tell the user.
6. If the change includes new animation, apply the smooth animation standard.
7. Produce a new `_revN` output; do not delete old revisions.

## First composition

The purpose of the first composition is to set up a structure that allows progress:

- Create a simple, understandable layout with the existing materials.
- An empty frame or temporary material may be used.
- Separate, by time range, the regions to be replaced when the real asset arrives.
- Do not present the first composition as final quality or the final script.

## Prohibitions

- Do not add a text overlay.
- Do not add an intro logo.
- Do not add a corner crystal.
- Do not swap a missing asset for another asset without telling the user.
- Do not overwrite the original video.

## Revision summary

Use this format at delivery:

```text
t1-t3: uygulandı — üst panel değiştirildi
t3-t5: atlandı — material_x.png eksik
t5-t7: uygulandı — geçiş yumuşatıldı
t7-t11: rasgele arka plan — kaynak ofset 62,0 sn
final: Outro.mp4 eklendi
```
