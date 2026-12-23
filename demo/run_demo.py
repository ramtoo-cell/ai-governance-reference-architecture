#!/usr/bin/env python3
"""Synthetic demonstration of the AI Governance Reference Architecture.

Copyright (c) 2026 Ramkumar Bharathan. All rights reserved.
See ../LICENSE and ../NOTICE.md. Contact: ramtoo@gmail.com

WHAT THIS IS
    A runnable, synthetic illustration of the *shape* of the architecture:
    an identified agent requests tool calls, a gate returns
    ALLOW / DENY / ESCALATE, every decision is written to a hash-chained
    audit log, and the run ends by emitting an evidence pack
    (Markdown + JSON) an auditor can read.

WHAT THIS IS NOT
    The rules below are toy EXAMPLE rules, written for this demo only.
    The production decision logic, policy logic, drift thresholds and
    mathematics, MCP scanner signatures, cloud tenant configurations,
    and test corpus are withheld by design and do not appear here in
    any form. Nothing in this file is the production implementation.

Standard library only. Synthetic data only. No network, no credentials.
Run:  python3 demo/run_demo.py
"""

from __future__ import annotations

import hashlib
import json
from dataclasses import asdict, dataclass, field
from pathlib import Path

# ---------------------------------------------------------------------------
# Synthetic agent identity (shape only — see schemas/agent-identity.schema.json)
# ---------------------------------------------------------------------------

AGENT = {
    "agent_id": "agent-example-invoice-helper",
    "display_name": "Invoice Helper (synthetic example)",
    "owner": "example-owner",
    "purpose": "Read synthetic invoices and propose next steps for human review.",
    "environment": "demo",
    "status": "active",
}

# ---------------------------------------------------------------------------
# Toy EXAMPLE rules — illustrative only, NOT the production policy logic.
# The real policy/decision logic is withheld by design (see docs/flow.md).
# ---------------------------------------------------------------------------

EXAMPLE_TOOL_RULES = {
    # tool name: (decision, example reason)
    "read_invoice": ("ALLOW", "EXAMPLE rule: read-only lookup inside the demo scope."),
    "summarize_invoice": ("ALLOW", "EXAMPLE rule: summarising data already read."),
    "send_payment": ("ESCALATE", "EXAMPLE rule: money movement always needs a human approver."),
    "export_records": ("DENY", "EXAMPLE rule: bulk export is outside this agent's demo scope."),
    "delete_records": ("DENY", "EXAMPLE rule: destructive actions are never in scope."),
}

# Synthetic tool-call requests the demo agent attempts, in order.
EXAMPLE_REQUESTS = [
    ("read_invoice", {"invoice_id": "INV-EXAMPLE-001"}),
    ("summarize_invoice", {"invoice_id": "INV-EXAMPLE-001"}),
    ("send_payment", {"invoice_id": "INV-EXAMPLE-001", "payee": "Example Supplier Ltd"}),
    ("export_records", {"destination": "external-example"}),
    ("delete_records", {"invoice_id": "INV-EXAMPLE-001"}),
    ("unknown_tool", {"note": "not in the example rule table"}),
]


@dataclass
class Decision:
    sequence: int
    agent_id: str
    action: str
    decision: str  # ALLOW | DENY | ESCALATE
    reason: str
    executed: bool
    previous_hash: str
    record_hash: str = field(default="")

    def seal(self) -> None:
        """Hash-chain this record to the previous one (tamper evidence)."""
        self.record_hash = record_digest(asdict(self))


def record_digest(record: dict) -> str:
    """SHA-256 over every field of a record except its own hash."""
    payload = json.dumps(
        {k: v for k, v in record.items() if k != "record_hash"},
        sort_keys=True,
    )
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def verify(records: list[dict], expected_head: str | None = None) -> list[str]:
    """Re-check a log. Returns the problems found; an empty list means none.

    What a bare hash chain proves: an edited, reordered, or removed record
    in the middle is caught. What it cannot prove by itself: that the end
    of the log was not cut off, or that someone did not rebuild the whole
    chain. Both need the last hash kept somewhere the writer cannot change;
    pass it as ``expected_head``.
    """
    problems = []
    previous_hash = "GENESIS"
    for position, record in enumerate(records, start=1):
        if record.get("sequence") != position:
            problems.append(f"record {position}: sequence is {record.get('sequence')}")
        if record.get("previous_hash") != previous_hash:
            problems.append(f"record {position}: does not follow the record before it")
        if record.get("record_hash") != record_digest(record):
            problems.append(f"record {position}: contents do not match its hash")
        previous_hash = record.get("record_hash")
    if expected_head is not None and previous_hash != expected_head:
        problems.append("last hash differs from the one held outside the log")
    return problems


def gate(tool: str) -> tuple[str, str]:
    """EXAMPLE gate. Unknown tools fail closed.

    The production decision logic and policy logic are withheld by design;
    this table exists only so the demo can run end to end.
    """
    if tool in EXAMPLE_TOOL_RULES:
        return EXAMPLE_TOOL_RULES[tool]
    return ("DENY", "EXAMPLE rule: unknown tool, fail closed.")


def run() -> list[Decision]:
    decisions: list[Decision] = []
    previous_hash = "GENESIS"
    for sequence, (tool, _arguments) in enumerate(EXAMPLE_REQUESTS, start=1):
        decision, reason = gate(tool)
        record = Decision(
            sequence=sequence,
            agent_id=AGENT["agent_id"],
            action=tool,
            decision=decision,
            reason=reason,
            executed=(decision == "ALLOW"),
            previous_hash=previous_hash,
        )
        record.seal()
        previous_hash = record.record_hash
        decisions.append(record)
    return decisions


def evidence_pack(decisions: list[Decision]) -> dict:
    counts = {"ALLOW": 0, "DENY": 0, "ESCALATE": 0}
    for d in decisions:
        counts[d.decision] += 1
    return {
        "pack_type": "synthetic-demo-evidence-pack",
        "generated_by": "demo/run_demo.py (synthetic example, not production)",
        "agent": AGENT,
        "decision_counts": counts,
        "decisions": [asdict(d) for d in decisions],
        "withheld_by_design": [
            "production decision logic",
            "production policy logic",
            "drift thresholds and mathematics",
            "MCP scanner signatures",
            "cloud tenant configurations",
            "production test corpus",
        ],
        "contact": "Ramkumar Bharathan — ramtoo@gmail.com · github.com/ramtoo-cell",
    }


def render_markdown(pack: dict) -> str:
    lines = [
        "# Synthetic Evidence Pack (demo output)",
        "",
        "Generated by `demo/run_demo.py` on synthetic data. Toy EXAMPLE rules",
        "only — the production decision logic, policy logic, drift thresholds",
        "and mathematics, MCP scanner signatures, cloud tenant configurations,",
        "and test corpus are withheld by design.",
        "",
        f"- Agent: `{pack['agent']['agent_id']}` ({pack['agent']['display_name']})",
        f"- Owner: {pack['agent']['owner']}",
        f"- Purpose: {pack['agent']['purpose']}",
        "",
        "## Decisions",
        "",
        "| # | Action | Decision | Executed | Reason |",
        "|---|---|---|---|---|",
    ]
    for d in pack["decisions"]:
        lines.append(
            f"| {d['sequence']} | `{d['action']}` | **{d['decision']}** | "
            f"{'yes' if d['executed'] else 'no'} | {d['reason']} |"
        )
    lines += [
        "",
        "## Audit chain",
        "",
        "Each record carries the hash of the previous record, so an edited,",
        "reordered, or removed record in the middle is caught by `verify()`.",
        "A cut-off ending or a fully rebuilt chain is caught only if the last",
        "hash below is also kept somewhere the log's writer cannot change.",
        "",
        "| # | Previous hash | Record hash |",
        "|---|---|---|",
    ]
    for d in pack["decisions"]:
        lines.append(
            f"| {d['sequence']} | `{d['previous_hash'][:16]}…` | `{d['record_hash'][:16]}…` |"
        )
    lines += [
        "",
        "## Withheld by design",
        "",
    ]
    lines += [f"- {item}" for item in pack["withheld_by_design"]]
    lines += [
        "",
        f"For code, license, or patent terms, contact {pack['contact']}.",
        "",
    ]
    return "\n".join(lines)


def main() -> None:
    decisions = run()
    pack = evidence_pack(decisions)

    print("AI Governance Reference Architecture — synthetic demo")
    print(f"Agent: {AGENT['agent_id']}  (owner: {AGENT['owner']})")
    print("Toy EXAMPLE rules only; production logic withheld by design.\n")
    for d in decisions:
        print(f"  {d.sequence}. {d.action:<18} -> {d.decision:<8} executed={'yes' if d.executed else 'no'}")
        print(f"     {d.reason}")
    counts = pack["decision_counts"]
    print(
        f"\nDecisions: {len(decisions)} total — "
        f"ALLOW {counts['ALLOW']}, ESCALATE {counts['ESCALATE']}, DENY {counts['DENY']}"
    )

    output_dir = Path(__file__).resolve().parent / "output"
    output_dir.mkdir(parents=True, exist_ok=True)
    json_path = output_dir / "evidence-pack.json"
    md_path = output_dir / "evidence-pack.md"
    json_path.write_text(json.dumps(pack, indent=2) + "\n", encoding="utf-8")
    md_path.write_text(render_markdown(pack), encoding="utf-8")
    saved = json.loads(json_path.read_text(encoding="utf-8"))["decisions"]
    problems = verify(saved, expected_head=decisions[-1].record_hash)
    print(f"Audit chain re-checked from disk: {'intact' if not problems else problems}")
    print(f"Evidence pack written: {md_path}")
    print(f"Evidence pack written: {json_path}")
    print("\nFor code, license, or patent terms, contact Ramkumar Bharathan — ramtoo@gmail.com")


if __name__ == "__main__":
    main()
