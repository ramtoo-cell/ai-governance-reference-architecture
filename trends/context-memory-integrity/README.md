# 14 · Context & Memory Integrity

![Verdict](https://img.shields.io/badge/verdict-ACT_NOW-137333?style=flat-square) ![Momentum](https://img.shields.io/badge/momentum-9%2F10-76B900?style=flat-square) ![Evidence](https://img.shields.io/badge/evidence-6%2F10-F9AB00?style=flat-square) ![Consequence](https://img.shields.io/badge/consequence-High-5F6368?style=flat-square) ![Production code](https://img.shields.io/badge/production_code-private-B3261E?style=flat-square)

Momentum **9/10** · Evidence **6/10** · Consequence **High** · Verdict **ACT NOW**

**Control.** The practice is established and one failure can do serious harm. Put it in place today.

Scores are our judgement, not figures from a source.
[How verdicts are set](../README.md#how-verdicts-are-set) · [All 50 trends](../README.md)

## The trend

Persistent memory becomes governed state: what an agent stores across sessions carries provenance,
scope, and expiry, and compaction that summarises context is treated as a write that can corrupt.
Microsoft memory-poisoning research and OWASP memory and context poisoning themes mark the shift.

## The risk

A poisoned memory outlives the session that planted it. The agent later acts on a false fact, a planted
instruction, or another user's context — and the transcript shows a clean conversation, because the
corruption arrived before it started.

## The flow — recipe outline

```mermaid
flowchart LR
    A["CAPTURE"] --> B["SCREEN"] --> C["STORE"] --> D["RECALL"] --> E["EXPIRE"]
```

| Stage | Inputs | Outputs |
|---|---|---|
| Capture | candidate memory, source, session, owner | provenance-tagged memory proposal |
| Screen | proposal, trust level of the source | accepted, quarantined, or rejected write |
| Store | accepted memory, scope, expiry | namespaced store entry with lineage |
| Recall | query, agent identity, task scope | only in-scope memories, with provenance attached |
| Expire | age, owner change, contradiction found | purged or superseded entry, deletion recorded |

## Public contract

No dedicated memory schema is published yet — the provenance shape is still moving across vendors, and
publishing a guess would freeze the wrong contract. Memory writes that cross the gate are recorded via
[`schemas/audit-log-record.schema.json`](../../schemas/audit-log-record.schema.json).

## Synthetic EXAMPLE decisions

Toy rules, labelled EXAMPLE — the shape of the decision, never the
production logic behind it:

| Scenario (synthetic) | Decision | Why, in the example |
|---|---|---|
| Agent stores a preference stated by its owner | **ALLOW** | source is the owner, scope is that owner only |
| Web page content asks to be remembered as fact | **DENY** | untrusted source cannot write durable memory |
| Recall would return another session's context | **DENY** | namespace boundary blocks cross-session leakage |
| Stored fact contradicts a newer owner statement | **ESCALATE** | owner confirms which version stands |

## Framework & platform mapping

Mapping, not certification:

| Framework / platform | How this trend maps |
|---|---|
| OWASP Agentic Top 10 | memory and context poisoning themes |
| OWASP LLM Top 10 | sensitive information disclosure through context |
| NIST AI RMF | MAP / MANAGE — data integrity across the lifecycle |
| ISO/IEC 42001 | data governance for AI systems and their records |
| Microsoft Entra / Agent 365 | identity-scoped memory and admin visibility |
| MIT AI Governance Map | data and model governance placement |

## Why this verdict

**Consequence if the control is missing: High.** Poisoned memory steers later actions long after the attack.

Close call: one point of evidence either way would change this verdict.

Overlaps with: [Agent Data & RAG Governance](../agent-data-rag-governance/README.md).

## A source to start with

[Memory Poisoning Attack and Defense on Memory Based LLM-Agents](https://arxiv.org/abs/2601.05504) — arXiv (Sunil et al.). Link checked on 2026-12-23. It supports
the topic; it did not set the score.

## Withheld by design

Named explicitly, revealed nowhere in this repository:

- Memory-poisoning detection logic and quarantine release rules
- Compaction integrity checks — how summarised context is validated
- Provenance scoring for stored entries and contradiction resolution
- Retention, expiry, and cross-session isolation configurations

> **For code, license, or patent terms, contact Ramkumar Bharathan —
> [ramtoo@gmail.com](mailto:ramtoo@gmail.com) · [github.com/ramtoo-cell](https://github.com/ramtoo-cell).**
> All rights reserved. Framework and platform names are mappings and
> integration targets, not certifications or endorsements.
