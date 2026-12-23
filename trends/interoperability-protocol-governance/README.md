# 32 · Interoperability & Protocol Governance

![Verdict](https://img.shields.io/badge/verdict-WATCH-5F6368?style=flat-square) ![Momentum](https://img.shields.io/badge/momentum-7%2F10-76B900?style=flat-square) ![Evidence](https://img.shields.io/badge/evidence-4%2F10-F9AB00?style=flat-square) ![Consequence](https://img.shields.io/badge/consequence-Medium-5F6368?style=flat-square) ![Production code](https://img.shields.io/badge/production_code-private-B3261E?style=flat-square)

Momentum **7/10** · Evidence **4/10** · Consequence **Medium** · Verdict **WATCH**

**Control.** Follow it and spend little for now.

Scores are our judgement, not figures from a source.
[How verdicts are set](../README.md#how-verdicts-are-set) · [All 50 trends](../README.md)

## The trend

Open protocols let agents discover tools and talk across vendors, and the NIST agent standards initiative signals that standards are forming rather than settled. Interoperability is coming; trustworthy interoperability is the part still under construction.

## The risk

Trust becomes transitive across vendors nobody vetted, conformance is claimed rather than tested, and identity or policy semantics get lost when messages cross protocol boundaries. The result can be lowest-common-denominator security with enterprise data in transit.

## The flow — recipe outline

```mermaid
flowchart LR
    A["DISCOVER"] --> B["NEGOTIATE"] --> C["VERIFY"] --> D["EXCHANGE"] --> E["AUDIT"]
```

| Stage | Inputs | Outputs |
|---|---|---|
| Discover | peer agent, advertised capabilities | candidate peer with claims on record |
| Negotiate | protocol options, trust terms, scope | agreed exchange terms for one task |
| Verify | peer identity, conformance evidence | verified peer or a refusal with reasons |
| Exchange | task messages inside negotiated scope | bounded cross-vendor work, nothing wider |
| Audit | message trace across both sides | end-to-end record either party can inspect |

## Public contract

No interoperability contract is published here, deliberately: protocol shapes are still moving, and publishing a local dialect would fragment what standards are trying to unify. Boundary decisions still use [`schemas/policy-decision.schema.json`](../../schemas/policy-decision.schema.json) and [`schemas/audit-log-record.schema.json`](../../schemas/audit-log-record.schema.json).

## Synthetic EXAMPLE decisions

Toy rules, labelled EXAMPLE — the shape of the decision, never the production
logic behind it:

| Scenario (synthetic) | Decision | Why, in the example |
|---|---|---|
| Verified peer, conformance evidence on file | **ALLOW** | limited exchange inside negotiated scope |
| Unverified peer agent requests internal data | **DENY** | identity and conformance unproven |
| Protocol mismatch between the two agents | **ESCALATE** | fallback path needs human approval |
| Peer forwards the request beyond agreed scope | **DENY** | transitive trust is not granted |

## Framework & platform mapping

Mapping, not certification:

| Framework / platform | How this trend maps |
|---|---|
| NIST AI RMF | GOVERN / MAP — standards context for agent interoperability |
| OWASP MCP Top 10 | tool and protocol trust-boundary themes |
| ISO/IEC 42001 | AI management system — third-party and interface control |
| MIT AI Governance Map | standards and ecosystem governance placement |
| OpenAI / Anthropic / Google Gemini | agent protocol surfaces as integration targets |
| Microsoft Entra / Agent 365 | cross-vendor agent identity and admin surface |

## Why this verdict

**Consequence if the control is missing: Medium.** Poor interoperability causes cost and lock-in more than direct harm.

## A source to start with

[Agent2Agent (A2A) Protocol Specification](https://a2a-protocol.org/latest/specification/) — A2A Project. Link checked on 2026-12-23. It supports
the topic; it did not set the score.

## Withheld by design

Named explicitly, revealed nowhere in this repository:

- Conformance test suite for peer protocol claims
- Peer trust scoring and transitive-trust limits
- Policy-preservation rules when messages cross boundaries
- Fallback routing when protocols do not align

> **For code, license, or patent terms, contact Ramkumar Bharathan —
> [ramtoo@gmail.com](mailto:ramtoo@gmail.com) · [github.com/ramtoo-cell](https://github.com/ramtoo-cell).**
> All rights reserved. Framework and platform names are mappings and
> integration targets, not certifications or endorsements.
