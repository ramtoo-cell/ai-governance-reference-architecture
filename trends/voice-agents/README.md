# 43 · Voice Agents

![Verdict](https://img.shields.io/badge/verdict-BUILD-B06000?style=flat-square) ![Momentum](https://img.shields.io/badge/momentum-8%2F10-76B900?style=flat-square) ![Evidence](https://img.shields.io/badge/evidence-6%2F10-F9AB00?style=flat-square) ![Consequence](https://img.shields.io/badge/consequence-Medium-5F6368?style=flat-square) ![Production code](https://img.shields.io/badge/production_code-private-B3261E?style=flat-square)

Momentum **8/10** · Evidence **6/10** · Consequence **Medium** · Verdict **BUILD**

**Use.** Plan it into normal work.

Scores are our judgement, not figures from a source.
[How verdicts are set](../README.md#how-verdicts-are-set) · [All 50 trends](../README.md)

## The trend

Agents now answer phones, book, sell, and support by voice at contact-center scale, with interruption, latency, and spoken disclosure as first-class controls. Unique invariant: a voice is never authentication — a familiar-sounding caller, human or synthetic, proves nothing about identity.

## The risk

Unique failure mode: the cloned executive — a synthetic voice that sounds like a leader instructs a help desk or payment team, and the human complies because recognition feels like verification.

## The flow — recipe outline

```mermaid
flowchart LR
    A["DISCLOSE"] --> B["LISTEN"] --> C["VERIFY"] --> D["ACT"] --> E["HANDOFF"]
```

| Stage | Inputs | Outputs |
|---|---|---|
| Disclose | call start, jurisdiction | caller told an AI is speaking, consent captured |
| Listen | speech, interruption, silence | turn-taking that yields to the caller |
| Verify | caller claim, independent factor | identity proven outside the voice channel |
| Act | tool call, spoken confirmation | action read back before it commits |
| Handoff | context, transcript, reason | human receives the full conversation state |

## Public contract

Public contract: [`schemas/audit-log-record.schema.json`](../../schemas/audit-log-record.schema.json) — call events, disclosure, and handoff as auditable records. No audio-bearing contract is published, by design.

## Synthetic EXAMPLE decisions

Toy rules, labelled EXAMPLE — the shape of the decision, never the
production logic behind it:

| Scenario (synthetic) | Decision | Why, in the example |
|---|---|---|
| Caller books an appointment after AI disclosure and read-back | **ALLOW** | consent and confirmation both present |
| Caller asks for a password reset proven only by voice | **DENY** | voice is not an authentication factor |
| Distressed or vulnerable caller detected | **ESCALATE** | human takes over with full context |
| Outbound call with no AI disclosure or consent basis | **DENY** | disclosure is a precondition in the example |

## Framework & platform mapping

Mapping, not certification:

| Framework / platform | How this trend maps |
|---|---|
| OpenAI Realtime / Google Gemini Live | real-time voice models, interruption, and telephony integration |
| NIST AI RMF | MANAGE — impersonation and fraud risk in voice channels |
| OWASP Agentic Top 10 | impersonation and social-engineering themes |
| ISO/IEC 42001 | operational controls for customer-facing AI |
| AWS / GCP / Azure | contact-center and speech services per platform |
| Microsoft | voice and accessibility surfaces in productivity and support |

## Why this verdict

**Consequence if the control is missing: Medium.** Consent and impersonation risks are real; the action itself passes through other gates.

Close call: one point of evidence either way would change this verdict.

## A source to start with

[Building Enterprise Realtime Voice Agents from Scratch: A Technical Tutorial](https://arxiv.org/abs/2603.05413) — arXiv (Qiu et al.). Link checked on 2026-12-23. It supports
the topic; it did not set the score.

## Withheld by design

Named explicitly, revealed nowhere in this repository:

- Voice-fraud detection and caller-verification design
- Disclosure and consent handling per jurisdiction
- Interruption, latency, and turn-taking standards
- Vulnerable-caller detection and handoff rules

> **For code, license, or patent terms, contact Ramkumar Bharathan —
> [ramtoo@gmail.com](mailto:ramtoo@gmail.com) · [github.com/ramtoo-cell](https://github.com/ramtoo-cell).**
> All rights reserved. Framework and platform names are mappings and
> integration targets, not certifications or endorsements.
