# 38 · Privacy, Retention & Deletion

![Verdict](https://img.shields.io/badge/verdict-ACT_NOW-137333?style=flat-square) ![Momentum](https://img.shields.io/badge/momentum-8%2F10-76B900?style=flat-square) ![Evidence](https://img.shields.io/badge/evidence-7%2F10-F9AB00?style=flat-square) ![Production code](https://img.shields.io/badge/production_code-private-B3261E?style=flat-square)

Momentum **8/10** · Evidence **7/10** · Verdict **ACT NOW** — our scoring from a December 2026 source scan across vendor, standards, and analyst publications — not source numbers.
Gap between momentum and evidence is hype risk. [All 50 trends](../README.md)

## The trend

Agents remember conversations, files, and tool results across many stores, so retention becomes a per-copy clock: what is kept, where, for how long, and how deletion is proven. Unique invariant: every copy of personal or confidential data carries its own expiry, and deletion is verified per store, not assumed from one delete call.

## The risk

Unique failure mode: the undeletable agent — the chat is deleted but the vector store, cache, trace, and vendor log still hold the content, so the erasure promise is false in four places at once.

## The flow — recipe outline

```mermaid
flowchart LR
    A["CLASSIFY"] --> B["STORE"] --> C["EXPIRE"] --> D["DELETE"] --> E["PROVE"]
```

| Stage | Inputs | Outputs |
|---|---|---|
| Classify | data, purpose, owner | retention class assigned at capture |
| Store | content, store inventory | each copy registered with its clock |
| Expire | clock, legal hold check | copy queued for deletion or justified retention |
| Delete | store, copy identifier | content removed from that store |
| Prove | deletion receipts per store | erasure evidence an auditor can re-check |

## Public contract

Public contract: [`schemas/audit-log-record.schema.json`](../../schemas/audit-log-record.schema.json) — retention and deletion events as auditable records. No content-bearing contract is published, by design.

## Synthetic EXAMPLE decisions

Toy rules, labelled EXAMPLE — the shape of the decision, never the
production logic behind it:

| Scenario (synthetic) | Decision | Why, in the example |
|---|---|---|
| Conversation copy reaches its retention limit and is deleted with receipt | **ALLOW** | clock and proof both present |
| Vendor endpoint would retain content the policy says must not persist | **DENY** | retention terms mismatch the class |
| Legal hold conflicts with a deletion request | **ESCALATE** | named owner decides, recorded |
| Delete succeeds in chat but vector copies remain | **DENY** | erasure is incomplete until every copy is gone |

## Framework & platform mapping

Mapping, not certification:

| Framework / platform | How this trend maps |
|---|---|
| NIST AI RMF | GOVERN / MANAGE — privacy risk across the lifecycle |
| ISO/IEC 42001 | data management within the AI management system |
| OWASP LLM Top 10 | sensitive-information disclosure themes |
| OpenAI / Anthropic / Google Gemini | retention controls, zero-retention options, data residency |
| AWS / GCP / Azure | lifecycle rules, deletion, and residency per store |
| MIT AI Governance Map | privacy placement in the governance lifecycle |

## Withheld by design

Named explicitly, revealed nowhere in this repository:

- Retention classes and clocks per data type
- Copy-discovery across caches, traces, and vendor stores
- Deletion-verification method per store
- Legal-hold conflict handling

> **For code, license, or patent terms, contact Ramkumar Bharathan —
> [ramtoo@gmail.com](mailto:ramtoo@gmail.com) · [github.com/ramtoo-cell](https://github.com/ramtoo-cell).**
> All rights reserved. Framework and platform names are mappings and
> integration targets, not certifications or endorsements.
