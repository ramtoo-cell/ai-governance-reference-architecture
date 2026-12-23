# 49 · Accessibility Agents

![Verdict](https://img.shields.io/badge/verdict-BUILD-B06000?style=flat-square) ![Momentum](https://img.shields.io/badge/momentum-7%2F10-76B900?style=flat-square) ![Evidence](https://img.shields.io/badge/evidence-7%2F10-F9AB00?style=flat-square) ![Consequence](https://img.shields.io/badge/consequence-Medium-5F6368?style=flat-square) ![Production code](https://img.shields.io/badge/production_code-private-B3261E?style=flat-square)

Momentum **7/10** · Evidence **7/10** · Consequence **Medium** · Verdict **BUILD**

**Use.** Plan it into normal work.

Scores are our judgement, not figures from a source.
[How verdicts are set](../README.md#how-verdicts-are-set) · [All 50 trends](../README.md)

## The trend

Agents that describe scenes, caption speech, and operate interfaces for disabled users carry a distinct duty: the user often cannot independently check the output. Unique invariant: when the user cannot verify, the agent must signal uncertainty and keep a human fallback one step away — confidence is not a substitute for correctness.

## The risk

Unique failure mode: the confident misdescription — a blind user is told a doorway is clear or a label says one thing when it says another, and acts on it with no way to cross-check.

## The flow — recipe outline

```mermaid
flowchart LR
    A["PERCEIVE"] --> B["DESCRIBE"] --> C["ACT"] --> D["FALLBACK"] --> E["IMPROVE"]
```

| Stage | Inputs | Outputs |
|---|---|---|
| Perceive | scene, speech, document, interface | input captured with user consent |
| Describe | content, uncertainty, alternatives | output that names what it is unsure of |
| Act | user instruction, confirmation | interface actions confirmed before committing |
| Fallback | low confidence, high stakes | human helper joined with context |
| Improve | corrections, representative data | accuracy measured with the community served |

## Public contract

Public contract: [`schemas/audit-log-record.schema.json`](../../schemas/audit-log-record.schema.json) — assistance events and fallback records. No content-bearing contract is published, by design.

## Synthetic EXAMPLE decisions

Toy rules, labelled EXAMPLE — the shape of the decision, never the
production logic behind it:

| Scenario (synthetic) | Decision | Why, in the example |
|---|---|---|
| Scene described with uncertainty named on the unclear part | **ALLOW** | user can judge what to trust |
| Medication label read with low confidence and no warning | **DENY** | high stakes plus hidden uncertainty |
| User asks for a human helper mid-task | **ESCALATE** | fallback is immediate, context carried over |
| Training data excludes disability objects and speech patterns | **DENY** | unrepresentative data fails the served community |

## Framework & platform mapping

Mapping, not certification:

| Framework / platform | How this trend maps |
|---|---|
| Microsoft Accessibility / Be My Eyes | disability-representative data and scene-description assistance |
| OpenAI / Google Gemini | vision and speech models used in accessibility products |
| NIST AI RMF | MAP — impact on people who cannot verify outputs |
| ISO/IEC 42001 | inclusiveness within the AI management system |
| OWASP Agentic Top 10 | over-reliance and impersonation themes |
| AWS / GCP / Azure | speech, vision, and captioning services per platform |

## Why this verdict

**Consequence if the control is missing: Medium.** Exclusion is a real harm and often a legal one, but it can be found and put right.

Evidence was 5 before the 2026-12-23 review. WCAG 2.2 is a formal W3C standard.

## A source to start with

[Web Content Accessibility Guidelines (WCAG) 2.2](https://www.w3.org/TR/WCAG22/) — W3C. Link checked on 2026-12-23. It supports
the topic; it did not set the score.

## Withheld by design

Named explicitly, revealed nowhere in this repository:

- Uncertainty signalling standards per task type
- Human-fallback design and context handoff
- Representative-data requirements and community testing
- Accuracy measurement with disabled users

> **For code, license, or patent terms, contact Ramkumar Bharathan —
> [ramtoo@gmail.com](mailto:ramtoo@gmail.com) · [github.com/ramtoo-cell](https://github.com/ramtoo-cell).**
> All rights reserved. Framework and platform names are mappings and
> integration targets, not certifications or endorsements.
