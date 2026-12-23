#!/usr/bin/env python3
"""Build every trend score, verdict and source from one file.

Copyright (c) 2026 Ramkumar Bharathan. All rights reserved.
See ../LICENSE and ../NOTICE.md. Contact: ramtoo@gmail.com

``trends/scores.json`` is the only place a score lives. This script works
out each verdict from the published rule and writes it into the trend
pages, both index tables and the one-line explainers.

    python3 tools/build_trends.py           write the pages
    python3 tools/build_trends.py --check   fail if any page is out of date

Standard library only.
"""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LEVELS = ("High", "Medium", "Low")
ORDER = ("ACT NOW", "CONTROL FIRST", "BUILD", "WATCH")
COLOUR = {"ACT NOW": "137333", "CONTROL FIRST": "B3261E", "BUILD": "B06000", "WATCH": "5F6368"}
HYPE_GAP = 4


def verdict(evidence, consequence):
    """The published rule. Momentum is deliberately not an input."""
    if consequence not in LEVELS:
        raise ValueError(consequence)
    if consequence == "High":
        return "ACT NOW" if evidence >= 6 else "CONTROL FIRST"
    if consequence == "Medium" and evidence >= 6:
        return "BUILD"
    return "WATCH"


def close_call(evidence, consequence):
    """True when moving evidence by one point would change the verdict."""
    here = verdict(evidence, consequence)
    return any(verdict(e, consequence) != here for e in (evidence - 1, evidence + 1))


MEANING = {
    ("ACT NOW", "Use"): "It is already in use and one failure can do serious harm. Put limits on it today.",
    ("ACT NOW", "Control"): "The practice is established and one failure can do serious harm. Put it in place today.",
    ("CONTROL FIRST", "Use"): "Do not scale it yet. Small pilots only, with a named human signing.",
    ("CONTROL FIRST", "Control"): "This control is not settled yet. Use a manual safeguard, and do not scale agents that depend on it.",
    ("BUILD", "Use"): "Plan it into normal work.",
    ("BUILD", "Control"): "Plan it into normal work.",
    ("WATCH", "Use"): "Follow it and spend little for now.",
    ("WATCH", "Control"): "Follow it and spend little for now.",
}


def load():
    data = json.loads((ROOT / "trends" / "scores.json").read_text(encoding="utf-8"))
    for t in data["trends"]:
        t["verdict"] = verdict(t["evidence"], t["consequence"])
        t["gap"] = t["momentum"] - t["evidence"]
        t["hype"] = t["gap"] >= HYPE_GAP
        t["close"] = close_call(t["evidence"], t["consequence"])
    return data


def swap(text, start, end, body, where):
    """Replace what sits between two literal markers, once."""
    i = text.find(start)
    j = text.find(end, i + len(start))
    if i < 0 or j < 0 or text.count(start) != 1:
        raise SystemExit(f"{where}: cannot find a single {start!r} .. {end!r}")
    return text[: i + len(start)] + body + text[j:]


def badge(label, value, colour):
    value = value.replace("-", "--").replace(" ", "_").replace("/", "%2F")
    return f"![{label}](https://img.shields.io/badge/{label.lower()}-{value}-{colour}?style=flat-square)"


def page(t, text, by_number, reviewed):
    top = " ".join([
        badge("Verdict", t["verdict"], COLOUR[t["verdict"]]),
        badge("Momentum", f"{t['momentum']}/10", "76B900"),
        badge("Evidence", f"{t['evidence']}/10", "F9AB00"),
        badge("Consequence", t["consequence"], "5F6368"),
        "![Production code](https://img.shields.io/badge/production_code-private-B3261E?style=flat-square)",
    ])
    hype = "\n**Hype warning:** momentum is well ahead of evidence here.\n" if t["hype"] else ""
    head = (
        f"\n\n{top}\n\n"
        f"Momentum **{t['momentum']}/10** · Evidence **{t['evidence']}/10** · "
        f"Consequence **{t['consequence']}** · Verdict **{t['verdict']}**\n\n"
        f"**{t['kind']}.** {MEANING[t['verdict'], t['kind']]}\n\n"
        "Scores are our judgement, not figures from a source.\n"
        "[How verdicts are set](../README.md#how-verdicts-are-set) · [All 50 trends](../README.md)\n"
        f"{hype}\n"
    )
    title = f"# {t['number']} · {t['title']}"
    text = swap(text, title, "## The trend", head, t["slug"])

    lines = ["## Why this verdict\n", f"**Consequence if the control is missing: {t['consequence']}.** {t['why']}\n"]
    if "evidence_change" in t:
        lines.append(f"Evidence was {t['before']['evidence']} before the {reviewed} review. {t['evidence_change']}\n")
    if t["close"]:
        lines.append("Close call: one point of evidence either way would change this verdict.\n")
    if t["overlaps"]:
        near = ", ".join(f"[{by_number[n]['title']}](../{by_number[n]['slug']}/README.md)" for n in t["overlaps"])
        lines.append(f"Overlaps with: {near}.\n")
    s = t["source"]
    lines.append("## A source to start with\n")
    if s:
        lines.append(f"[{s['title']}]({s['url']}) — {s['publisher']}. Link checked on {reviewed}. It supports\n"
                     "the topic; it did not set the score.\n")
    else:
        lines.append("None. This review found no standards body or government that certifies individual AI\n"
                     "agents, and that absence is why the evidence score is so low.\n")
    block = "\n".join(lines) + "\n"
    if "## Why this verdict\n" in text:
        i = text.index("## Why this verdict\n")
        text = text[:i] + text[text.index("## Withheld by design"):]
    return text.replace("## Withheld by design", block + "## Withheld by design", 1)


def self_test(t, text):
    """Keep the verdict quoted at the top of a self-test page in step."""
    new, n = re.subn(r"(· Verdict:\s+)\*\*[A-Z +]+\*\*", rf"\g<1>**{t['verdict']}**", text, count=1)
    if n != 1:
        raise SystemExit(f"{t['slug']}/self-test.md: verdict line not found")
    return new


def table(trends, prefix):
    rows = ["| # | Trend | Kind | Momentum | Evidence | Consequence | Verdict |", "|---|---|---|---|---|---|---|"]
    for t in trends:
        flag = (" · close call" if t["close"] else "") + (" · hype" if t["hype"] else "")
        rows.append(f"| {t['number']} | [{t['title']}]({prefix}{t['slug']}/README.md) | {t['kind']} | {t['momentum']} | "
                    f"{t['evidence']} | {t['consequence']} | **{t['verdict']}**{flag} |")
    return "\n" + "\n".join(rows) + "\n"


def changes(trends, reviewed):
    rows = ["| # | Trend | Evidence | Verdict before | Verdict now |", "|---|---|---|---|---|"]
    n = 0
    for t in trends:
        b = t["before"]
        if b["verdict"] == t["verdict"] and b["evidence"] == t["evidence"]:
            continue
        n += 1
        e = str(t["evidence"]) if b["evidence"] == t["evidence"] else f"{b['evidence']} → {t['evidence']}"
        rows.append(f"| {t['number']} | {t['title']} | {e} | {b['verdict']} | {t['verdict']} |")
    return f"\n{n} of {len(trends)} trends changed in the {reviewed} review.\n\n" + "\n".join(rows) + "\n"


def counts(trends):
    return "\n" + " · ".join(f"**{v}** {sum(t['verdict'] == v for t in trends)}" for v in ORDER) + (
        f"\n\n{sum(t['close'] for t in trends)} of {len(trends)} are close calls: one point of evidence would change the verdict.\n")


def explainers(trends):
    out = []
    for v in ORDER:
        group = [t for t in trends if t["verdict"] == v]
        out.append(f"\n## {v} — {len(group)} trends\n")
        out += [f"- [{t['title']}](../trends/{t['slug']}/README.md): \"{t['say']}\"" for t in group]
    return "\n".join(out) + "\n\n"


def build():
    data = load()
    trends, reviewed = data["trends"], data["reviewed"]
    by_number = {t["number"]: t for t in trends}
    out = {}
    for t in trends:
        p = ROOT / "trends" / t["slug"] / "README.md"
        out[p] = page(t, p.read_text(encoding="utf-8"), by_number, reviewed)
        q = p.with_name("self-test.md")
        if q.exists():
            out[q] = self_test(t, q.read_text(encoding="utf-8"))
    index = ROOT / "trends" / "README.md"
    text = index.read_text(encoding="utf-8")
    text = swap(text, "<!-- counts -->", "<!-- /counts -->", counts(trends), "index")
    text = swap(text, "<!-- table -->", "<!-- /table -->", table(trends, ""), "index")
    out[index] = swap(text, "<!-- changes -->", "<!-- /changes -->", changes(trends, reviewed), "index")
    root = ROOT / "README.md"
    out[root] = swap(root.read_text(encoding="utf-8"), "<!-- table -->", "<!-- /table -->", table(trends, "trends/"), "root")
    say = ROOT / "docs" / "one-line-explainers.md"
    out[say] = swap(say.read_text(encoding="utf-8"), "<!-- list -->", "<!-- /list -->", explainers(trends), "explainers")
    return out


def main():
    check = "--check" in sys.argv[1:]
    stale = []
    for path, text in build().items():
        if path.read_text(encoding="utf-8") != text:
            stale.append(str(path.relative_to(ROOT)))
            if not check:
                path.write_text(text, encoding="utf-8")
    if check and stale:
        raise SystemExit("Out of date, run tools/build_trends.py:\n  " + "\n  ".join(stale))
    print("Up to date." if not stale else f"Wrote {len(stale)} files.")


if __name__ == "__main__":
    main()
