"""Print the public Standing Lane query plan, or check it against a round log."""

import argparse
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1]
QUALIFIERS = {
    "GRADE": '"agent execution" "dependency"',
    "FORTIS": '"agent skills" benchmark',
    "Aegis": '"tool calls" firewall',
    "auditable": '"yzhao062" agent',
    "agent-risk": '"Zhao" logs',
    "agent-audit": '"HeadyZhang"',
    "Topology Matters": '"memory leakage"',
    "No Attacker Needed": '"cross-user"',
}


def artifacts():
    text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    tables = text.split("### Artifacts to Search Every Round", 1)[1].split("### Concept Vocabulary", 1)[0]
    for row in tables.splitlines():
        if row.startswith("| ") and not row.startswith("| Work |"):
            work, identifiers = (cell.strip() for cell in row.strip("|").split("|"))
            name = work.split(" (")[0].strip("`")
            keys = re.findall(r"arXiv:([\d.]+)|DOI (\S+?)(?=,|$)|`([^`]+)`", identifiers)
            terms = [a or b or c for a, b, c in keys]
            for ssrn in re.findall(r"SSRN:(\d+)", identifiers):
                terms.append(f"abstract_id={ssrn}")
            yield name, terms


def plan():
    for work, keys in artifacts():
        yield work, f'"{work}" {QUALIFIERS.get(work, "")}'.rstrip()
        for key in keys:
            yield work, f'"{key}"'
    bank = (SKILL / "references/search-queries.md").read_text(encoding="utf-8")
    section = bank.split("### Research Questions and Evidence", 1)[1].split("### Additional Artifact Queries", 1)[0]
    blocks = re.findall(r"^#### (.+)\n\n```\n([^`]+)```", section, re.M)
    if not blocks or len(blocks) != section.count("#### "):
        raise ValueError("Expected a query block for each research question")
    for question, queries in blocks:
        for query in queries.splitlines():
            if query.strip():
                yield question, query.strip()


def check(log, planned=None):
    results = defaultdict(set)
    for line in log:
        row = json.loads(line)
        n = row.get("n_results")
        if row.get("error") or row.get("status") in {"blocked", "error", "failed"}:
            state = "blocked"
        elif type(n) is int and n >= 0 and row.get("engine"):
            state = "hits" if n else "zero"
        else:
            state = "incomplete"
        results[row["query"].strip()].add(state)
    for focus, query in (plan() if planned is None else planned):
        state = next((s for s in ("hits", "zero", "blocked", "incomplete")
                      if s in results[query]), "missing")
        yield focus, query, state


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", type=Path, metavar="QUERIES.jsonl")
    parser.add_argument("--plan", type=Path, help="Check a saved TSV instead of today's inventory")
    args = parser.parse_args()
    planned = None
    if args.plan:
        if not args.check:
            parser.error("--plan requires --check")
        planned = [line.split("\t") for line in args.plan.read_text(encoding="utf-8").splitlines()]
        if not planned or any(len(row) != 2 or not all(row) for row in planned):
            parser.error("Expected nonempty focus and query columns in the saved plan")
    if args.check:
        with args.check.open(encoding="utf-8") as log:
            rows = list(check(log, planned))
        for focus, query, state in rows:
            print(f"{state}\t{focus}\t{query}")
        counts = Counter(state for _, _, state in rows)
        print(dict(counts))
        if counts.keys() - {"hits", "zero"}:
            raise SystemExit(1)
    else:
        for focus, query in plan():
            print(f"{focus}\t{query}")
