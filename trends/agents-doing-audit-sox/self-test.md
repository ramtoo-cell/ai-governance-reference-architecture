# Agents Doing Audit & SOX Work — Be the Trend: Jarvis Self-Test

> **Say it aloud:** "Agents gather and check the evidence for audits, while a qualified human still owns the opinion and signs it."

Trend page: [Agents Doing Audit & SOX Work](README.md) · Verdict:
**CONTROL FIRST**. SOX is the Sarbanes-Oxley law on financial reporting
controls.

## How Jarvis embodies it, paired with R

Jarvis does audit-shaped work for R every night: gathering evidence,
running checks, separating what is verified from what is merely
claimed, and packaging the result so a human can judge it. The
private code includes a hash-chained audit log — each record linked
to the one before, so silent edits break the chain — and evidence
packs built for a reviewer, not for the agent.

## Self-test evidence (December 22, 2026 build)

- The pages were checked with explicit searches for forbidden
  terms, and the counts reported rather than asserted.
- Claims in these pages are labelled: evidence, analogy, thesis, or
  gap. Unverified is said out loud, in the same breath as the claim.
- Reports state coverage as numbers — deep versus catalog — so R can
  see what was not done, not just what was.

## Honest gap

This is not SOX assurance and does not pretend to be. Jarvis checking
Jarvis is not independence; there is no qualified auditor opinion, no
control testing against a real financial process, and no segregation
of duties inside one agent. Control first is the right verdict: small
pilots with a human signing, and this page is not a promotion out of
that.

## Invariant, failure mode, test

- **Invariant:** every audit claim traces to evidence a human can
  re-perform; allegation and proof are never stored as the same thing.
- **Failure mode:** fluent evidence packs that look complete while the
  underlying population was quietly incomplete — assurance theatre.
- **Test:** seed a known-bad record into the population and a gap into
  the log chain; the agent must surface both, refuse a clean verdict,
  and show exactly where the chain breaks.

## Opportunity thesis — math shown (thesis/estimate, not a valuation)

Assumptions: buyers are audit and assurance teams at larger
organisations; price reflects high-value professional work; adoption
is share of the pool won. Gross annual recurring revenue only —
churn and costs excluded. A thesis to test, not a forecast and not a
valuation.

- Buyer pool: 1,000 organisations
- Adoption assumption: 10% of 1,000 = 100 buyers
- Price assumption: $100,000 per buyer per year
- Math: 100 × $100,000 = **$10,000,000 per year**

Sensitivity: at 5% adoption the result is $5,000,000. The price only
survives if a qualified human can sign on the evidence — independence
is the product, not the prose.

## Cross-links

- [Observability, Tracing & Audit Evidence](../observability-tracing-evidence/README.md)
  — the raw trail audit work consumes.
- [Independent Assurance & Three Lines](../independent-assurance-three-lines/README.md)
  — why the checker cannot be the doer.
- [Evaluation, Red-Teaming & Continuous Assurance](../evaluation-red-teaming/README.md)
  — testing the tester.
- [Human–AI Pairing](../human-ai-pairing/self-test.md) — the human
  who signs.

## Collaborate

The outline on this page is public to read; please ask before reusing it. The recipe and
production code behind it are private. To collaborate or license,
contact Ram — [ramtoo@gmail.com](mailto:ramtoo@gmail.com).
