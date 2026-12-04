# Skill: Module Research

## Purpose
Verify Make apps, modules, fields, connection types and operation behaviors against current official sources and the live UI.

## Serves Goals
- Module accuracy: 100%
- Design quality: ≥ 95% validations with no blocking errors

## Inputs
- The user's service and operation requirements
- `BROWSER_RESEARCH` output
- The selected template, if any

## Process
1. Verify the module names for each service. Two sources (verified on 2026-07-01):
   - **Fast:** In the live scenario editor, type the service name into the app picker with `slowly: true` → full module names + descriptions are listed (see BROWSER_RESEARCH → In-Canvas Module Discovery).
   - **Deep:** The official app page on `apps.make.com` — for connection type, required fields, limits, plan restrictions.
2. Record the following:
   - Full app name
   - Full module/operation name
   - Trigger / action / search type
   - Connection or Credentials type
   - Required fields
   - Expected input/output bundle structure
   - Pagination, limit, timeout and error behavior
   - Plan or Enterprise restriction
3. If fields are missing from the documentation, inspect the module panel read-only inside the live Make scenario builder.
4. If the native module does not meet the requirement:
   - Review the target service's official API documentation
   - Verify the current Make HTTP module from the official app documentation
   - Route authentication details to the dedicated Credentials/connection field
5. If a module has changed or is legacy, recommend the current version; if the existing method is still valid, do not change the architecture without user approval.
6. Structure the research results for `SCENARIO_DESIGN`.

## Outputs

| App | Module | Type | Required fields | Connection | Limits | Evidence |
|-----|--------|------|-----------------|------------|--------|----------|
| | | | | | | |

- Native module / HTTP choice and its rationale
- Fields that could not be verified
- Plan/feature dependencies

## Quality Bar
- Module names or fields are never guessed from memory.
- Critical fields are verified with official documentation or the live UI.
- The HTTP fallback is used only if the native module is insufficient.
- Secrets are never written into any sample config or output.

## Integration
- Runs when there is no template or when the template's modules need a currency check.
- Its output is a mandatory input for `SCENARIO_DESIGN` and `SCENARIO_VALIDATE`.
