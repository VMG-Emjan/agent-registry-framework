# Skill: OBSERVE

## Purpose
Capture per-query observability: separate retrieval and generation spans, with
trace_id, latency, token and provider cost — Langfuse when configured, else
local JSON telemetry.

## Serves Goals
- Observability (100% trace_id coverage on live queries).

## Inputs
- Pipeline runs (from QUERY / EVALUATE).
- `.env`: Langfuse keys (optional) and `RAG_TRACE_REDACT` (default true).

## Process
1. For each query, open a trace and record two spans: `retrieval` and
   `generation` (plus `rerank`).
2. Attach trace_id, model, input/output tokens, latency; provider cost when the
   provider returns usage.
3. If Langfuse is configured, send spans (content redacted by default); capture
   the real Langfuse trace ID. Otherwise write structured JSON to
   `artifacts/telemetry/`.
4. Never crash if Langfuse init/send fails — degrade to JSON.

## Outputs
- Langfuse traces (if configured) and/or `artifacts/.../trace_*.json`.
- `trace-ids.json` in each eval run.

## Quality Bar
- Every live query has a trace_id.
- No corpus content leaves for Langfuse cloud without human approval; payloads
  redacted by default.
- "Observability A-evidence" requires a REAL Langfuse trace ID — JSON fallback
  is B-level only.

## Tools
- `rag_eval.telemetry.Telemetry`.

## Integration
- Consumes QUERY/EVALUATE runs; its trace IDs are part of the evidence bundle.
