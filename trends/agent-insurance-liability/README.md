# 47 · Agent Insurance & Liability Transfer

![Verdict](https://img.shields.io/badge/verdict-WATCH-5F6368?style=flat-square) ![Momentum](https://img.shields.io/badge/momentum-6%2F10-76B900?style=flat-square) ![Evidence](https://img.shields.io/badge/evidence-2%2F10-F9AB00?style=flat-square) ![Consequence](https://img.shields.io/badge/consequence-Low-5F6368?style=flat-square) ![Production code](https://img.shields.io/badge/production_code-private-B3261E?style=flat-square)

Momentum **6/10** · Evidence **2/10** · Consequence **Low** · Verdict **WATCH**

**Control.** Follow it and spend little for now.

Scores are our judgement, not figures from a source.
[How verdicts are set](../README.md#how-verdicts-are-set) · [All 50 trends](../README.md)

**Hype warning:** momentum is well ahead of evidence here.

## The trend

When an agent's error causes loss, someone pays: vendors, deployers, or insurers. AI-specific cover now transfers defined performance and liability risk. Unique invariant: insurability requires measurability — a risk can be transferred only when failure is defined, observable, and attributable to the agent.

## The risk

Unique failure mode: the uninsured hallucination — a customer relies on a confident wrong answer, general liability excludes AI output, and the loss lands entirely on the deployer who assumed cover existed.

## The flow — recipe outline

```mermaid
flowchart LR
    A["DEFINE"] --> B["MEASURE"] --> C["ALLOCATE"] --> D["CLAIM"] --> E["LEARN"]
```

| Stage | Inputs | Outputs |
|---|---|---|
| Define | failure modes, loss scenarios | insurable events named in plain language |
| Measure | performance evidence, monitoring | failure observable when it happens |
| Allocate | vendor, deployer, insurer shares | contract assigns each loss before it occurs |
| Claim | incident, evidence pack | attribution proven from records |
| Learn | claims, near misses | controls and cover repriced together |

## Public contract

Public contract: [`schemas/evidence-pack.schema.json`](../../schemas/evidence-pack.schema.json) — the incident evidence an insurer or counterparty can re-check. Policy terms themselves are never published here.

## Synthetic EXAMPLE decisions

Toy rules, labelled EXAMPLE — the shape of the decision, never the
production logic behind it:

| Scenario (synthetic) | Decision | Why, in the example |
|---|---|---|
| Performance warranty backed by measured failure definition | **ALLOW** | risk is defined, observable, attributable |
| Cover assumed from a general policy with AI exclusions | **DENY** | assumed cover is not cover in the example |
| Loss spans vendor model and deployer configuration | **ESCALATE** | allocation decided from evidence, recorded |
| Failure cannot be observed or attributed after the fact | **DENY** | unmeasurable risk cannot transfer |

## Framework & platform mapping

Mapping, not certification:

| Framework / platform | How this trend maps |
|---|---|
| NIST AI RMF | MANAGE — residual risk acceptance and transfer |
| ISO/IEC 42001 | risk treatment within the AI management system |
| OWASP Agentic Top 10 | agent failure modes that create liability |
| MIT AI Governance Map | accountability and redress placement |
| AWS / GCP / Azure | shared-responsibility boundaries per platform |
| Microsoft / IBM | enterprise AI governance and assurance surfaces |

## Why this verdict

**Consequence if the control is missing: Low.** Insurance moves a loss; it does not prevent one.

Evidence was 5 before the 2026-12-23 review. The best source found is a pricing model on paper, not claims history.

## A source to start with

[AI-Native Insurance for Agentic AI: Pricing, Underwriting, and End-to-End Automation](https://arxiv.org/abs/2607.13230) — arXiv (Zhu). Link checked on 2026-12-23. It supports
the topic; it did not set the score.

## Withheld by design

Named explicitly, revealed nowhere in this repository:

- Failure-definition and measurability standards
- Evidence requirements for attribution
- Vendor-deployer allocation templates
- Claims feedback into control design

> **For code, license, or patent terms, contact Ramkumar Bharathan —
> [ramtoo@gmail.com](mailto:ramtoo@gmail.com) · [github.com/ramtoo-cell](https://github.com/ramtoo-cell).**
> All rights reserved. Framework and platform names are mappings and
> integration targets, not certifications or endorsements.
