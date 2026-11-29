# Skill: INGEST

## Purpose
Index the allowlisted corpus into Qdrant, idempotently (no duplicates on re-run).

## Serves Goals
- Retrieval quality (a correct, complete, de-duplicated index is the foundation).

## Inputs
- `knowledge/*.md`, `journal/entries/*.md` (allowlist — nothing else).
- `rag-eval-lab/.env`: Qdrant profile (local/server), embed model, collection.

## Process
1. Verify workspace root exists; refuse if missing.
2. Load corpus via `rag_eval.loader.load_corpus` — allowlist + secret-reject +
   heading-aware chunking. Each chunk carries source_path, document_type, date,
   agent, tags, heading, chunk_index, content_hash.
3. Embed chunks with `BAAI/bge-m3`.
4. `ensure_collection` (cosine, dim=1024), then `upsert` with deterministic
   UUIDv5 point IDs.
5. Record files_read, files_skipped, chunk count, points_before/after.

## Outputs
- Populated Qdrant collection.
- Ingest report (counts) to the cycle log / journal.

## Quality Bar
- Second run leaves the point count unchanged (idempotency; no duplicates).
- Zero non-allowlisted files indexed; skip list is auditable.

## Tools
- `rag-eval-lab/scripts/smoke.ps1` (runs ingest twice + asserts idempotency).
- `rag_eval.ingest.run_ingest`.

## Integration
- Feeds QUERY and EVALUATE — both require a populated index.
