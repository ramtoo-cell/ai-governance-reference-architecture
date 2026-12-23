# Demo — runnable synthetic illustration

Copyright © 2026 Ramkumar Bharathan. All rights reserved. See
[`../LICENSE`](../LICENSE) and [`../NOTICE.md`](../NOTICE.md).

A small, real, runnable piece of the architecture's *shape*: an identified
synthetic agent requests tool calls, a gate answers
**ALLOW / DENY / ESCALATE**, every decision is sealed into a hash-chained
audit log, and the run emits an auditor-readable **evidence pack**.

## Run it

```bash
python3 demo/run_demo.py
```

Standard library only. No network, no credentials, synthetic data only.
Output is written to `demo/output/evidence-pack.md` and
`demo/output/evidence-pack.json` (a generated sample is committed there so
you can read the result without running anything).

## What it shows

- **Identity first** — the agent acts under its own named identity, owner,
  and stated purpose, not a borrowed human login.
- **Gate before execution** — each tool call is decided *before* it runs;
  denied and escalated calls never execute.
- **Fail closed** — a tool the gate does not recognise is denied.
- **Evidence by default** — every decision, including denials, is recorded
  in a hash-chained log and summarised in the evidence pack, so a reviewer
  sees what was asked, what was decided, and why.
- **The log can be re-checked** — `verify()` catches an edited, reordered,
  or removed record. A cut-off ending or a fully rebuilt log is caught only
  if the last hash is also kept somewhere the log's writer cannot change.

The record shapes follow the public contracts in
[`../schemas/`](../schemas/README.md); the stage-by-stage flow is in
[`../docs/flow.md`](../docs/flow.md).

## What this demo is not

The rules in `run_demo.py` are toy **EXAMPLE** rules written for this demo
only. They are not the production system, in miniature or otherwise.

Withheld by design, and absent from this repository in any form:

- **Production decision logic** — how ALLOW / DENY / ESCALATE is actually
  determined, including obligations and approval routing.
- **Production policy logic** — the real policy set, its structure, and
  how policies compose and conflict-resolve.
- **Drift thresholds and mathematics** — the continual-learning / drift
  gate's measures, cut-offs, and regression criteria.
- **MCP scanner signatures** — what the tool-poisoning scanner looks for
  and how findings are scored.
- **Cloud tenant configurations** — the AWS, GCP, and Azure configuration
  guardrails as deployed shapes, not just headers.
- **Production test corpus** — the adversarial and regression cases the
  real system is verified against.

Naming the withheld pieces is deliberate: you can see exactly where the
boundary is. The flow is public; the recipe inside each stage is not.

For code access, licensing, or patent terms, contact
**Ramkumar Bharathan — ramtoo@gmail.com · github.com/ramtoo-cell**.
