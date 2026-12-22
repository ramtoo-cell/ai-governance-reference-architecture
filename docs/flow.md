# Flow — the recipe outline

Copyright © 2026 Ramkumar Bharathan. All rights reserved. See
[`../LICENSE`](../LICENSE) and [`../NOTICE.md`](../NOTICE.md).

This is the outline of the recipe: every stage, what goes in, and what
comes out. The ingredients and proportions inside each stage — the
production logic — are withheld by design and named explicitly below, so
the boundary is never ambiguous.

```mermaid
flowchart LR
    A["1 · IDENTITY<br/>who is the agent"]:::green --> B["2 · POLICY<br/>what may it do"]:::green
    B --> C["3 · GATE<br/>allow · deny · escalate"]:::amber
    C --> D["4 · EXECUTE<br/>tools under watch"]:::amber
    D --> E["5 · EVIDENCE<br/>tamper-evident trail"]:::green
    E --> F["6 · JUDGMENT<br/>allegation vs proof"]:::red
    F --> G["7 · ASSURANCE<br/>audit-ready verdict"]:::green
    C -.->|deny / escalate| E
    classDef green fill:#E6F4EA,stroke:#137333,color:#0D652D,stroke-width:2px
    classDef amber fill:#FEF7E0,stroke:#B06000,color:#7A3E00,stroke-width:2px
    classDef red fill:#FCE8E6,stroke:#A50E0E,color:#7A0C0C,stroke-width:2px
```

## Stage by stage

| Stage | Inputs | Outputs | Public contract / illustration |
|---|---|---|---|
| 1 · Identity | Agent registration: owner, purpose, environment | The agent's own identity, separate from any human login, with lifecycle status and expiry | [`schemas/agent-identity.schema.json`](../schemas/agent-identity.schema.json) |
| 2 · Policy | Agent identity, requested action, context | The applicable constraints and obligations for that request | Headers only — policy logic withheld |
| 3 · Gate | Requested tool call, applicable policy | ALLOW, DENY, or ESCALATE with a recorded reason; denied/escalated calls do not execute | [`schemas/policy-decision.schema.json`](../schemas/policy-decision.schema.json), [`demo/`](../demo/README.md) |
| 4 · Execute | Allowed tool call | Tool result, under watch; runaway behaviour can be stopped | Headers only |
| 5 · Evidence | Every decision, including denials | Hash-chained audit log and an auditor-readable evidence pack | [`schemas/audit-log-record.schema.json`](../schemas/audit-log-record.schema.json), [`schemas/evidence-pack.schema.json`](../schemas/evidence-pack.schema.json) |
| 6 · Judgment | Evidence pack, claims made about the run | Allegation separated from admissible proof; resolve or escalate | Headers only |
| 7 · Assurance | Judged evidence, control mappings | Audit-ready verdict with limitations stated plainly | Headers only |

Integration targets named in the architecture — AWS, GCP, and Azure, and
the major model platforms — are where these stages land in production.
Framework references (NIST AI RMF, ISO/IEC 42001, OWASP) are mappings, not
certifications.

## Withheld by design

Named explicitly, revealed nowhere in this repository:

| Withheld component | Why it is withheld |
|---|---|
| Production **decision logic** | It is the core mechanism: how ALLOW / DENY / ESCALATE, obligations, and approval routing are actually determined |
| Production **policy logic** | The real policy set, its structure, and how policies compose and conflict-resolve are the product, not the outline |
| **Drift thresholds and mathematics** | The continual-learning / drift gate's measures, cut-offs, and regression criteria are tuned production values |
| **MCP scanner signatures** | Publishing detection signatures teaches evasion; the scanner's existence and place in the flow are public, its signatures are not |
| **Cloud tenant configurations** | The AWS / GCP / Azure configuration guardrails as deployable shapes are licensed material, not documentation |
| **Production test corpus** | The adversarial and regression cases are the verification asset; publishing them would let systems be tuned to the test instead of the threat |

The demo in [`../demo/`](../demo/README.md) runs the flow end to end on
synthetic data with toy EXAMPLE rules, so the shape can be exercised
without any withheld component being disclosed.

## Contact

For code access, licensing, or patent terms, contact
**Ramkumar Bharathan — ramtoo@gmail.com · github.com/ramtoo-cell**.
Patent rights are expressly reserved; no license under any patent is
granted, expressly or by implication.
