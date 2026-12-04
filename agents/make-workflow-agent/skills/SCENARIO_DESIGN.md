# Skill: Scenario Design

## Purpose
Design a complete, safe and operation-efficient Make.com scenario architecture on top of verified app/module information and, if available, a template.

## Serves Goals
- Design quality: ≥ 95% validations with no blocking errors
- Suitable template reuse: ≥ 60%

## Inputs
- User goal and success criterion
- `BROWSER_RESEARCH` output
- `TEMPLATE_SEARCH` output
- `MODULE_RESEARCH` output
- Sample payload or data schema

## Process
1. Write the architecture before producing any JSON/blueprint:
   ```text
   Trigger → Normalize/Parse → Filter/Router → Operation → Aggregation → Error handling → Result
   ```
2. For each module, state:
   - App and full module name
   - Purpose
   - Connection placeholder
   - Critical settings
   - Expected input/output
3. Build the mapping table:
   ```text
   Source module.field → Target module.field → transformation/fallback
   ```
4. Write router and filter conditions clearly and in a testable form.
5. You must assess the following:
   - Pagination and maximum records
   - Rate limit and retry/backoff
   - Empty/null/malformed data
   - Duplicates and idempotency
   - Iterator/aggregator bundle behavior
   - Schedule, timezone and webhook mode
   - Error handler, incomplete execution and notification
   - Operation/credit consumption
   - Personal data and log visibility
6. If a native module covers the standard job, do not use Code/HTTP unnecessarily.
7. A blueprint is prepared only if:
   - There is a verified base exported from Make, or
   - The current blueprint schema can be validated with a tool.
8. Otherwise, do not produce fake JSON; present a module-by-module deployment plan.
9. Show the user the architecture, assumptions, risks and test plan; wait for Gate 1 approval.

## Outputs
- Scenario name
- Architecture flow
- Module table
- Mapping table
- Router/filter rules
- Error handling and idempotency plan
- Operation/credit assessment
- Assumptions and open points
- Safe test plan
- Blueprint draft, if verified

## Quality Bar
- Every module is based on `MODULE_RESEARCH` evidence.
- Behavior-critical fields are stated explicitly.
- For external write operations, idempotency and the error path are assessed.
- Blueprints are never made up.
- No changes are made in the live UI without user approval.

## Integration
- Runs after the research skills.
- After the user's Gate 1 approval, the output is used by `SCENARIO_DEPLOY` and then `SCENARIO_VALIDATE`.
