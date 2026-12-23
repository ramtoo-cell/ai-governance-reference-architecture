# AI Governance Reference Architecture

**Agent assurance, built by an auditor.** The flow, the contracts, and a
runnable synthetic demo are public. The production code behind every
project below is private — withheld components are named explicitly,
never revealed.

> **For code, license, or patent terms, contact Ramkumar Bharathan —
> [ramtoo@gmail.com](mailto:ramtoo@gmail.com) · [github.com/ramtoo-cell](https://github.com/ramtoo-cell).**
> All rights reserved.

![Reference Architecture](https://img.shields.io/badge/reference_architecture-flow_%C2%B7_contracts_%C2%B7_demo-76B900?style=flat-square)
![Production code](https://img.shields.io/badge/production_code-private-B3261E?style=flat-square)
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

## Be the trend: lived evidence, not generated pages

The top 12 trends are deep, not shallow: each has a self-test page
showing how the agent paired with Ram embodies that trend, the real
evidence from the December 22, 2026 build, the honest gap, a unique
invariant and failure mode, and a labelled opportunity thesis with
the math shown. Trends 13–50 are catalog treatment until they earn
the same depth. Read [Be the Trend](docs/be-the-trend.md) and the
[one-line explainers](docs/one-line-explainers.md).

## Collaborate

The outline is public to read: chevrons, flow, contracts, catalog. To
reuse it, ask first; [`NOTICE.md`](NOTICE.md) has the terms. The recipe
stays private: production decision logic, policy logic, drift
math, scanner signatures, and test corpus are withheld by design and
named per trend. If you are building agent governance and want the
code, a license, patent terms, or a collaborator who audits what he
builds: **Ramkumar Bharathan — [ramtoo@gmail.com](mailto:ramtoo@gmail.com)**.

---

## Run the demo

Real code you can leverage today — a synthetic agent, a gate that answers
ALLOW / DENY / ESCALATE before anything executes, a hash-chained audit
log that is re-checked at the end, and an auditor-readable evidence pack:

```bash
python3 demo/run_demo.py
```

Standard library only, synthetic data only, toy EXAMPLE rules clearly
labelled. `python3 -m unittest discover -s tests` checks the demo against
the public contracts and tries to tamper with its log. See [`demo/README.md`](demo/README.md), including *What this
demo is not*.

## Build to the contracts

The interface shapes are public so others can integrate and emit
compatible records; the implementation behind them is private:

- [`schemas/agent-identity.schema.json`](schemas/agent-identity.schema.json) — who the agent is
- [`schemas/policy-decision.schema.json`](schemas/policy-decision.schema.json) — one gate decision
- [`schemas/audit-log-record.schema.json`](schemas/audit-log-record.schema.json) — one tamper-evident log record
- [`schemas/evidence-pack.schema.json`](schemas/evidence-pack.schema.json) — the auditor-readable pack

See [`schemas/README.md`](schemas/README.md).

## The flow, and what is withheld

[`docs/flow.md`](docs/flow.md) is the recipe outline: identity → policy →
gate → execute → evidence → judgment → assurance, with inputs and outputs
per stage — and a **Withheld by design** table naming exactly what is not
disclosed: production decision logic, production policy logic, drift
thresholds and mathematics, MCP scanner signatures, cloud tenant
configurations, and the production test corpus. The flow is public; the
recipe inside each stage is not.

## The 50 trends of 2027 — control catalog

Every trend gets the same treatment: flow outline, public contract,
synthetic EXAMPLE decisions, framework/platform mapping, and the
production logic named as withheld. Evidence and consequence set the
verdict by one published rule; momentum never does. Scores are our
judgement, and each links to a source where one exists. Rule, limits and
change log: [`trends/README.md`](trends/README.md).

<!-- table -->
| # | Trend | Kind | Momentum | Evidence | Consequence | Verdict |
|---|---|---|---|---|---|---|
| 1 | [Agent Identity](trends/agent-identity/README.md) | Control | 9 | 8 | High | **ACT NOW** |
| 2 | [MCP & Tool Security](trends/mcp-tool-security/README.md) | Control | 9 | 6 | High | **ACT NOW** · close call |
| 3 | [Control Plane & Agent Registry](trends/control-plane-registry/README.md) | Control | 8 | 7 | Medium | **BUILD** |
| 4 | [Long-Horizon Agents](trends/long-horizon-agents/README.md) | Use | 9 | 6 | Medium | **BUILD** · close call |
| 5 | [Agents Doing Audit & SOX Work](trends/agents-doing-audit-sox/README.md) | Use | 8 | 3 | High | **CONTROL FIRST** · hype |
| 6 | [Continual Learning & Drift](trends/continual-learning-drift/README.md) | Use | 7 | 4 | Medium | **WATCH** |
| 7 | [AI-Native Swarms](trends/ai-native-swarms/README.md) | Use | 8 | 3 | Medium | **WATCH** · hype |
| 8 | [Agent-Native Web](trends/agent-native-web/README.md) | Use | 7 | 2 | Medium | **WATCH** · hype |
| 9 | [Human–AI Pairing](trends/human-ai-pairing/README.md) | Use | 8 | 6 | Medium | **BUILD** · close call |
| 10 | [Agent Certification](trends/agent-certification/README.md) | Control | 6 | 1 | Low | **WATCH** · hype |
| 11 | [Autonomous Scientific Discovery](trends/scientific-discovery/README.md) | Use | 6 | 3 | Medium | **WATCH** |
| 12 | [Neuro-Architected AI](trends/neuro-architected-ai/README.md) | Use | 5 | 2 | Low | **WATCH** |
| 13 | [Runtime Containment & Sandboxing](trends/runtime-containment/README.md) | Control | 9 | 7 | High | **ACT NOW** |
| 14 | [Context & Memory Integrity](trends/context-memory-integrity/README.md) | Control | 9 | 6 | High | **ACT NOW** · close call |
| 15 | [Instruction Trust & Prompt Injection](trends/instruction-trust-prompt-injection/README.md) | Control | 9 | 7 | High | **ACT NOW** |
| 16 | [Agent Data & RAG Governance](trends/agent-data-rag-governance/README.md) | Control | 9 | 6 | High | **ACT NOW** · close call |
| 17 | [Egress, Exfiltration & DLP](trends/egress-exfiltration-dlp/README.md) | Control | 8 | 6 | High | **ACT NOW** · close call |
| 18 | [Agent Supply Chain & AI-BOM](trends/supply-chain-ai-bom/README.md) | Control | 8 | 6 | High | **ACT NOW** · close call |
| 19 | [Evaluation, Red-Teaming & Continuous Assurance](trends/evaluation-red-teaming/README.md) | Control | 9 | 6 | Medium | **BUILD** · close call |
| 20 | [Observability, Tracing & Audit Evidence](trends/observability-tracing-evidence/README.md) | Control | 9 | 7 | High | **ACT NOW** |
| 21 | [Incident Response & Rogue Agents](trends/incident-response-rogue-agents/README.md) | Control | 8 | 6 | High | **ACT NOW** · close call |
| 22 | [Cost, Budget & Rate Governance](trends/cost-budget-governance/README.md) | Control | 8 | 6 | Medium | **BUILD** · close call |
| 23 | [Model Routing & Portfolio Governance](trends/model-routing-portfolio/README.md) | Control | 7 | 5 | Low | **WATCH** |
| 24 | [Third-Party, Shadow & Local Agents](trends/third-party-shadow-agents/README.md) | Control | 9 | 6 | High | **ACT NOW** · close call |
| 25 | [Jurisdictional Compliance & Sovereignty](trends/jurisdictional-compliance-sovereignty/README.md) | Control | 8 | 8 | High | **ACT NOW** |
| 26 | [Responsible-AI Impacts](trends/responsible-ai-impacts/README.md) | Control | 7 | 5 | High | **CONTROL FIRST** · close call |
| 27 | [Payments & Commerce Agents](trends/payments-commerce-agents/README.md) | Use | 8 | 5 | High | **CONTROL FIRST** · close call |
| 28 | [Coding & Computer-Use Agents](trends/coding-computer-use-agents/README.md) | Use | 9 | 7 | High | **ACT NOW** |
| 29 | [Agent Change Management & Versioning](trends/agent-change-management/README.md) | Control | 8 | 6 | Medium | **BUILD** · close call |
| 30 | [Digital Workforce & Decision Rights](trends/digital-workforce-decision-rights/README.md) | Control | 7 | 4 | Medium | **WATCH** |
| 31 | [Sequence & Temporal Policy](trends/sequence-temporal-policy/README.md) | Control | 8 | 5 | High | **CONTROL FIRST** · close call |
| 32 | [Interoperability & Protocol Governance](trends/interoperability-protocol-governance/README.md) | Control | 7 | 4 | Medium | **WATCH** |
| 33 | [Independent Assurance & Three Lines](trends/independent-assurance-three-lines/README.md) | Control | 7 | 5 | Medium | **WATCH** · close call |
| 34 | [Edge & Physical Agents](trends/edge-physical-agents/README.md) | Use | 6 | 3 | High | **CONTROL FIRST** |
| 35 | [Secrets & Credential Governance](trends/secrets-credential-governance/README.md) | Control | 8 | 7 | High | **ACT NOW** |
| 36 | [Delegation Chains & Authority Attenuation](trends/delegation-chains-authority/README.md) | Control | 8 | 5 | High | **CONTROL FIRST** · close call |
| 37 | [Kill Switch & Emergency Stop](trends/kill-switch-emergency-stop/README.md) | Control | 7 | 4 | High | **CONTROL FIRST** |
| 38 | [Privacy, Retention & Deletion](trends/privacy-retention-deletion/README.md) | Control | 8 | 6 | High | **ACT NOW** · close call |
| 39 | [Data Lineage & Taint Tracking](trends/data-lineage-taint-tracking/README.md) | Control | 7 | 6 | Medium | **BUILD** · close call |
| 40 | [Approval Fatigue & Oversight Quality](trends/approval-fatigue-oversight-quality/README.md) | Control | 8 | 6 | High | **ACT NOW** · close call |
| 41 | [Content Provenance, C2PA & Watermarking](trends/content-provenance-c2pa/README.md) | Control | 8 | 6 | Medium | **BUILD** · close call |
| 42 | [Monitor & Judge Agents](trends/monitor-judge-agents/README.md) | Control | 8 | 6 | Medium | **BUILD** · close call |
| 43 | [Voice Agents](trends/voice-agents/README.md) | Use | 8 | 6 | Medium | **BUILD** · close call |
| 44 | [Synthetic Data Governance](trends/synthetic-data-governance/README.md) | Control | 7 | 5 | Medium | **WATCH** · close call |
| 45 | [Model Extraction & Theft Defense](trends/model-extraction-theft/README.md) | Control | 8 | 6 | High | **ACT NOW** · close call |
| 46 | [Agent Marketplaces & Procurement](trends/agent-marketplaces-procurement/README.md) | Control | 8 | 4 | Medium | **WATCH** · hype |
| 47 | [Agent Insurance & Liability Transfer](trends/agent-insurance-liability/README.md) | Control | 6 | 2 | Low | **WATCH** · hype |
| 48 | [Energy & Carbon Governance](trends/energy-carbon-governance/README.md) | Control | 7 | 7 | Low | **WATCH** |
| 49 | [Accessibility Agents](trends/accessibility-agents/README.md) | Use | 7 | 7 | Medium | **BUILD** |
| 50 | [Localization & Language Parity](trends/localization-language-parity/README.md) | Control | 7 | 5 | Medium | **WATCH** · close call |
<!-- /table -->

Framework and platform names across the catalog — NIST AI RMF,
ISO/IEC 42001, OWASP MCP / LLM / Agentic Top 10, MITRE ATLAS, MIT AI
Governance Map, AWS, GCP, Azure, OpenAI, Anthropic, Google Gemini,
NVIDIA NIM / NeMo, Microsoft Entra / Agent 365, IBM — are mappings and
integration targets, not certifications or endorsements.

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

**[See the showcase](controltrace/README.md)** — a sample case, front and back, and the results.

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

Security configuration guardrails for the 50 AI-agent trends and control
families of 2027 —
identity, MCP security, control plane, drift, long-horizon execution,
SOX evidence — across AWS, GCP, and Azure, for all major models.

**[Agent Guardrails 2027 — Overview](https://github.com/ramtoo-cell/agent-guardrails-2027-overview)**
— trend graph, architecture diagram, control headers. Code private,
contact Ramkumar Bharathan.

---

## About

Built by **Ramkumar Bharathan** — technology audit innovation, AI
governance research. This reference architecture publishes the flow, the public contracts,
and a synthetic demo. The inner production code and ideas stay private.

> **For code, license, or patent terms, contact Ramkumar Bharathan —
> [ramtoo@gmail.com](mailto:ramtoo@gmail.com) · [github.com/ramtoo-cell](https://github.com/ramtoo-cell).**

All rights reserved. Nothing here certifies compliance with any standard;
references to audit and AI-governance frameworks are mappings, not
certifications.
