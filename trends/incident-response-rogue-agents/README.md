# 21 · Incident Response & Rogue Agents

![Verdict](https://img.shields.io/badge/verdict-ACT_NOW-137333?style=flat-square) ![Momentum](https://img.shields.io/badge/momentum-8%2F10-76B900?style=flat-square) ![Evidence](https://img.shields.io/badge/evidence-6%2F10-F9AB00?style=flat-square) ![Consequence](https://img.shields.io/badge/consequence-High-5F6368?style=flat-square) ![Production code](https://img.shields.io/badge/production_code-private-B3261E?style=flat-square)

Momentum **8/10** · Evidence **6/10** · Consequence **High** · Verdict **ACT NOW**

**Control.** The practice is established and one failure can do serious harm. Put it in place today.

Scores are our judgement, not figures from a source.
[How verdicts are set](../README.md#how-verdicts-are-set) · [All 50 trends](../README.md)

## The trend

Response playbooks extend to agents: revoke identity, quarantine the workload, roll back actions where
rollback exists, and bound blast radius before the incident. The kill switch becomes one sub-control
inside a rehearsed sequence, not the whole plan.

## The risk

A rogue or hijacked agent acts at machine speed across every tool it holds, and cascading failures
spread through peer agents and shared memory. Stopping the process does not undo sent mail, moved data,
or poisoned state.

## The flow — recipe outline

```mermaid
flowchart LR
    A["DETECT"] --> B["CONTAIN"] --> C["ASSESS"] --> D["REVERSE"] --> E["RESTORE"]
```

| Stage | Inputs | Outputs |
|---|---|---|
| Detect | behaviour signals, peer reports, monitors | incident declared with scope estimate |
| Contain | agent identity, workload, credentials | revoked access, quarantined runtime |
| Assess | trace evidence, actions taken, data touched | blast-radius map for the incident |
| Reverse | reversible actions, poisoned state | rollback executed, residue documented |
| Restore | root cause, narrowed scope, re-test | agent returns under tighter bounds |

## Public contract

Public contract: [`schemas/evidence-pack.schema.json`](../../schemas/evidence-pack.schema.json) — the
incident evidence bundle, denials and reversals included. Revocation decisions:
[`schemas/audit-log-record.schema.json`](../../schemas/audit-log-record.schema.json).

## Synthetic EXAMPLE decisions

Toy rules, labelled EXAMPLE — the shape of the decision, never the
production logic behind it:

| Scenario (synthetic) | Decision | Why, in the example |
|---|---|---|
| Agent exceeds its scope, identity revoked | **ALLOW** | containment proceeds without owner delay |
| Quarantined agent requests credential renewal | **DENY** | revoked identity stays revoked |
| Rollback would overwrite newer legitimate work | **ESCALATE** | owner arbitrates reversal against residue |
| Peer agents shared the poisoned memory entry | **ESCALATE** | cascade scope needs human-led sweep |

## Framework & platform mapping

Mapping, not certification:

| Framework / platform | How this trend maps |
|---|---|
| NIST AI RMF | MANAGE — incident response and recovery planning |
| ISO/IEC 42001 | incident management for AI systems |
| OWASP Agentic Top 10 | rogue agent and cascading failure themes |
| Microsoft Entra / Agent 365 | identity revocation and admin kill controls |
| AWS / GCP / Azure | workload quarantine and credential revocation |
| MITRE ATLAS | impact techniques the playbook must answer |

## Why this verdict

**Consequence if the control is missing: High.** A slow or improvised response lets a contained fault become a loss.

Evidence was 5 before the 2026-12-23 review. Incident response is an established discipline with current NIST guidance; agent-specific drills are what is new.

Close call: one point of evidence either way would change this verdict.

## A source to start with

[SP 800-61 Rev. 3, Incident Response Recommendations and Considerations for Cybersecurity Risk Management](https://csrc.nist.gov/pubs/sp/800/61/r3/final) — NIST. Link checked on 2026-12-23. It supports
the topic; it did not set the score.

## Withheld by design

Named explicitly, revealed nowhere in this repository:

- Rogue-behaviour detection signals and declaration thresholds
- Quarantine sequencing across identity, runtime, and memory
- Rollback procedures per action type and residue accounting
- Cascade tracing through peer agents and shared state

> **For code, license, or patent terms, contact Ramkumar Bharathan —
> [ramtoo@gmail.com](mailto:ramtoo@gmail.com) · [github.com/ramtoo-cell](https://github.com/ramtoo-cell).**
> All rights reserved. Framework and platform names are mappings and
> integration targets, not certifications or endorsements.
