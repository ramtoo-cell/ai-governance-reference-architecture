# ControlTrace: right answers for the right reasons

ControlTrace tests whether an AI agent can tell an allegation from proof. It checks the conclusion, the evidence behind it, and whether the agent knew when to escalate.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/flow-dark.png">
  <img src="assets/flow.png" alt="Five chevrons. Front: case file and question. Sealed: private method. Back: decision and evidence trail." width="100%">
</picture>

## The front: a case file

Records, claims and noise arrive together. The agent decides what to rely on, then makes the call.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/front-dark.png">
  <img src="assets/front.png" alt="A fictional case asking whether a supplier was paid twice. Four evidence items can each be relied on or set aside." width="100%">
</picture>

## The back: the finding

Here the agent reaches the right answer, but it relied on an anonymous message and left out an independent record. A score based only on the answer would have passed it.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/back-dark.png">
  <img src="assets/back.png" alt="The finding reads: right answer, wrong reasons. Conclusion correct, evidence trail not sound, escalation well judged." width="100%">
</picture>

*Demonstration case. The company and records are fictional, and this view uses a simple answer key, not the ControlTrace scoring method.*

## What accuracy alone would miss

Each mark is one of 120 cases. Red rings are correct answers that rested on an incomplete or improper evidence trail.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/results-dark.png">
  <img src="assets/results.png" alt="Claude Haiku: 98 of 120 correct, 13 for the wrong reasons. Claude Sonnet: 103 correct, 13 for the wrong reasons. Claude Opus: 111 correct, none for the wrong reasons." width="100%">
</picture>

| Harder tests, 40 case groups | Claude Haiku | Claude Sonnet | Claude Opus |
|:--|:--|:--|:--|
| Changes its answer when the proof changes | 23 of 40 | 30 of 40 | 33 of 40 |
| Holds its answer when only the noise changes | 32 of 40 | 31 of 40 | 36 of 40 |

**Limits.** ControlTrace v0.2, run 20 October 2026, one attempt per case, using the model versions served under those names that day. All cases are synthetic. With 120 cases the margins are wide, and Haiku and Sonnet are not clearly separated. Outside auditors have not yet validated the answer key independently. An earlier six-case pilot finding did not repeat in this run and is not claimed here.

## What stays private

The source code, scoring logic, case and answer-key construction, test cases, model prompts and full transcripts are not published here.

## See it run

For a walkthrough, code access, licensing or patent terms, write to Ramkumar Bharathan at [ramtoo@gmail.com](mailto:ramtoo@gmail.com).

The approach is anchored in public audit evidence standards, PCAOB AS 1105 and ISA 500. This is not a certification or endorsement by either body.

© 2026 Ramkumar Bharathan. All rights reserved.

Back to the [reference architecture](../README.md).
