# Skill: EVALUATE

## Purpose
Run the golden set through the pipeline and produce dated, measured evidence
artifacts comparing baseline vs reranked retrieval.

## Serves Goals
- All four KPIs (this is the step that produces the numbers).

## Inputs
- `rag-eval-lab/data/golden/golden_set.jsonl` (human-approval pending).
- Populated index; `.env` (evaluator provider → Ragas or BLOCKED).

## Process
1. Load the golden set (BOM-tolerant; corrupt JSONL fails with a clear error).
2. For each question, run the pipeline; compute deterministic metrics on BOTH
   baseline and reranked orders: Recall@5, MRR@10, nDCG@10, citation accuracy,
   abstention accuracy, retrieval p50/p95 (retrieval-only + rerank-inclusive).
3. Attempt Ragas (faithfulness, answer relevancy, correctness, context
   precision/recall); mark BLOCKED if no evaluator — never 0.
4. Evaluate acceptance gates (targets fixed in code, not post-hoc).
5. Write `artifacts/<run-id>/`: eval-results.json, eval-report.md,
   latency-cost.csv, config-snapshot.json, trace-ids.json; the eval script also
   captures test-output.txt (pytest).

## Outputs
- `artifacts/<run-id>/` (six files); report shows failing metrics, not hidden.

## Quality Bar
- Same config/seed reproduces the same results.
- Report never self-declares "approved"; evidence level assigned externally.
- Golden set ≥ 25 questions across all four categories.

## Tools
- `rag_eval.evaluate.run_eval`; `rag-eval-lab/scripts/eval.ps1`.

## Integration
- On a passing run, triggers the capability-evidence journal handoff (see RULES).
