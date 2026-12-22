# 33 · Independent Assurance & Three Lines

![Verdict](https://img.shields.io/badge/verdict-BUILD-B06000?style=flat-square) ![Momentum](https://img.shields.io/badge/momentum-7%2F10-76B900?style=flat-square) ![Evidence](https://img.shields.io/badge/evidence-5%2F10-F9AB00?style=flat-square) ![Production code](https://img.shields.io/badge/production_code-private-B3261E?style=flat-square)

Momentum **7/10** · Evidence **5/10** · Verdict **BUILD** — our scoring from a
December 2026 source scan across vendor, standards, and analyst/auditor
publications — not source numbers. Gap between momentum and evidence is hype
risk. [All 34 trends](../README.md)

## The trend

Assurance over agents is being separated from agents doing audit work. The IIA assurance framework shift and three-lines accountability clarify who owns agent risk, who oversees it, and who independently assures it — three different jobs that tooling alone cannot merge.

## The risk

Management ends up marking its own homework when second-line tooling is mistaken for independent assurance, and SOC or ISO evidence alone is insufficient for ICFR conclusions about agent-driven processes. Agent-generated evidence that nobody independent has tested compounds the problem.

## The flow — recipe outline

```mermaid
flowchart LR
    A["SCOPE"] --> B["EVIDENCE"] --> C["TEST"] --> D["OPINE"] --> E["FOLLOW-UP"]
```

| Stage | Inputs | Outputs |
|---|---|---|
| Scope | agent estate, material processes, risk | assurance plan with independence stated |
| Evidence | control records, evidence packs, logs | evidence set whose provenance is known |
| Test | sampling, reperformance, walkthroughs | independent results, not management assertions |
| Opine | test results, gaps, scope limits | assurance conclusion with limitations named |
| Follow-up | findings, remediation, retest dates | closure evidence or escalated overdue items |

## Public contract

Public contract: [`schemas/evidence-pack.schema.json`](../../schemas/evidence-pack.schema.json) — the evidence shape independent assurance can test against. Log shape: [`schemas/audit-log-record.schema.json`](../../schemas/audit-log-record.schema.json), so sampled decisions can be traced to records.

## Synthetic EXAMPLE decisions

Toy rules, labelled EXAMPLE — the shape of the decision, never the production
logic behind it:

| Scenario (synthetic) | Decision | Why, in the example |
|---|---|---|
| Evidence pack complete and independently tested | **ALLOW** | reliance justified, limitations recorded |
| SOC report offered as the sole ICFR evidence | **ESCALATE** | insufficient alone for that conclusion |
| Agent assigned to assure its own output | **DENY** | independence failure by construction |
| Logs missing for a material agent-driven process | **ESCALATE** | scope limitation for the opinion |

## Framework & platform mapping

Mapping, not certification:

| Framework / platform | How this trend maps |
|---|---|
| NIST AI RMF | GOVERN / MANAGE — oversight and independent review placement |
| ISO/IEC 42001 | AI management system — internal audit and review duties |
| MIT AI Governance Map | assurance and accountability placement |
| OWASP Agentic Top 10 | auditability and traceability themes |
| IBM | audit and governance practice as integration target |
| AWS / GCP / Azure | audit evidence and logging services per cloud |

## Withheld by design

Named explicitly, revealed nowhere in this repository:

- Assurance sampling logic for agent decision populations
- Materiality criteria for agent-driven processes
- Evidence sufficiency rules, including SOC and ISO reliance limits
- Opinion escalation and scope-limitation thresholds

> **For code, license, or patent terms, contact Ramkumar Bharathan —
> [ramtoo@gmail.com](mailto:ramtoo@gmail.com) · [github.com/ramtoo-cell](https://github.com/ramtoo-cell).**
> All rights reserved. Framework and platform names are mappings and
> integration targets, not certifications or endorsements.
