# 18 · Agent Supply Chain & AI-BOM

![Verdict](https://img.shields.io/badge/verdict-BUILD-B06000?style=flat-square) ![Momentum](https://img.shields.io/badge/momentum-8%2F10-76B900?style=flat-square) ![Evidence](https://img.shields.io/badge/evidence-6%2F10-F9AB00?style=flat-square) ![Production code](https://img.shields.io/badge/production_code-private-B3261E?style=flat-square)

Momentum **8/10** · Evidence **6/10** · Verdict **BUILD** — our scoring from a December 2026 source scan across vendor, standards, and analyst/auditor publications — not source numbers.
Gap between momentum and evidence is hype risk. [All 34 trends](../README.md)

## The trend

Skills, plugins, MCP servers, prompts, and models become inventoried artifacts: signed, version-pinned,
and listed in an AI bill of materials before an agent may load them. Provenance attestation replaces the
current habit of installing whatever a registry serves.

## The risk

Tool poisoning and dependency tampering turn the agent's own toolbox against it. An unsigned skill
update or a swapped MCP server inherits the agent's identity and permissions — and without an inventory,
nobody can even name what was running.

## The flow — recipe outline

```mermaid
flowchart LR
    A["INVENTORY"] --> B["VERIFY"] --> C["APPROVE"] --> D["PIN"] --> E["RECALL"]
```

| Stage | Inputs | Outputs |
|---|---|---|
| Inventory | skills, plugins, servers, models in use | AI bill of materials per agent |
| Verify | artifact, signature, pinned version | provenance attestation checked before load |
| Approve | new or changed artifact, owner review | admitted to the catalogue or refused |
| Pin | approved artifact, exact version | runtime loads only the pinned build |
| Recall | compromised artifact, affected agents | fleet-wide disable and evidence sweep |

## Public contract

No dedicated AI-BOM schema is published yet — component inventory formats are still converging, and a
premature shape would mislead integrators. Admission and recall decisions are recorded via
[`schemas/policy-decision.schema.json`](../../schemas/policy-decision.schema.json).

## Synthetic EXAMPLE decisions

Toy rules, labelled EXAMPLE — the shape of the decision, never the
production logic behind it:

| Scenario (synthetic) | Decision | Why, in the example |
|---|---|---|
| Signed, pinned skill matches the catalogue | **ALLOW** | signature and version both verify |
| Plugin update arrives unsigned | **DENY** | unattested artifacts never load |
| MCP server description changed since approval | **DENY** | drift from the pinned artifact blocks use |
| New model version requested for production | **ESCALATE** | owner reviews the bill of materials change |

## Framework & platform mapping

Mapping, not certification:

| Framework / platform | How this trend maps |
|---|---|
| OWASP MCP Top 10 | tool poisoning and supply chain themes |
| OWASP Agentic Top 10 | compromised component themes |
| NIST AI RMF | MAP / MANAGE — third-party and supply chain risk |
| ISO/IEC 42001 | supplier and third-party AI governance |
| AWS / GCP / Azure | artifact registries, signing, and admission control |
| MITRE ATLAS | supply chain compromise techniques |

## Withheld by design

Named explicitly, revealed nowhere in this repository:

- Artifact signing, attestation, and verification pipeline logic
- Catalogue admission rules for skills, plugins, and MCP servers
- Drift detection between approved and running artifacts
- Recall and fleet-disable procedures for compromised components

> **For code, license, or patent terms, contact Ramkumar Bharathan —
> [ramtoo@gmail.com](mailto:ramtoo@gmail.com) · [github.com/ramtoo-cell](https://github.com/ramtoo-cell).**
> All rights reserved. Framework and platform names are mappings and
> integration targets, not certifications or endorsements.
