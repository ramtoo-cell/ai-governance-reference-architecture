# 2 · MCP & Tool Security

![Verdict](https://img.shields.io/badge/verdict-ACT_NOW-137333?style=flat-square) ![Momentum](https://img.shields.io/badge/momentum-9%2F10-76B900?style=flat-square) ![Evidence](https://img.shields.io/badge/evidence-6%2F10-F9AB00?style=flat-square) ![Production code](https://img.shields.io/badge/production_code-private-B3261E?style=flat-square)

Momentum **9/10** · Evidence **6/10** · Verdict **ACT NOW** — our
scoring from a 16-video scan of 2027 AI-agent trends, not source numbers.
Gap between momentum and evidence is hype risk. [All 34 trends](../README.md)

## The trend

The Model Context Protocol turns every tool server into an attack surface: poisoned tool descriptions, excessive privilege, secret leakage through context. Tool access is where agents actually touch the world.

## The risk

A compromised or malicious MCP server can steer the agent, exfiltrate data through tool arguments, or hide instructions in tool metadata the human never sees.

## The flow — recipe outline

```mermaid
flowchart LR
    A["REGISTER"] --> B["SCAN"] --> C["GATE"] --> D["SANDBOX"] --> E["EVIDENCE"]
```

| Stage | Inputs | Outputs |
|---|---|---|
| Register | MCP server, tool manifest | allowlisted server and tool set |
| Scan | tool descriptions, schemas | poisoning / injection findings |
| Gate | tool call + arguments | ALLOW / DENY / ESCALATE before execution |
| Sandbox | allowed call | isolated execution, secret isolation |
| Evidence | every call, including denials | hash-chained log, evidence pack |

## Public contract

Public contracts: [`schemas/policy-decision.schema.json`](../../schemas/policy-decision.schema.json) for each gated call, [`schemas/audit-log-record.schema.json`](../../schemas/audit-log-record.schema.json) for the trail.

## Synthetic EXAMPLE decisions

Toy rules, labelled EXAMPLE — the shape of the decision, never the
production logic behind it:

| Scenario (synthetic) | Decision | Why, in the example |
|---|---|---|
| Allowlisted read tool, in-scope arguments | **ALLOW** | server and tool both registered |
| Tool description contains hidden instructions | **DENY** | scanner flags poisoned metadata |
| Call would send a secret as an argument | **DENY** | secrets never enter tool arguments |
| New MCP server appears mid-run | **ESCALATE** | unregistered servers need human approval |

## Framework & platform mapping

Mapping, not certification:

| Framework / platform | How this trend maps |
|---|---|
| OWASP MCP Top 10 | tool poisoning, excessive privilege, secret exposure themes |
| OWASP LLM Top 10 | prompt injection and excessive agency themes |
| MITRE ATLAS | adversarial techniques against AI systems |
| NIST AI RMF | MAP / MANAGE — third-party and tool risk |
| Anthropic / OpenAI / Google Gemini | MCP clients and tool-use surfaces |
| AWS / GCP / Azure | sandboxing, egress control, secret management |

## Withheld by design

Named explicitly, revealed nowhere in this repository:

- MCP scanner signatures — publishing them teaches evasion
- Tool-manifest trust scoring and change-detection logic
- Argument-inspection rules for secret and data-loss patterns
- Production allowlist policy logic and approval routing

> **For code, license, or patent terms, contact Ramkumar Bharathan —
> [ramtoo@gmail.com](mailto:ramtoo@gmail.com) · [github.com/ramtoo-cell](https://github.com/ramtoo-cell).**
> All rights reserved. Framework and platform names are mappings and
> integration targets, not certifications or endorsements.
