"""Checks that the trend catalogue follows its own published rule.

Copyright (c) 2026 Ramkumar Bharathan. All rights reserved.
Standard library only. Run: python3 -m unittest discover -s tests
"""

import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import build_trends  # noqa: E402


class Trends(unittest.TestCase):
    def setUp(self):
        self.trends = build_trends.load()["trends"]

    def test_the_rule(self):
        for evidence in range(11):
            strong = evidence >= 6
            self.assertEqual(build_trends.verdict(evidence, "High"), "ACT NOW" if strong else "CONTROL FIRST")
            self.assertEqual(build_trends.verdict(evidence, "Medium"), "BUILD" if strong else "WATCH")
            self.assertEqual(build_trends.verdict(evidence, "Low"), "WATCH")
        with self.assertRaises(ValueError):
            build_trends.verdict(9, "Severe")

    def test_close_calls_are_only_where_one_point_matters(self):
        self.assertTrue(build_trends.close_call(5, "High"))
        self.assertTrue(build_trends.close_call(6, "Medium"))
        self.assertFalse(build_trends.close_call(7, "High"))
        self.assertFalse(build_trends.close_call(5, "Low"))

    def test_fifty_complete_rows(self):
        self.assertEqual([t["number"] for t in self.trends], list(range(1, 51)))
        self.assertEqual(len({t["slug"] for t in self.trends}), 50)
        for t in self.trends:
            for key in ("momentum", "evidence"):
                self.assertIn(t[key], range(11), t["slug"])
            self.assertIn(t["kind"], ("Use", "Control"), t["slug"])
            self.assertTrue(t["why"].strip() and t["say"].strip(), t["slug"])
            if t["evidence"] != t["before"]["evidence"]:
                self.assertTrue(t["evidence_change"].strip(), t["slug"])

    def test_sources_are_links_or_openly_missing(self):
        missing = [t["number"] for t in self.trends if t["source"] is None]
        self.assertEqual(missing, [10])
        for t in self.trends:
            if t["source"]:
                self.assertRegex(t["source"]["url"], r"^https://\S+$")

    def test_overlaps_point_both_ways(self):
        near = {t["number"]: set(t["overlaps"]) for t in self.trends}
        for n, others in near.items():
            for other in others:
                self.assertIn(n, near[other])

    def test_every_page_matches_the_scores(self):
        for path, text in build_trends.build().items():
            self.assertEqual(path.read_text(encoding="utf-8"), text, path)

    def test_every_relative_link_and_anchor_resolves(self):
        for path in ROOT.rglob("*.md"):
            for link in re.findall(r"\]\((?!https?:|mailto:)([^)\s]+)\)", path.read_text(encoding="utf-8")):
                name, _, anchor = link.partition("#")
                target = (path.parent / name) if name else path
                self.assertTrue(target.exists(), f"{path}: {link}")
                if anchor:
                    heads = re.findall(r"^#+ (.+)$", target.read_text(encoding="utf-8"), re.M)
                    slugs = {re.sub(r"[^\w\- ]", "", h.lower()).replace(" ", "-") for h in heads}
                    self.assertIn(anchor, slugs, f"{path}: {link}")


if __name__ == "__main__":
    unittest.main()
