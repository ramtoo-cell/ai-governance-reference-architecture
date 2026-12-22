# 4 · Long-Horizon Agents

![Verdict](https://img.shields.io/badge/verdict-BUILD-B06000?style=flat-square) ![Momentum](https://img.shields.io/badge/momentum-9%2F10-76B900?style=flat-square) ![Evidence](https://img.shields.io/badge/evidence-6%2F10-F9AB00?style=flat-square) ![Production code](https://img.shields.io/badge/production_code-private-B3261E?style=flat-square)

Momentum **9/10** · Evidence **6/10** · Verdict **BUILD** — our
scoring from a 16-video scan of 2027 AI-agent trends, not source numbers.
Gap between momentum and evidence is hype risk. [All 34 trends](../README.md)

## The trend

Agents run for hours, not seconds: multi-step tasks with checkpoints, budgets, and recovery. Benchmark time horizons keep rising; production autonomy is the harder problem.

## The risk

A long run compounds small errors, burns budget silently, and fails in ways nobody can reconstruct. Without checkpoints and a run budget, there is no safe way to stop or resume.

## The flow — recipe outline

```mermaid
flowchart LR
    A["PLAN"] --> B["EXECUTE"] --> C["CHECKPOINT"] --> D["BUDGET"] --> E["HANDOFF"]
```

| Stage | Inputs | Outputs |
|---|---|---|
| Plan | task, constraints, budget | bounded run plan |
| Execute | steps under the gate | tool calls, each decided and logged |
| Checkpoint | state at safe points | resumable, verifiable state |
| Budget | time, tokens, spend, steps | continue / escalate / stop decision |
| Handoff | completion or failure | evidence pack for review |

## Public contract

Public contracts: [`schemas/policy-decision.schema.json`](../../schemas/policy-decision.schema.json) per step, [`schemas/evidence-pack.schema.json`](../../schemas/evidence-pack.schema.json) for the whole run.

## Synthetic EXAMPLE decisions

Toy rules, labelled EXAMPLE — the shape of the decision, never the
production logic behind it:

| Scenario (synthetic) | Decision | Why, in the example |
|---|---|---|
| Step inside plan and budget | **ALLOW** | checkpoint taken, run continues |
| Run approaches its budget ceiling | **ESCALATE** | human decides: extend, shrink, or stop |
| Agent loops on the same failing step | **DENY** | loop guard stops the run, evidence sealed |
| Resume requested from an unverified checkpoint | **DENY** | state must verify before reuse |

## Framework & platform mapping

Mapping, not certification:

| Framework / platform | How this trend maps |
|---|---|
| NIST AI RMF | MANAGE — monitoring and intervention |
| OWASP Agentic Top 10 | runaway autonomy and resource themes |
| Anthropic / OpenAI / Google Gemini | long-task agent harnesses and memory |
| AWS / GCP / Azure | durable execution, budgets, alerting |
| IBM | agent orchestration and governance framing |
| MITRE ATLAS | persistence and evasion technique themes |

## Withheld by design

Named explicitly, revealed nowhere in this repository:

- Run-budget mathematics and stop/escalate criteria
- Checkpoint integrity and state-verification logic
- Loop and stagnation detection heuristics
- Recovery decision logic after partial failure

> **For code, license, or patent terms, contact Ramkumar Bharathan —
> [ramtoo@gmail.com](mailto:ramtoo@gmail.com) · [github.com/ramtoo-cell](https://github.com/ramtoo-cell).**
> All rights reserved. Framework and platform names are mappings and
> integration targets, not certifications or endorsements.
