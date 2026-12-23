# 41 · Content Provenance, C2PA & Watermarking

![Verdict](https://img.shields.io/badge/verdict-BUILD-B06000?style=flat-square) ![Momentum](https://img.shields.io/badge/momentum-8%2F10-76B900?style=flat-square) ![Evidence](https://img.shields.io/badge/evidence-6%2F10-F9AB00?style=flat-square) ![Consequence](https://img.shields.io/badge/consequence-Medium-5F6368?style=flat-square) ![Production code](https://img.shields.io/badge/production_code-private-B3261E?style=flat-square)

Momentum **8/10** · Evidence **6/10** · Consequence **Medium** · Verdict **BUILD**

**Control.** Plan it into normal work.

Scores are our judgement, not figures from a source.
[How verdicts are set](../README.md#how-verdicts-are-set) · [All 50 trends](../README.md)

## The trend

Agent-generated media needs an origin story that travels with it: signed provenance metadata plus durable watermarking, so platforms and people can tell what was made by AI and how it was edited. Unique invariant: provenance is a signed claim about origin, never a claim that the content is true — and missing provenance proves nothing either way.

## The risk

Unique failure mode: the stripped credential — metadata is removed by a screenshot or re-upload, and downstream systems treat unmarked synthetic media as camera-original.

## The flow — recipe outline

```mermaid
flowchart LR
    A["SIGN"] --> B["WATERMARK"] --> C["PUBLISH"] --> D["VERIFY"] --> E["DECIDE"]
```

| Stage | Inputs | Outputs |
|---|---|---|
| Sign | generated asset, generator identity | signed provenance record attached |
| Watermark | asset, durable signal | invisible mark survives common transforms |
| Publish | asset, platform | provenance preserved through distribution |
| Verify | asset, credentials, watermark | origin and edit history surfaced |
| Decide | verification result, context | label, trust, or escalate with reasons |

## Public contract

Public contract: none published for provenance records — the interoperable contract is the external C2PA standard itself, and inventing a parallel shape would fragment verification. Gate decisions still use [`schemas/policy-decision.schema.json`](../../schemas/policy-decision.schema.json).

## Synthetic EXAMPLE decisions

Toy rules, labelled EXAMPLE — the shape of the decision, never the
production logic behind it:

| Scenario (synthetic) | Decision | Why, in the example |
|---|---|---|
| Image carries valid signed credentials and watermark | **ALLOW** | origin claim verifies end to end |
| Asset claims human origin but watermark says AI-generated | **DENY** | signals contradict the claim |
| No provenance signal found on suspect media | **ESCALATE** | absence is inconclusive, human review decides |
| Edited asset preserves its edit-history chain | **ALLOW** | provenance survived transformation |

## Framework & platform mapping

Mapping, not certification:

| Framework / platform | How this trend maps |
|---|---|
| C2PA | open technical standard for content credentials and signing |
| OpenAI / Google Gemini | C2PA conformance plus SynthID watermarking and verification tools |
| Anthropic / Microsoft | provenance marking in generated files and productivity content |
| NIST AI RMF | MANAGE — synthetic-content risk and transparency |
| ISO/IEC 42001 | transparency within the AI management system |
| AWS / GCP / Azure | media pipelines that preserve or strip metadata |

## Why this verdict

**Consequence if the control is missing: Medium.** Missing labels let fakes spread and can breach a labelling duty, but labels can be added.

Close call: one point of evidence either way would change this verdict.

## A source to start with

[C2PA Specifications 2.5](https://spec.c2pa.org/specifications/specifications/2.5/index.html) — Coalition for Content Provenance and Authenticity. Link checked on 2026-12-23. It supports
the topic; it did not set the score.

## Withheld by design

Named explicitly, revealed nowhere in this repository:

- Signal-combination logic when credentials and watermark disagree
- Verification standards per distribution channel
- Stripped-provenance handling per platform
- Label wording and placement standards

> **For code, license, or patent terms, contact Ramkumar Bharathan —
> [ramtoo@gmail.com](mailto:ramtoo@gmail.com) · [github.com/ramtoo-cell](https://github.com/ramtoo-cell).**
> All rights reserved. Framework and platform names are mappings and
> integration targets, not certifications or endorsements.
