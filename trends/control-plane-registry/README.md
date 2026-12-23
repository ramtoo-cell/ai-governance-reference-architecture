# 3 · Control Plane & Agent Registry

![Verdict](https://img.shields.io/badge/verdict-BUILD-B06000?style=flat-square) ![Momentum](https://img.shields.io/badge/momentum-8%2F10-76B900?style=flat-square) ![Evidence](https://img.shields.io/badge/evidence-7%2F10-F9AB00?style=flat-square) ![Consequence](https://img.shields.io/badge/consequence-Medium-5F6368?style=flat-square) ![Production code](https://img.shields.io/badge/production_code-private-B3261E?style=flat-square)

Momentum **8/10** · Evidence **7/10** · Consequence **Medium** · Verdict **BUILD**

**Control.** Plan it into normal work.

Scores are our judgement, not figures from a source.
[How verdicts are set](../README.md#how-verdicts-are-set) · [All 50 trends](../README.md)

## The trend

Enterprises get a control plane for agents: one registry of every agent, its owner, model, tools, and status — with policy, budget, and kill switch enforced centrally instead of per-team.

## The risk

Shadow agents. Without a registry nobody can answer how many agents exist, what they can reach, or how to stop one — the audit question that ends careers.

## The flow — recipe outline

```mermaid
flowchart LR
    A["INVENTORY"] --> B["CLASSIFY"] --> C["ENFORCE"] --> D["OBSERVE"] --> E["STOP"]
```

| Stage | Inputs | Outputs |
|---|---|---|
| Inventory | agent registrations, discovery | single registry of record |
| Classify | purpose, data, autonomy | risk tier per agent |
| Enforce | policy, budget, tool scope | central guardrails on every run |
| Observe | decisions, spend, drift signals | control-plane telemetry |
| Stop | incident, breach of limits | kill switch, sealed evidence |

## Public contract

Public contracts: [`schemas/agent-identity.schema.json`](../../schemas/agent-identity.schema.json) is the registry record shape; [`schemas/evidence-pack.schema.json`](../../schemas/evidence-pack.schema.json) is what the control plane hands an auditor.

## Synthetic EXAMPLE decisions

Toy rules, labelled EXAMPLE — the shape of the decision, never the
production logic behind it:

| Scenario (synthetic) | Decision | Why, in the example |
|---|---|---|
| Registered agent runs inside budget and scope | **ALLOW** | registry, policy, and budget all satisfied |
| Unregistered agent attempts a tool call | **DENY** | not in the registry, does not run |
| Agent crosses its spend ceiling mid-run | **ESCALATE** | budget guardrail trips, owner notified |
| Kill switch engaged during an incident | **DENY** | all further calls blocked and recorded |

## Framework & platform mapping

Mapping, not certification:

| Framework / platform | How this trend maps |
|---|---|
| NIST AI RMF | GOVERN — inventory, accountability, oversight |
| ISO/IEC 42001 | AI system inventory and operational control |
| Microsoft Agent 365 | admin registry and control surface |
| AWS / GCP / Azure | org policy, budgets, event-driven kill switch |
| NVIDIA NIM / NeMo | model endpoints under central policy |
| MIT AI Governance Map | governance lifecycle placement |

## Why this verdict

**Consequence if the control is missing: Medium.** A missing registry hides agents, but the harm itself comes through identity, tools and egress.

## A source to start with

[AgentRegistry Control Plane API Reference](https://docs.aws.amazon.com/agent-registry-control/latest/APIReference/Welcome.html) — Amazon Web Services. Link checked on 2026-12-23. It supports
the topic; it did not set the score.

## Withheld by design

Named explicitly, revealed nowhere in this repository:

- Registry risk-tiering logic and tier consequences
- Budget and rate guardrail mathematics
- Kill-switch wiring and cloud tenant configurations
- Discovery heuristics for shadow agents

> **For code, license, or patent terms, contact Ramkumar Bharathan —
> [ramtoo@gmail.com](mailto:ramtoo@gmail.com) · [github.com/ramtoo-cell](https://github.com/ramtoo-cell).**
> All rights reserved. Framework and platform names are mappings and
> integration targets, not certifications or endorsements.
