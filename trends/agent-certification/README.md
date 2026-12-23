# 10 · Agent Certification

![Verdict](https://img.shields.io/badge/verdict-WATCH-5F6368?style=flat-square) ![Momentum](https://img.shields.io/badge/momentum-6%2F10-76B900?style=flat-square) ![Evidence](https://img.shields.io/badge/evidence-1%2F10-F9AB00?style=flat-square) ![Consequence](https://img.shields.io/badge/consequence-Low-5F6368?style=flat-square) ![Production code](https://img.shields.io/badge/production_code-private-B3261E?style=flat-square)

Momentum **6/10** · Evidence **1/10** · Consequence **Low** · Verdict **WATCH**

**Control.** Follow it and spend little for now.

Scores are our judgement, not figures from a source.
[How verdicts are set](../README.md#how-verdicts-are-set) · [All 50 trends](../README.md)

**Hype warning:** momentum is well ahead of evidence here.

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

## Why this verdict

**Consequence if the control is missing: Low.** Having no stamp causes no direct harm. A false stamp would.

Overlaps with: [Independent Assurance & Three Lines](../independent-assurance-three-lines/README.md).

## A source to start with

None. This review found no standards body or government that certifies individual AI
agents, and that absence is why the evidence score is so low.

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
