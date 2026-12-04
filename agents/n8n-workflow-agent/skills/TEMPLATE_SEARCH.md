# Skill: Template Search

## Purpose
Before building from scratch, search the n8n template catalog to find a suitable template and adapt it.

## Serves Goals
- Template reuse rate ≥ 60%
- First-draft approval ≥ 70% (a ready-made template needs fewer revisions)

## Inputs
- The user's workflow goal (trigger, service names, operation type)
- Required node types (if known)

## Process
1. Initialize the MCP tools with `tools_documentation({topic: "overview"})` (if not yet initialized)
2. Search for the goal as a task:
   ```
   search_templates({searchMode: "by_task", task: "<hedef>"})
   ```
3. Search by keyword:
   ```
   search_templates({query: "<servis adı veya işlem>"})
   ```
4. If needed, search by node type:
   ```
   search_templates({searchMode: "by_nodes", nodeTypes: [...]})
   ```
5. Narrow down with metadata filters (optional):
   ```
   search_templates({searchMode: "by_metadata", complexity: "simple", maxSetupMinutes: 30})
   ```
6. Evaluate the results:
   - Does the template meet 80%+ of the user requirement?
   - Are the node versions current? (validate)
   - Are there unnecessary nodes that can be removed?
7. If a suitable template exists: configure it and add the attribution
8. If no suitable template exists: run the NODE_RESEARCH skill

## Outputs
- Selected template name, author and URL (including the attribution line)
- Template suitability assessment
- List of required adaptations
- If there is no alternative: a "No template found, a from-scratch build is needed" note

## Quality Bar
- A "no template" decision is not made without running at least 3 different search queries
- The selected template must always go through WORKFLOW_VALIDATE (it may have old node versions)
- The attribution line is always added:
  > "Based on template by **[author.name]** (@[username]). View at: [url]"

## Tools
- `tools_documentation()` — MCP tool list
- `search_templates({searchMode, query, task, nodeTypes, complexity, maxSetupMinutes})`

## Integration
- This skill always runs before WORKFLOW_DESIGN
- The selected template is passed to WORKFLOW_VALIDATE
- The result is logged to the journal (whether a template was used or none was found)
