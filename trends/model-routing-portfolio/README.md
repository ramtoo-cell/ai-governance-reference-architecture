# 23 · Model Routing & Portfolio Governance

![Verdict](https://img.shields.io/badge/verdict-WATCH-5F6368?style=flat-square) ![Momentum](https://img.shields.io/badge/momentum-7%2F10-76B900?style=flat-square) ![Evidence](https://img.shields.io/badge/evidence-5%2F10-F9AB00?style=flat-square) ![Consequence](https://img.shields.io/badge/consequence-Low-5F6368?style=flat-square) ![Production code](https://img.shields.io/badge/production_code-private-B3261E?style=flat-square)

Momentum **7/10** · Evidence **5/10** · Consequence **Low** · Verdict **WATCH**

**Control.** Follow it and spend little for now.

Scores are our judgement, not figures from a source.
[How verdicts are set](../README.md#how-verdicts-are-set) · [All 50 trends](../README.md)

## The trend

Routing becomes an auditable control point: each task is matched to a model — frontier, open, or
domain-specific — on capability, price, latency, and data-egress grounds, and the choice is recorded.
The portfolio, not a single vendor default, is the governed asset.

## The risk

Silent routing is silent policy. A task carrying sensitive data lands on a model whose egress terms
nobody reviewed, a downgrade quietly changes behaviour, and when output quality shifts nobody can say
which model actually answered.

## The flow — recipe outline

```mermaid
flowchart LR
    A["CLASSIFY"] --> B["SELECT"] --> C["CONSTRAIN"] --> D["VERIFY"] --> E["REVIEW"]
```

| Stage | Inputs | Outputs |
|---|---|---|
| Classify | task, data sensitivity, capability need | routing requirements stated up front |
| Select | approved portfolio, price and egress terms | model chosen with reasons recorded |
| Constrain | chosen model, data boundary, tools | call confined to the approved terms |
| Verify | output quality signals, behaviour drift | route kept, adjusted, or withdrawn |
| Review | portfolio performance, vendor changes | approved list refreshed under change control |

## Public contract

Public contract: [`schemas/policy-decision.schema.json`](../../schemas/policy-decision.schema.json) —
the routing decision per task, with its reasons. The model actually used is sealed in
[`schemas/audit-log-record.schema.json`](../../schemas/audit-log-record.schema.json).

## Synthetic EXAMPLE decisions

Toy rules, labelled EXAMPLE — the shape of the decision, never the
production logic behind it:

| Scenario (synthetic) | Decision | Why, in the example |
|---|---|---|
| Public task routes to an open model | **ALLOW** | capability fits, no sensitive data leaves |
| Sensitive task would route outside the boundary | **DENY** | egress terms fail the data classification |
| Unlisted model appears in a team configuration | **DENY** | portfolio admission comes before use |
| Domain model requested for a regulated workflow | **ESCALATE** | owner reviews capability and egress together |

## Framework & platform mapping

Mapping, not certification:

| Framework / platform | How this trend maps |
|---|---|
| NIST AI RMF | MAP / MANAGE — model selection as risk decision |
| ISO/IEC 42001 | supplier evaluation and AI system change control |
| AWS / GCP / Azure | multi-model gateways and routing controls |
| OpenAI / Anthropic / Google Gemini | frontier model terms, regions, and data handling |
| NVIDIA NIM / NeMo | self-hosted and domain model serving |
| MIT AI Governance Map | model governance placement in the lifecycle |

## Why this verdict

**Consequence if the control is missing: Low.** A poor routing choice costs money or quality, and is easy to reverse.

## A source to start with

[RouteLLM: Learning to Route LLMs with Preference Data](https://arxiv.org/abs/2406.18665) — arXiv (Ong et al.). Link checked on 2026-12-23. It supports
the topic; it did not set the score.

## Withheld by design

Named explicitly, revealed nowhere in this repository:

- Routing criteria weighting capability, price, and egress
- Portfolio admission and withdrawal decision logic
- Behaviour-drift detection when routes or versions change
- Vendor terms review and data-boundary verification procedures

> **For code, license, or patent terms, contact Ramkumar Bharathan —
> [ramtoo@gmail.com](mailto:ramtoo@gmail.com) · [github.com/ramtoo-cell](https://github.com/ramtoo-cell).**
> All rights reserved. Framework and platform names are mappings and
> integration targets, not certifications or endorsements.
