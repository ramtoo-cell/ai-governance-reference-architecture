# 9 · Human–AI Pairing

![Verdict](https://img.shields.io/badge/verdict-BUILD-B06000?style=flat-square) ![Momentum](https://img.shields.io/badge/momentum-8%2F10-76B900?style=flat-square) ![Evidence](https://img.shields.io/badge/evidence-6%2F10-F9AB00?style=flat-square) ![Consequence](https://img.shields.io/badge/consequence-Medium-5F6368?style=flat-square) ![Production code](https://img.shields.io/badge/production_code-private-B3261E?style=flat-square)

Momentum **8/10** · Evidence **6/10** · Consequence **Medium** · Verdict **BUILD**

**Use.** Plan it into normal work.

Scores are our judgement, not figures from a source.
[How verdicts are set](../README.md#how-verdicts-are-set) · [All 50 trends](../README.md)

## The trend

Humans and agents working as pairs: agent proposes, human disposes. The evidence says approval clicks alone are not governance — review must be redesigned around evidence, not summaries.

## The risk

Rubber-stamping. A reviewer shown only a fluent summary approves what they cannot see, and accountability lands on the human who never had the evidence.

## The flow — recipe outline

```mermaid
flowchart LR
    A["PROPOSE"] --> B["PRESENT"] --> C["DECIDE"] --> D["EXECUTE"] --> E["LEARN"]
```

| Stage | Inputs | Outputs |
|---|---|---|
| Propose | agent action + full evidence | reviewable proposal, not a summary |
| Present | logs, tool calls, sources | reviewer sees what the agent saw |
| Decide | independent approver | approve / reject with recorded reason |
| Execute | approved action only | gate enforces the decision |
| Learn | overrides and rejections | review-quality telemetry |

## Public contract

Public contract: [`schemas/evidence-pack.schema.json`](../../schemas/evidence-pack.schema.json) — the pack the reviewer actually sees. Requester and approver are different identities in the schema's world.

## Synthetic EXAMPLE decisions

Toy rules, labelled EXAMPLE — the shape of the decision, never the
production logic behind it:

| Scenario (synthetic) | Decision | Why, in the example |
|---|---|---|
| Approver reviews full evidence pack | **ALLOW** | independent approver, evidence complete |
| Requester attempts to approve own action | **DENY** | requester is never the approver |
| Proposal arrives as summary only | **ESCALATE** | returned for full evidence |
| Approver rejects with recorded reason | **DENY** | action blocked, reason in the log |

## Framework & platform mapping

Mapping, not certification:

| Framework / platform | How this trend maps |
|---|---|
| NIST AI RMF | GOVERN — human oversight and accountability |
| ISO/IEC 42001 | human oversight of AI systems |
| OWASP Agentic Top 10 | human-trust exploitation themes |
| Microsoft Agent 365 | approval and oversight surfaces |
| IBM | human-in-the-loop governance framing |
| MIT AI Governance Map | oversight placement in the lifecycle |

## Why this verdict

**Consequence if the control is missing: Medium.** Weak pairing lowers decision quality over time. The last gate before an irreversible action is row 40.

Evidence was 3 before the 2026-12-23 review. Human bias when reviewing AI suggestions has been studied directly; a 3 ignored that.

Close call: one point of evidence either way would change this verdict.

Overlaps with: [Approval Fatigue & Oversight Quality](../approval-fatigue-oversight-quality/README.md).

## A source to start with

[Bias in the Loop: How Humans Evaluate AI-Generated Suggestions](https://arxiv.org/abs/2509.08514) — arXiv (Beck et al.). Link checked on 2026-12-23. It supports
the topic; it did not set the score.

## Withheld by design

Named explicitly, revealed nowhere in this repository:

- Evidence-sufficiency criteria for a reviewable proposal
- Approver routing and independence enforcement logic
- Review-quality and rubber-stamp detection heuristics
- Escalation timing and fatigue guardrail mathematics

> **For code, license, or patent terms, contact Ramkumar Bharathan —
> [ramtoo@gmail.com](mailto:ramtoo@gmail.com) · [github.com/ramtoo-cell](https://github.com/ramtoo-cell).**
> All rights reserved. Framework and platform names are mappings and
> integration targets, not certifications or endorsements.
