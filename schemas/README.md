# Schemas — public contracts

Copyright © 2026 Ramkumar Bharathan. All rights reserved. See
[`../LICENSE`](../LICENSE) and [`../NOTICE.md`](../NOTICE.md).

The **contracts are public so others can build to the interface**. The
implementation behind them is private. That split is deliberate: an
ecosystem can integrate, emit compatible records, and review compatible
evidence without the production logic changing hands.

| Schema | Contract |
|---|---|
| [`agent-identity.schema.json`](agent-identity.schema.json) | Who the agent is: its own identity, named owner, stated purpose, environment, lifecycle status, validity window |
| [`policy-decision.schema.json`](policy-decision.schema.json) | One gate decision on one requested action: ALLOW / DENY / ESCALATE, reason, whether it executed, who approved |
| [`audit-log-record.schema.json`](audit-log-record.schema.json) | One tamper-evident log record: a decision sealed into a hash chain |
| [`evidence-pack.schema.json`](evidence-pack.schema.json) | The auditor-readable pack for a run: agent, decision counts, every decision including denials |

Each schema is JSON Schema (draft 2020-12), with a description on every
field. The runnable [`../demo/`](../demo/README.md) emits records in these
shapes on synthetic data, and `tests/test_demo.py` checks that it does.

## What the schemas deliberately do not contain

Shapes, not values. No thresholds, no scoring, no policy content, no
scanner signatures, no tenant configuration. Specifically withheld by
design:

- **Production decision logic** and **policy logic** — the schemas record
  a decision and its reason; how the decision is reached is not disclosed.
- **Drift thresholds and mathematics** — no measures or cut-offs appear.
- **MCP scanner signatures** — no detection content appears.
- **Cloud tenant configurations** — integration targets (AWS, GCP, Azure,
  and the major model platforms) are named in the architecture; their
  production configurations are not published.
- **Production test corpus** — example values here are synthetic and
  illustrative only.

References to frameworks such as NIST AI RMF, ISO/IEC 42001, and OWASP
material in this repository are mappings, not certifications.

For code access, licensing, or patent terms, contact
**Ramkumar Bharathan — ramtoo@gmail.com · github.com/ramtoo-cell**.
