# 48 · Energy & Carbon Governance

![Verdict](https://img.shields.io/badge/verdict-WATCH-5F6368?style=flat-square) ![Momentum](https://img.shields.io/badge/momentum-7%2F10-76B900?style=flat-square) ![Evidence](https://img.shields.io/badge/evidence-7%2F10-F9AB00?style=flat-square) ![Consequence](https://img.shields.io/badge/consequence-Low-5F6368?style=flat-square) ![Production code](https://img.shields.io/badge/production_code-private-B3261E?style=flat-square)

Momentum **7/10** · Evidence **7/10** · Consequence **Low** · Verdict **WATCH**

**Control.** Follow it and spend little for now.

Scores are our judgement, not figures from a source.
[How verdicts are set](../README.md#how-verdicts-are-set) · [All 50 trends](../README.md)

## The trend

Agent fleets consume electricity at data-center scale, so energy and carbon become governed resources beside money. Unique invariant: cheap is not clean — a routing choice can win on price and lose on carbon, and only explicit accounting makes that trade-off visible.

## The risk

Unique failure mode: the invisible footprint — per-task energy is too small to notice, fleet-wide it rivals a facility load, and nobody owns the total because cost dashboards never show carbon.

## The flow — recipe outline

```mermaid
flowchart LR
    A["METER"] --> B["ATTRIBUTE"] --> C["ROUTE"] --> D["BUDGET"] --> E["REPORT"]
```

| Stage | Inputs | Outputs |
|---|---|---|
| Meter | task, model, region, energy | consumption attributed per agent run |
| Attribute | grid mix, time of use | carbon assigned with stated method |
| Route | quality, price, carbon, latency | placement chosen with all four visible |
| Budget | team, fleet, reporting period | energy and carbon envelopes set |
| Report | actuals, method, uncertainty | disclosure an auditor can re-perform |

## Public contract

Public contract: [`schemas/audit-log-record.schema.json`](../../schemas/audit-log-record.schema.json) — per-run consumption events. Accounting method detail is withheld, by design.

## Synthetic EXAMPLE decisions

Toy rules, labelled EXAMPLE — the shape of the decision, never the
production logic behind it:

| Scenario (synthetic) | Decision | Why, in the example |
|---|---|---|
| Task routed to a region that is clean and adequate | **ALLOW** | carbon counted in the routing decision |
| Retry loop burns energy with no task progress | **DENY** | waste is visible in the meter |
| Fleet approaches its carbon envelope mid-period | **ESCALATE** | owner trades quality, speed, or budget |
| Carbon reported with no stated accounting method | **DENY** | unmethodical numbers are not evidence |

## Framework & platform mapping

Mapping, not certification:

| Framework / platform | How this trend maps |
|---|---|
| IEA Energy and AI | data-center electricity demand driven by AI adoption |
| NIST AI RMF | MANAGE — environmental impact as operational risk |
| ISO/IEC 42001 | resource management for AI operations |
| AWS / GCP / Azure | carbon and energy reporting per platform |
| Google Gemini / Microsoft | model and data-center efficiency reporting |
| NVIDIA | accelerator efficiency and inference optimization |

## Why this verdict

**Consequence if the control is missing: Low.** The harm is gradual and shared, not a sudden control failure.

Evidence was 5 before the 2026-12-23 review. Data-centre energy use is measured and published by government.

## A source to start with

[United States Data Center Energy Usage Report: 2025 Update](https://www.energy.gov/documents/united-states-data-center-energy-usage-report-2025-update) — U.S. Department of Energy. Link checked on 2026-12-23. It supports
the topic; it did not set the score.

## Withheld by design

Named explicitly, revealed nowhere in this repository:

- Per-task energy attribution method
- Carbon accounting choices and uncertainty handling
- Routing trade-offs among quality, price, and carbon
- Fleet envelope derivation and reporting standards

> **For code, license, or patent terms, contact Ramkumar Bharathan —
> [ramtoo@gmail.com](mailto:ramtoo@gmail.com) · [github.com/ramtoo-cell](https://github.com/ramtoo-cell).**
> All rights reserved. Framework and platform names are mappings and
> integration targets, not certifications or endorsements.
