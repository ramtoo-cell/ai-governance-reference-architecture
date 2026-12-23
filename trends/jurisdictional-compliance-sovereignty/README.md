# 25 · Jurisdictional Compliance & Sovereignty

![Verdict](https://img.shields.io/badge/verdict-ACT_NOW-137333?style=flat-square) ![Momentum](https://img.shields.io/badge/momentum-8%2F10-76B900?style=flat-square) ![Evidence](https://img.shields.io/badge/evidence-8%2F10-F9AB00?style=flat-square) ![Consequence](https://img.shields.io/badge/consequence-High-5F6368?style=flat-square) ![Production code](https://img.shields.io/badge/production_code-private-B3261E?style=flat-square)

Momentum **8/10** · Evidence **8/10** · Consequence **High** · Verdict **ACT NOW**

**Control.** The practice is established and one failure can do serious harm. Put it in place today.

Scores are our judgement, not figures from a source.
[How verdicts are set](../README.md#how-verdicts-are-set) · [All 50 trends](../README.md)

## The trend

The same agent falls under different duties depending on where its user, data, model, and decision sit. EU AI Act risk tiers, data residency and sovereignty expectations, and conformity duties now vary by jurisdiction, so one global deployment posture no longer fits.

## The risk

A deployment compliant in one jurisdiction can be unlawful in another, and moving data home under geopatriation pressure can break the architecture that made it compliant elsewhere. Coverage gaps in any single governance map become blind spots when duties differ by place.

## The flow — recipe outline

```mermaid
flowchart LR
    A["MAP"] --> B["CLASSIFY"] --> C["LOCALIZE"] --> D["ATTEST"] --> E["MONITOR"]
```

| Stage | Inputs | Outputs |
|---|---|---|
| Map | users, data, models, decisions by place | jurisdiction footprint of the deployment |
| Classify | use case, jurisdiction footprint | risk tier and duties per jurisdiction |
| Localize | tier, residency and sovereignty duties | routing and deployment constraints |
| Attest | constraints, control evidence | conformity evidence pack per jurisdiction |
| Monitor | regulatory change, deployment drift | reclassification trigger, updated duties |

## Public contract

Public contract: [`schemas/evidence-pack.schema.json`](../../schemas/evidence-pack.schema.json) — the conformity evidence shape assembled per jurisdiction. Decision records: [`schemas/policy-decision.schema.json`](../../schemas/policy-decision.schema.json), so the rule applied in each place is recorded with the decision.

## Synthetic EXAMPLE decisions

Toy rules, labelled EXAMPLE — the shape of the decision, never the production
logic behind it:

| Scenario (synthetic) | Decision | Why, in the example |
|---|---|---|
| Low-risk internal use inside an approved region | **ALLOW** | tier and residency duties satisfied |
| High-risk use with no conformity evidence on file | **DENY** | evidence pack incomplete for that jurisdiction |
| Cross-border transfer to a region never approved | **DENY** | residency constraint blocks the route |
| Launch into a new jurisdiction is requested | **ESCALATE** | legal review of duties before deployment |

## Framework & platform mapping

Mapping, not certification:

| Framework / platform | How this trend maps |
|---|---|
| NIST AI RMF | GOVERN / MAP — legal and regulatory context per deployment |
| ISO/IEC 42001 | AI management system — compliance obligations by jurisdiction |
| MIT AI Governance Map | coverage check — where duties fall outside the map |
| AWS / GCP / Azure | regional deployment, residency, and sovereignty controls |
| IBM | governance tooling for multi-jurisdiction policy management |
| OpenAI / Anthropic / Google Gemini | model deployment terms that vary by region |

## Why this verdict

**Consequence if the control is missing: High.** One unlawful transfer or prohibited use is a breach that cannot be taken back.

Evidence was 6 before the 2026-12-23 review. The EU AI Act is enacted law, which is stronger evidence than a 6.

## A source to start with

[Regulation (EU) 2024/1689 (Artificial Intelligence Act)](https://eur-lex.europa.eu/eli/reg/2024/1689/oj/eng) — European Union. Link checked on 2026-12-23. It supports
the topic; it did not set the score.

## Withheld by design

Named explicitly, revealed nowhere in this repository:

- Jurisdiction rule packs — the encoded duties for each place
- Risk-tier classification logic for borderline use cases
- Residency routing rules and geopatriation fallback behaviour
- Conformity evidence sufficiency criteria per jurisdiction

> **For code, license, or patent terms, contact Ramkumar Bharathan —
> [ramtoo@gmail.com](mailto:ramtoo@gmail.com) · [github.com/ramtoo-cell](https://github.com/ramtoo-cell).**
> All rights reserved. Framework and platform names are mappings and
> integration targets, not certifications or endorsements.
