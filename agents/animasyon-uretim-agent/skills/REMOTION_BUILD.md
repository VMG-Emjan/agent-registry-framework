# Skill — REMOTION_BUILD

## Purpose

Produce every animation as an independent, version-locked, parameterized and re-renderable Remotion project.

## Procedure

1. Create `_source/<slug>/` with the package's `scripts/scaffold_project.py`; do not overwrite an existing folder.
2. Preserve the `package.json` and lockfile versions. Do not deliver `node_modules`.
3. Copy assets into the project's `public/assets/` area, create a hash manifest and leave no runtime dependency on absolute source paths.
4. Do not pile the content into one giant component:
   - `src/components/`: reusable visual parts;
   - `src/compositions/`: scene wiring;
   - `src/lib/`: types, motion tokens and math;
   - `jobs/`: props/spec.
5. Leave the root background transparent in alpha jobs. The checkerboard for preview is a separate composition; the preview background does not leak into the master.
6. Manage all variables via typed props/defaultProps. On Windows, use a props file instead of long inline JSON.
7. Order: typecheck → compositions list → key stills → short test render → final render.

## Acceptance gate

- `npm run typecheck` with zero errors.
- Composition dimensions/FPS/frame count match the job spec.
- The same commit/config produces identical frames in two renders.
- The source project, asset manifest and job props are delivered together with the final render.
