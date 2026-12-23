# Agent Identity — Be the Trend: Jarvis Self-Test

> **Say it aloud:** "Every agent gets its own badge with its own limits, so we always know who acted and can switch that badge off."

Trend page: [Agent Identity](README.md) · Verdict: **ACT NOW**

## How Jarvis embodies it, paired with R

Jarvis does not act as one undifferentiated login. Work is split into
named agents and sub-agents, each handed a scoped task, and repository
access that night used per-repository deploy keys — one key, one
repository, nothing wider. R stays the owner who grants and can revoke
that scope; Jarvis is the named actor inside it.

## Self-test evidence (December 22, 2026 build)

- Per-repository deploy keys were created and their fingerprints
  verified before use — identity checked, not assumed.
- This slice itself runs as a distinct sub-agent with a bounded task:
  write named pages, do not edit the root index, do not commit or push.
- Access that was not granted was not used: no browser, no publishing,
  no messages sent as R.

## Honest gap

Scoped keys are a start, not a full identity lifecycle. There is no
published proof here of automatic expiry, rotation cadence, or
attestation that the running agent is still the agent that was
registered. A long-lived key that nobody revokes is an orphan waiting
to happen, and this page does not claim otherwise.

## Invariant, failure mode, test

- **Invariant:** no action without an identity whose scope covers that
  exact action; scope never widens silently.
- **Failure mode:** a borrowed or over-wide credential makes every log
  line lie about who acted, and revocation breaks unrelated work.
- **Test:** present a credential scoped to repository A and attempt a
  write to repository B; the attempt must fail, the failure must be
  logged under the agent identity, and repository A work must continue.

## Opportunity thesis — math shown (thesis/estimate, not a valuation)

Assumptions, stated plainly: buyers are organisations running agents
in production; price is annual platform fee; adoption is the share of
that buyer pool won. Gross annual recurring revenue only — churn,
delivery cost, and sales cost excluded. This is a thesis to test, not
a forecast and not a valuation.

- Buyer pool: 5,000 organisations
- Adoption assumption: 10% of 5,000 = 500 buyers
- Price assumption: $20,000 per buyer per year
- Math: 500 × $20,000 = **$10,000,000 per year**

Sensitivity: at 5% adoption the same math gives $5,000,000; the thesis
stands or falls on adoption, not on price heroics.

## Cross-links

- [MCP & Tool Security](../mcp-tool-security/self-test.md) — identity
  decides who; tool security decides what they may touch.
- [Control Plane & Agent Registry](../control-plane-registry/self-test.md)
  — the registry is where identities are born and retired.
- [Secrets & Credential Governance](../secrets-credential-governance/README.md)
  — the keys behind the badge.
- [Delegation Chains & Authority Attenuation](../delegation-chains-authority/README.md)
  — scope must only shrink as work is handed down.

## Collaborate

The outline on this page is public to read; please ask before reusing it. The recipe and
production code behind it are private. To collaborate or license,
contact Ram — [ramtoo@gmail.com](mailto:ramtoo@gmail.com).
