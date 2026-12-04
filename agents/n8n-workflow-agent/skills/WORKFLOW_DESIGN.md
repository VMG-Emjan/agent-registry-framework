# Skill: Workflow Design

## Purpose
Building on the researched node schemas and/or a template, create a complete n8n workflow JSON that meets the user's requirements.

## Serves Goals
- First-draft approval ≥ 70%
- Validation quality ≥ 95%

## Inputs
- NODE_RESEARCH output (node types and configuration templates)
- TEMPLATE_SEARCH output (template to adapt, if any)
- The user's workflow goal, trigger type, data structure

## Process
1. Plan the architecture (before building the JSON):
   ```
   Trigger → Processing/Transformation → Condition/Branching → External API calls → Error handling → Final response/output
   ```
2. Write explicit configuration for every node; do not rely on defaults
3. Use n8n expression syntax correctly:
   - `$json` — current node output
   - `$json.fieldName` — field access
   - `$node["Node Name"].json` — reference to a previous node
4. Add placeholders for credentials: `{{CREDENTIAL_NAME}}`
5. Use descriptive node names (e.g. "Parse Webhook Payload" > "Set")
6. Add Sticky Note nodes: architecture explanations, important configuration notes
7. Add error handling: an error branch or try/catch on external API calls
8. Add nodes or checks for edge cases:
   - Pagination (large data sets)
   - Rate limiting (external APIs)
   - Empty data / null values
   - Duplicate data
   - Malformed input
9. Create the workflow JSON
10. Trigger the WORKFLOW_VALIDATE skill

## Outputs
- Full workflow JSON (`outputs/YYYY-MM-DD_n8n-workflow-agent_<isim>.json`)
- Architecture summary (trigger, main flow, output — shown to the user)
- List of assumptions (for user approval)

## Quality Bar
- Behavior-critical parameters are set explicitly on every node
- There are no hardcoded credential values
- External API calls have error handling
- A workflow is not considered "complete" until it passes WORKFLOW_VALIDATE with zero errors
- A Code node is used only when standard nodes cannot meet the requirement

## Tools
- NODE_RESEARCH and TEMPLATE_SEARCH outputs (previous skills)
- `validate_node({nodeType, config, mode: "minimal"})` — early check
- Chained triggering of the WORKFLOW_VALIDATE skill

## Integration
- Runs after NODE_RESEARCH or TEMPLATE_SEARCH
- Its output is always passed to WORKFLOW_VALIDATE
- WORKFLOW_DEPLOY runs after user approval
