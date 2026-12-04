# Skill: Workflow Validation

## Purpose
Systematically validate every node and the whole workflow with the MCP tools; do not allow deployment until it passes with zero errors.

## Serves Goals
- Validation quality ≥ 95%

## Inputs
- WORKFLOW_DESIGN output (workflow JSON)
- All node types used and their configurations

## Process

### Node-Level Validation
For each critical node, in order:

1. Minimal validation:
   ```
   validate_node({nodeType: "<tip>", config: {...}, mode: "minimal"})
   ```
2. Full runtime validation:
   ```
   validate_node({nodeType: "<tip>", config: {...}, mode: "full", profile: "runtime"})
   ```
3. If there are errors, fix them and validate again

### Workflow-Level Validation
After all nodes pass:

4. Workflow integrity check:
   ```
   validate_workflow({workflow: <JSON>})
   ```
5. Connection validation (if available):
   ```
   validate_workflow_connections(workflow)
   ```
6. Expression validation (if available):
   ```
   validate_workflow_expressions(workflow)
   ```

### Evaluating the Result
7. **If there are errors**: Fix → go back to the relevant step → repeat the validation sequence
8. **If there are warnings**: List the warnings and tell the user whether they are acceptable
9. **All checks passed**: Mark as ready for deployment

## Outputs
- Validation report:
  - Each node: PASS / ERROR / WARNING
  - Workflow level: PASS / ERROR
  - Warnings in a separate list
- Corrected workflow JSON (if there were errors)
- Summary for the user: "Validation: passed / X errors fixed / Y warnings (acceptable)"

## Quality Bar
- Minimal AND full+runtime validation is mandatory for every critical node
- A workflow is not considered "validated" without zero errors
- Warnings are not suppressed; they are explained to the user
- IF node branch routing (`branch: "true"` / `branch: "false"`) is checked explicitly
- In AI Agent workflows, LLM + memory + tool connections get a special check

## Tools
- `validate_node({nodeType, config, mode: "minimal"})`
- `validate_node({nodeType, config, mode: "full", profile: "runtime"})`
- `validate_workflow({workflow})`
- `validate_workflow_connections(workflow)` — if available and applicable
- `validate_workflow_expressions(workflow)` — if available and applicable

## Integration
- Triggered automatically after WORKFLOW_DESIGN
- On error, returns to WORKFLOW_DESIGN
- When completed successfully, gives a "ready" signal for WORKFLOW_DEPLOY
