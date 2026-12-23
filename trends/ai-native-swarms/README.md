# 7 · AI-Native Swarms

![Verdict](https://img.shields.io/badge/verdict-WATCH-5F6368?style=flat-square) ![Momentum](https://img.shields.io/badge/momentum-8%2F10-76B900?style=flat-square) ![Evidence](https://img.shields.io/badge/evidence-3%2F10-F9AB00?style=flat-square) ![Consequence](https://img.shields.io/badge/consequence-Medium-5F6368?style=flat-square) ![Production code](https://img.shields.io/badge/production_code-private-B3261E?style=flat-square)

Momentum **8/10** · Evidence **3/10** · Consequence **Medium** · Verdict **WATCH**

**Use.** Follow it and spend little for now.

Scores are our judgement, not figures from a source.
[How verdicts are set](../README.md#how-verdicts-are-set) · [All 50 trends](../README.md)

**Hype warning:** momentum is well ahead of evidence here.

## The trend

Multi-agent systems where agents delegate to agents: planners, workers, critics. Capability demos are plentiful; evidence that swarms stay governable at scale is thin.

## The risk

Delegation chains dilute accountability: no single identity owns the outcome, permissions compound across hops, and one poisoned agent can steer the swarm.

## The flow — recipe outline

```mermaid
flowchart LR
    A["DECOMPOSE"] --> B["DELEGATE"] --> C["EXECUTE"] --> D["AGGREGATE"] --> E["ACCOUNT"]
```

| Stage | Inputs | Outputs |
|---|---|---|
| Decompose | task, constraints | sub-tasks with bounded scope |
| Delegate | sub-agent identities | scoped, expiring permissions per hop |
| Execute | parallel work under the gate | decisions logged per agent |
| Aggregate | sub-results, provenance | combined output with lineage |
| Account | full delegation tree | one accountable owner, evidence pack |

## Public contract

Public contracts: [`schemas/agent-identity.schema.json`](../../schemas/agent-identity.schema.json) per sub-agent, [`schemas/evidence-pack.schema.json`](../../schemas/evidence-pack.schema.json) for the delegation tree.

## Synthetic EXAMPLE decisions

Toy rules, labelled EXAMPLE — the shape of the decision, never the
production logic behind it:

| Scenario (synthetic) | Decision | Why, in the example |
|---|---|---|
| Sub-agent works inside delegated scope | **ALLOW** | scope narrows at every hop, never widens |
| Sub-agent delegates beyond its own scope | **DENY** | cannot grant what it does not hold |
| Delegation depth exceeds the run limit | **ESCALATE** | human approves deeper chains |
| Sub-result arrives without provenance | **DENY** | unattributed work is not aggregated |

## Framework & platform mapping

Mapping, not certification:

| Framework / platform | How this trend maps |
|---|---|
| OWASP Agentic Top 10 | multi-agent trust and delegation themes |
| NIST AI RMF | GOVERN / MAP — accountability across actors |
| MITRE ATLAS | agent-to-agent attack technique themes |
| Anthropic / OpenAI / Google Gemini | multi-agent orchestration surfaces |
| AWS / GCP / Azure | identity federation and workload isolation |
| IBM | agent orchestration framing |

## Why this verdict

**Consequence if the control is missing: Medium.** Swarms mostly multiply cost and error; direct harm comes through each agent's own access.

## A source to start with

[Multi-Agent Systems Powered by Large Language Models: Applications in Swarm Intelligence](https://arxiv.org/abs/2503.03800) — arXiv (Jimenez-Romero et al.). Link checked on 2026-12-23. It supports
the topic; it did not set the score.

## Withheld by design

Named explicitly, revealed nowhere in this repository:

- Delegation scope-attenuation logic across hops
- Swarm trust scoring and poisoned-agent containment
- Aggregation and provenance-verification logic
- Depth, fan-out, and budget guardrail mathematics

> **For code, license, or patent terms, contact Ramkumar Bharathan —
> [ramtoo@gmail.com](mailto:ramtoo@gmail.com) · [github.com/ramtoo-cell](https://github.com/ramtoo-cell).**
> All rights reserved. Framework and platform names are mappings and
> integration targets, not certifications or endorsements.
