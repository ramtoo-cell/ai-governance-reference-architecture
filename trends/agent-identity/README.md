# 1 · Agent Identity

![Verdict](https://img.shields.io/badge/verdict-ACT_NOW-137333?style=flat-square) ![Momentum](https://img.shields.io/badge/momentum-9%2F10-76B900?style=flat-square) ![Evidence](https://img.shields.io/badge/evidence-8%2F10-F9AB00?style=flat-square) ![Consequence](https://img.shields.io/badge/consequence-High-5F6368?style=flat-square) ![Production code](https://img.shields.io/badge/production_code-private-B3261E?style=flat-square)

Momentum **9/10** · Evidence **8/10** · Consequence **High** · Verdict **ACT NOW**

**Control.** The practice is established and one failure can do serious harm. Put it in place today.

Scores are our judgement, not figures from a source.
[How verdicts are set](../README.md#how-verdicts-are-set) · [All 50 trends](../README.md)

## The trend

Agents stop borrowing human logins and get their own identity: named owner, scoped permissions, lifecycle, expiry. This is the strongest-evidenced 2027 trend in our scan — vendors are already shipping it.

## The risk

An agent acting under a human's credentials makes every log entry a lie about who acted. Excess privilege, orphaned agents, and no owner to call when one misbehaves.

## The flow — recipe outline

```mermaid
flowchart LR
    A["REGISTER"] --> B["SCOPE"] --> C["AUTHENTICATE"] --> D["AUTHORIZE"] --> E["RETIRE"]
```

| Stage | Inputs | Outputs |
|---|---|---|
| Register | owner, purpose, environment | agent identity, separate from any human |
| Scope | identity, requested tools/data | least-privilege permission set |
| Authenticate | workload credential | verified agent, short-lived token |
| Authorize | identity + action | ALLOW / DENY / ESCALATE at the gate |
| Retire | expiry, owner change, incident | revoked identity, sealed evidence |

## Public contract

Public contract: [`schemas/agent-identity.schema.json`](../../schemas/agent-identity.schema.json) — the identity shape others can emit and consume. Decision records: [`schemas/policy-decision.schema.json`](../../schemas/policy-decision.schema.json).

## Synthetic EXAMPLE decisions

Toy rules, labelled EXAMPLE — the shape of the decision, never the
production logic behind it:

| Scenario (synthetic) | Decision | Why, in the example |
|---|---|---|
| Registered agent reads inside its scope | **ALLOW** | identity verified, scope covers the read |
| Agent requests a tool never granted to it | **DENY** | scope is deny-by-default |
| Expired agent identity presents a token | **DENY** | lifecycle status is not active |
| Agent requests privilege beyond its scope | **ESCALATE** | owner approval required, recorded |

## Framework & platform mapping

Mapping, not certification:

| Framework / platform | How this trend maps |
|---|---|
| NIST AI RMF | GOVERN / MANAGE — accountability and lifecycle mapping |
| ISO/IEC 42001 | AI management system — roles, responsibilities, lifecycle |
| OWASP Agentic Top 10 | identity and privilege-abuse themes |
| Microsoft Entra / Agent 365 | agent identity and admin control surface |
| AWS / GCP / Azure | workload identity, IAM roles, permission boundaries |
| MIT AI Governance Map | governance lifecycle placement |

## Why this verdict

**Consequence if the control is missing: High.** A borrowed or over-wide identity lets an agent act as someone it is not.

Overlaps with: [Secrets & Credential Governance](../secrets-credential-governance/README.md), [Delegation Chains & Authority Attenuation](../delegation-chains-authority/README.md).

## A source to start with

[What are agent identities? Microsoft Entra Agent ID](https://learn.microsoft.com/en-us/entra/agent-id/what-are-agent-identities) — Microsoft. Link checked on 2026-12-23. It supports
the topic; it did not set the score.

## Withheld by design

Named explicitly, revealed nowhere in this repository:

- Production identity lifecycle rules — provisioning, attestation, and revocation triggers
- Scope-derivation logic — how a purpose becomes a permission set
- Risk-tiering of agents and the approval routing that follows from it
- Cloud tenant identity configurations for AWS, GCP, and Azure

> **For code, license, or patent terms, contact Ramkumar Bharathan —
> [ramtoo@gmail.com](mailto:ramtoo@gmail.com) · [github.com/ramtoo-cell](https://github.com/ramtoo-cell).**
> All rights reserved. Framework and platform names are mappings and
> integration targets, not certifications or endorsements.
