# 37 · Kill Switch & Emergency Stop

![Verdict](https://img.shields.io/badge/verdict-CONTROL_FIRST-B3261E?style=flat-square) ![Momentum](https://img.shields.io/badge/momentum-7%2F10-76B900?style=flat-square) ![Evidence](https://img.shields.io/badge/evidence-4%2F10-F9AB00?style=flat-square) ![Consequence](https://img.shields.io/badge/consequence-High-5F6368?style=flat-square) ![Production code](https://img.shields.io/badge/production_code-private-B3261E?style=flat-square)

Momentum **7/10** · Evidence **4/10** · Consequence **High** · Verdict **CONTROL FIRST**

**Control.** This control is not settled yet. Use a manual safeguard, and do not scale agents that depend on it.

Scores are our judgement, not figures from a source.
[How verdicts are set](../README.md#how-verdicts-are-set) · [All 50 trends](../README.md)

## The trend

Every autonomous fleet needs a stop that works under pressure: one action that halts an agent, a class of agents, or the fleet, and lands work in a safe state instead of mid-transaction. Unique invariant: stopping is always available, always faster than the harm, and never depends on the misbehaving agent cooperating.

## The risk

Unique failure mode: the decorative stop button — a pause control that queues politely behind the agent's current plan, so by the time it lands the payment, message, or deletion has already happened.

## The flow — recipe outline

```mermaid
flowchart LR
    A["ARM"] --> B["SIGNAL"] --> C["HALT"] --> D["SAFE-STATE"] --> E["RESUME"]
```

| Stage | Inputs | Outputs |
|---|---|---|
| Arm | fleet registry, stop authority | named humans and systems who may stop |
| Signal | stop order, scope | halt instruction broadcast outside the agent |
| Halt | running tasks, tool calls | no new actions start; in-flight calls fenced |
| Safe-State | partial work, open transactions | work parked, rolled back, or handed to a human |
| Resume | incident review, owner sign-off | restart only by explicit decision, recorded |

## Public contract

Public contract: [`schemas/policy-decision.schema.json`](../../schemas/policy-decision.schema.json) — stop and resume decisions recorded like any other gate decision. Evidence: [`schemas/evidence-pack.schema.json`](../../schemas/evidence-pack.schema.json).

## Synthetic EXAMPLE decisions

Toy rules, labelled EXAMPLE — the shape of the decision, never the
production logic behind it:

| Scenario (synthetic) | Decision | Why, in the example |
|---|---|---|
| Operator stops one agent; its queued actions never start | **ALLOW** | stop lands outside the agent's plan |
| Agent ignores the stop signal and keeps calling tools | **DENY** | tool gate refuses calls from a stopped identity |
| Fleet-wide stop during a suspected compromise | **ESCALATE** | named authority confirms scope before resume |
| Resume requested with no incident review | **DENY** | restart requires recorded sign-off in the example |

## Framework & platform mapping

Mapping, not certification:

| Framework / platform | How this trend maps |
|---|---|
| EU AI Act Article 14 | stop button or similar procedure bringing the system to a halt in a safe state |
| NIST AI RMF | MANAGE — incident containment and recovery |
| OWASP Agentic Top 10 | rogue-agent and cascading-failure themes |
| ISO/IEC 42001 | operational control and incident readiness |
| AWS / GCP / Azure | workload stop, session revocation, network fencing |
| Microsoft Agent 365 | admin control surface for agent fleets |

## Why this verdict

**Consequence if the control is missing: High.** If the stop does not work, every other failure keeps running.

Evidence was 6 before the 2026-12-23 review. Whether outside kill switches work is still an open research question.

## A source to start with

[Can We Stop Malicious AI? KILLBENCH: A Benchmark for External AI Kill Switch Feasibility](https://arxiv.org/abs/2511.13725) — arXiv (Lee et al.). Link checked on 2026-12-23. It supports
the topic; it did not set the score.

## Withheld by design

Named explicitly, revealed nowhere in this repository:

- Stop-propagation design across runtimes and clouds
- Safe-state definitions per workflow type
- Fencing of in-flight tool calls and transactions
- Resume authority and review requirements

> **For code, license, or patent terms, contact Ramkumar Bharathan —
> [ramtoo@gmail.com](mailto:ramtoo@gmail.com) · [github.com/ramtoo-cell](https://github.com/ramtoo-cell).**
> All rights reserved. Framework and platform names are mappings and
> integration targets, not certifications or endorsements.
