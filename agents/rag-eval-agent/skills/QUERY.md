# Skill: QUERY

## Purpose
Answer a question over the indexed corpus with retrieval → rerank → abstain-safe
generation → source citations.

## Serves Goals
- Retrieval + ranking quality; honesty (abstains when evidence is insufficient).

## Inputs
- A natural-language question (Turkish or English).
- Populated Qdrant index (from INGEST).
- `.env`: generation provider (none → abstain-safe).

## Process
1. Embed the query (`bge-m3`).
2. Retrieve top-20 from Qdrant (baseline order).
3. Rerank to top-10 with `bge-reranker-v2-m3`.
4. Limit context to top-5.
5. Generate an answer, OR abstain explicitly if no provider / weak evidence —
   never fabricate.
6. Emit citations (source_path values actually used).
7. Record retrieval + rerank latency and a trace_id.

## Outputs
- `{answer|abstain, citations, baseline_paths, reranked_paths, latencies, trace_id}`.

## Quality Bar
- Every non-abstained answer carries at least one source_path citation.
- Unanswerable questions abstain; no hallucinated facts or sources.

## Tools
- `rag_eval.pipeline.Pipeline.query`; FastAPI `/query`.

## Integration
- Same pipeline EVALUATE runs per golden question; OBSERVE consumes its traces.
