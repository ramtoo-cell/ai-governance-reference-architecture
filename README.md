# AI Governance Reference Architecture

**Agent assurance, built by an auditor.** Headers and diagrams only — the
code behind every project below is private.

> **For code, license, or patent terms, contact Ramkumar Bharathan —
> [ramtoo@gmail.com · github.com/ramtoo-cell](https://ramtoo@gmail.com · github.com/ramtoo-cell).**
> All rights reserved.

![Reference Architecture](https://img.shields.io/badge/reference architecture-headers_%26_diagrams_only-76B900?style=flat-square)
![Code](https://img.shields.io/badge/code-private-B3261E?style=flat-square)
![Contact](https://img.shields.io/badge/for_code-contact_Ramkumar_Bharathan-F9AB00?style=flat-square)

## The agent control lifecycle

Every project in this reference architecture guards a stage of one lifecycle: an agent
is identified, constrained, watched, evidenced, and judged.

```mermaid
flowchart LR
    A["1 · IDENTITY<br/>who is the agent"]:::green --> B["2 · POLICY<br/>what may it do"]:::green
    B --> C["3 · GATE<br/>allow · review · deny"]:::amber
    C --> D["4 · EXECUTE<br/>tools under watch"]:::amber
    D --> E["5 · EVIDENCE<br/>tamper-evident trail"]:::green
    E --> F["6 · JUDGMENT<br/>allegation vs proof"]:::red
    F --> G["7 · ASSURANCE<br/>audit-ready verdict"]:::green
    classDef green fill:#E6F4EA,stroke:#137333,color:#0D652D,stroke-width:2px
    classDef amber fill:#FEF7E0,stroke:#B06000,color:#7A3E00,stroke-width:2px
    classDef red fill:#FCE8E6,stroke:#A50E0E,color:#7A0C0C,stroke-width:2px
```

| Stage | Question it answers | Reference Architecture project |
|---|---|---|
| Identity & policy | Who is allowed to do what? | agent-guardian |
| Gate | Who approved this tool call? | agentgate |
| Evidence | Can the log be quietly rewritten? | agent-guardian · agentgate |
| Judgment | Is this allegation, or proof? | ControlTrace |
| Platform | How does it all compose at scale? | AI Agent Research Engine |
| Horizon | What must be controlled by 2027? | Agent Guardrails 2027 |

---

## 1 · agent-guardian — the governance sidecar

Policy enforcement, budget guardrails, a tamper-evident audit log, and
red-team evals wrapped around an agent — without changing how the agent
works. Agents that browse, write code, and spend money need the same
controls any production system gets.

```mermaid
flowchart LR
    A["caller"]:::green --> B["input policy"]:::amber
    B --> C["budget guardrail"]:::amber
    C --> D["agent"]:::green
    D --> E["output policy"]:::amber
    E --> F["tamper-evident<br/>audit log"]:::green
    B -.->|deny| X["blocked + recorded"]:::red
    C -.->|over budget| X
    E -.->|deny| X
    classDef green fill:#E6F4EA,stroke:#137333,color:#0D652D,stroke-width:2px
    classDef amber fill:#FEF7E0,stroke:#B06000,color:#7A3E00,stroke-width:2px
    classDef red fill:#FCE8E6,stroke:#A50E0E,color:#7A0C0C,stroke-width:2px
```

**Headers:** policy engine · budget enforcement · hash-chained audit log ·
red-team eval pack · reasoning evals · governance report · fail-closed
denials, recorded before they raise.

*Code is private — for code, license, or patent terms, contact
Ramkumar Bharathan.*

---

## 2 · agentgate — the tool-call gate

Policy, human approval, and a tamper-evident audit trail for AI agent
tool calls — as a decorator, or as a drop-in proxy in front of any MCP
server. What did the agent do, who allowed it, and can you prove the log
wasn't edited afterward?

```mermaid
flowchart LR
    A["agent"]:::green --> B["rate limit"]:::amber
    B --> C{"policy"}:::amber
    C -->|allow| D["tool"]:::green
    C -->|review| E["human approver"]:::amber
    E --> D
    C -->|deny| F["blocked"]:::red
    D --> G["result"]:::green
    B -.-> H["hash-chained ledger"]:::green
    C -.-> H
    E -.-> H
    F -.-> H
    classDef green fill:#E6F4EA,stroke:#137333,color:#0D652D,stroke-width:2px
    classDef amber fill:#FEF7E0,stroke:#B06000,color:#7A3E00,stroke-width:2px
    classDef red fill:#FCE8E6,stroke:#A50E0E,color:#7A0C0C,stroke-width:2px
```

**Headers:** MCP proxy with no code changes · blocked calls never reach
the server · disallowed tools hidden from the model · pluggable human
approvals · every decision in the ledger.

*Code is private — for code, license, or patent terms, contact
Ramkumar Bharathan.*

---

## 3 · ControlTrace — allegation vs proof

Teaching AI agents the difference between allegation and proof:
evaluating AI judgment, evidence sufficiency, and calibrated escalation
under codified audit standards (PCAOB AS 1105 & ISA 500). The most
dangerous error is not the wrong conclusion — it is the right conclusion
reached for the wrong reasons.

```mermaid
flowchart LR
    A["case file<br/>mixed evidence"]:::amber --> B["weigh sources<br/>independence · corroboration"]:::green
    B --> C["separate allegation<br/>from admissible proof"]:::red
    C --> D{"resolve or<br/>escalate"}:::amber
    D --> E["verdict +<br/>faithful citations"]:::green
    classDef green fill:#E6F4EA,stroke:#137333,color:#0D652D,stroke-width:2px
    classDef amber fill:#FEF7E0,stroke:#B06000,color:#7A3E00,stroke-width:2px
    classDef red fill:#FCE8E6,stroke:#A50E0E,color:#7A0C0C,stroke-width:2px
```

**Headers:** three-axis scoring — conclusion accuracy · citation
faithfulness · calibrated escalation · counterfactual twin cases ·
outcome accuracy can hide unfaithful evidence trails · limitations stated
plainly, non-replicating pilots kept on the record.

*Code is private — for code, license, or patent terms, contact
Ramkumar Bharathan.*

---

## 4 · AI Agent Research Engine — the platform

A governance, safety, and orchestration platform for autonomous agents in
high-stakes environments: zero-trust interception of every interaction
between models, tools, and data stores.

```mermaid
flowchart TB
    A["client applications"]:::green --> B["governance routing layer"]:::amber
    B --> C["policy"]:::green
    B --> D["safety nets"]:::amber
    B --> E["runtime"]:::amber
    B --> F["audit ledger"]:::green
    C --> G["core orchestrator"]:::green
    D --> G
    E --> G
    F --> G
    G --> H["models"]:::green
    G --> I["tool sandbox"]:::red
    G --> J["data stores"]:::amber
    classDef green fill:#E6F4EA,stroke:#137333,color:#0D652D,stroke-width:2px
    classDef amber fill:#FEF7E0,stroke:#B06000,color:#7A3E00,stroke-width:2px
    classDef red fill:#FCE8E6,stroke:#A50E0E,color:#7A0C0C,stroke-width:2px
```

**Headers:** governance & access control · real-time input/output safety ·
sandboxed runtime with human-in-the-loop gates · tamper-evident audit ·
continuous red-team evaluation · telemetry & observability · a 100-case
experiment catalog across security, governance, reliability, capability.

*Code is private — for code, license, or patent terms, contact
Ramkumar Bharathan.*

---

## 5 · Agent Guardrails 2027 — the horizon

Security configuration guardrails for the 12 AI-agent trends of 2027 —
identity, MCP security, control plane, drift, long-horizon execution,
SOX evidence — across AWS, GCP, and Azure, for all major models.

**[Agent Guardrails 2027 — Overview](https://ramtoo@gmail.com · github.com/ramtoo-cell/agent-guardrails-2027-overview)**
— trend graph, architecture diagram, control headers. Code private,
contact Ramkumar Bharathan.

---

## About

Built by **Ramkumar Bharathan** — technology audit innovation, AI
governance research. This reference architecture is the shop window: diagrams, headers,
and the shape of the work. The inner code and ideas stay private.

> **For code, license, or patent terms, contact Ramkumar Bharathan —
> [ramtoo@gmail.com · github.com/ramtoo-cell](https://ramtoo@gmail.com · github.com/ramtoo-cell).**

All rights reserved. Nothing here certifies compliance with any standard;
references to audit and AI-governance frameworks are mappings, not
certifications.
