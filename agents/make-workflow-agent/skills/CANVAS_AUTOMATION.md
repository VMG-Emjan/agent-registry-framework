# Skill: Canvas Automation (Playwright)

## Purpose
Mechanical rules, verified in live testing, for reliably driving the Make.com scenario editor with Playwright MCP. Since there is no Make API/MCP, all build/test/activation runs through these mechanics.

## Serves Goals
- Safe operation: 0 unapproved external changes
- Design quality: ≥ 95% validations with no blocking errors
- Module accuracy: 100%

## Source
2026-07-01 live test (eu1.make.com, Org <ORG_ID>, Free plan). Findings are in sync with MEMORY.md and BROWSER_RESEARCH.md.

## Golden Rules (verified)

### 1. Search = `slowly: true`
When typing into the app/module search box, **always** use `browser_type` + `slowly: true`.
- A bulk `.fill()` writes the value into the box but does not trigger the search handler → the list is not filtered and stays on starred apps.
- `slowly: true` = `pressSequentially`, character by character → the filter works.
- This rule is assumed for all of Make's live-search boxes (app picker, scenario list search).

### 2. Close the overlay first
Before clicking, check the snapshot for a blocking overlay:
- `imt-new-controls-modal` — "Pan & zoom" onboarding. Close it with Close/`Next`.
- Cookie banner ("Select Cookies Settings" / "Understood").
- An open overlay swallows pointer events → `browser_click` 5000ms timeout ("intercepts pointer events").
- Refs may change once the overlay closes → take a new snapshot.

### 3. Param names
In this Playwright MCP version:
- `browser_click` / `browser_type`: required `target` (snapshot ref or selector) + human-readable `element`. There is NO param named `ref`.
- `browser_type` optional: `slowly`, `submit`.
- Wrong param → `Invalid input: expected string, received undefined`.

### 4. Ref lifecycle
- Ref format is `f<frame>e<N>` (e.g. `f14e427`); refs are renumbered when the route/frame changes.
- After every `browser_navigate` / route change / overlay close, take a **fresh `browser_snapshot`**; do not use stale refs.
- For heavy panels, wait with `browser_wait_for` (text/element); no blind clicks.

## Canvas Workflow (Gate-approved)

### Adding a module (NOT drag-drop; search-and-click)
1. Open the big-plus / app picker on the canvas (get the ref from the snapshot).
2. Type the service name into the search box — `slowly: true`.
3. Snapshot: the app + modules come with full names + descriptions. Open them all with `Show more`.
4. `browser_click` on the target module.
5. The module panel opens → get the field refs via snapshot.

### Filling fields
- Mapping field = `imt-coder` (CodeMirror contenteditable). The ref does not appear in the snapshot; target it with CSS:
  - Named field: `imt-input-text[name="<field>"] [contenteditable="true"]` (e.g. Set variable name).
  - Unnamed/mapping field: `imt-coder >> nth=<i>` (e.g. Set variable value = nth=1). First click the collapsed field to **expand** it; while collapsed it is invisible and the click times out.
- **DO NOT USE `.fill()`** — it does not trigger the CodeMirror handler: the value shows as `<empty>` when collapsed, and then typing with `slowly` results in a DOUBLE entry. Correct order: click the field → clear it with `Ctrl+A` + `Delete` → `browser_type` `slowly:true` **once**.
- After every fill, verify the field value via snapshot.
- Dropdown: `browser_select_option`.
- **STOP at the connection field** — the user selects/creates the connection inside Make themselves. Do not write secrets.

### Connecting modules
- `browser_drag` from the source node's output to the target (source ref → target ref).
- Verify the connection via snapshot. If it fails, do not blindly retry 3 times → screenshot + escalate.
- (Note: drag has not been live-tested; verify it on the first real build, it may be fragile.)

### Save / state
- Save the module panel: the panel **Save** button (`getByTestId('panel-save')`) or the snapshot ref. After saving, take a fresh snapshot (panel refs are renumbered).
- **PERSISTENCE CORRECTION (2026-07-01):** When you save a module and run **Run once**, the scenario becomes PERSISTENT — the URL changes from `/scenarios/add` → `/scenarios/<ID>/edit` and it appears in the list. "An unsaved canvas is discarded" applies ONLY to an empty canvas on which no module was ever saved. Saving a module / Run once = a Gate 1/2 external change; do not do it without approval.
- Leave the scenario **inactive** (Run once does not activate it, but the scenario record remains).
- If the test scenario is no longer wanted, delete it under Gate 4.

### Run once / Activation
- Only if Gate 2 (Run once) / Gate 3 (activation) is approved.
- Run once button: `getByTestId('btn-inspector-run-once')` (" Run once" in the top bar).
- Click → `browser_wait_for` (~3s) → snapshot. Execution log lines appear: `Preparing` → `Requesting execution` → `accepted` → `initialized` → `finalized` → **`completed`**.
- **Reading output:** the right inspector panel lists "Summary" (operation count + credit) and, for each operation, the Input/Output bundles. The output bundle is read directly from the snapshot (e.g. `test_output: <değer>`). No screenshot needed; the a11y tree is sufficient.
- If an error occurs, the error text appears in the execution log line → record it verbatim, do not blindly retry.

### Known testId selectors (prefer over fragile refs)
- App search box: `getByTestId('app-search-input')`
- Module panel save: `getByTestId('panel-save')`
- Run once: `getByTestId('btn-inspector-run-once')`

## In-Canvas Module Discovery
apps.make.com is not required — full module names are read from the app picker.
- Verified example: Gmail → "Send an email", "Watch emails" (trigger), "Get an email".
- For connection type / required fields / limits, read the module panel or confirm with apps.make.com.

## Account Context (eu1)
- URL root: `eu1.make.com`. Org <ORG_ID>, Team <TEAM_ID>.
- Free plan: 1000 credits/month, max 2 active scenarios. Take the limit into account when recommending activation.

## Quality Bar
- Searches are never done without `slowly: true`.
- Overlays are checked before clicking.
- After every interaction, the visible state is re-verified via snapshot.
- The agent does not write connection secrets.
- No save/Run once/activation without approval.

## Integration
- `BROWSER_RESEARCH` and `SCENARIO_DEPLOY` apply these mechanics; this file is the single reference source.
- When a newly verified quirk comes up, this file + `MEMORY.md` are updated.
