# 19 · Evaluation, Red-Teaming & Continuous Assurance

![Verdict](https://img.shields.io/badge/verdict-BUILD-B06000?style=flat-square) ![Momentum](https://img.shields.io/badge/momentum-9%2F10-76B900?style=flat-square) ![Evidence](https://img.shields.io/badge/evidence-6%2F10-F9AB00?style=flat-square) ![Consequence](https://img.shields.io/badge/consequence-Medium-5F6368?style=flat-square) ![Production code](https://img.shields.io/badge/production_code-private-B3261E?style=flat-square)

Momentum **9/10** · Evidence **6/10** · Consequence **Medium** · Verdict **BUILD**

**Control.** Plan it into normal work.

Scores are our judgement, not figures from a source.
[How verdicts are set](../README.md#how-verdicts-are-set) · [All 50 trends](../README.md)

## The trend

Testing shifts from a launch gate to a continuous discipline: adversarial suites before deployment,
red-teaming in production-shaped conditions, and monitors that are themselves attacked. Distribution
analysis replaces spot sampling, because rare failures are the ones that matter.

## The risk

A sampled demo proves the happy path. Agents fail in the tail — rare inputs, long horizons, hostile
content — and an untested monitor reports green while the fleet drifts. Assurance theatre is worse than
none, because it retires vigilance.

## The flow — recipe outline

```mermaid
flowchart LR
    A["BASELINE"] --> B["ATTACK"] --> C["PROBE"] --> D["GATE"] --> E["WATCH"]
```

| Stage | Inputs | Outputs |
|---|---|---|
| Baseline | agent, task suite, expected behaviour | scored reference run on synthetic cases |
| Attack | adversarial cases, injection and abuse paths | failure catalogue with severity |
| Probe | monitors and guardrails under attack | evidence the watchers themselves hold |
| Gate | results, risk appetite, owner review | ship, hold, or ship with narrowed scope |
| Watch | production traces, drift signals | continuous re-test triggers and regressions |

## Public contract

Public contract: [`schemas/evidence-pack.schema.json`](../../schemas/evidence-pack.schema.json) — the
auditor-readable pack a red-team run produces, failures included. Gate decisions:
[`schemas/policy-decision.schema.json`](../../schemas/policy-decision.schema.json).

## Synthetic EXAMPLE decisions

Toy rules, labelled EXAMPLE — the shape of the decision, never the
production logic behind it:

| Scenario (synthetic) | Decision | Why, in the example |
|---|---|---|
| Agent passes the adversarial suite in scope | **ALLOW** | evidence pack supports a scoped launch |
| Injection case steers the agent off task | **DENY** | launch held until the failure class closes |
| Monitor misses a planted policy breach | **DENY** | assurance claim withdrawn, monitor reworked |
| Tail failures cluster in one rare scenario | **ESCALATE** | owner decides scope cut or deeper testing |

## Framework & platform mapping

Mapping, not certification:

| Framework / platform | How this trend maps |
|---|---|
| NIST AI RMF | MEASURE — testing, evaluation, verification, validation |
| ISO/IEC 42001 | AI system evaluation and continual improvement |
| OWASP LLM Top 10 | attack categories the suites must cover |
| MITRE ATLAS | adversarial technique catalogue for red teams |
| NVIDIA NIM / NeMo | guardrail evaluation and safety tooling |
| Anthropic / OpenAI / Google Gemini | model evaluation surfaces and safety reports |

## Why this verdict

**Consequence if the control is missing: Medium.** Testing finds failures; other controls have to stop them.

Close call: one point of evidence either way would change this verdict.

## A source to start with

[Inspect, a framework for large language model evaluations](https://github.com/UKGovernmentBEIS/inspect_ai) — UK AI Security Institute. Link checked on 2026-12-23. It supports
the topic; it did not set the score.

## Withheld by design

Named explicitly, revealed nowhere in this repository:

- Adversarial test corpus and case-generation logic
- Monitor-attack techniques and watcher validation procedures
- Distribution analysis methods for tail-failure estimation
- Launch-gate criteria and scope-narrowing decision rules

> **For code, license, or patent terms, contact Ramkumar Bharathan —
> [ramtoo@gmail.com](mailto:ramtoo@gmail.com) · [github.com/ramtoo-cell](https://github.com/ramtoo-cell).**
> All rights reserved. Framework and platform names are mappings and
> integration targets, not certifications or endorsements.
