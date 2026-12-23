# 22 · Cost, Budget & Rate Governance

![Verdict](https://img.shields.io/badge/verdict-BUILD-B06000?style=flat-square) ![Momentum](https://img.shields.io/badge/momentum-8%2F10-76B900?style=flat-square) ![Evidence](https://img.shields.io/badge/evidence-6%2F10-F9AB00?style=flat-square) ![Consequence](https://img.shields.io/badge/consequence-Medium-5F6368?style=flat-square) ![Production code](https://img.shields.io/badge/production_code-private-B3261E?style=flat-square)

Momentum **8/10** · Evidence **6/10** · Consequence **Medium** · Verdict **BUILD**

**Control.** Plan it into normal work.

Scores are our judgement, not figures from a source.
[How verdicts are set](../README.md#how-verdicts-are-set) · [All 50 trends](../README.md)

## The trend

Spend becomes a governed resource per agent, task, and fleet: token, step, and money budgets enforced at
the gate, with cumulative accounting that catches many small spends. Denial-of-wallet joins
denial-of-service as a named attack on agent systems.

## The risk

Retry loops, runaway planning, and a fleet of individually cheap agents produce the surprise invoice.
Sub-threshold spend is invisible to per-call limits, and an attacker who can trigger work can bill the
victim for the privilege.

## The flow — recipe outline

```mermaid
flowchart LR
    A["BUDGET"] --> B["METER"] --> C["FORECAST"] --> D["GATE"] --> E["RECONCILE"]
```

| Stage | Inputs | Outputs |
|---|---|---|
| Budget | agent, task, owner, spend envelope | token, step, and money limits set |
| Meter | each call, tool use, and retry | cumulative consumption against the envelope |
| Forecast | burn rate, remaining steps, task value | early warning before the envelope empties |
| Gate | next action, remaining budget | ALLOW / DENY / ESCALATE at the boundary |
| Reconcile | actual spend, task outcome, owner report | fleet cost attributed, anomalies flagged |

## Public contract

Public contract: [`schemas/policy-decision.schema.json`](../../schemas/policy-decision.schema.json) —
the budget gate decision per action, including refusals. Consumption events:
[`schemas/audit-log-record.schema.json`](../../schemas/audit-log-record.schema.json).

## Synthetic EXAMPLE decisions

Toy rules, labelled EXAMPLE — the shape of the decision, never the
production logic behind it:

| Scenario (synthetic) | Decision | Why, in the example |
|---|---|---|
| Task runs inside its token and step envelope | **ALLOW** | cumulative meter stays within budget |
| Retry loop repeats a failing tool call | **DENY** | loop pattern exhausts the step budget |
| Many small calls approach the fleet ceiling | **DENY** | cumulative accounting catches sub-threshold spend |
| Valuable task needs a larger envelope | **ESCALATE** | owner approves the increase, recorded |

## Framework & platform mapping

Mapping, not certification:

| Framework / platform | How this trend maps |
|---|---|
| OWASP LLM Top 10 | unbounded consumption themes |
| OWASP Agentic Top 10 | resource exhaustion and rogue agent themes |
| NIST AI RMF | MANAGE — operational risk and resource control |
| ISO/IEC 42001 | resource management for AI operations |
| AWS / GCP / Azure | budgets, quotas, and rate controls per workload |
| OpenAI / Anthropic / Google Gemini | usage metering and rate-limit surfaces |

## Why this verdict

**Consequence if the control is missing: Medium.** Runaway spend is real money, but a cap bounds it.

Close call: one point of evidence either way would change this verdict.

## A source to start with

[FinOps for AI](https://www.finops.org/framework/technology-categories/ai/) — FinOps Foundation. Link checked on 2026-12-23. It supports
the topic; it did not set the score.

## Withheld by design

Named explicitly, revealed nowhere in this repository:

- Budget derivation from task value and risk appetite
- Retry-loop and runaway-planning detection logic
- Cumulative sub-threshold spend correlation across the fleet
- Denial-of-wallet response and cost-attribution procedures

> **For code, license, or patent terms, contact Ramkumar Bharathan —
> [ramtoo@gmail.com](mailto:ramtoo@gmail.com) · [github.com/ramtoo-cell](https://github.com/ramtoo-cell).**
> All rights reserved. Framework and platform names are mappings and
> integration targets, not certifications or endorsements.
