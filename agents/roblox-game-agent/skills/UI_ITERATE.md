# Skill: UI_ITERATE

## Purpose
On a built and working UI, change the SINGLE region the user has explicitly selected, in a small and verifiable iteration. This skill is not a rebuild (BUILD_STUDIO) — it is surgical intervention on the existing UI.

## When To Use
- The project has `Work mode = ITERATE` in `PROJECT_LOCK.md`.
- The user indicated a location and change with red/black markings on a screenshot.
- The request is limited to a single UI region (window, button, row, icon, hotspot, color, size, position).

## When NOT To Use
- A new window/system from scratch → DESIGN_SPEC + approval + BUILD_STUDIO.
- Server services, economy, RNG, combat, persistence → OUTSIDE this skill's scope.
- The request is ambiguous or spans more than one region → split it, ask the user, handle one at a time.

## Serves Goals
- Working build (100% deliveries that pass testing)
- Approval discipline (going out of scope = 0)
- Project isolation (writes to the wrong place/UI = 0)

## Inputs
- The user's marked screenshot or a clear description of the location
- The project's UI handoff/context files (for Fight RNG: `Documents\Codex\2026-07-24\ro\outputs\`)
- Live Studio (Roblox_Studio MCP)
- The existing installer `.lua` (the reproducible source of the UI)

## Process

1. **Verify the target.** `list_roblox_studios` → select the correct instance with `set_active_studio` → read `game.PlaceId` and `game.GameId` with `execute_luau`, compare with PROJECT_LOCK. If they do not match, STOP.
2. **Guarantee Edit mode.** If Studio is in Play mode, stop it with `start_stop_play`.
3. **Write the scope.** Report the exact Instance path to be changed and the list of affected properties to the user in a single paragraph. Do not go outside this list.
4. **Inspect read-only.** Read the current values of the target region with `inspect_instance` + `script_read`. Also read the corresponding section in the local installer. If the two do not match, report this first.
5. **Take measurements from the live build.** Do not guess Position/Size values; read `AbsolutePosition`/`AbsoluteSize` and the active `ResponsiveScale` value. Do not confuse the design base with the runtime size.
6. **Back up if there is a conflict.** If user content is going to be overwritten, first clone it under `ServerStorage/<Proje>_Backups/<Ad>_<UTC timestamp>`.
7. **Apply.** A small, targeted `multi_edit` or a narrowly scoped `execute_luau`. Do not create a second UI with the same name. Do not re-run the installer as a whole.
8. **Sync the installer.** Update the same section in the local installer `.lua` with the same values. Make the `InstallerVersion`, `AssetStatus`, `AssetCount` attributes exactly match Studio.
9. **Playtest.** `start_stop_play` → open the relevant window → visual evidence with `screen_capture` → test real click areas with `user_mouse_input` → check for errors/warnings with `get_console_output`.
10. **Stop Play.** Leave Studio in Edit mode.
11. **Update the documents.** Update the project's CONTEXT and CHANGELOG files; bump the version tag.
12. **Delivery report.** The four headings below are mandatory.

## Mandatory Delivery Report

The template below stays in Turkish as written (fields: what changed, playtest result, working interactions, Save/Publish — "YAPILMADI" = not done, "kullanıcı onayıyla YAPILDI" = done with user approval):

```text
Ne değişti:      <tek cümle + tam Instance yolu>
Playtest sonucu: <console durumu + görsel doğrulama>
Çalışan etkileşimler: <tıklanan hotspot / açılan pencere listesi>
Save/Publish:    YAPILMADI  (veya: kullanıcı onayıyla YAPILDI)
```

## Hard Constraints

- NO `Save` or `Publish` without the user's explicit approval.
- Do not touch server-authoritative systems unless the user explicitly asks.
- The top-left dead zone (`X=0–310`, `Y=0–105`) is Roblox's own HUD — do not place elements there.
- If a new Roblox asset upload is needed, show the upload list first and get explicit approval.
- All `rbxassetid://` values stay in the central `AssetRegistry`; they are not embedded in scripts.
- Do not start splitting values inside a static raster image into dynamic layers unless the user asks.
- Do not pass a large installer file to a single `execute_luau` call — it causes a parse/size error. Use `multi_edit` or chunked blocks.

## Outputs
- Updated Studio UI
- Updated local installer `.lua`
- Updated project CONTEXT + CHANGELOG
- Delivery report (the four headings above)

## Quality Bar
- UI-originated errors/warnings in the console = 0.
- The change is only within the reported scope; no other window/element was affected.
- Click areas verified with real mouse input — a visual check alone is not enough.
- Studio left in Edit mode.
- Studio and the local installer carry the same values.

## Tools
`list_roblox_studios`, `set_active_studio`, `inspect_instance`, `script_read`, `script_grep`, `multi_edit`, `execute_luau`, `start_stop_play`, `screen_capture`, `user_mouse_input`, `get_console_output`

## Integration
- `PROJECT_INTAKE` locks the target, then work comes here.
- If the change exposes a new mechanic in the genre bar, hand off to `DESIGN_SPEC`.
- A verified lesson is written to `MEMORY.md` via `SELF_IMPROVE`.
