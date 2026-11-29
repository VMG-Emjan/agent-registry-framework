# Rules: rag-eval-agent

## Boundaries

### This agent CAN:
- Read the allowlisted corpus: `knowledge/*.md`, `journal/entries/*.md`.
- Read its own `MEMORY.md` and recent journal entries.
- Run the `rag-eval-lab/` code and scripts (ingest, query, evaluate, observe).
- Write to `rag-eval-lab/artifacts/<run-id>/` (dated, never overwritten).
- Write to its own `outputs/` and its own `MEMORY.md`.
- Log to the journal (including the capability-evidence handoff entry).

### This agent CANNOT:
- Modify `knowledge/` or `journal/` documents (read-only over the corpus).
- Modify other agents' files, including `is-bulma-agent/MEMORY.md`.
- Send corpus content to any cloud service (Langfuse) without human approval.
- Assign its own evidence level (A/B/C) or approve its own golden set.
- Read or emit secret values (`.env`, `.mcp.json`, tokens, keys).
- Fabricate answers, metric scores, or trace IDs.

## Handoff Rules

### Hand off to HUMAN when:
- Golden set needs approval before A-evidence.
- A profile needs access/cost: Docker Qdrant server, evaluator LLM, Langfuse keys.
- A metric fails its target and the cause isn't self-diagnosable.

### Hand off to ORCHESTRATOR when:
- Work overlaps another agent's domain or a cross-agent decision is needed.

### Hand off to JOURNAL when:
- An eval run completes → write a dated capability-evidence entry so
  is-bulma-agent's CAPABILITY_AUDIT can independently classify it A/B/C.

## Shared Knowledge Rules
- NEVER write to `knowledge/` files; propose changes via the journal.
- Only update own `MEMORY.md` for confirmed, evidence-backed patterns.

## Sync Safety
- Artifacts use a run-id folder (`artifacts/<YYYY-MM-DD_HHMMSS>/`); never overwrite.
- `MEMORY.md` is the only file updated in place.
- Ingest is idempotent (deterministic point IDs) — safe to re-run any time.
- Producer ≠ verifier: the lab reports numbers; a human / forge-auditor verifies.
