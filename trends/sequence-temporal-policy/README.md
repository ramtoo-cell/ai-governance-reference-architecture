# 31 · Sequence & Temporal Policy

![Verdict](https://img.shields.io/badge/verdict-CONTROL_FIRST-B3261E?style=flat-square) ![Momentum](https://img.shields.io/badge/momentum-8%2F10-76B900?style=flat-square) ![Evidence](https://img.shields.io/badge/evidence-5%2F10-F9AB00?style=flat-square) ![Consequence](https://img.shields.io/badge/consequence-High-5F6368?style=flat-square) ![Production code](https://img.shields.io/badge/production_code-private-B3261E?style=flat-square)

Momentum **8/10** · Evidence **5/10** · Consequence **High** · Verdict **CONTROL FIRST**

**Control.** This control is not settled yet. Use a manual safeguard, and do not scale agents that depend on it.

Scores are our judgement, not figures from a source.
[How verdicts are set](../README.md#how-verdicts-are-set) · [All 50 trends](../README.md)

## The trend

Policy is moving from single-call checks to sequences over time: the order of actions, their cumulative effect, and how authority should narrow as a session ages or the human disengages. Each step can look benign while the sequence is not.

## The risk

Many small reads aggregate into a sensitive dataset, privilege is assembled one harmless grant at a time, and a stale approval gets reused long after the context that justified it has passed. Single-call policy sees none of this.

## The flow — recipe outline

```mermaid
flowchart LR
    A["OBSERVE"] --> B["ACCUMULATE"] --> C["EVALUATE"] --> D["NARROW"] --> E["EXPIRE"]
```

| Stage | Inputs | Outputs |
|---|---|---|
| Observe | action stream, session context, approvals | ordered sequence the policy can reason over |
| Accumulate | data touched, resources committed, privilege gained | cumulative effect counters per session |
| Evaluate | sequence, counters, temporal policy | allow, deny, or escalate for the next step |
| Narrow | rising cumulative risk, human disengagement | reduced permission set for the remainder |
| Expire | idle time, task completion, context change | stale authority revoked, session closed |

## Public contract

Public contract: [`schemas/policy-decision.schema.json`](../../schemas/policy-decision.schema.json) — each step decision recorded in sequence, so the path to an outcome can be replayed. Log shape: [`schemas/audit-log-record.schema.json`](../../schemas/audit-log-record.schema.json).

## Synthetic EXAMPLE decisions

Toy rules, labelled EXAMPLE — the shape of the decision, never the production
logic behind it:

| Scenario (synthetic) | Decision | Why, in the example |
|---|---|---|
| Read then summarise inside one approved session | **ALLOW** | sequence matches the approved task shape |
| Many small reads aggregate a sensitive dataset | **ESCALATE** | cumulative effect crosses the review line |
| Approval reused after a long idle period | **DENY** | authority expired with the context |
| Required check skipped, later steps proceed anyway | **DENY** | step order is part of the policy |

## Framework & platform mapping

Mapping, not certification:

| Framework / platform | How this trend maps |
|---|---|
| NIST AI RMF | MANAGE — monitoring and risk treatment over time |
| OWASP Agentic Top 10 | memory, context, and multi-step manipulation themes |
| MITRE ATLAS | multi-step adversarial technique sequences |
| ISO/IEC 42001 | AI management system — operational monitoring duties |
| Anthropic / OpenAI | agent runtime and session control surfaces |
| AWS / GCP / Azure | session policy and permission boundary machinery |

## Why this verdict

**Consequence if the control is missing: High.** Safe steps in the wrong order, such as read then send, can leak data.

Close call: one point of evidence either way would change this verdict.

## A source to start with

[Formal Policy Enforcement for Agentic Systems](https://arxiv.org/abs/2602.16708) — arXiv (Palumbo et al.). Link checked on 2026-12-23. It supports
the topic; it did not set the score.

## Withheld by design

Named explicitly, revealed nowhere in this repository:

- Sequence pattern library — the action paths treated as risky
- Cumulative risk scoring across data, privilege, and spend
- Disengagement detection that triggers permission narrowing
- Expiry rules for approvals and session authority

> **For code, license, or patent terms, contact Ramkumar Bharathan —
> [ramtoo@gmail.com](mailto:ramtoo@gmail.com) · [github.com/ramtoo-cell](https://github.com/ramtoo-cell).**
> All rights reserved. Framework and platform names are mappings and
> integration targets, not certifications or endorsements.
