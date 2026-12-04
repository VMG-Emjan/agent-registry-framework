# Skill: SOURCE_CC0

## Purpose
Safely source ready-made free assets — Creator Store + CC0 libraries (Poly Haven, ambientCG, Kenney). Zero compute; mandatory script + license check.

## Serves Goals
- Request fulfillment
- License/security

## Inputs
- `route.md` (SOURCE_CC0 selected)
- `brief.md` — asset type, style, size, license expectation

## Process

### A. Creator Store (inside Roblox)
1. `search_asset` — price=Free, type/tag filter; Roblox/verified creator first.
2. Add **to quarantine** with `insert_asset` (`Workspace/QuarantineAssets/`), not to production.
3. **Security scan (mandatory):** scan all `Script`/`LocalScript`/`ModuleScript`/`RemoteEvent`/`RemoteFunction` + unusual service references. Report/disable anything suspicious without running it.
4. Count triangles/textures/collision/instances.
5. Source asset ID + creator + date → manifest.

### B. CC0 libraries (external)
- **Poly Haven** — 3D + PBR + HDRI, CC0. The API requires a custom User-Agent + crediting the source; write the terms date/version to the manifest.
  `curl.exe -H "User-Agent: RobloxAssetAgent/1.0" https://api.polyhaven.com/assets`
- **ambientCG** — CC0 PBR (color+normal+rough+displacement+AO), no attribution required. Wide range of materials.
- **Kenney** — CC0 2D/UI/icons/sprites/simple 3D/sound; target the free individual asset pages (All-in-1 is paid).
- **OpenGameArt etc.** — only CC0 or an explicitly accepted license; if CC-BY, `CREDITS.md` (name+creator+URL+license+changes). GPL/CC-BY-SA/NC → ask the human.

## Outputs
- Quarantined asset (Studio) or downloaded file + manifest
- `CREDITS.md` (if CC-BY was used)

## Quality Bar
No asset proceeds without a script + license scan. A license other than CC0 is not assumed "suitable" without human approval. Source/license written in the manifest.

## Tools
- Roblox_Studio MCP `search_asset`, `insert_asset`, `inspect_instance`, `script_grep`, `script_search`.
- `curl` / WebFetch (Poly Haven/ambientCG/Kenney).

## Integration
Output → VALIDATE_QA. The license check starts here and is locked into the manifest in QA.
