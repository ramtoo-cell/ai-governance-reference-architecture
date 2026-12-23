# Control Plane & Agent Registry — Be the Trend: Jarvis Self-Test

> **Say it aloud:** "One registry lists every agent, its owner, and its limits, so nothing runs that nobody can name."

Trend page: [Control Plane & Agent Registry](README.md) · Verdict:
**BUILD**

## How Jarvis embodies it, paired with R

The build ran as registered slices under a coordinator: each
slice had a name, a scope, an owner in R, and a report-back contract.
The trend catalog itself is a control catalog — every trend named,
scored, and given a verdict — which is the registry habit applied to
controls, not just to agents.

## Self-test evidence (December 22, 2026 build)

- Parallel slices were dispatched with explicit scope and explicit
  exclusions, then integrated by the coordinator rather than merged
  blindly.
- A priority change from R reordered the work — top twelve deep first
  — and the registry of slices absorbed it without losing the rest.
- The catalog counts its own coverage: deep pages versus catalog rows,
  stated as numbers, not adjectives.

## Honest gap

A catalog in documents is not a live control plane. There is no
published heartbeat, no measured time from "revoke this agent" to
"that agent can no longer act," and no proof that an unregistered
agent would be detected rather than merely unlisted. Registry as
paperwork is the failure this trend exists to prevent, and we are not
fully past it.

## Invariant, failure mode, test

- **Invariant:** if it is not in the registry with an owner and a
  scope, it does not run; if it is revoked in the registry, it stops
  everywhere.
- **Failure mode:** shadow agents — helpful automations nobody
  registered, still holding credentials after their owner moved on.
- **Test:** start an unregistered agent with valid-looking credentials;
  the control plane must refuse or quarantine it and alert the named
  owner, with the refusal in the evidence trail.

## Opportunity thesis — math shown (thesis/estimate, not a valuation)

Assumptions: buyers are larger organisations with many agents to
govern; price reflects a platform fee; adoption is share of the pool
won. Gross annual recurring revenue only — churn and costs excluded.
A thesis to test, not a forecast and not a valuation.

- Buyer pool: 2,500 organisations
- Adoption assumption: 10% of 2,500 = 250 buyers
- Price assumption: $40,000 per buyer per year
- Math: 250 × $40,000 = **$10,000,000 per year**

Sensitivity: at 5% adoption the result is $5,000,000; fewer, larger
buyers means each lost deal hurts more — that concentration is part
of the thesis, not hidden by it.

## Cross-links

- [Agent Identity](../agent-identity/self-test.md) — registry entries
  are identities with owners.
- [Third-Party, Shadow & Local Agents](../third-party-shadow-agents/README.md)
  — the agents the registry has not met yet.
- [Kill Switch & Emergency Stop](../kill-switch-emergency-stop/README.md)
  — revocation is only real if stopping works.
- [Agent Change Management & Versioning](../agent-change-management/README.md)
  — what changed, in which registered agent, when.

## Collaborate

The outline on this page is public to read; please ask before reusing it. The recipe and
production code behind it are private. To collaborate or license,
contact Ram — [ramtoo@gmail.com](mailto:ramtoo@gmail.com).
