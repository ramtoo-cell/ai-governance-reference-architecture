# 13 · Runtime Containment & Sandboxing

![Verdict](https://img.shields.io/badge/verdict-ACT_NOW-137333?style=flat-square) ![Momentum](https://img.shields.io/badge/momentum-9%2F10-76B900?style=flat-square) ![Evidence](https://img.shields.io/badge/evidence-7%2F10-F9AB00?style=flat-square) ![Consequence](https://img.shields.io/badge/consequence-High-5F6368?style=flat-square) ![Production code](https://img.shields.io/badge/production_code-private-B3261E?style=flat-square)

Momentum **9/10** · Evidence **7/10** · Consequence **High** · Verdict **ACT NOW**

**Control.** The practice is established and one failure can do serious harm. Put it in place today.

Scores are our judgement, not figures from a source.
[How verdicts are set](../README.md#how-verdicts-are-set) · [All 50 trends](../README.md)

## The trend

Enforcement moves outside the agent: the workload runs in a sandbox or microVM, and a layer the agent
cannot talk to decides what processes, files, network routes, and credentials it may touch. NVIDIA
OpenShell, AWS microVM isolation, and IBM sandbox and kill-switch work all point the same way.

## The risk

A guardrail inside the same process is advice, not containment. One injected instruction or compromised
tool turns command execution into host access, credential theft, and unrestricted egress — with the
agent's own logs as the only witness.

## The flow — recipe outline

```mermaid
flowchart LR
    A["PROVISION"] --> B["ISOLATE"] --> C["BROKER"] --> D["MONITOR"] --> E["QUARANTINE"]
```

| Stage | Inputs | Outputs |
|---|---|---|
| Provision | agent identity, task scope, runtime profile | ephemeral sandbox with no standing privilege |
| Isolate | workload, filesystem and network policy | bounded process, memory, and egress envelope |
| Broker | credential or tool request from inside | short-lived, scoped credential — never the raw secret |
| Monitor | syscalls, tool calls, outbound attempts | containment events streamed outside the sandbox |
| Quarantine | policy breach or operator stop | frozen workload, revoked credentials, sealed evidence |

## Public contract

Public contract: [`schemas/policy-decision.schema.json`](../../schemas/policy-decision.schema.json) —
each containment gate decision, including denials. Quarantine and breach events:
[`schemas/audit-log-record.schema.json`](../../schemas/audit-log-record.schema.json).

## Synthetic EXAMPLE decisions

Toy rules, labelled EXAMPLE — the shape of the decision, never the
production logic behind it:

| Scenario (synthetic) | Decision | Why, in the example |
|---|---|---|
| Sandboxed script writes inside its workspace | **ALLOW** | write stays inside the provisioned envelope |
| Agent tries to read a host credential file | **DENY** | credentials are brokered, never present in the sandbox |
| Workload opens a connection to an unlisted host | **DENY** | egress is allowlist-only at the boundary |
| Task asks for a wider filesystem mount | **ESCALATE** | envelope change needs owner approval, recorded |

## Framework & platform mapping

Mapping, not certification:

| Framework / platform | How this trend maps |
|---|---|
| OWASP Agentic Top 10 | command execution and unexpected code execution themes |
| NIST AI RMF | MANAGE — containment as a risk treatment control |
| ISO/IEC 42001 | operational control of the AI system in production |
| NVIDIA NIM / NeMo | sandboxed agent runtime and guardrail placement |
| AWS / GCP / Azure | microVM isolation, workload identity, network policy |
| IBM | sandbox execution and kill-switch control surface |

## Why this verdict

**Consequence if the control is missing: High.** Without containment, one bad action reaches the whole system.

## A source to start with

[gVisor container sandbox](https://github.com/google/gvisor) — Google Open Source. Link checked on 2026-12-23. It supports
the topic; it did not set the score.

## Withheld by design

Named explicitly, revealed nowhere in this repository:

- Sandbox escape detection logic and the signals that trigger quarantine
- Credential-brokering rules — scope derivation, lifetime, and revocation triggers
- Egress allowlist construction and per-task network policy generation
- Cloud tenant runtime configurations for AWS, GCP, and Azure

> **For code, license, or patent terms, contact Ramkumar Bharathan —
> [ramtoo@gmail.com](mailto:ramtoo@gmail.com) · [github.com/ramtoo-cell](https://github.com/ramtoo-cell).**
> All rights reserved. Framework and platform names are mappings and
> integration targets, not certifications or endorsements.
