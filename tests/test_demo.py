"""Checks that the synthetic demo obeys the public contracts it advertises.

Copyright (c) 2026 Ramkumar Bharathan. All rights reserved.
Standard library only. Run: python3 -m unittest discover -s tests
"""

import copy
import json
import sys
import unittest
from dataclasses import asdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "demo"))

import run_demo  # noqa: E402

TYPES = {"string": str, "integer": int, "boolean": bool, "object": dict, "array": list}


def contract_errors(schema_name, value):
    """Check required, unexpected, type and enum rules of a flat schema."""
    schema = json.loads((ROOT / "schemas" / schema_name).read_text(encoding="utf-8"))
    errors = [f"missing {k}" for k in schema["required"] if k not in value]
    for key, item in value.items():
        rule = schema["properties"].get(key)
        if rule is None:
            errors.append(f"unexpected {key}")
            continue
        if type(item) is not TYPES[rule["type"]]:
            errors.append(f"wrong type for {key}")
        if "enum" in rule and item not in rule["enum"]:
            errors.append(f"value not allowed for {key}")
    return errors


class DemoCase(unittest.TestCase):
    def setUp(self):
        self.decisions = run_demo.run()
        self.pack = run_demo.evidence_pack(self.decisions)
        self.records = [asdict(d) for d in self.decisions]
        self.head = self.records[-1]["record_hash"]


class DemoContracts(DemoCase):
    def test_every_output_matches_its_public_contract(self):
        self.assertEqual(contract_errors("evidence-pack.schema.json", self.pack), [])
        self.assertEqual(contract_errors("agent-identity.schema.json", self.pack["agent"]), [])
        for record in self.records:
            self.assertEqual(contract_errors("audit-log-record.schema.json", record), [])

    def test_only_allowed_actions_execute_and_unknown_fails_closed(self):
        for d in self.decisions:
            self.assertEqual(d.executed, d.decision == "ALLOW")
        self.assertEqual(run_demo.gate("never_heard_of_it")[0], "DENY")

    def test_committed_sample_is_current(self):
        out = ROOT / "demo" / "output"
        self.assertEqual(json.loads((out / "evidence-pack.json").read_text(encoding="utf-8")), self.pack)
        self.assertEqual((out / "evidence-pack.md").read_text(encoding="utf-8"), run_demo.render_markdown(self.pack))


class DemoAuditChain(DemoCase):
    def test_untouched_log_verifies(self):
        self.assertEqual(run_demo.verify(self.records, self.head), [])

    def test_editing_any_field_of_any_record_is_caught(self):
        for i, record in enumerate(self.records):
            for key in record:
                changed = copy.deepcopy(self.records)
                old = changed[i][key]
                changed[i][key] = (not old) if isinstance(old, bool) else (old + 1 if isinstance(old, int) else old + "x")
                self.assertTrue(run_demo.verify(changed, self.head), (i, key))

    def test_removed_and_reordered_records_are_caught(self):
        self.assertTrue(run_demo.verify(self.records[:2] + self.records[3:]))
        self.assertTrue(run_demo.verify([self.records[1], self.records[0]] + self.records[2:]))

    def test_cut_off_ending_needs_the_outside_hash(self):
        self.assertEqual(run_demo.verify(self.records[:-1]), [])
        self.assertTrue(run_demo.verify(self.records[:-1], self.head))


if __name__ == "__main__":
    unittest.main()
