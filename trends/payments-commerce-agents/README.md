# 27 · Payments & Commerce Agents

![Verdict](https://img.shields.io/badge/verdict-CONTROL_FIRST-B3261E?style=flat-square) ![Momentum](https://img.shields.io/badge/momentum-8%2F10-76B900?style=flat-square) ![Evidence](https://img.shields.io/badge/evidence-5%2F10-F9AB00?style=flat-square) ![Consequence](https://img.shields.io/badge/consequence-High-5F6368?style=flat-square) ![Production code](https://img.shields.io/badge/production_code-private-B3261E?style=flat-square)

Momentum **8/10** · Evidence **5/10** · Consequence **High** · Verdict **CONTROL FIRST**

**Use.** Do not scale it yet. Small pilots only, with a named human signing.

Scores are our judgement, not figures from a source.
[How verdicts are set](../README.md#how-verdicts-are-set) · [All 50 trends](../README.md)

## The trend

Agents that browse, compare, negotiate, and check out are arriving before the rules for them settle. The working pattern is approval-locked payment authority: the human approves purpose and merchant, credentials stay tokenized with the payment service, and the agent never holds them.

## The risk

A manipulated agent turns shopping into spending: prompt injection, merchant-side steering, or simple misunderstanding can commit real money. Who bears the loss — user, merchant, platform, or agent provider — remains an open question, so pilots must be bounded before scale.

## The flow — recipe outline

```mermaid
flowchart LR
    A["AUTHORIZE"] --> B["TOKENIZE"] --> C["TRANSACT"] --> D["CONFIRM"] --> E["RECONCILE"]
```

| Stage | Inputs | Outputs |
|---|---|---|
| Authorize | human approval, merchant, purpose, limits | bounded payment authority for one task |
| Tokenize | payment credential held by payment service | token the agent can present, never the credential |
| Transact | token, cart, merchant rules | purchase attempt inside approved bounds |
| Confirm | receipt, amount, counterparty | recorded confirmation the human can inspect |
| Reconcile | statement, dispute window, loss owner | matched spend, disputes routed with evidence |

## Public contract

Public contract: [`schemas/policy-decision.schema.json`](../../schemas/policy-decision.schema.json) and [`schemas/audit-log-record.schema.json`](../../schemas/audit-log-record.schema.json) — the approval and transaction record shapes. No credential contract is published, by design: the agent must never hold payment credentials to describe.

## Synthetic EXAMPLE decisions

Toy rules, labelled EXAMPLE — the shape of the decision, never the production
logic behind it:

| Scenario (synthetic) | Decision | Why, in the example |
|---|---|---|
| Approved merchant, purchase inside the approved purpose | **ALLOW** | authority, token, and merchant rules all check out |
| Agent is asked to reveal the underlying card number | **DENY** | credential is never held by the agent |
| Checkout at a merchant outside the approval | **ESCALATE** | fresh human approval required first |
| Duplicate charge appears at reconciliation | **ESCALATE** | dispute opened with the transaction record |

## Framework & platform mapping

Mapping, not certification:

| Framework / platform | How this trend maps |
|---|---|
| NIST AI RMF | GOVERN / MANAGE — authority limits and accountability |
| ISO/IEC 42001 | AI management system — operational control of agent actions |
| OWASP Agentic Top 10 | goal manipulation and privilege abuse in commerce flows |
| AWS / GCP / Azure | token vaults and payment service integration points |
| OpenAI | commerce agent surface as integration target |
| Microsoft Entra / Agent 365 | agent identity behind payment authority |

## Why this verdict

**Consequence if the control is missing: High.** Money sent to the wrong place may not come back.

Close call: one point of evidence either way would change this verdict.

## A source to start with

[Agentic Commerce Protocol](https://docs.stripe.com/agentic-commerce/protocols/acp) — Stripe. Link checked on 2026-12-23. It supports
the topic; it did not set the score.

## Withheld by design

Named explicitly, revealed nowhere in this repository:

- Approval limit derivation — how purpose becomes spending bounds
- Merchant trust scoring and steering detection
- Fraud and manipulation signals checked before checkout
- Dispute handling and loss-allocation playbook

> **For code, license, or patent terms, contact Ramkumar Bharathan —
> [ramtoo@gmail.com](mailto:ramtoo@gmail.com) · [github.com/ramtoo-cell](https://github.com/ramtoo-cell).**
> All rights reserved. Framework and platform names are mappings and
> integration targets, not certifications or endorsements.
