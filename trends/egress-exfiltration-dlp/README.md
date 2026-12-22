# 17 · Egress, Exfiltration & DLP

![Verdict](https://img.shields.io/badge/verdict-ACT_NOW-137333?style=flat-square) ![Momentum](https://img.shields.io/badge/momentum-8%2F10-76B900?style=flat-square) ![Evidence](https://img.shields.io/badge/evidence-6%2F10-F9AB00?style=flat-square) ![Production code](https://img.shields.io/badge/production_code-private-B3261E?style=flat-square)

Momentum **8/10** · Evidence **6/10** · Verdict **ACT NOW** — our scoring from a December 2026 source scan across vendor, standards, and analyst/auditor publications — not source numbers.
Gap between momentum and evidence is hype risk. [All 34 trends](../README.md)

## The trend

Outbound becomes the controlled direction: allowlisted destinations, DLP inspection on tool outputs and
messages, and sequence awareness that treats read-then-send as one act. Sensitive disclosure through an
agent's own tools is now a named failure mode.

## The risk

Exfiltration no longer needs malware — it needs an agent with read access, a helpful summariser, and one
outbound tool. Data leaves encoded in arguments, attachments, or DNS lookups, each step innocent in
isolation.

## The flow — recipe outline

```mermaid
flowchart LR
    A["CLASSIFY"] --> B["SEQUENCE"] --> C["INSPECT"] --> D["GATE"] --> E["RECORD"]
```

| Stage | Inputs | Outputs |
|---|---|---|
| Classify | content the agent holds, its sensitivity | label that travels with the data |
| Sequence | recent reads, proposed send | read-then-send pattern recognised as one act |
| Inspect | outbound payload, destination, channel | DLP verdict before anything leaves |
| Gate | inspection result, destination allowlist | ALLOW / DENY / ESCALATE at the boundary |
| Record | decision, payload hash, destination | evidence without retaining the payload itself |

## Public contract

Public contract: [`schemas/policy-decision.schema.json`](../../schemas/policy-decision.schema.json) —
the egress gate decision per outbound act. Sealed in
[`schemas/audit-log-record.schema.json`](../../schemas/audit-log-record.schema.json) without storing the
payload.

## Synthetic EXAMPLE decisions

Toy rules, labelled EXAMPLE — the shape of the decision, never the
production logic behind it:

| Scenario (synthetic) | Decision | Why, in the example |
|---|---|---|
| Agent sends a public summary to an allowlisted address | **ALLOW** | content label permits the destination |
| Agent reads records, then posts to an unknown host | **DENY** | sequence and destination both fail the gate |
| Tool output contains a secret the agent tries to echo | **DENY** | DLP inspection blocks disclosure at egress |
| Bulk export to an approved partner destination | **ESCALATE** | volume and sensitivity need owner sign-off |

## Framework & platform mapping

Mapping, not certification:

| Framework / platform | How this trend maps |
|---|---|
| OWASP LLM Top 10 | sensitive information disclosure themes |
| OWASP Agentic Top 10 | data exfiltration through tool use themes |
| MITRE ATLAS | exfiltration techniques against AI systems |
| NIST AI RMF | MANAGE — data loss as a managed risk |
| AWS / GCP / Azure | network egress policy and DLP service integration |
| ISO/IEC 42001 | information security controls for AI operations |

## Withheld by design

Named explicitly, revealed nowhere in this repository:

- DLP inspection logic and sensitive-content detection rules
- Read-then-send sequence correlation across tools and sessions
- Covert-channel detection, including DNS and encoded arguments
- Destination allowlist construction and partner-export approval routing

> **For code, license, or patent terms, contact Ramkumar Bharathan —
> [ramtoo@gmail.com](mailto:ramtoo@gmail.com) · [github.com/ramtoo-cell](https://github.com/ramtoo-cell).**
> All rights reserved. Framework and platform names are mappings and
> integration targets, not certifications or endorsements.
