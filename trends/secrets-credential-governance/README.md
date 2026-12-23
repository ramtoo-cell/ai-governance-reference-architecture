# 35 · Secrets & Credential Governance

![Verdict](https://img.shields.io/badge/verdict-ACT_NOW-137333?style=flat-square) ![Momentum](https://img.shields.io/badge/momentum-8%2F10-76B900?style=flat-square) ![Evidence](https://img.shields.io/badge/evidence-7%2F10-F9AB00?style=flat-square) ![Consequence](https://img.shields.io/badge/consequence-High-5F6368?style=flat-square) ![Production code](https://img.shields.io/badge/production_code-private-B3261E?style=flat-square)

Momentum **8/10** · Evidence **7/10** · Consequence **High** · Verdict **ACT NOW**

**Control.** The practice is established and one failure can do serious harm. Put it in place today.

Scores are our judgement, not figures from a source.
[How verdicts are set](../README.md#how-verdicts-are-set) · [All 50 trends](../README.md)

## The trend

Agents call tools that need keys, tokens, and passwords, so credential handling becomes an agent control family of its own: vaulted, short-lived, per-tool secrets injected at execution time, never shown to the model. Unique invariant: the model can request an action but can never read, repeat, or carry away the credential that authorizes it.

## The risk

Unique failure mode: a secret pasted into a prompt, tool result, or trace becomes model-visible text that can be quoted back, logged, or exfiltrated by injection — one leaked master key silently unlocks every tool the agent touches.

## The flow — recipe outline

```mermaid
flowchart LR
    A["VAULT"] --> B["SCOPE"] --> C["INJECT"] --> D["ROTATE"] --> E["REVOKE"]
```

| Stage | Inputs | Outputs |
|---|---|---|
| Vault | secret, owner, purpose | centrally stored, access-logged credential |
| Scope | agent, tool, task | narrowest credential for that one tool |
| Inject | approved tool call | credential added outside model context |
| Rotate | age, suspicion, owner change | new credential live, old one dying |
| Revoke | incident, retirement, leak signal | credential refused everywhere, evidence sealed |

## Public contract

Public contract: [`schemas/policy-decision.schema.json`](../../schemas/policy-decision.schema.json) — the gate decision for each credentialed tool call, including refusals. No secret-bearing contract is published, by design.

## Synthetic EXAMPLE decisions

Toy rules, labelled EXAMPLE — the shape of the decision, never the
production logic behind it:

| Scenario (synthetic) | Decision | Why, in the example |
|---|---|---|
| Tool broker injects a short-lived credential the model never sees | **ALLOW** | secret stays outside model context |
| Agent asks for the raw API key to pass to a tool itself | **DENY** | model-visible secrets are forbidden in the example |
| One shared master key is offered for every tool | **DENY** | blast radius spans the whole fleet |
| Suspected leak of a tool credential | **ESCALATE** | owner rotates and revokes before work resumes |

## Framework & platform mapping

Mapping, not certification:

| Framework / platform | How this trend maps |
|---|---|
| OWASP Secrets Management Cheat Sheet | centralize, least privilege, dynamic secrets, automated rotation, audit |
| OWASP Agentic Top 10 | identity and privilege-abuse themes |
| NIST AI RMF | MANAGE — credential lifecycle as operational risk |
| ISO/IEC 42001 | AI management system — access and resource controls |
| AWS / GCP / Azure | managed secret stores, workload identity, key vaults |
| Microsoft Entra / Agent 365 | agent identity bound to credential issuance |

## Why this verdict

**Consequence if the control is missing: High.** A leaked key gives an attacker everything the agent could do.

Overlaps with: [Agent Identity](../agent-identity/README.md), [Delegation Chains & Authority Attenuation](../delegation-chains-authority/README.md).

## A source to start with

[Secrets Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html) — OWASP. Link checked on 2026-12-23. It supports
the topic; it did not set the score.

## Withheld by design

Named explicitly, revealed nowhere in this repository:

- Secret-injection broker design and redaction logic
- Rotation triggers and overlap handling per provider
- Leak detection in prompts, traces, and tool results
- Cloud tenant vault configurations

> **For code, license, or patent terms, contact Ramkumar Bharathan —
> [ramtoo@gmail.com](mailto:ramtoo@gmail.com) · [github.com/ramtoo-cell](https://github.com/ramtoo-cell).**
> All rights reserved. Framework and platform names are mappings and
> integration targets, not certifications or endorsements.
