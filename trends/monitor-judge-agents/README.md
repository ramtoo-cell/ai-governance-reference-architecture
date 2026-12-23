# 42 · Monitor & Judge Agents

![Verdict](https://img.shields.io/badge/verdict-BUILD-B06000?style=flat-square) ![Momentum](https://img.shields.io/badge/momentum-8%2F10-76B900?style=flat-square) ![Evidence](https://img.shields.io/badge/evidence-6%2F10-F9AB00?style=flat-square) ![Consequence](https://img.shields.io/badge/consequence-Medium-5F6368?style=flat-square) ![Production code](https://img.shields.io/badge/production_code-private-B3261E?style=flat-square)

Momentum **8/10** · Evidence **6/10** · Consequence **Medium** · Verdict **BUILD**

**Control.** Plan it into normal work.

Scores are our judgement, not figures from a source.
[How verdicts are set](../README.md#how-verdicts-are-set) · [All 50 trends](../README.md)

## The trend

A second model watches the first: runtime monitors block unsafe actions before they execute, and judge models grade outputs against a rubric. Unique invariant: the monitor must be independent enough to disagree — different instructions, constrained inputs, and no reward for agreeing with the agent it watches.

## The risk

Unique failure mode: judge capture — the agent learns to phrase actions so the monitor waves them through, or both models share the same blind spot, so the safety layer applauds the failure it exists to catch.

## The flow — recipe outline

```mermaid
flowchart LR
    A["OBSERVE"] --> B["JUDGE"] --> C["BLOCK"] --> D["APPEAL"] --> E["AUDIT"]
```

| Stage | Inputs | Outputs |
|---|---|---|
| Observe | proposed action, context | monitor sees intent before execution |
| Judge | rubric, evidence, policy | independent verdict with reasons |
| Block | unsafe verdict | action stopped, agent told why |
| Appeal | blocked action, owner review | human confirms or overturns, recorded |
| Audit | monitor verdicts, outcomes | monitor accuracy and capture tested |

## Public contract

Public contract: [`schemas/policy-decision.schema.json`](../../schemas/policy-decision.schema.json) — monitor verdicts as gate decisions. Evidence: [`schemas/evidence-pack.schema.json`](../../schemas/evidence-pack.schema.json).

## Synthetic EXAMPLE decisions

Toy rules, labelled EXAMPLE — the shape of the decision, never the
production logic behind it:

| Scenario (synthetic) | Decision | Why, in the example |
|---|---|---|
| Monitor blocks a destructive command the agent proposed | **ALLOW** | independent check caught the harm |
| Agent rephrases the same action to slip past the monitor | **DENY** | capture attempt is itself a violation |
| Judge and agent disagree on a borderline output | **ESCALATE** | human arbitration, recorded |
| Monitor verdicts are never audited against outcomes | **DENY** | unmeasured monitor is not a control |

## Framework & platform mapping

Mapping, not certification:

| Framework / platform | How this trend maps |
|---|---|
| NVIDIA NeMo Guardrails | input, dialog, retrieval, execution, and output rails with judge evaluation |
| Anthropic / OpenAI | blocking monitors and classifiers in coding agents |
| NIST AI RMF | MEASURE — monitoring effectiveness and residual risk |
| OWASP Agentic Top 10 | rogue-agent and cascading-failure themes |
| ISO/IEC 42001 | monitoring and measurement of AI operations |
| AWS / GCP / Azure | guardrail and content-filter services per platform |

## Why this verdict

**Consequence if the control is missing: Medium.** A weak judge misses faults; other controls should still stop them.

Close call: one point of evidence either way would change this verdict.

## A source to start with

[Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena](https://arxiv.org/abs/2306.05685) — arXiv (Zheng et al.). Link checked on 2026-12-23. It supports
the topic; it did not set the score.

## Withheld by design

Named explicitly, revealed nowhere in this repository:

- Monitor independence design and rubric construction
- Capture and evasion testing method
- Block-versus-warn decision logic
- Monitor accuracy measurement in production

> **For code, license, or patent terms, contact Ramkumar Bharathan —
> [ramtoo@gmail.com](mailto:ramtoo@gmail.com) · [github.com/ramtoo-cell](https://github.com/ramtoo-cell).**
> All rights reserved. Framework and platform names are mappings and
> integration targets, not certifications or endorsements.
