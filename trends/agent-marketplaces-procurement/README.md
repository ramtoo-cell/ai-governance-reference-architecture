# 46 · Agent Marketplaces & Procurement

![Verdict](https://img.shields.io/badge/verdict-WATCH-5F6368?style=flat-square) ![Momentum](https://img.shields.io/badge/momentum-8%2F10-76B900?style=flat-square) ![Evidence](https://img.shields.io/badge/evidence-4%2F10-F9AB00?style=flat-square) ![Consequence](https://img.shields.io/badge/consequence-Medium-5F6368?style=flat-square) ![Production code](https://img.shields.io/badge/production_code-private-B3261E?style=flat-square)

Momentum **8/10** · Evidence **4/10** · Consequence **Medium** · Verdict **WATCH**

**Control.** Follow it and spend little for now.

Scores are our judgement, not figures from a source.
[How verdicts are set](../README.md#how-verdicts-are-set) · [All 50 trends](../README.md)

**Hype warning:** momentum is well ahead of evidence here.

## The trend

Agents are now bought, not only built: cloud and platform marketplaces list third-party agents that deploy into the buyer's tenant with real permissions. Unique invariant: a marketplace listing is a procurement claim, not a runtime permission — vetting at purchase never substitutes for least-privilege at execution.

## The risk

Unique failure mode: the trusted listing — a vetted agent ships an update that widens its tool access, and every buyer inherits the new permissions without a new decision.

## The flow — recipe outline

```mermaid
flowchart LR
    A["DISCOVER"] --> B["VET"] --> C["DEPLOY"] --> D["MONITOR"] --> E["DELIST"]
```

| Stage | Inputs | Outputs |
|---|---|---|
| Discover | catalog, seller, claims | candidate agent with stated capabilities |
| Vet | security review, data handling, terms | procurement decision with evidence |
| Deploy | buyer tenant, permission grant | agent runs under buyer-set limits |
| Monitor | version changes, behavior, spend | drift from vetted state detected |
| Delist | seller exit, incident, end of need | access revoked, data returned or deleted |

## Public contract

Public contract: [`schemas/agent-identity.schema.json`](../../schemas/agent-identity.schema.json) — the identity a purchased agent runs under in the buyer tenant. Decision records: [`schemas/policy-decision.schema.json`](../../schemas/policy-decision.schema.json).

## Synthetic EXAMPLE decisions

Toy rules, labelled EXAMPLE — the shape of the decision, never the
production logic behind it:

| Scenario (synthetic) | Decision | Why, in the example |
|---|---|---|
| Vetted agent deployed with buyer-scoped permissions | **ALLOW** | procurement and runtime controls both present |
| Listing claims compliance with no reviewable evidence | **DENY** | claim is not vetting in the example |
| Update widens tool access beyond the vetted version | **ESCALATE** | buyer re-approves before the update runs |
| Seller delisted but agent keeps tenant access | **DENY** | exit must revoke execution rights |

## Framework & platform mapping

Mapping, not certification:

| Framework / platform | How this trend maps |
|---|---|
| AWS Marketplace | AI agents and tools deployable into buyer accounts |
| Microsoft Marketplace / Agent Store | curated agent catalog with validation rules |
| Google Gemini Enterprise | partner agent gallery and marketplace |
| NIST AI RMF | GOVERN — third-party and supply-chain risk |
| ISO/IEC 42001 | supplier and third-party AI controls |
| OWASP Agentic Top 10 | supply-chain and third-party agent themes |

## Why this verdict

**Consequence if the control is missing: Medium.** A bad purchase is reversible; the risk it brings is covered by third-party agents (row 24).

Evidence was 6 before the 2026-12-23 review. Vendor catalogues exist, but there is little public evidence on how well listed agents are vetted.

Overlaps with: [Agent Supply Chain & AI-BOM](../supply-chain-ai-bom/README.md), [Third-Party, Shadow & Local Agents](../third-party-shadow-agents/README.md).

## A source to start with

[Explore AI agents on Cloud Marketplace](https://docs.cloud.google.com/marketplace/docs/explore-ai-agents) — Google Cloud. Link checked on 2026-12-23. It supports
the topic; it did not set the score.

## Withheld by design

Named explicitly, revealed nowhere in this repository:

- Listing-vetting standards and evidence requirements
- Version-change re-approval triggers
- Buyer-side permission ceilings per agent class
- Exit, data-return, and revocation procedures

> **For code, license, or patent terms, contact Ramkumar Bharathan —
> [ramtoo@gmail.com](mailto:ramtoo@gmail.com) · [github.com/ramtoo-cell](https://github.com/ramtoo-cell).**
> All rights reserved. Framework and platform names are mappings and
> integration targets, not certifications or endorsements.
