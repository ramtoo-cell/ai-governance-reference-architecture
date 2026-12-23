# 36 · Delegation Chains & Authority Attenuation

![Verdict](https://img.shields.io/badge/verdict-CONTROL_FIRST-B3261E?style=flat-square) ![Momentum](https://img.shields.io/badge/momentum-8%2F10-76B900?style=flat-square) ![Evidence](https://img.shields.io/badge/evidence-5%2F10-F9AB00?style=flat-square) ![Consequence](https://img.shields.io/badge/consequence-High-5F6368?style=flat-square) ![Production code](https://img.shields.io/badge/production_code-private-B3261E?style=flat-square)

Momentum **8/10** · Evidence **5/10** · Consequence **High** · Verdict **CONTROL FIRST**

**Control.** This control is not settled yet. Use a manual safeguard, and do not scale agents that depend on it.

Scores are our judgement, not figures from a source.
[How verdicts are set](../README.md#how-verdicts-are-set) · [All 50 trends](../README.md)

## The trend

Agents act for people and hand work to other agents, so authority itself needs a chain of custody: who delegated, to which agent, for what, and with how much power. Unique invariant: authority only ever narrows as it passes down the chain — a sub-agent can never hold more than its parent was given.

## The risk

Unique failure mode: the confused deputy — an agent with broad standing access does what a low-privilege caller asks, and the log credits the human, so nobody can reconstruct whose authority was actually spent.

## The flow — recipe outline

```mermaid
flowchart LR
    A["DELEGATE"] --> B["EXCHANGE"] --> C["ATTENUATE"] --> D["ACT"] --> E["EXPIRE"]
```

| Stage | Inputs | Outputs |
|---|---|---|
| Delegate | human, agent, task | scoped grant naming both parties |
| Exchange | grant, target resource | new token for that audience only |
| Attenuate | parent grant, sub-task | equal-or-narrower child grant |
| Act | delegated token, action | call attributed to human and agent |
| Expire | task end, revocation, risk signal | whole chain refused from that link down |

## Public contract

Public contract: [`schemas/agent-identity.schema.json`](../../schemas/agent-identity.schema.json) — the identity shape each link in the chain emits. Decision records: [`schemas/policy-decision.schema.json`](../../schemas/policy-decision.schema.json).

## Synthetic EXAMPLE decisions

Toy rules, labelled EXAMPLE — the shape of the decision, never the
production logic behind it:

| Scenario (synthetic) | Decision | Why, in the example |
|---|---|---|
| Agent exchanges a user grant for a read-only token for one resource | **ALLOW** | audience and scope both narrow |
| Sub-agent requests write access its parent never held | **DENY** | authority cannot grow down the chain |
| Agent forwards the human's original token to a downstream tool | **DENY** | token was minted for a different audience |
| Chain depth or scope looks unusual for the task | **ESCALATE** | granting human re-approves, recorded |

## Framework & platform mapping

Mapping, not certification:

| Framework / platform | How this trend maps |
|---|---|
| Microsoft Entra Agent ID | delegated on-behalf-of access, token subject versus actor |
| OWASP Agentic Top 10 | identity and privilege-abuse themes |
| NIST AI RMF | GOVERN — accountability across human-agent chains |
| ISO/IEC 42001 | roles and responsibilities for delegated action |
| AWS / GCP / Azure | session policies, service-account impersonation controls |
| MIT AI Governance Map | accountability placement for delegated systems |

## Why this verdict

**Consequence if the control is missing: High.** Authority that grows as it is passed on defeats every limit above it.

Evidence was 7 before the 2026-12-23 review. Single-step token exchange is a mature standard; shrinking authority across several agents is not yet settled practice.

Close call: one point of evidence either way would change this verdict.

Overlaps with: [Agent Identity](../agent-identity/README.md), [Secrets & Credential Governance](../secrets-credential-governance/README.md).

## A source to start with

[RFC 8693: OAuth 2.0 Token Exchange](https://datatracker.ietf.org/doc/html/rfc8693) — IETF. Link checked on 2026-12-23. It supports
the topic; it did not set the score.

## Withheld by design

Named explicitly, revealed nowhere in this repository:

- Attenuation rules per hop and per resource type
- Chain-depth and fan-out limits in production
- Revocation propagation timing across sub-agents
- Confused-deputy detection logic

> **For code, license, or patent terms, contact Ramkumar Bharathan —
> [ramtoo@gmail.com](mailto:ramtoo@gmail.com) · [github.com/ramtoo-cell](https://github.com/ramtoo-cell).**
> All rights reserved. Framework and platform names are mappings and
> integration targets, not certifications or endorsements.
