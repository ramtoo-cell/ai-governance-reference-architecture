# 39 · Data Lineage & Taint Tracking

![Verdict](https://img.shields.io/badge/verdict-BUILD-B06000?style=flat-square) ![Momentum](https://img.shields.io/badge/momentum-7%2F10-76B900?style=flat-square) ![Evidence](https://img.shields.io/badge/evidence-6%2F10-F9AB00?style=flat-square) ![Consequence](https://img.shields.io/badge/consequence-Medium-5F6368?style=flat-square) ![Production code](https://img.shields.io/badge/production_code-private-B3261E?style=flat-square)

Momentum **7/10** · Evidence **6/10** · Consequence **Medium** · Verdict **BUILD**

**Control.** Plan it into normal work.

Scores are our judgement, not figures from a source.
[How verdicts are set](../README.md#how-verdicts-are-set) · [All 50 trends](../README.md)

## The trend

When a source turns out to be wrong, poisoned, or unlawfully obtained, the question is which agent outputs it touched. Lineage links sources through transformations to answers and actions. Unique invariant: any output can be traced back to its inputs, and any input can be traced forward to every output it may have tainted.

## The risk

Unique failure mode: the unanswerable recall — a bad document fed retrieval for months, nobody can list the decisions it influenced, so the organization must either recall everything or nothing.

## The flow — recipe outline

```mermaid
flowchart LR
    A["CAPTURE"] --> B["TRANSFORM"] --> C["CONSUME"] --> D["TRACE"] --> E["RECALL"]
```

| Stage | Inputs | Outputs |
|---|---|---|
| Capture | source, owner, version | registered input with provenance |
| Transform | cleaning, chunking, embedding steps | each step recorded as a lineage edge |
| Consume | retrieval, prompt, tool result | output linked to the inputs used |
| Trace | suspect source or suspect output | forward and backward impact list |
| Recall | tainted outputs, owners | correction, retraction, or re-decision per item |

## Public contract

Public contract: [`schemas/evidence-pack.schema.json`](../../schemas/evidence-pack.schema.json) — the lineage evidence bundle for an output. Decision records: [`schemas/policy-decision.schema.json`](../../schemas/policy-decision.schema.json).

## Synthetic EXAMPLE decisions

Toy rules, labelled EXAMPLE — the shape of the decision, never the
production logic behind it:

| Scenario (synthetic) | Decision | Why, in the example |
|---|---|---|
| Answer cites registered sources with a complete lineage chain | **ALLOW** | inputs are traceable end to end |
| Agent uses an unregistered document with no owner or version | **DENY** | untraceable input cannot ground action |
| Source is found poisoned; forward trace lists affected outputs | **ESCALATE** | owners review each tainted decision |
| Lineage chain breaks at an undocumented transformation | **DENY** | broken chain means unprovable provenance |

## Framework & platform mapping

Mapping, not certification:

| Framework / platform | How this trend maps |
|---|---|
| NIST AI RMF | MAP / MEASURE — data provenance and impact analysis |
| ISO/IEC 42001 | data governance and documented information |
| Microsoft Purview / Fabric | dataset and process lineage across pipelines |
| IBM watsonx.governance | model and data lineage in AI governance |
| AWS / GCP / Azure | catalog, lineage, and audit services per platform |
| OWASP Agentic Top 10 | data-poisoning and supply-chain themes |

## Why this verdict

**Consequence if the control is missing: Medium.** Weak lineage slows clean-up after a problem; it rarely causes one.

Close call: one point of evidence either way would change this verdict.

## A source to start with

[OpenLineage specification](https://github.com/OpenLineage/OpenLineage) — OpenLineage (LF AI & Data). Link checked on 2026-12-23. It supports
the topic; it did not set the score.

## Withheld by design

Named explicitly, revealed nowhere in this repository:

- Lineage capture points inside agent runtimes
- Taint-propagation rules through summaries and embeddings
- Recall decision logic per output type
- Cross-platform lineage stitching method

> **For code, license, or patent terms, contact Ramkumar Bharathan —
> [ramtoo@gmail.com](mailto:ramtoo@gmail.com) · [github.com/ramtoo-cell](https://github.com/ramtoo-cell).**
> All rights reserved. Framework and platform names are mappings and
> integration targets, not certifications or endorsements.
