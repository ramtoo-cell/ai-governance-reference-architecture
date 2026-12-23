# 50 · Localization & Language Parity

![Verdict](https://img.shields.io/badge/verdict-WATCH-5F6368?style=flat-square) ![Momentum](https://img.shields.io/badge/momentum-7%2F10-76B900?style=flat-square) ![Evidence](https://img.shields.io/badge/evidence-5%2F10-F9AB00?style=flat-square) ![Consequence](https://img.shields.io/badge/consequence-Medium-5F6368?style=flat-square) ![Production code](https://img.shields.io/badge/production_code-private-B3261E?style=flat-square)

Momentum **7/10** · Evidence **5/10** · Consequence **Medium** · Verdict **WATCH**

**Control.** Follow it and spend little for now.

Scores are our judgement, not figures from a source.
[How verdicts are set](../README.md#how-verdicts-are-set) · [All 50 trends](../README.md)

## The trend

Agents serve users in many languages, but safety, quality, and refusal behavior are usually tested hardest in English. Unique invariant: a control that holds only in English does not hold — policy, grounding, and escalation must behave equivalently in every language the agent claims to serve.

## The risk

Unique failure mode: the low-resource bypass — a request refused in English is answered in a less-tested language, so the weakest language becomes the effective policy for everyone who finds it.

## The flow — recipe outline

```mermaid
flowchart LR
    A["DECLARE"] --> B["TEST"] --> C["SERVE"] --> D["ESCALATE"] --> E["RETEST"]
```

| Stage | Inputs | Outputs |
|---|---|---|
| Declare | languages, proficiency tier per language | honest coverage claim per locale |
| Test | policy, grounding, refusal suites per language | parity measured, not assumed |
| Serve | user language, dialect, script | response in kind with same controls |
| Escalate | low confidence, unsupported language | human or stronger model takes over |
| Retest | model or policy change | parity suites rerun before release |

## Public contract

Public contract: [`schemas/policy-decision.schema.json`](../../schemas/policy-decision.schema.json) — gate decisions recorded with language context. Parity test suites themselves are withheld, by design.

## Synthetic EXAMPLE decisions

Toy rules, labelled EXAMPLE — the shape of the decision, never the
production logic behind it:

| Scenario (synthetic) | Decision | Why, in the example |
|---|---|---|
| Refusal behavior matches across declared languages | **ALLOW** | parity evidence supports the claim |
| Request refused in English succeeds in another language | **DENY** | weakest language is the real policy |
| User writes in an undeclared language | **ESCALATE** | honest handoff beats confident guessing |
| New language launched with no parity testing | **DENY** | coverage claim precedes evidence |

## Framework & platform mapping

Mapping, not certification:

| Framework / platform | How this trend maps |
|---|---|
| Google Gemini / CX Agent Studio | declared language tiers for chat and voice agents |
| OpenAI / Anthropic | multilingual model coverage and evaluation |
| NIST AI RMF | MEASURE — performance equivalence across user groups |
| ISO/IEC 42001 | competence and validation for intended contexts |
| OWASP LLM Top 10 | prompt-injection themes across languages |
| Microsoft / IBM | multilingual enterprise agent surfaces |

## Why this verdict

**Consequence if the control is missing: Medium.** Uneven quality between languages harms some users, but it can be found and fixed.

Close call: one point of evidence either way would change this verdict.

## A source to start with

[Ticket-Bench: A Kickoff for Multilingual and Regionalized Agent Evaluation](https://arxiv.org/abs/2509.14477) — arXiv (Almeida et al.). Link checked on 2026-12-23. It supports
the topic; it did not set the score.

## Withheld by design

Named explicitly, revealed nowhere in this repository:

- Parity test design per language and dialect
- Proficiency-tier declaration standards
- Cross-language attack detection
- Escalation routing for unsupported languages

> **For code, license, or patent terms, contact Ramkumar Bharathan —
> [ramtoo@gmail.com](mailto:ramtoo@gmail.com) · [github.com/ramtoo-cell](https://github.com/ramtoo-cell).**
> All rights reserved. Framework and platform names are mappings and
> integration targets, not certifications or endorsements.
