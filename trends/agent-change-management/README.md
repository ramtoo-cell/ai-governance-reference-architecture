# 29 · Agent Change Management & Versioning

![Verdict](https://img.shields.io/badge/verdict-BUILD-B06000?style=flat-square) ![Momentum](https://img.shields.io/badge/momentum-8%2F10-76B900?style=flat-square) ![Evidence](https://img.shields.io/badge/evidence-6%2F10-F9AB00?style=flat-square) ![Consequence](https://img.shields.io/badge/consequence-Medium-5F6368?style=flat-square) ![Production code](https://img.shields.io/badge/production_code-private-B3261E?style=flat-square)

Momentum **8/10** · Evidence **6/10** · Consequence **Medium** · Verdict **BUILD**

**Control.** Plan it into normal work.

Scores are our judgement, not figures from a source.
[How verdicts are set](../README.md#how-verdicts-are-set) · [All 50 trends](../README.md)

## The trend

For agents, the release unit is a bundle: prompt, model, tools, and configuration together. Vendors also update models behind an unchanged name, so behaviour can shift with no commit in your repository and no change ticket in your queue.

## The risk

A silent change voids prior assurance: safety and quality regressions arrive unannounced, audits cannot reconstruct which agent actually acted, and rollback is impossible if the earlier bundle was never pinned or recorded.

## The flow — recipe outline

```mermaid
flowchart LR
    A["VERSION"] --> B["PIN"] --> C["TEST"] --> D["RELEASE"] --> E["MONITOR"]
```

| Stage | Inputs | Outputs |
|---|---|---|
| Version | prompt, model, tools, configuration | identified bundle that can be named in records |
| Pin | approved bundle, target environment | environment locked to the approved bundle |
| Test | candidate bundle, regression and safety suites | pass or fail evidence against the baseline |
| Release | test evidence, approval, rollout plan | staged promotion with a rollback path |
| Monitor | behaviour drift, vendor update notices | drift alert or rollback trigger fired |

## Public contract

Public contract: [`schemas/evidence-pack.schema.json`](../../schemas/evidence-pack.schema.json) — regression evidence assembled before release. No change-record schema is published yet: vendor model-update notice formats differ too widely, and freezing one shape now would misdescribe the rest.

## Synthetic EXAMPLE decisions

Toy rules, labelled EXAMPLE — the shape of the decision, never the production
logic behind it:

| Scenario (synthetic) | Decision | Why, in the example |
|---|---|---|
| Pinned bundle passes regression against baseline | **ALLOW** | staged release with evidence on file |
| Prompt edited directly in production, unversioned | **DENY** | change bypassed version control |
| Vendor swaps the model behind the same name | **ESCALATE** | promotion frozen pending retest |
| Tool configuration change with no test evidence | **DENY** | assurance from the prior bundle does not carry |

## Framework & platform mapping

Mapping, not certification:

| Framework / platform | How this trend maps |
|---|---|
| NIST AI RMF | MANAGE — change, drift, and lifecycle control |
| ISO/IEC 42001 | AI management system — change management duties |
| MIT AI Governance Map | lifecycle and monitoring placement |
| OpenAI / Anthropic / Google Gemini | model versioning and update notice surfaces |
| NVIDIA NIM / NeMo | model serving and version pinning as integration target |
| AWS / GCP / Azure | deployment, rollout, and rollback machinery |

## Why this verdict

**Consequence if the control is missing: Medium.** An uncontrolled change is serious but can be rolled back.

Close call: one point of evidence either way would change this verdict.

## A source to start with

[SP 800-128, Guide for Security-Focused Configuration Management of Information Systems](https://csrc.nist.gov/pubs/sp/800/128/upd1/final) — NIST. Link checked on 2026-12-23. It supports
the topic; it did not set the score.

## Withheld by design

Named explicitly, revealed nowhere in this repository:

- Regression and safety suite contents for each agent class
- Pass criteria that decide whether assurance carries over
- Vendor update-notice monitoring and drift detection rules
- Rollback triggers and freeze authority

> **For code, license, or patent terms, contact Ramkumar Bharathan —
> [ramtoo@gmail.com](mailto:ramtoo@gmail.com) · [github.com/ramtoo-cell](https://github.com/ramtoo-cell).**
> All rights reserved. Framework and platform names are mappings and
> integration targets, not certifications or endorsements.
