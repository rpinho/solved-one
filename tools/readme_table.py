#!/usr/bin/env python3
"""Rewrite the README index of stand-alone problems and problem families."""

import argparse

from families import FAMILIES, group_records
from problem_records import ROOT, holder_text, markdown_row, natural, records

START, END = "<!-- problems:start -->", "<!-- problems:end -->"


def table(problem_records):
    rows = [
        (record["name"], record["value"], holder_text(record), f"[Problem](problems/{slug}/PROBLEM.md)")
        for slug, record in problem_records.items()
        if "family" not in record
    ]
    for family, instances in group_records(problem_records).items():
        metadata = FAMILIES[family]
        count = len(instances)
        label = f"{count} instance" if count == 1 else f"{count} instances"
        rows.append((metadata.title, label, metadata.source, f"[Family](families/{family}.md)"))
    rows.sort(key=lambda row: natural(row[0]))
    lines = [
        "| Problem or family | Current best or instances | Holder or source | Link |",
        "| --- | --- | --- | --- |",
    ]
    lines.extend(markdown_row(row) for row in rows)
    return "\n".join(lines), len(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="report a stale index without writing")
    args = parser.parse_args()
    readme = ROOT / "README.md"
    text = readme.read_text(encoding="utf-8")
    body, count = table(records())
    head, rest = text.split(START, 1)
    _, tail = rest.split(END, 1)
    new = f"{head}{START}\n{body}\n{END}{tail}"
    if args.check:
        if new != text:
            parser.exit(1, "README problem table is stale: run python3 tools/readme_table.py\n")
    else:
        readme.write_text(new, encoding="utf-8")
    print(f"{count} index rows")


if __name__ == "__main__":
    main()
