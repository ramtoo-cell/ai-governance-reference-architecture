# 34 · Edge & Physical Agents

![Verdict](https://img.shields.io/badge/verdict-CONTROL_FIRST-B3261E?style=flat-square) ![Momentum](https://img.shields.io/badge/momentum-6%2F10-76B900?style=flat-square) ![Evidence](https://img.shields.io/badge/evidence-3%2F10-F9AB00?style=flat-square) ![Consequence](https://img.shields.io/badge/consequence-High-5F6368?style=flat-square) ![Production code](https://img.shields.io/badge/production_code-private-B3261E?style=flat-square)

Momentum **6/10** · Evidence **3/10** · Consequence **High** · Verdict **CONTROL FIRST**

**Use.** Do not scale it yet. Small pilots only, with a named human signing.

Scores are our judgement, not figures from a source.
[How verdicts are set](../README.md#how-verdicts-are-set) · [All 50 trends](../README.md)

## The trend

Physical AI puts agents on robots, vehicles, and edge devices, executing on-device for latency and offline operation. Evidence here is thinner than the software trends: analyst-led, with fewer production deployments open to inspection, and this page says so plainly.

## The risk

Failure is physical, not informational: a planner can request an unsafe action, offline autonomy can continue past safe bounds, and telemetry gaps leave incidents unexplained. Safety interlocks must therefore sit outside the agent, able to veto it.

## The flow — recipe outline

```mermaid
flowchart LR
    A["SENSE"] --> B["PLAN"] --> C["INTERLOCK"] --> D["ACT"] --> E["REPORT"]
```

| Stage | Inputs | Outputs |
|---|---|---|
| Sense | local sensors, environment state | grounded picture of the physical context |
| Plan | task, bounds, on-device model output | proposed action inside approved limits |
| Interlock | proposed action, independent safety checks | veto or clearance the agent cannot override |
| Act | cleared action, actuators or tools | physical movement or device operation |
| Report | telemetry, vetoes, incidents | record delivered when connectivity returns |

## Public contract

No edge or physical-agent contract is published here: device and safety interfaces are vendor-specific and the evidence base is still thin, so a generic shape would overclaim. Telemetry, when it returns, follows [`schemas/audit-log-record.schema.json`](../../schemas/audit-log-record.schema.json).

## Synthetic EXAMPLE decisions

Toy rules, labelled EXAMPLE — the shape of the decision, never the production
logic behind it:

| Scenario (synthetic) | Decision | Why, in the example |
|---|---|---|
| Movement inside bounds, interlock healthy | **ALLOW** | independent safety check cleared the action |
| Planner requests an action the interlock vetoes | **DENY** | veto stands, agent cannot override |
| Connectivity lost beyond the approved offline bound | **DENY** | autonomy stops at the bound, safe state held |
| Sensors disagree about the environment | **ESCALATE** | human takeover requested before acting |

## Framework & platform mapping

Mapping, not certification:

| Framework / platform | How this trend maps |
|---|---|
| NIST AI RMF | MAP / MANAGE — physical-world risk context and treatment |
| ISO/IEC 42001 | AI management system — operational control duties |
| MITRE ATLAS | adversarial techniques against embodied systems |
| OWASP Agentic Top 10 | autonomy and tool-use abuse themes at the edge |
| NVIDIA NIM / NeMo | on-device model serving as integration target |
| AWS / GCP / Azure | edge deployment and telemetry ingestion services |

## Why this verdict

**Consequence if the control is missing: High.** A software mistake can injure someone.

## A source to start with

[PhysiAgent: An Embodied Agent Framework in Physical World](https://arxiv.org/abs/2509.24524) — arXiv (Wang et al.). Link checked on 2026-12-23. It supports
the topic; it did not set the score.

## Withheld by design

Named explicitly, revealed nowhere in this repository:

- Safety interlock logic and veto authority design
- Offline autonomy bounds and safe-state behaviour
- Sensor disagreement and failure-handling rules
- Field update, rollback, and recall procedure

> **For code, license, or patent terms, contact Ramkumar Bharathan —
> [ramtoo@gmail.com](mailto:ramtoo@gmail.com) · [github.com/ramtoo-cell](https://github.com/ramtoo-cell).**
> All rights reserved. Framework and platform names are mappings and
> integration targets, not certifications or endorsements.
