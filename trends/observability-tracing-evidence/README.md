# 20 · Observability, Tracing & Audit Evidence

![Verdict](https://img.shields.io/badge/verdict-ACT_NOW-137333?style=flat-square) ![Momentum](https://img.shields.io/badge/momentum-9%2F10-76B900?style=flat-square) ![Evidence](https://img.shields.io/badge/evidence-7%2F10-F9AB00?style=flat-square) ![Consequence](https://img.shields.io/badge/consequence-High-5F6368?style=flat-square) ![Production code](https://img.shields.io/badge/production_code-private-B3261E?style=flat-square)

Momentum **9/10** · Evidence **7/10** · Consequence **High** · Verdict **ACT NOW**

**Control.** The practice is established and one failure can do serious harm. Put it in place today.

Scores are our judgement, not figures from a source.
[How verdicts are set](../README.md#how-verdicts-are-set) · [All 50 trends](../README.md)

## The trend

Every run leaves a reconstructable trail: prompts, inputs, tool calls, model and configuration versions,
decisions including denials, captured at runtime rather than summarised after. Tracing becomes audit
evidence, with telemetry privacy designed in from the start.

## The risk

Without runtime capture, an incident review gets a fluent summary and no facts. Which model version,
which prompt, which tool output steered the act becomes unanswerable — and the telemetry itself, hoarded
carelessly, becomes the next breach.

## The flow — recipe outline

```mermaid
flowchart LR
    A["CAPTURE"] --> B["REDACT"] --> C["CHAIN"] --> D["RETAIN"] --> E["RECONSTRUCT"]
```

| Stage | Inputs | Outputs |
|---|---|---|
| Capture | prompts, inputs, tool calls, versions | runtime trace sealed as events occur |
| Redact | trace content, sensitivity labels | telemetry minimised before storage |
| Chain | events, prior record hash | tamper-evident sequence per run |
| Retain | sealed trace, retention policy | evidence held for the required window |
| Reconstruct | run identifier, reviewer query | full decision path replayed for audit |

## Public contract

Public contract: [`schemas/audit-log-record.schema.json`](../../schemas/audit-log-record.schema.json) —
one tamper-evident record per decision. The reviewer-facing bundle:
[`schemas/evidence-pack.schema.json`](../../schemas/evidence-pack.schema.json).

## Synthetic EXAMPLE decisions

Toy rules, labelled EXAMPLE — the shape of the decision, never the
production logic behind it:

| Scenario (synthetic) | Decision | Why, in the example |
|---|---|---|
| Run trace captured with model and config versions | **ALLOW** | reconstruction is possible end to end |
| Tool call executes without a trace record | **DENY** | unrecorded action is treated as unapproved |
| Trace would store raw secrets from tool output | **DENY** | redaction runs before retention |
| Reviewer requests replay of a denied action | **ESCALATE** | evidence access itself needs approval |

## Framework & platform mapping

Mapping, not certification:

| Framework / platform | How this trend maps |
|---|---|
| NIST AI RMF | GOVERN / MANAGE — accountability through records |
| ISO/IEC 42001 | records, monitoring, and measurement of AI systems |
| OWASP Agentic Top 10 | insufficient logging and monitoring themes |
| AWS / GCP / Azure | trace pipelines, immutable storage, retention policy |
| IBM | governance observability and audit evidence tooling |
| MIT AI Governance Map | monitoring and accountability placement |

## Why this verdict

**Consequence if the control is missing: High.** With no trustworthy record, nobody can show what the agent did.

## A source to start with

[Semantic Conventions for Generative AI](https://github.com/open-telemetry/semantic-conventions-genai) — OpenTelemetry. Link checked on 2026-12-23. It supports
the topic; it did not set the score.

## Withheld by design

Named explicitly, revealed nowhere in this repository:

- Trace capture instrumentation and event schema internals
- Redaction logic for secrets and personal data in telemetry
- Hash-chain sealing, verification, and tamper response procedures
- Retention windows and evidence-access approval routing

> **For code, license, or patent terms, contact Ramkumar Bharathan —
> [ramtoo@gmail.com](mailto:ramtoo@gmail.com) · [github.com/ramtoo-cell](https://github.com/ramtoo-cell).**
> All rights reserved. Framework and platform names are mappings and
> integration targets, not certifications or endorsements.
