# 45 · Model Extraction & Theft Defense

![Verdict](https://img.shields.io/badge/verdict-ACT_NOW-137333?style=flat-square) ![Momentum](https://img.shields.io/badge/momentum-8%2F10-76B900?style=flat-square) ![Evidence](https://img.shields.io/badge/evidence-6%2F10-F9AB00?style=flat-square) ![Consequence](https://img.shields.io/badge/consequence-High-5F6368?style=flat-square) ![Production code](https://img.shields.io/badge/production_code-private-B3261E?style=flat-square)

Momentum **8/10** · Evidence **6/10** · Consequence **High** · Verdict **ACT NOW**

**Control.** The practice is established and one failure can do serious harm. Put it in place today.

Scores are our judgement, not figures from a source.
[How verdicts are set](../README.md#how-verdicts-are-set) · [All 50 trends](../README.md)

## The trend

A model API is also a copying machine: enough queries and answers can distill a functional clone or extract memorized training data. Unique invariant: every answer leaks a little of the model, so output richness and query volume are security decisions, not just product ones.

## The risk

Unique failure mode: the patient harvest — thousands of ordinary-looking accounts each ask a modest number of questions, and only in aggregate does the extraction campaign become visible.

## The flow — recipe outline

```mermaid
flowchart LR
    A["IDENTIFY"] --> B["LIMIT"] --> C["DETECT"] --> D["THROTTLE"] --> E["RESPOND"]
```

| Stage | Inputs | Outputs |
|---|---|---|
| Identify | caller, account history | queries attributed to a durable identity |
| Limit | volume, output richness | answers no richer than the use case needs |
| Detect | query patterns across accounts | harvest campaigns spotted in aggregate |
| Throttle | suspect caller, campaign | friction applied before capability leaks |
| Respond | evidence, terms, legal review | accounts closed, evidence preserved |

## Public contract

Public contract: [`schemas/audit-log-record.schema.json`](../../schemas/audit-log-record.schema.json) — query attribution and enforcement events. Detection logic itself is never published, by design.

## Synthetic EXAMPLE decisions

Toy rules, labelled EXAMPLE — the shape of the decision, never the
production logic behind it:

| Scenario (synthetic) | Decision | Why, in the example |
|---|---|---|
| Normal product use inside volume and output limits | **ALLOW** | leakage stays within accepted bounds |
| Systematic probing across many fresh accounts | **DENY** | aggregate pattern is an extraction campaign |
| Legitimate customer hits limits during a launch spike | **ESCALATE** | owner reviews before friction hardens |
| Raw scores exposed where a label would suffice | **DENY** | output richness exceeds need in the example |

## Framework & platform mapping

Mapping, not certification:

| Framework / platform | How this trend maps |
|---|---|
| OWASP LLM Top 10 | unbounded consumption and functional model replication themes |
| MITRE ATLAS | exfiltration via AI inference API and proxy-model techniques |
| Anthropic / OpenAI / Google Gemini | distillation-attack detection and enforcement reporting |
| NIST AI RMF | MANAGE — intellectual-property and misuse risk |
| ISO/IEC 42001 | protection of AI assets within the management system |
| AWS / GCP / Azure | API quotas, identity, and abuse controls per platform |

## Why this verdict

**Consequence if the control is missing: High.** A stolen model cannot be taken back.

Close call: one point of evidence either way would change this verdict.

## A source to start with

[Stealing Part of a Production Language Model](https://arxiv.org/abs/2403.06634) — arXiv (Carlini et al.). Link checked on 2026-12-23. It supports
the topic; it did not set the score.

## Withheld by design

Named explicitly, revealed nowhere in this repository:

- Harvest-pattern detection across accounts
- Output-minimization standards per endpoint
- Throttle and enforcement decision logic
- Evidence preservation for legal action

> **For code, license, or patent terms, contact Ramkumar Bharathan —
> [ramtoo@gmail.com](mailto:ramtoo@gmail.com) · [github.com/ramtoo-cell](https://github.com/ramtoo-cell).**
> All rights reserved. Framework and platform names are mappings and
> integration targets, not certifications or endorsements.
