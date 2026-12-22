# 8 · Agent-Native Web

![Verdict](https://img.shields.io/badge/verdict-WATCH-A50E0E?style=flat-square) ![Momentum](https://img.shields.io/badge/momentum-7%2F10-76B900?style=flat-square) ![Evidence](https://img.shields.io/badge/evidence-2%2F10-F9AB00?style=flat-square) ![Production code](https://img.shields.io/badge/production_code-private-B3261E?style=flat-square)

Momentum **7/10** · Evidence **2/10** · Verdict **WATCH** — our
scoring from a 16-video scan of 2027 AI-agent trends, not source numbers.
Gap between momentum and evidence is hype risk. [All 12 trends](../README.md)

## The trend

The web rebuilt for agents: machine-readable sites, agent protocols, and services that transact with software instead of humans. Direction is plausible; deployed evidence is the weakest in this set.

## The risk

Agents browsing an untrusted web ingest instructions disguised as content. Every page, listing, and API response becomes a prompt-injection carrier with a payment rail attached.

## The flow — recipe outline

```mermaid
flowchart LR
    A["DISCOVER"] --> B["VERIFY"] --> C["TRANSACT"] --> D["SANITISE"] --> E["EVIDENCE"]
```

| Stage | Inputs | Outputs |
|---|---|---|
| Discover | agent-facing services | candidate endpoints, untrusted by default |
| Verify | service identity, terms | trusted / untrusted classification |
| Transact | bounded mandate, budget | gated actions, human approval for value |
| Sanitise | web content into context | instructions stripped, data labelled |
| Evidence | every fetch and transaction | reconstructable trail |

## Public contract

Public contract: [`schemas/policy-decision.schema.json`](../../schemas/policy-decision.schema.json) for each web action. No schema is published for web-content trust — that classification logic is withheld.

## Synthetic EXAMPLE decisions

Toy rules, labelled EXAMPLE — the shape of the decision, never the
production logic behind it:

| Scenario (synthetic) | Decision | Why, in the example |
|---|---|---|
| Fetch from a verified, allowlisted service | **ALLOW** | identity and terms checked first |
| Page content instructs the agent to pay | **DENY** | web content is data, never instruction |
| Transaction above the mandate ceiling | **ESCALATE** | human approves value movement |
| Unknown agent-facing endpoint | **DENY** | unverified services do not transact |

## Framework & platform mapping

Mapping, not certification:

| Framework / platform | How this trend maps |
|---|---|
| OWASP LLM Top 10 | prompt injection and insecure output themes |
| OWASP Agentic Top 10 | untrusted-content and autonomy themes |
| MITRE ATLAS | indirect injection technique themes |
| NIST AI RMF | MAP — third-party and environment risk |
| Google Gemini / OpenAI / Anthropic | browsing and computer-use agents |
| AWS / GCP / Azure | egress control and sandboxing |

## Withheld by design

Named explicitly, revealed nowhere in this repository:

- Web-content trust classification and sanitisation logic
- Transaction mandate and ceiling enforcement mathematics
- Service-identity verification heuristics
- Injection-detection signatures for fetched content

> **For code, license, or patent terms, contact Ramkumar Bharathan —
> [ramtoo@gmail.com](mailto:ramtoo@gmail.com) · [github.com/ramtoo-cell](https://github.com/ramtoo-cell).**
> All rights reserved. Framework and platform names are mappings and
> integration targets, not certifications or endorsements.
