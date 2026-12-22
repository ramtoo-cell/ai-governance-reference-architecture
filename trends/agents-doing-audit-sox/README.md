# 5 · Agents Doing Audit & SOX Work

![Verdict](https://img.shields.io/badge/verdict-PILOT_ONLY-B06000?style=flat-square) ![Momentum](https://img.shields.io/badge/momentum-8%2F10-76B900?style=flat-square) ![Evidence](https://img.shields.io/badge/evidence-3%2F10-F9AB00?style=flat-square) ![Production code](https://img.shields.io/badge/production_code-private-B3261E?style=flat-square)

Momentum **8/10** · Evidence **3/10** · Verdict **PILOT ONLY** — our
scoring from a 16-video scan of 2027 AI-agent trends, not source numbers.
Gap between momentum and evidence is hype risk. [All 12 trends](../README.md)

## The trend

Agents start performing audit procedures: evidence gathering, control testing, SOX walkthrough support. Vendor claims of large efficiency gains are ahead of independent evidence — pilot, measure, then scale.

## The risk

An agent that both performs and evidences a control destroys segregation of duties. Fluent summaries can hide missing evidence, and SOX reliance on untested agent work is an audit finding waiting to happen.

## The flow — recipe outline

```mermaid
flowchart LR
    A["SCOPE"] --> B["GATHER"] --> C["TEST"] --> D["REVIEW"] --> E["RELY"]
```

| Stage | Inputs | Outputs |
|---|---|---|
| Scope | control, period, evidence standard | bounded audit task |
| Gather | source systems, documents | evidence with provenance |
| Test | control attributes | exceptions, each cited to source |
| Review | human auditor, full trail | accept / reject / re-perform |
| Rely | reviewed evidence pack | SOX-ready documentation |

## Public contract

Public contract: [`schemas/evidence-pack.schema.json`](../../schemas/evidence-pack.schema.json) — the pack a human auditor reviews. Summary-only review is rejected by design; logs and tool calls travel with the pack.

## Synthetic EXAMPLE decisions

Toy rules, labelled EXAMPLE — the shape of the decision, never the
production logic behind it:

| Scenario (synthetic) | Decision | Why, in the example |
|---|---|---|
| Agent gathers evidence, cites every source | **ALLOW** | provenance complete, human reviews |
| Agent summarises without source citations | **ESCALATE** | summary-only evidence is not reviewable |
| Agent proposes marking its own control effective | **DENY** | preparer is never the approver |
| Evidence period does not match control period | **DENY** | period mismatch fails the test |

## Framework & platform mapping

Mapping, not certification:

| Framework / platform | How this trend maps |
|---|---|
| NIST AI RMF | MEASURE / MANAGE — validity and oversight |
| ISO/IEC 42001 | monitoring, measurement, internal audit |
| OWASP LLM Top 10 | overreliance and misinformation themes |
| Microsoft Agent 365 | agent oversight in the admin plane |
| AWS / GCP / Azure | evidence collection and retention |
| IBM | audit and governance workflow framing |

## Withheld by design

Named explicitly, revealed nowhere in this repository:

- SOX evidence-sufficiency scoring and reliance criteria
- Segregation-of-duties enforcement logic for agent preparers
- Exception-triage and materiality heuristics
- Production audit test corpus and expected-result logic

> **For code, license, or patent terms, contact Ramkumar Bharathan —
> [ramtoo@gmail.com](mailto:ramtoo@gmail.com) · [github.com/ramtoo-cell](https://github.com/ramtoo-cell).**
> All rights reserved. Framework and platform names are mappings and
> integration targets, not certifications or endorsements.
