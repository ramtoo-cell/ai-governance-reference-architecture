# 44 · Synthetic Data Governance

![Verdict](https://img.shields.io/badge/verdict-WATCH-A50E0E?style=flat-square) ![Momentum](https://img.shields.io/badge/momentum-7%2F10-76B900?style=flat-square) ![Evidence](https://img.shields.io/badge/evidence-5%2F10-F9AB00?style=flat-square) ![Production code](https://img.shields.io/badge/production_code-private-B3261E?style=flat-square)

Momentum **7/10** · Evidence **5/10** · Verdict **WATCH** — our scoring from a December 2026 source scan across vendor, standards, and analyst publications — not source numbers.
Gap between momentum and evidence is hype risk. [All 50 trends](../README.md)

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
