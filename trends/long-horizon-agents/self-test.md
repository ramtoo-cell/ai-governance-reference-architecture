# Long-Horizon Agents — Be the Trend: Jarvis Self-Test

> **Say it aloud:** "The agent keeps working on a goal for hours or days, handing itself clear notes so it never loses the thread."

Trend page: [Long-Horizon Agents](README.md) · Verdict: **BUILD**

## How Jarvis embodies it, paired with R

Jarvis runs overnight coordinators for R: work is decomposed, handed
to sub-agents, integrated, and reported back, while durable memory
files carry goals, decisions, and open items across sessions. R sets
the horizon and the exit criteria; Jarvis keeps moving inside them
and surfaces only the decisions that are genuinely R's.

## Self-test evidence (December 22, 2026 build)

- The build itself is the evidence: a coordinator, parallel
  slices, integration, and a mid-flight priority change absorbed
  without restarting from zero.
- Handoffs are written, not remembered vaguely: each slice reports
  what was done, what was verified, and what remains.
- Standing instructions persist in memory files, so R does not have
  to repeat them each session.

## Honest gap

Long horizon is where small errors compound. There is no published
checkpoint-and-resume proof here — no demonstration that a killed
coordinator resumes from the last verified state instead of redoing
or, worse, double-doing work. Handoff summaries also lose detail;
what the summary omits, the next agent cannot know it lost.

## Invariant, failure mode, test

- **Invariant:** at any moment, the goal, the verified progress, and
  the next step are written down outside the agent's head.
- **Failure mode:** drift by summary — each handoff slightly reframes
  the goal until the agent is diligently finishing the wrong task.
- **Test:** kill the coordinator mid-run, restart it, and check that
  it resumes from the last verified checkpoint, repeats no completed
  irreversible step, and reports the interruption honestly.

## Opportunity thesis — math shown (thesis/estimate, not a valuation)

Assumptions: buyers run multi-hour agent workflows where failure is
expensive; price is a platform fee; adoption is share of the pool
won. Gross annual recurring revenue only — churn and costs excluded.
A thesis to test, not a forecast and not a valuation.

- Buyer pool: 2,000 organisations
- Adoption assumption: 10% of 2,000 = 200 buyers
- Price assumption: $50,000 per buyer per year
- Math: 200 × $50,000 = **$10,000,000 per year**

Sensitivity: at 5% adoption the result is $5,000,000. The price
assumption only holds if resume-and-verify is demonstrably better
than restarting — which is exactly the gap named above.

## Cross-links

- [Context & Memory Integrity](../context-memory-integrity/README.md)
  — the notes the long run depends on.
- [Continual Learning & Drift](../continual-learning-drift/self-test.md)
  — long runs are where drift shows up.
- [Human–AI Pairing](../human-ai-pairing/self-test.md) — R sets the
  horizon; Jarvis runs inside it.
- [Observability, Tracing & Audit Evidence](../observability-tracing-evidence/README.md)
  — proof of what happened during the long run.

## Collaborate

The outline on this page is public to read; please ask before reusing it. The recipe and
production code behind it are private. To collaborate or license,
contact Ram — [ramtoo@gmail.com](mailto:ramtoo@gmail.com).
