# 6 · Continual Learning & Drift

![Verdict](https://img.shields.io/badge/verdict-WATCH-5F6368?style=flat-square) ![Momentum](https://img.shields.io/badge/momentum-7%2F10-76B900?style=flat-square) ![Evidence](https://img.shields.io/badge/evidence-4%2F10-F9AB00?style=flat-square) ![Consequence](https://img.shields.io/badge/consequence-Medium-5F6368?style=flat-square) ![Production code](https://img.shields.io/badge/production_code-private-B3261E?style=flat-square)

Momentum **7/10** · Evidence **4/10** · Consequence **Medium** · Verdict **WATCH**

**Use.** Follow it and spend little for now.

Scores are our judgement, not figures from a source.
[How verdicts are set](../README.md#how-verdicts-are-set) · [All 50 trends](../README.md)

## The trend

Agents that keep learning from production data — memory updates, verifier loops, offline retraining. The evidence supports controlled, offline learning; unsupervised online weight updates in production remain unproven.

## The risk

Drift is silent: synthetic-data feedback loops, rare-case forgetting, and gradual behaviour change that no change ticket ever approved. Model collapse is the documented failure mode.

## The flow — recipe outline

```mermaid
flowchart LR
    A["CAPTURE"] --> B["SCREEN"] --> C["RETRAIN"] --> D["REGRESS"] --> E["PROMOTE"]
```

| Stage | Inputs | Outputs |
|---|---|---|
| Capture | production interactions, outcomes | candidate learning data, quarantined |
| Screen | provenance, synthetic ratio, quality | admitted vs rejected data |
| Retrain | offline, versioned | candidate model / memory version |
| Regress | rare cases, safety suite, drift measures | promote / hold decision |
| Promote | approved version | staged rollout with rollback |

## Public contract

Public contract: [`schemas/audit-log-record.schema.json`](../../schemas/audit-log-record.schema.json) records every promotion decision. The drift measures themselves are withheld — see below.

## Synthetic EXAMPLE decisions

Toy rules, labelled EXAMPLE — the shape of the decision, never the
production logic behind it:

| Scenario (synthetic) | Decision | Why, in the example |
|---|---|---|
| Offline retrain passes regression suite | **ALLOW** | staged promotion, rollback armed |
| Training mix exceeds synthetic-data cap | **DENY** | feedback-loop guard trips |
| Rare-case performance regresses | **ESCALATE** | human reviews before any promotion |
| Online weight update proposed in production | **DENY** | learning is offline and gated |

## Framework & platform mapping

Mapping, not certification:

| Framework / platform | How this trend maps |
|---|---|
| NIST AI RMF | MEASURE / MANAGE — drift and performance monitoring |
| ISO/IEC 42001 | change management and continual improvement |
| OWASP LLM Top 10 | data and model poisoning themes |
| MITRE ATLAS | poisoning technique themes |
| NVIDIA NIM / NeMo | model serving, evaluation, guardrails |
| AWS / GCP / Azure | model monitoring and staged deployment |

## Why this verdict

**Consequence if the control is missing: Medium.** Behaviour drifts gradually, and a watched agent can be rolled back. Sudden poisoning is covered by memory integrity (row 14).

## A source to start with

[Continual Learning, Not Training: Online Adaptation For Agents](https://arxiv.org/abs/2511.01093) — arXiv (Jaglan et al.). Link checked on 2026-12-23. It supports
the topic; it did not set the score.

## Withheld by design

Named explicitly, revealed nowhere in this repository:

- Drift measures, thresholds, and mathematics — tuned production values
- Synthetic-data ratio cap and data-admission logic
- Rare-case regression criteria and promotion gates
- Memory-write and memory-correction policy logic

> **For code, license, or patent terms, contact Ramkumar Bharathan —
> [ramtoo@gmail.com](mailto:ramtoo@gmail.com) · [github.com/ramtoo-cell](https://github.com/ramtoo-cell).**
> All rights reserved. Framework and platform names are mappings and
> integration targets, not certifications or endorsements.
