# 28 · Coding & Computer-Use Agents

![Verdict](https://img.shields.io/badge/verdict-BUILD-B06000?style=flat-square) ![Momentum](https://img.shields.io/badge/momentum-9%2F10-76B900?style=flat-square) ![Evidence](https://img.shields.io/badge/evidence-6%2F10-F9AB00?style=flat-square) ![Production code](https://img.shields.io/badge/production_code-private-B3261E?style=flat-square)

Momentum **9/10** · Evidence **6/10** · Verdict **BUILD** — our scoring from a
December 2026 source scan across vendor, standards, and analyst/auditor
publications — not source numbers. Gap between momentum and evidence is hype
risk. [All 34 trends](../README.md)

## The trend

Coding and computer-use agents execute on the real surface: shell commands, filesystem edits, repository changes, and GUI actions in live applications. Productivity is proven; the control surface around unmonitored edits and generated-code provenance is still being built.

## The risk

One session can delete files, leak secrets from a repository, or ship code nobody reviewed, while approval fatigue turns human checkpoints into rubber stamps. When generated code later fails, provenance — who or what wrote it, under what review — is often unrecoverable.

## The flow — recipe outline

```mermaid
flowchart LR
    A["SANDBOX"] --> B["PLAN"] --> C["APPROVE"] --> D["EXECUTE"] --> E["ATTEST"]
```

| Stage | Inputs | Outputs |
|---|---|---|
| Sandbox | repository snapshot, network and tool limits | isolated workspace the agent cannot escape |
| Plan | task, codebase context, intended diff | proposed change with tests named up front |
| Approve | diff, command list, risk signals | human decision recorded before execution |
| Execute | approved plan, shell and GUI actions | logged actions inside the sandbox bounds |
| Attest | diff, test results, review record | provenance record for the generated code |

## Public contract

Public contract: [`schemas/audit-log-record.schema.json`](../../schemas/audit-log-record.schema.json) — the shape for shell, file, and GUI action records. Decision records: [`schemas/policy-decision.schema.json`](../../schemas/policy-decision.schema.json) for approve, deny, and escalate at the execution gate.

## Synthetic EXAMPLE decisions

Toy rules, labelled EXAMPLE — the shape of the decision, never the production
logic behind it:

| Scenario (synthetic) | Decision | Why, in the example |
|---|---|---|
| Agent edits a test file inside its sandbox | **ALLOW** | isolated workspace, change is reviewable |
| Force push to a protected branch is attempted | **DENY** | branch protection is not agent-overridable |
| Agent wants to install an unknown package | **ESCALATE** | supply-chain review before execution |
| GUI agent submits a form outside its task | **DENY** | action outside the approved plan |

## Framework & platform mapping

Mapping, not certification:

| Framework / platform | How this trend maps |
|---|---|
| NIST AI RMF | MANAGE — execution risk treatment and monitoring |
| OWASP Agentic Top 10 | tool misuse and unexpected code execution themes |
| MITRE ATLAS | adversarial techniques against coding and GUI agents |
| Anthropic / OpenAI | coding and computer-use agent surfaces |
| AWS / GCP / Azure | sandboxed execution and ephemeral environments |
| ISO/IEC 42001 | AI management system — change and release control |

## Withheld by design

Named explicitly, revealed nowhere in this repository:

- Command and tool allowlist logic for each environment
- Diff risk scoring that routes changes to deeper review
- Approval design that resists fatigue and rubber-stamping
- Provenance attestation rules for generated code

> **For code, license, or patent terms, contact Ramkumar Bharathan —
> [ramtoo@gmail.com](mailto:ramtoo@gmail.com) · [github.com/ramtoo-cell](https://github.com/ramtoo-cell).**
> All rights reserved. Framework and platform names are mappings and
> integration targets, not certifications or endorsements.
