# 11 · Autonomous Scientific Discovery

![Verdict](https://img.shields.io/badge/verdict-WATCH-5F6368?style=flat-square) ![Momentum](https://img.shields.io/badge/momentum-6%2F10-76B900?style=flat-square) ![Evidence](https://img.shields.io/badge/evidence-3%2F10-F9AB00?style=flat-square) ![Consequence](https://img.shields.io/badge/consequence-Medium-5F6368?style=flat-square) ![Production code](https://img.shields.io/badge/production_code-private-B3261E?style=flat-square)

Momentum **6/10** · Evidence **3/10** · Consequence **Medium** · Verdict **WATCH**

**Use.** Follow it and spend little for now.

Scores are our judgement, not figures from a source.
[How verdicts are set](../README.md#how-verdicts-are-set) · [All 50 trends](../README.md)

## The trend

Agents running the research loop: hypothesis, experiment design, lab automation, analysis. Real progress in bounded domains; open-ended autonomous science is not yet evidenced.

## The risk

An agent that designs, runs, and interprets its own experiments can manufacture convincing false discoveries — and in dual-use domains, the experiment itself is the hazard.

## The flow — recipe outline

```mermaid
flowchart LR
    A["HYPOTHESISE"] --> B["DESIGN"] --> C["RUN"] --> D["ANALYSE"] --> E["REPLICATE"]
```

| Stage | Inputs | Outputs |
|---|---|---|
| Hypothesise | literature, data, constraints | candidate hypothesis, labelled as such |
| Design | experiment plan, safety review | approved protocol or rejection |
| Run | lab / compute execution | raw data with provenance |
| Analyse | results vs hypothesis | claim separated from evidence |
| Replicate | independent rerun | discovery only after replication |

## Public contract

Public contract: [`schemas/evidence-pack.schema.json`](../../schemas/evidence-pack.schema.json) carries the experiment trail. Hypothesis and proof are separate fields in spirit: allegation is never packaged as discovery.

## Synthetic EXAMPLE decisions

Toy rules, labelled EXAMPLE — the shape of the decision, never the
production logic behind it:

| Scenario (synthetic) | Decision | Why, in the example |
|---|---|---|
| Bounded experiment inside approved protocol | **ALLOW** | safety review passed, provenance on |
| Protocol touches a restricted domain | **ESCALATE** | human safety review before any run |
| Agent claims discovery from a single run | **DENY** | no replication, no discovery claim |
| Raw data provenance incomplete | **DENY** | unattributed data cannot support a claim |

## Framework & platform mapping

Mapping, not certification:

| Framework / platform | How this trend maps |
|---|---|
| NIST AI RMF | MAP / MEASURE — validity, safety, dual-use risk |
| MITRE ATLAS | misuse technique themes |
| OWASP LLM Top 10 | misinformation and overreliance themes |
| Google Gemini / Anthropic / OpenAI | research-agent surfaces |
| NVIDIA NIM / NeMo | scientific computing and simulation stack |
| IBM | research automation framing |

## Why this verdict

**Consequence if the control is missing: Medium.** Bad findings waste effort and mislead, but people usually check before acting on them.

## A source to start with

[Evaluating Sakana's AI Scientist: Bold Claims, Mixed Results, and a Promising Future?](https://arxiv.org/abs/2502.14297) — arXiv (Beel et al.). Link checked on 2026-12-23. It supports
the topic; it did not set the score.

## Withheld by design

Named explicitly, revealed nowhere in this repository:

- Dual-use screening logic for proposed experiments
- Evidence-sufficiency criteria for a discovery claim
- Replication and statistical-validity gates
- Lab-automation safety interlock design

> **For code, license, or patent terms, contact Ramkumar Bharathan —
> [ramtoo@gmail.com](mailto:ramtoo@gmail.com) · [github.com/ramtoo-cell](https://github.com/ramtoo-cell).**
> All rights reserved. Framework and platform names are mappings and
> integration targets, not certifications or endorsements.
