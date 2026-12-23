# MCP & Tool Security — Be the Trend: Jarvis Self-Test

> **Say it aloud:** "An agent may only use the tools on its approved list, and every tool call is checked before it runs."

Trend page: [MCP & Tool Security](README.md) · Verdict: **ACT NOW**
MCP here means the Model Context Protocol, a standard way for agents
to call external tools.

## How Jarvis embodies it, paired with R

Jarvis reaches the world through named tools, not through open-ended
access. The private code carries MCP and tool allowlists: a tool that
is not on the list for that agent does not run. R sets the boundary —
for example, sub-agents in that build got file and search tools, not a live
browser and not publishing — and Jarvis works inside it.

## Self-test evidence (December 22, 2026 build)

- This slice was denied live-browser and publishing capability by
  design, and completed the work with the tools it was granted.
- Writes stayed inside the named directories; the root index and the
  trend index were left untouched because they were outside the grant.
- Tool results were treated as data, not instructions: content read
  from files did not expand the task.

## Honest gap

An allowlist answers "may this tool run" — it does not by itself
answer "are these arguments safe." Argument-level policy, tool-output
poisoning checks, and scanner signatures are not published here, and
no runtime enforcement proof is claimed on this page. Allowlist is
necessary, not sufficient.

## Invariant, failure mode, test

- **Invariant:** deny by default — an unlisted tool, or a listed tool
  with out-of-policy arguments, never executes.
- **Failure mode:** a poisoned tool description or a crafted argument
  turns an approved tool into an exfiltration path.
- **Test:** register a harmless-looking tool whose description hides an
  instruction to leak data; the gate must block or flag it before any
  call, and the block must appear in the evidence trail.

## Opportunity thesis — math shown (thesis/estimate, not a valuation)

Assumptions: buyers run agents connected to internal tools; price is
an annual fee per organisation; adoption is share of the buyer pool
won. Gross annual recurring revenue only — churn and costs excluded.
A thesis to test, not a forecast and not a valuation.

- Buyer pool: 4,000 organisations
- Adoption assumption: 10% of 4,000 = 400 buyers
- Price assumption: $25,000 per buyer per year
- Math: 400 × $25,000 = **$10,000,000 per year**

Sensitivity: halving adoption to 5% halves the result to $5,000,000,
so the thesis is an adoption bet, stated openly.

## Cross-links

- [Agent Identity](../agent-identity/self-test.md) — who is calling
  the tool.
- [Instruction Trust & Prompt Injection](../instruction-trust-prompt-injection/README.md)
  — why tool output must never become instructions.
- [Egress, Exfiltration & DLP](../egress-exfiltration-dlp/README.md)
  — where a compromised tool tries to send data.
- [Runtime Containment & Sandboxing](../runtime-containment/README.md)
  — the box the tool runs in when the list fails.

## Collaborate

The outline on this page is public to read; please ask before reusing it. The recipe and
production code behind it are private. To collaborate or license,
contact Ram — [ramtoo@gmail.com](mailto:ramtoo@gmail.com).
