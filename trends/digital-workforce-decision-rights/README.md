# 30 · Digital Workforce & Decision Rights

![Verdict](https://img.shields.io/badge/verdict-CONTROL_FIRST-B06000?style=flat-square) ![Momentum](https://img.shields.io/badge/momentum-7%2F10-76B900?style=flat-square) ![Evidence](https://img.shields.io/badge/evidence-4%2F10-F9AB00?style=flat-square) ![Production code](https://img.shields.io/badge/production_code-private-B3261E?style=flat-square)

Momentum **7/10** · Evidence **4/10** · Verdict **CONTROL FIRST** — our
scoring from a December 2026 source scan across vendor, standards, and
analyst/auditor publications — not source numbers. Gap between momentum and
evidence is hype risk. [All 34 trends](../README.md)

## The trend

Agents are being described as digital employees with roles, targets, and managers. The substantive work underneath the metaphor is decision-rights redesign: which decisions an agent may take alone, which need a human, and who is accountable either way.

## The risk

When an agent acts without approval, accountability can fall into a vacuum — the nominal human approver had neither time nor information, and the agent cannot answer for the outcome. Authority also creeps: a narrow mandate quietly widens as the agent proves convenient.

## The flow — recipe outline

```mermaid
flowchart LR
    A["DEFINE"] --> B["ASSIGN"] --> C["DELEGATE"] --> D["SUPERVISE"] --> E["REVIEW"]
```

| Stage | Inputs | Outputs |
|---|---|---|
| Define | decision inventory, stakes, reversibility | decision catalogue with risk per decision |
| Assign | catalogue, human owner, agent role | named owner and bounded agent mandate |
| Delegate | mandate, escalation path, expiry | delegated authority the gate can enforce |
| Supervise | approvals, exceptions, outcomes | oversight record with real human decisions |
| Review | incidents, role changes, outcome data | decision rights redrawn where evidence demands |

## Public contract

Public contract: [`schemas/agent-identity.schema.json`](../../schemas/agent-identity.schema.json) — owner and mandate travel with the agent identity. Decision records: [`schemas/policy-decision.schema.json`](../../schemas/policy-decision.schema.json). No decision-rights schema is published: the catalogue is organisation-specific by nature.

## Synthetic EXAMPLE decisions

Toy rules, labelled EXAMPLE — the shape of the decision, never the production
logic behind it:

| Scenario (synthetic) | Decision | Why, in the example |
|---|---|---|
| Routine reversible decision inside delegated rights | **ALLOW** | mandate covers it, owner on record |
| Irreversible commitment without human approval | **DENY** | decision class requires a human |
| Two teams claim ownership of the same agent decision | **ESCALATE** | accountability must be settled first |
| Agent acts beyond its role mandate | **DENY** | authority creep blocked at the gate |

## Framework & platform mapping

Mapping, not certification:

| Framework / platform | How this trend maps |
|---|---|
| NIST AI RMF | GOVERN — accountability, roles, and decision authority |
| ISO/IEC 42001 | AI management system — roles and responsibilities |
| MIT AI Governance Map | organisational governance placement |
| Microsoft Entra / Agent 365 | digital workforce administration surface |
| IBM | workforce and governance operating model as reference |
| OWASP Agentic Top 10 | human oversight and autonomy abuse themes |

## Withheld by design

Named explicitly, revealed nowhere in this repository:

- Decision-rights matrix logic — how stakes map to authority
- Authority tiering and mandate expiry rules
- Supervision design that keeps approval meaningful, not nominal
- Escalation routing when ownership is contested

> **For code, license, or patent terms, contact Ramkumar Bharathan —
> [ramtoo@gmail.com](mailto:ramtoo@gmail.com) · [github.com/ramtoo-cell](https://github.com/ramtoo-cell).**
> All rights reserved. Framework and platform names are mappings and
> integration targets, not certifications or endorsements.
