# 44 · Synthetic Data Governance

![Verdict](https://img.shields.io/badge/verdict-WATCH-5F6368?style=flat-square) ![Momentum](https://img.shields.io/badge/momentum-7%2F10-76B900?style=flat-square) ![Evidence](https://img.shields.io/badge/evidence-5%2F10-F9AB00?style=flat-square) ![Consequence](https://img.shields.io/badge/consequence-Medium-5F6368?style=flat-square) ![Production code](https://img.shields.io/badge/production_code-private-B3261E?style=flat-square)

Momentum **7/10** · Evidence **5/10** · Consequence **Medium** · Verdict **WATCH**

**Control.** Follow it and spend little for now.

Scores are our judgement, not figures from a source.
[How verdicts are set](../README.md#how-verdicts-are-set) · [All 50 trends](../README.md)

## The trend

Generated datasets stand in for real records in training and testing, promising privacy with utility. Unique invariant: synthetic describes how data was made, not how safe it is — a synthetic dataset keeps the source classification until re-identification testing earns it a lower one.

## The risk

Unique failure mode: the memorized outlier — the generator reproduces a rare real record almost exactly, so the privacy-safe dataset quietly contains the one person it most needed to protect.

## The flow — recipe outline

```mermaid
flowchart LR
    A["SOURCE"] --> B["GENERATE"] --> C["TEST"] --> D["RELEASE"] --> E["RETIRE"]
```

| Stage | Inputs | Outputs |
|---|---|---|
| Source | real dataset, classification | approved purpose and handling recorded |
| Generate | generator, privacy method | synthetic dataset with method documented |
| Test | membership, linkage, outlier checks | re-identification risk measured |
| Release | test results, audience | sandbox, controlled, or public release decided |
| Retire | dataset version, downstream uses | copies withdrawn when risk or purpose ends |

## Public contract

Public contract: [`schemas/evidence-pack.schema.json`](../../schemas/evidence-pack.schema.json) — generation method and privacy-test evidence per dataset. No dataset-bearing contract is published, by design.

## Synthetic EXAMPLE decisions

Toy rules, labelled EXAMPLE — the shape of the decision, never the
production logic behind it:

| Scenario (synthetic) | Decision | Why, in the example |
|---|---|---|
| Synthetic set passes re-identification tests for sandbox use | **ALLOW** | evidence supports the release scope |
| Rare real record reproduced near-verbatim in output | **DENY** | outlier memorization breaks the privacy claim |
| Public release requested on internal-use evidence | **ESCALATE** | release scope needs stronger proof |
| Dataset labelled anonymous with no privacy testing | **DENY** | label is not evidence in the example |

## Framework & platform mapping

Mapping, not certification:

| Framework / platform | How this trend maps |
|---|---|
| NIST | de-identification and differential-privacy guidance for synthetic data |
| Gartner | synthetic data privacy-utility balance and adoption barriers |
| ISO/IEC 42001 | data governance within the AI management system |
| NIST AI RMF | MAP / MEASURE — privacy risk of generated data |
| AWS / GCP / Azure | synthetic-data generation and privacy tooling per platform |
| IBM | data governance and privacy engineering surfaces |

## Why this verdict

**Consequence if the control is missing: Medium.** Poor synthetic data lowers quality slowly and can be replaced.

Close call: one point of evidence either way would change this verdict.

## A source to start with

[AI models collapse when trained on recursively generated data](https://www.nature.com/articles/s41586-024-07566-y) — Nature (Shumailov et al.). Link checked on 2026-12-23. It supports
the topic; it did not set the score.

## Withheld by design

Named explicitly, revealed nowhere in this repository:

- Re-identification test suite and pass standards
- Privacy-method selection per dataset type
- Release-scope decision logic
- Downstream-use tracking and withdrawal method

> **For code, license, or patent terms, contact Ramkumar Bharathan —
> [ramtoo@gmail.com](mailto:ramtoo@gmail.com) · [github.com/ramtoo-cell](https://github.com/ramtoo-cell).**
> All rights reserved. Framework and platform names are mappings and
> integration targets, not certifications or endorsements.
