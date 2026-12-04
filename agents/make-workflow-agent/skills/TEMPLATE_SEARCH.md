# Skill: Template Search

## Purpose
Before building a scenario from scratch, find a current and safe starting point in the official Make template catalog.

## Serves Goals
- Suitable template reuse: ≥ 60%
- Design quality: ≥ 95% validations with no blocking errors

## Inputs
- User goal
- Trigger, source and target services
- `BROWSER_RESEARCH` output

## Process
1. Open `https://www.make.com/en/templates` with the browser skill.
2. First do a single focused search aimed at the target task.
3. If the results are insufficient, do a second search using the service combination.
4. If there are still no results, do only one additional narrowed search; do not generate endless query variations.
5. Evaluate the strongest candidates against these criteria:
   - Does it meet at least 80% of the requirement?
   - Is the trigger correct?
   - Are the required apps present?
   - Do the module names appear in the current official app documentation?
   - Are there unnecessary or risky external write operations?
   - Is there a Premium/Enterprise dependency?
   - Are the setup and estimated operation cost acceptable?
6. If a suitable template exists:
   - Record the template name and URL
   - List the modules to keep, change and remove
   - Show the user the adaptation plan before importing
7. If no suitable template exists, write down the rationale and move on to the `MODULE_RESEARCH` skill.

## Outputs
- Selected template name and official URL
- Fit percentage and its rationale
- Adaptation list
- Plan/feature dependencies
- From-scratch rationale if there is no template

## Quality Bar
- A template is never selected just on title similarity; the module chain is inspected.
- Outdated or unverifiable modules are not used as is.
- Template import is never done without Gate 1 approval.
- If a template is not suitable, it is not forced in for the sake of the reuse KPI.

## Integration
- Runs after `BROWSER_RESEARCH`.
- The selected template goes through a currency check with `MODULE_RESEARCH` and validation with `SCENARIO_VALIDATE`.
