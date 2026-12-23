# The 50 AI-Agent Trends of 2027 — Control Catalog

Copyright © 2026 Ramkumar Bharathan. All rights reserved. See
[`../LICENSE`](../LICENSE) and [`../NOTICE.md`](../NOTICE.md).

Fifty trends and control families, each with the same treatment:
the flow outline, the public contract, a synthetic EXAMPLE decision
table, framework and platform mappings — and the production logic named
as withheld, never revealed. The recipe outline is public; the main
recipe is not.

## How verdicts are set

Each trend is either a **Use** (something agents do) or a **Control**
(something that keeps agents safe), and gets three inputs.

**Momentum (0–10):** how much attention and spending it is getting.

**Evidence (0–10):** how much public, checkable support there is that it is
real and in use.

| Evidence | What it takes |
|---|---|
| 8–10 | Enacted law, a ratified standard, or broad production use for agents |
| 6–7 | A standard, official guidance or shipping products cover it, with gaps for agents |
| 3–5 | Research, drafts or early products |
| 0–2 | Mostly an idea |

**Consequence:** what one failure can do if the control is missing.

| Consequence | What it means |
|---|---|
| High | One failure can by itself lose or expose data, move money wrongly, commit a legal breach that cannot be put right, hurt someone, take any other step that cannot be undone, or leave no trustworthy record of what the agent did |
| Medium | Real harm that is bounded, builds slowly, or can be put right |
| Low | Mostly missed value or added cost |

The verdict follows from evidence and consequence, with no exceptions:

| | Evidence 6 or more | Evidence 5 or less |
|---|---|---|
| **High** | **ACT NOW** | **CONTROL FIRST** |
| **Medium** | **BUILD** | **WATCH** |
| **Low** | **WATCH** | **WATCH** |

- **ACT NOW** — for a Use, put limits on it today. For a Control, put it in
  place today.
- **CONTROL FIRST** — for a Use, small pilots only, with a named human
  signing. For a Control, it is not settled yet: use a manual safeguard, and
  do not scale agents that depend on it.
- **BUILD** — plan it into normal work.
- **WATCH** — follow it and spend little for now.

**Momentum never changes a verdict.** Attention is not proof. Where
momentum leads evidence by four or more, the row is marked *hype*. Where
one point of evidence would change the verdict, it is marked *close call*.

<!-- counts -->
**ACT NOW** 17 · **CONTROL FIRST** 7 · **BUILD** 11 · **WATCH** 15

26 of 50 are close calls: one point of evidence would change the verdict.
<!-- /counts -->

<!-- table -->
| # | Trend | Kind | Momentum | Evidence | Consequence | Verdict |
|---|---|---|---|---|---|---|
| 1 | [Agent Identity](agent-identity/README.md) | Control | 9 | 8 | High | **ACT NOW** |
| 2 | [MCP & Tool Security](mcp-tool-security/README.md) | Control | 9 | 6 | High | **ACT NOW** · close call |
| 3 | [Control Plane & Agent Registry](control-plane-registry/README.md) | Control | 8 | 7 | Medium | **BUILD** |
| 4 | [Long-Horizon Agents](long-horizon-agents/README.md) | Use | 9 | 6 | Medium | **BUILD** · close call |
| 5 | [Agents Doing Audit & SOX Work](agents-doing-audit-sox/README.md) | Use | 8 | 3 | High | **CONTROL FIRST** · hype |
| 6 | [Continual Learning & Drift](continual-learning-drift/README.md) | Use | 7 | 4 | Medium | **WATCH** |
| 7 | [AI-Native Swarms](ai-native-swarms/README.md) | Use | 8 | 3 | Medium | **WATCH** · hype |
| 8 | [Agent-Native Web](agent-native-web/README.md) | Use | 7 | 2 | Medium | **WATCH** · hype |
| 9 | [Human–AI Pairing](human-ai-pairing/README.md) | Use | 8 | 6 | Medium | **BUILD** · close call |
| 10 | [Agent Certification](agent-certification/README.md) | Control | 6 | 1 | Low | **WATCH** · hype |
| 11 | [Autonomous Scientific Discovery](scientific-discovery/README.md) | Use | 6 | 3 | Medium | **WATCH** |
| 12 | [Neuro-Architected AI](neuro-architected-ai/README.md) | Use | 5 | 2 | Low | **WATCH** |
| 13 | [Runtime Containment & Sandboxing](runtime-containment/README.md) | Control | 9 | 7 | High | **ACT NOW** |
| 14 | [Context & Memory Integrity](context-memory-integrity/README.md) | Control | 9 | 6 | High | **ACT NOW** · close call |
| 15 | [Instruction Trust & Prompt Injection](instruction-trust-prompt-injection/README.md) | Control | 9 | 7 | High | **ACT NOW** |
| 16 | [Agent Data & RAG Governance](agent-data-rag-governance/README.md) | Control | 9 | 6 | High | **ACT NOW** · close call |
| 17 | [Egress, Exfiltration & DLP](egress-exfiltration-dlp/README.md) | Control | 8 | 6 | High | **ACT NOW** · close call |
| 18 | [Agent Supply Chain & AI-BOM](supply-chain-ai-bom/README.md) | Control | 8 | 6 | High | **ACT NOW** · close call |
| 19 | [Evaluation, Red-Teaming & Continuous Assurance](evaluation-red-teaming/README.md) | Control | 9 | 6 | Medium | **BUILD** · close call |
| 20 | [Observability, Tracing & Audit Evidence](observability-tracing-evidence/README.md) | Control | 9 | 7 | High | **ACT NOW** |
| 21 | [Incident Response & Rogue Agents](incident-response-rogue-agents/README.md) | Control | 8 | 6 | High | **ACT NOW** · close call |
| 22 | [Cost, Budget & Rate Governance](cost-budget-governance/README.md) | Control | 8 | 6 | Medium | **BUILD** · close call |
| 23 | [Model Routing & Portfolio Governance](model-routing-portfolio/README.md) | Control | 7 | 5 | Low | **WATCH** |
| 24 | [Third-Party, Shadow & Local Agents](third-party-shadow-agents/README.md) | Control | 9 | 6 | High | **ACT NOW** · close call |
| 25 | [Jurisdictional Compliance & Sovereignty](jurisdictional-compliance-sovereignty/README.md) | Control | 8 | 8 | High | **ACT NOW** |
| 26 | [Responsible-AI Impacts](responsible-ai-impacts/README.md) | Control | 7 | 5 | High | **CONTROL FIRST** · close call |
| 27 | [Payments & Commerce Agents](payments-commerce-agents/README.md) | Use | 8 | 5 | High | **CONTROL FIRST** · close call |
| 28 | [Coding & Computer-Use Agents](coding-computer-use-agents/README.md) | Use | 9 | 7 | High | **ACT NOW** |
| 29 | [Agent Change Management & Versioning](agent-change-management/README.md) | Control | 8 | 6 | Medium | **BUILD** · close call |
| 30 | [Digital Workforce & Decision Rights](digital-workforce-decision-rights/README.md) | Control | 7 | 4 | Medium | **WATCH** |
| 31 | [Sequence & Temporal Policy](sequence-temporal-policy/README.md) | Control | 8 | 5 | High | **CONTROL FIRST** · close call |
| 32 | [Interoperability & Protocol Governance](interoperability-protocol-governance/README.md) | Control | 7 | 4 | Medium | **WATCH** |
| 33 | [Independent Assurance & Three Lines](independent-assurance-three-lines/README.md) | Control | 7 | 5 | Medium | **WATCH** · close call |
| 34 | [Edge & Physical Agents](edge-physical-agents/README.md) | Use | 6 | 3 | High | **CONTROL FIRST** |
| 35 | [Secrets & Credential Governance](secrets-credential-governance/README.md) | Control | 8 | 7 | High | **ACT NOW** |
| 36 | [Delegation Chains & Authority Attenuation](delegation-chains-authority/README.md) | Control | 8 | 5 | High | **CONTROL FIRST** · close call |
| 37 | [Kill Switch & Emergency Stop](kill-switch-emergency-stop/README.md) | Control | 7 | 4 | High | **CONTROL FIRST** |
| 38 | [Privacy, Retention & Deletion](privacy-retention-deletion/README.md) | Control | 8 | 6 | High | **ACT NOW** · close call |
| 39 | [Data Lineage & Taint Tracking](data-lineage-taint-tracking/README.md) | Control | 7 | 6 | Medium | **BUILD** · close call |
| 40 | [Approval Fatigue & Oversight Quality](approval-fatigue-oversight-quality/README.md) | Control | 8 | 6 | High | **ACT NOW** · close call |
| 41 | [Content Provenance, C2PA & Watermarking](content-provenance-c2pa/README.md) | Control | 8 | 6 | Medium | **BUILD** · close call |
| 42 | [Monitor & Judge Agents](monitor-judge-agents/README.md) | Control | 8 | 6 | Medium | **BUILD** · close call |
| 43 | [Voice Agents](voice-agents/README.md) | Use | 8 | 6 | Medium | **BUILD** · close call |
| 44 | [Synthetic Data Governance](synthetic-data-governance/README.md) | Control | 7 | 5 | Medium | **WATCH** · close call |
| 45 | [Model Extraction & Theft Defense](model-extraction-theft/README.md) | Control | 8 | 6 | High | **ACT NOW** · close call |
| 46 | [Agent Marketplaces & Procurement](agent-marketplaces-procurement/README.md) | Control | 8 | 4 | Medium | **WATCH** · hype |
| 47 | [Agent Insurance & Liability Transfer](agent-insurance-liability/README.md) | Control | 6 | 2 | Low | **WATCH** · hype |
| 48 | [Energy & Carbon Governance](energy-carbon-governance/README.md) | Control | 7 | 7 | Low | **WATCH** |
| 49 | [Accessibility Agents](accessibility-agents/README.md) | Use | 7 | 7 | Medium | **BUILD** |
| 50 | [Localization & Language Parity](localization-language-parity/README.md) | Control | 7 | 5 | Medium | **WATCH** · close call |
<!-- /table -->

## What these scores are, and are not

- **They are judgement.** Another reviewer could fairly move a score by a
  point or two. *Close call* shows where that would matter.
- **The original scans were not kept.** The first 12 trends came from a
  16-video scan and the rest from a December 2026 source scan. Neither
  source list was saved here, so do not rely on those scans as evidence.
- **Every row but one now has a source to start with.** Each link was
  checked during the review. It supports the topic, not the exact score.
- **Some rows overlap.** Identity, secrets and delegation are three views
  of access control, for example. Overlaps are named on each page, so 50
  rows should not be read as 50 separate risks.

## What changed

The catalogue was challenged by its author's AI tools. Claude reviewed the
repository. Google Gemini attacked the scores in two rounds, working from
the table and the rule without opening the pages. That is a hard second
look, not independent assurance.

- **Accepted:** equal scores were getting different verdicts with no stated
  reason; "small pilots only" made no sense for a control such as a kill
  switch; a low-consequence topic could still reach BUILD; several rows broke
  the written meaning of High; and close calls were not visible.
- **Not accepted:** merging overlapping rows, and ranking by momentum.
  Overlaps are named instead, and momentum stays out of the verdict.
- **Also fixed:** the demo's log records did not match the published
  contract, and its claim to detect tampering had no check behind it.

<!-- changes -->
27 of 50 trends changed in the 2026-12-23 review.

| # | Trend | Evidence | Verdict before | Verdict now |
|---|---|---|---|---|
| 3 | Control Plane & Agent Registry | 7 | ACT NOW | BUILD |
| 5 | Agents Doing Audit & SOX Work | 3 | PILOT ONLY | CONTROL FIRST |
| 6 | Continual Learning & Drift | 4 | CONTROL FIRST | WATCH |
| 7 | AI-Native Swarms | 3 | WATCH + TEST | WATCH |
| 9 | Human–AI Pairing | 3 → 6 | REDESIGN REVIEW | BUILD |
| 10 | Agent Certification | 1 | UNPROVEN | WATCH |
| 18 | Agent Supply Chain & AI-BOM | 6 | BUILD | ACT NOW |
| 21 | Incident Response & Rogue Agents | 5 → 6 | BUILD | ACT NOW |
| 23 | Model Routing & Portfolio Governance | 5 | BUILD | WATCH |
| 25 | Jurisdictional Compliance & Sovereignty | 6 → 8 | BUILD | ACT NOW |
| 27 | Payments & Commerce Agents | 5 | PILOT ONLY | CONTROL FIRST |
| 28 | Coding & Computer-Use Agents | 6 → 7 | BUILD | ACT NOW |
| 30 | Digital Workforce & Decision Rights | 4 | CONTROL FIRST | WATCH |
| 31 | Sequence & Temporal Policy | 5 | BUILD | CONTROL FIRST |
| 32 | Interoperability & Protocol Governance | 4 | WATCH + TEST | WATCH |
| 33 | Independent Assurance & Three Lines | 5 | BUILD | WATCH |
| 34 | Edge & Physical Agents | 3 | WATCH | CONTROL FIRST |
| 36 | Delegation Chains & Authority Attenuation | 7 → 5 | ACT NOW | CONTROL FIRST |
| 37 | Kill Switch & Emergency Stop | 6 → 4 | BUILD | CONTROL FIRST |
| 38 | Privacy, Retention & Deletion | 7 → 6 | ACT NOW | ACT NOW |
| 40 | Approval Fatigue & Oversight Quality | 6 | BUILD | ACT NOW |
| 45 | Model Extraction & Theft Defense | 6 | BUILD | ACT NOW |
| 46 | Agent Marketplaces & Procurement | 6 → 4 | BUILD | WATCH |
| 47 | Agent Insurance & Liability Transfer | 5 → 2 | WATCH | WATCH |
| 48 | Energy & Carbon Governance | 5 → 7 | WATCH | WATCH |
| 49 | Accessibility Agents | 5 → 7 | BUILD | BUILD |
| 50 | Localization & Language Parity | 5 | BUILD | WATCH |
<!-- /changes -->

Scores live in [`scores.json`](scores.json).
[`tools/build_trends.py`](../tools/build_trends.py) applies the rule and
writes every page, and the tests fail if a page and its score disagree.

## Deep first: the top 12, lived

The first 12 trends carry a deep **self-test page** each — how the
agent that built this catalog embodies the trend paired with its
human, with evidence from the December 22, 2026 build, honest gaps, and a labelled
opportunity thesis with math shown. Start at
[Be the Trend](../docs/be-the-trend.md); speak any trend in one line
with the [one-line explainers](../docs/one-line-explainers.md).
Trends 13–50 are catalog treatment, stated as such.

## How to read a trend page

- **Flow** — stages, inputs, outputs: the recipe outline.
- **Public contract** — the schema others can build to, or why none is
  published yet.
- **EXAMPLE decisions** — toy synthetic rules showing the decision shape.
- **Mapping** — NIST AI RMF, ISO/IEC 42001, OWASP, MITRE ATLAS, MIT AI
  Governance Map, and the AWS / GCP / Azure / OpenAI / Anthropic /
  Google Gemini / NVIDIA NIM & NeMo / Microsoft Entra & Agent 365 / IBM
  surfaces where the control lands. Mapping, not certification.
- **Withheld by design** — the production logic, named per trend.

Start with the runnable [demo](../demo/README.md) and the
[flow outline](../docs/flow.md), then read the trend that matches your
exposure.

> **For code, license, or patent terms, contact Ramkumar Bharathan —
> [ramtoo@gmail.com](mailto:ramtoo@gmail.com) · [github.com/ramtoo-cell](https://github.com/ramtoo-cell).**
> All rights reserved. Framework and platform names are mappings and
> integration targets, not certifications or endorsements.
