# 24 · Third-Party, Shadow & Local Agents

![Verdict](https://img.shields.io/badge/verdict-ACT_NOW-137333?style=flat-square) ![Momentum](https://img.shields.io/badge/momentum-9%2F10-76B900?style=flat-square) ![Evidence](https://img.shields.io/badge/evidence-6%2F10-F9AB00?style=flat-square) ![Consequence](https://img.shields.io/badge/consequence-High-5F6368?style=flat-square) ![Production code](https://img.shields.io/badge/production_code-private-B3261E?style=flat-square)

Momentum **9/10** · Evidence **6/10** · Consequence **High** · Verdict **ACT NOW**

**Control.** The practice is established and one failure can do serious harm. Put it in place today.

Scores are our judgement, not figures from a source.
[How verdicts are set](../README.md#how-verdicts-are-set) · [All 50 trends](../README.md)

## The trend

Agents now arrive inside vendor products, embedded in SaaS workflows, built by citizen developers, or running locally on endpoints outside central IT view. An inventory that only counts centrally deployed agents misses most of the estate, and the missed agents still hold data access and tool rights.

## The risk

An unknown agent acts with nobody accountable for it: no owner to call, no approval on record, and no reliable log when something goes wrong. Vendor logs are often partial and local agents may leave no central trace, so incident scope cannot be bounded from SOC evidence alone.

## The flow — recipe outline

```mermaid
flowchart LR
    A["DISCOVER"] --> B["CLASSIFY"] --> C["FEDERATE"] --> D["MONITOR"] --> E["CONTAIN"]
```

| Stage | Inputs | Outputs |
|---|---|---|
| Discover | vendor contracts, SaaS admin consoles, endpoint signals | candidate agent inventory with source of discovery |
| Classify | candidate agent, data reach, tool rights | risk class and a named accountable owner |
| Federate | classified agent, vendor identity claims | registry entry linked to central identity |
| Monitor | federated agent, vendor and endpoint logs | coverage view with evidence gaps flagged |
| Contain | incident signal, owner decision | access suspended, evidence preserved |

## Public contract

Public contract: [`schemas/agent-identity.schema.json`](../../schemas/agent-identity.schema.json) — the identity shape a vendor, citizen-built, or local agent must be registered under. Log shape: [`schemas/audit-log-record.schema.json`](../../schemas/audit-log-record.schema.json), so gaps in vendor evidence are visible as gaps, not silence.

## Synthetic EXAMPLE decisions

Toy rules, labelled EXAMPLE — the shape of the decision, never the production
logic behind it:

| Scenario (synthetic) | Decision | Why, in the example |
|---|---|---|
| Registered vendor agent reads inside its approved scope | **ALLOW** | identity federated, scope covers the read |
| Unregistered local agent requests a shared drive | **DENY** | not in the registry, deny-by-default |
| Citizen-built agent found sharing data externally | **ESCALATE** | owner and purpose must be established first |
| Shadow agent with no owner holds a live API key | **DENY** | access suspended until an owner claims it |

## Framework & platform mapping

Mapping, not certification:

| Framework / platform | How this trend maps |
|---|---|
| NIST AI RMF | MAP / MANAGE — inventory, third-party risk, lifecycle |
| ISO/IEC 42001 | AI management system — supplier and third-party controls |
| OWASP Agentic Top 10 | rogue and shadow agent themes |
| MIT AI Governance Map | governance coverage for agents outside central control |
| Microsoft Entra / Agent 365 | agent discovery and admin control surface |
| AWS / GCP / Azure | workload identity and permission boundaries per cloud |

## Why this verdict

**Consequence if the control is missing: High.** An agent nobody registered can hold live credentials nobody will revoke.

Close call: one point of evidence either way would change this verdict.

Overlaps with: [Agent Supply Chain & AI-BOM](../supply-chain-ai-bom/README.md), [Agent Marketplaces & Procurement](../agent-marketplaces-procurement/README.md).

## A source to start with

[The hidden risks of shadow AI](https://www.ncsc.gov.uk/blogs/the-hidden-risks-of-shadow-ai) — UK National Cyber Security Centre. Link checked on 2026-12-23. It supports
the topic; it did not set the score.

## Withheld by design

Named explicitly, revealed nowhere in this repository:

- Discovery detection rules — which signals reveal a shadow or local agent
- Risk classification logic for vendor, embedded, and citizen-built agents
- Federation trust rules — when a vendor identity claim is accepted
- Containment playbooks for ownerless agents and live credentials

> **For code, license, or patent terms, contact Ramkumar Bharathan —
> [ramtoo@gmail.com](mailto:ramtoo@gmail.com) · [github.com/ramtoo-cell](https://github.com/ramtoo-cell).**
> All rights reserved. Framework and platform names are mappings and
> integration targets, not certifications or endorsements.
