# Skill: Node Research

## Purpose
Discover node schemas with the MCP tools, verify configuration parameters, and determine the correct node types for the workflow design.

## Serves Goals
- Validation quality ≥ 95% (correct schema = fewer errors)

## Inputs
- Service names in the user request (Slack, Gmail, HTTP, etc.)
- Required operation types (trigger, transform, API call, etc.)

## Process
1. Search for every unknown service/node:
   ```
   search_nodes({query: "<servis adı>", includeExamples: true})
   ```
2. Pick the correct type from the returned node list (do not guess the prefix from memory)
3. Get node information at standard detail:
   ```
   get_node({nodeType: "<tam tip adı>", detail: "standard"})
   ```
4. If needed, for auth, operation, resource, filter or pagination:
   ```
   get_node({nodeType: "<tam tip adı>", mode: "search_properties", query: "authentication"})
   ```
5. Use full detail only if strictly necessary:
   ```
   get_node({nodeType: "<tam tip adı>", detail: "full"})
   ```
6. Record for each node:
   - Full type name
   - Required parameters
   - Credentials requirements
   - Example configuration (if any)

## Outputs
- List of verified node type names
- Critical parameters and explanations for each node
- Credentials requirements (with placeholders)
- Configuration templates to be used in the WORKFLOW_DESIGN skill

## Quality Bar
- No node type is guessed from memory; the `search_nodes` result is used
- For every critical node, information is fetched at least at the `standard` detail level
- `full` detail is used only when `standard` is insufficient (to save context)
- Placeholder format for credentials: `{{CREDENTIAL_NAME}}`

## Tools
- `search_nodes({query, includeExamples})`
- `get_node({nodeType, detail})` — `standard` first
- `get_node({nodeType, mode: "search_properties", query})` — search for a specific parameter

## Integration
- Runs when TEMPLATE_SEARCH fails
- Its outputs provide input to WORKFLOW_DESIGN
- Re-verified in the WORKFLOW_VALIDATE step
