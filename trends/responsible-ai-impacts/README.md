# 26 · Responsible-AI Impacts

![Verdict](https://img.shields.io/badge/verdict-CONTROL_FIRST-B3261E?style=flat-square) ![Momentum](https://img.shields.io/badge/momentum-7%2F10-76B900?style=flat-square) ![Evidence](https://img.shields.io/badge/evidence-5%2F10-F9AB00?style=flat-square) ![Consequence](https://img.shields.io/badge/consequence-High-5F6368?style=flat-square) ![Production code](https://img.shields.io/badge/production_code-private-B3261E?style=flat-square)

Momentum **7/10** · Evidence **5/10** · Consequence **High** · Verdict **CONTROL FIRST**

**Control.** This control is not settled yet. Use a manual safeguard, and do not scale agents that depend on it.

Scores are our judgement, not figures from a source.
[How verdicts are set](../README.md#how-verdicts-are-set) · [All 50 trends](../README.md)

## The trend

Fairness, explainability, and transparency are moving from principles to outcome testing: who is affected by the agent, whether a decision can be explained to the person it touches, and what must be disclosed about AI involvement before trust is asked for.

## The risk

Aggregate accuracy hides subgroup harm, and a fluent explanation may not reflect the real drivers of a decision. Undisclosed AI interaction breaches transparency duties, while discrimination and toxicity sit in risk domains that capability testing alone never touches.

## The flow — recipe outline

```mermaid
flowchart LR
    A["DEFINE"] --> B["MEASURE"] --> C["EXPLAIN"] --> D["DISCLOSE"] --> E["REMEDIATE"]
```

| Stage | Inputs | Outputs |
|---|---|---|
| Define | affected groups, harm hypotheses, audience | impact test plan with named owners |
| Measure | outcome data, error and toxicity distribution | disparity and harm findings, not averages |
| Explain | decision factors, limits, recourse path | explanation a non-specialist can act on |
| Disclose | AI involvement, data use, human contact | transparency notice shown before reliance |
| Remediate | disparity finding, complaint, drift | fix, retest, and evidence of closure |

## Public contract

Public contract: [`schemas/evidence-pack.schema.json`](../../schemas/evidence-pack.schema.json) — the shape for outcome-testing and disclosure evidence. No fairness metric contract is published: metric choice depends on the decision and the population, and a generic shape would invite box-ticking.

## Synthetic EXAMPLE decisions

Toy rules, labelled EXAMPLE — the shape of the decision, never the production
logic behind it:

| Scenario (synthetic) | Decision | Why, in the example |
|---|---|---|
| Outcome tests pass and disclosure is shown to users | **ALLOW** | fairness and transparency evidence on file |
| Unexplained subgroup disparity appears in outcomes | **ESCALATE** | release held pending investigation |
| Customer-facing agent hides that it is an AI | **DENY** | transparency duty not met |
| Toxic output pattern found in pre-release testing | **DENY** | harm domain failure blocks release |

## Framework & platform mapping

Mapping, not certification:

| Framework / platform | How this trend maps |
|---|---|
| NIST AI RMF | MEASURE / MANAGE — bias, validity, and impact testing |
| ISO/IEC 42001 | AI management system — impact assessment duties |
| MIT AI Governance Map | fairness, transparency, and accountability placement |
| OWASP LLM Top 10 | toxicity and harmful output themes |
| IBM | fairness and explainability tooling as integration target |
| Anthropic / Google Gemini | model transparency and safety reporting surfaces |

## Why this verdict

**Consequence if the control is missing: High.** Unfair or unsafe outcomes land on people who never agreed to the risk.

Close call: one point of evidence either way would change this verdict.

## A source to start with

[AI Risk Management Framework: Generative Artificial Intelligence Profile (NIST AI 600-1)](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence) — NIST. Link checked on 2026-12-23. It supports
the topic; it did not set the score.

## Withheld by design

Named explicitly, revealed nowhere in this repository:

- Subgroup definitions and disparity tolerance for each decision type
- Explanation fidelity tests — proving the explanation matches the drivers
- Toxicity and discrimination test sets for each deployment context
- Remediation triggers and release-hold authority

> **For code, license, or patent terms, contact Ramkumar Bharathan —
> [ramtoo@gmail.com](mailto:ramtoo@gmail.com) · [github.com/ramtoo-cell](https://github.com/ramtoo-cell).**
> All rights reserved. Framework and platform names are mappings and
> integration targets, not certifications or endorsements.
