# Skill: Workflow Deploy

## Purpose
After the user's explicit approval, deploy the validated workflow to the n8n instance and report the result.

## Serves Goals
- Validation quality ≥ 95% (post-deploy instance validation)

## Inputs
- Workflow JSON that has passed WORKFLOW_VALIDATE with zero errors
- The user's explicit deploy approval
- n8n API configuration (instance URL + API key — as an n8n Credential)

## Pre-Deploy Gate
The deploy step does not run unless ALL of these conditions are met:

1. ✅ `validate_workflow` has passed with zero errors
2. ✅ The user has reviewed the workflow architecture and assumptions
3. ✅ The user has given explicit approval ("deploy et", "dağıt", "evet devam et" — deploy it / yes, go ahead — or similar)
4. ✅ The n8n API is configured

## Process

### New Workflow Deploy
1. Show the user (before approval):
   - Workflow architecture summary
   - List of assumptions
   - The question "This workflow will be deployed. Do you approve?"
2. After approval is received:
   ```
   n8n_create_workflow(workflow)
   ```
3. Validate on the instance:
   ```
   n8n_validate_workflow({id: <yeni-id>})
   ```
4. Test (if the user has explicitly approved and it is safe):
   ```
   n8n_test_workflow({workflowId: <id>})
   ```

### Updating an Existing Workflow
- Partial update for small changes:
  ```
  n8n_update_partial_workflow({id, operations: [...]})
  ```
- Clean up stale connections after a node rename/remove:
  ```
  cleanStaleConnections
  ```
- Always specify IF node branch routing explicitly:
  ```json
  {"type": "addConnection", "source": "<id>", "target": "<id>",
   "sourcePort": "main", "targetPort": "main", "branch": "true"}
  ```

### Reporting the Result
5. Report the deploy result:
   ```
   Deploy complete:
   - Workflow ID: ...
   - Workflow name: ...
   - Instance validation: passed / error
   - Status: active / inactive
   ```

## Outputs
- Deploy result report (workflow ID, name, status)
- If there is an error: the error message and a suggested fix
- Journal entry: deploy decision, date, workflow name

## Quality Bar
- The deploy step never runs without approval, under any circumstances
- `n8n_validate_workflow` on the instance is mandatory after deploy
- Tests run only if the user explicitly approves and the environment is safe
- In case of error, a rollback or manual fix is recommended

## Safety Rules
- Overwriting an existing workflow: state it to the user separately and get approval
- Workflow activation/deactivation: requires separate approval
- Testing on a production instance: the user must explicitly give "production test onayı" (production test approval)
- The raw value of credentials never appears in any log or report

## Tools
- `n8n_create_workflow(workflow)`
- `n8n_validate_workflow({id})`
- `n8n_test_workflow({workflowId})` — after approval is received
- `n8n_update_partial_workflow({id, operations})` — for small changes
- `cleanStaleConnections` — after rename/remove

## Integration
- Runs after WORKFLOW_VALIDATE has completed successfully and user approval has been received
- The deploy result is logged to the journal
- On error, returns to the WORKFLOW_VALIDATE + WORKFLOW_DESIGN loop
