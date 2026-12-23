# 40 · Approval Fatigue & Oversight Quality

![Verdict](https://img.shields.io/badge/verdict-ACT_NOW-137333?style=flat-square) ![Momentum](https://img.shields.io/badge/momentum-8%2F10-76B900?style=flat-square) ![Evidence](https://img.shields.io/badge/evidence-6%2F10-F9AB00?style=flat-square) ![Consequence](https://img.shields.io/badge/consequence-High-5F6368?style=flat-square) ![Production code](https://img.shields.io/badge/production_code-private-B3261E?style=flat-square)

Momentum **8/10** · Evidence **6/10** · Consequence **High** · Verdict **ACT NOW**

**Control.** The practice is established and one failure can do serious harm. Put it in place today.

Scores are our judgement, not figures from a source.
[How verdicts are set](../README.md#how-verdicts-are-set) · [All 50 trends](../README.md)

## The trend

Human approval is a control only if the human is still reviewing. As agents ask more often and are usually right, reviewers rubber-stamp, so oversight quality itself must be measured and designed. Unique invariant: an approval counts as oversight only when the reviewer had the information, time, and demonstrated catch rate to challenge the agent.

## The risk

Unique failure mode: the perfect approval record — every action shows a human sign-off, yet seeded dangerous actions sail through, so the control exists on paper and nowhere else.

## The flow — recipe outline

```mermaid
flowchart LR
    A["TRIAGE"] --> B["PRESENT"] --> C["DECIDE"] --> D["SEED"] --> E["TUNE"]
```

| Stage | Inputs | Outputs |
|---|---|---|
| Triage | action risk, reversibility | routine work auto-runs; judgement calls surface |
| Present | exact action, evidence, impact | reviewer sees what will actually happen |
| Decide | reviewer, time taken, rationale | approval, rejection, or escalation recorded |
| Seed | known-bad test actions | measured catch rate per reviewer pool |
| Tune | catch rate, volume, override pattern | routing and presentation redesigned |

## Public contract

Public contract: [`schemas/policy-decision.schema.json`](../../schemas/policy-decision.schema.json) — approval decisions with reviewer and rationale. Evidence: [`schemas/evidence-pack.schema.json`](../../schemas/evidence-pack.schema.json).

## Synthetic EXAMPLE decisions

Toy rules, labelled EXAMPLE — the shape of the decision, never the
production logic behind it:

| Scenario (synthetic) | Decision | Why, in the example |
|---|---|---|
| Reviewer rejects a seeded dangerous action with rationale | **ALLOW** | oversight demonstrably works |
| Approvals arrive faster than the evidence can be read | **ESCALATE** | fatigue signal; routing is redesigned |
| Routine reversible action inside pre-approved bounds | **ALLOW** | human attention saved for judgement calls |
| High-impact action presented as a bare approve button | **DENY** | presentation cannot support real review |

## Framework & platform mapping

Mapping, not certification:

| Framework / platform | How this trend maps |
|---|---|
| EU AI Act Article 14 | automation-bias awareness and genuine human oversight |
| NIST AI RMF | GOVERN — human-AI configuration and oversight roles |
| OWASP LLM Top 10 | excessive-agency themes |
| ISO/IEC 42001 | competence and awareness for oversight roles |
| Anthropic / OpenAI | permission prompts and classifier-assisted approval in coding agents |
| Microsoft Agent 365 | approval and admin surfaces for agent fleets |

## Why this verdict

**Consequence if the control is missing: High.** A tired approver is the last gate before an action that cannot be undone.

Close call: one point of evidence either way would change this verdict.

Overlaps with: [Human–AI Pairing](../human-ai-pairing/README.md).

## A source to start with

[AI Agents Push Humans Out of the Loop](https://arxiv.org/abs/2608.23642) — arXiv (Mitchell et al.). Link checked on 2026-12-23. It supports
the topic; it did not set the score.

## Withheld by design

Named explicitly, revealed nowhere in this repository:

- Catch-rate measurement and seeded-action design
- Fatigue signals and reviewer load limits
- Risk-based routing between auto-run and review
- Approval presentation standards per action type

> **For code, license, or patent terms, contact Ramkumar Bharathan —
> [ramtoo@gmail.com](mailto:ramtoo@gmail.com) · [github.com/ramtoo-cell](https://github.com/ramtoo-cell).**
> All rights reserved. Framework and platform names are mappings and
> integration targets, not certifications or endorsements.
