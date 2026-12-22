# 10 · Agent Certification

![Verdict](https://img.shields.io/badge/verdict-UNPROVEN-A50E0E?style=flat-square) ![Momentum](https://img.shields.io/badge/momentum-6%2F10-76B900?style=flat-square) ![Evidence](https://img.shields.io/badge/evidence-1%2F10-F9AB00?style=flat-square) ![Production code](https://img.shields.io/badge/production_code-private-B3261E?style=flat-square)

Momentum **6/10** · Evidence **1/10** · Verdict **UNPROVEN** — our
scoring from a 16-video scan of 2027 AI-agent trends, not source numbers.
Gap between momentum and evidence is hype risk. [All 12 trends](../README.md)

## The trend

The prediction that agents will carry cross-vendor certification — tested, stamped, trusted. In our 16-video scan exactly one source predicted it and none demonstrated a regime. Treat as unproven.

## The risk

A certification stamp without a real test regime manufactures trust. Auditors who rely on a badge instead of evidence inherit the failure when the certified agent misbehaves.

## The flow — recipe outline

```mermaid
flowchart LR
    A["CLAIM"] --> B["TEST"] --> C["EVIDENCE"] --> D["RELY"] --> E["RETEST"]
```

| Stage | Inputs | Outputs |
|---|---|---|
| Claim | vendor certification assertion | claim recorded, not trusted |
| Test | independent evaluation | behaviour measured, not asserted |
| Evidence | test trail, scope, expiry | what was actually verified |
| Rely | scoped reliance decision | reliance bounded by test scope |
| Retest | model, tool, or policy change | certification lapses until retested |

## Public contract

No public contract is published for certification, deliberately: the identity record in [`schemas/agent-identity.schema.json`](../../schemas/agent-identity.schema.json) carries lifecycle status, and any certification claim must attach evidence, not a badge.

## Synthetic EXAMPLE decisions

Toy rules, labelled EXAMPLE — the shape of the decision, never the
production logic behind it:

| Scenario (synthetic) | Decision | Why, in the example |
|---|---|---|
| Certified agent, evidence pack attached | **ALLOW** | reliance scoped to tested behaviour |
| Certification badge with no test evidence | **ESCALATE** | claim without proof goes to a human |
| Model changed since certification | **DENY** | change voids the stamp until retest |
| Certification scope narrower than the task | **DENY** | out-of-scope reliance is not permitted |

## Framework & platform mapping

Mapping, not certification:

| Framework / platform | How this trend maps |
|---|---|
| NIST AI RMF | MEASURE — evaluation validity and limits |
| ISO/IEC 42001 | conformity and management-system claims |
| OWASP Agentic Top 10 | trust and verification themes |
| MIT AI Governance Map | assurance placement in the lifecycle |
| AWS / GCP / Azure | evaluation and attestation surfaces |
| NVIDIA NIM / NeMo | guardrail evaluation tooling |

## Withheld by design

Named explicitly, revealed nowhere in this repository:

- Certification test design and pass criteria
- Reliance-scoping logic — what a stamp may and may not cover
- Change-detection rules that void certification
- Production evaluation corpus and scoring mathematics

> **For code, license, or patent terms, contact Ramkumar Bharathan —
> [ramtoo@gmail.com](mailto:ramtoo@gmail.com) · [github.com/ramtoo-cell](https://github.com/ramtoo-cell).**
> All rights reserved. Framework and platform names are mappings and
> integration targets, not certifications or endorsements.
