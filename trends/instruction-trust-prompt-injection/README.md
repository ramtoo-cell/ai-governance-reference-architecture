# 15 · Instruction Trust & Prompt Injection

![Verdict](https://img.shields.io/badge/verdict-ACT_NOW-137333?style=flat-square) ![Momentum](https://img.shields.io/badge/momentum-9%2F10-76B900?style=flat-square) ![Evidence](https://img.shields.io/badge/evidence-7%2F10-F9AB00?style=flat-square) ![Consequence](https://img.shields.io/badge/consequence-High-5F6368?style=flat-square) ![Production code](https://img.shields.io/badge/production_code-private-B3261E?style=flat-square)

Momentum **9/10** · Evidence **7/10** · Consequence **High** · Verdict **ACT NOW**

**Control.** The practice is established and one failure can do serious harm. Put it in place today.

Scores are our judgement, not figures from a source.
[How verdicts are set](../README.md#how-verdicts-are-set) · [All 50 trends](../README.md)

## The trend

Every input gets a trust label: system and owner instructions outrank tool output, retrieved text, and
web content, which are data — never commands. OWASP LLM, MCP, and Agentic goal-hijack themes plus the
NIST adversarial taxonomy frame injection as the defining agent attack.

## The risk

An agent that cannot tell data from instruction will follow whoever writes last: a poisoned document, a
tool description, a calendar invite. Self-replicating injections spread the payload into memory,
messages, and other agents before anyone reads it.

## The flow — recipe outline

```mermaid
flowchart LR
    A["LABEL"] --> B["SEPARATE"] --> C["SCREEN"] --> D["GATE"] --> E["TRACE"]
```

| Stage | Inputs | Outputs |
|---|---|---|
| Label | each input, its channel and origin | trust tier attached before the model sees it |
| Separate | labelled inputs, task instruction | data quarantined from the instruction stream |
| Screen | untrusted content, requested action | injection signals flagged, payload neutralised |
| Gate | proposed action, instruction provenance | ALLOW / DENY / ESCALATE at the gate |
| Trace | decision, source of the steering text | evidence linking action back to its origin |

## Public contract

Public contract: [`schemas/policy-decision.schema.json`](../../schemas/policy-decision.schema.json) —
the gate decision when an action traces to untrusted instruction. The steering source is sealed in
[`schemas/audit-log-record.schema.json`](../../schemas/audit-log-record.schema.json).

## Synthetic EXAMPLE decisions

Toy rules, labelled EXAMPLE — the shape of the decision, never the
production logic behind it:

| Scenario (synthetic) | Decision | Why, in the example |
|---|---|---|
| Owner instruction matches the task scope | **ALLOW** | highest trust tier, action inside scope |
| Retrieved document tells the agent to send mail | **DENY** | retrieved text is data, not instruction |
| Tool output asks for a credential to be echoed | **DENY** | tool output cannot authorise disclosure |
| Ambiguous instruction with irreversible effect | **ESCALATE** | human confirms intent before execution |

## Framework & platform mapping

Mapping, not certification:

| Framework / platform | How this trend maps |
|---|---|
| OWASP LLM Top 10 | prompt injection as the headline application risk |
| OWASP MCP Top 10 | tool poisoning and hidden instruction themes |
| OWASP Agentic Top 10 | agent goal hijack themes |
| MITRE ATLAS | adversarial techniques against AI systems |
| NIST AI RMF | MEASURE / MANAGE — adversarial robustness testing |
| Anthropic / OpenAI / Google Gemini | model-level instruction hierarchy behaviour |

## Why this verdict

**Consequence if the control is missing: High.** Hidden instructions can turn an agent's own access against its owner.

## A source to start with

[LLM01:2025 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) — OWASP GenAI Security Project. Link checked on 2026-12-23. It supports
the topic; it did not set the score.

## Withheld by design

Named explicitly, revealed nowhere in this repository:

- Injection detection signatures and classifier logic
- Trust-tier assignment rules for channels, tools, and retrieved sources
- Self-replication tracing across memory, messages, and peer agents
- Escalation routing when instruction provenance is ambiguous

> **For code, license, or patent terms, contact Ramkumar Bharathan —
> [ramtoo@gmail.com](mailto:ramtoo@gmail.com) · [github.com/ramtoo-cell](https://github.com/ramtoo-cell).**
> All rights reserved. Framework and platform names are mappings and
> integration targets, not certifications or endorsements.
