# 16 · Agent Data & RAG Governance

![Verdict](https://img.shields.io/badge/verdict-ACT_NOW-137333?style=flat-square) ![Momentum](https://img.shields.io/badge/momentum-9%2F10-76B900?style=flat-square) ![Evidence](https://img.shields.io/badge/evidence-6%2F10-F9AB00?style=flat-square) ![Production code](https://img.shields.io/badge/production_code-private-B3261E?style=flat-square)

Momentum **9/10** · Evidence **6/10** · Verdict **ACT NOW** — our scoring from a December 2026 source scan across vendor, standards, and analyst/auditor publications — not source numbers.
Gap between momentum and evidence is hype risk. [All 34 trends](../README.md)

## The trend

Retrieval becomes a governed context layer: ingestion carries provenance, every chunk inherits access
control from its source, and the agent retrieves only what its identity may see. Lineage, retention, and
deletion apply to embeddings exactly as they apply to records.

## The risk

Ungoverned RAG is a permission bypass with a search box. Stale, poisoned, or over-shared chunks surface
regulated data to the wrong agent, and nobody can reconstruct which document steered an answer — or
delete it everywhere it landed.

## The flow — recipe outline

```mermaid
flowchart LR
    A["INGEST"] --> B["CLASSIFY"] --> C["RETRIEVE"] --> D["CITE"] --> E["RETIRE"]
```

| Stage | Inputs | Outputs |
|---|---|---|
| Ingest | source document, owner, classification | chunked corpus entry with provenance |
| Classify | chunk, source access list, sensitivity | access labels inherited, never loosened |
| Retrieve | query, agent identity, task scope | only chunks the identity may read |
| Cite | answer, chunks used | lineage from claim back to source |
| Retire | retention expiry or deletion request | chunks and embeddings purged, proof recorded |

## Public contract

Public contract: [`schemas/evidence-pack.schema.json`](../../schemas/evidence-pack.schema.json) — the
run pack that carries retrieval lineage for review. Ingestion and deletion events:
[`schemas/audit-log-record.schema.json`](../../schemas/audit-log-record.schema.json).

## Synthetic EXAMPLE decisions

Toy rules, labelled EXAMPLE — the shape of the decision, never the
production logic behind it:

| Scenario (synthetic) | Decision | Why, in the example |
|---|---|---|
| Agent retrieves chunks inside its access scope | **ALLOW** | labels match the agent identity |
| Query matches a restricted collection | **DENY** | retrieval respects source access control |
| Chunk arrives without provenance at ingestion | **DENY** | unattributed content never enters the corpus |
| Answer would cite a chunk past its retention date | **ESCALATE** | data owner decides refresh or removal |

## Framework & platform mapping

Mapping, not certification:

| Framework / platform | How this trend maps |
|---|---|
| NIST AI RMF | GOVERN / MAP — data governance and provenance |
| ISO/IEC 42001 | data for AI systems, quality, and lifecycle control |
| OWASP LLM Top 10 | vector and embedding weakness themes |
| AWS / GCP / Azure | managed retrieval with identity-aware access control |
| Microsoft Entra / Agent 365 | identity-based access to enterprise content |
| MIT AI Governance Map | data governance placement in the lifecycle |

## Withheld by design

Named explicitly, revealed nowhere in this repository:

- Ingestion screening logic for poisoned or mislabelled sources
- Access-label inheritance and conflict rules across merged corpora
- Lineage reconstruction from answer back to chunk and source
- Retention, deletion, and embedding-purge verification procedures

> **For code, license, or patent terms, contact Ramkumar Bharathan —
> [ramtoo@gmail.com](mailto:ramtoo@gmail.com) · [github.com/ramtoo-cell](https://github.com/ramtoo-cell).**
> All rights reserved. Framework and platform names are mappings and
> integration targets, not certifications or endorsements.
