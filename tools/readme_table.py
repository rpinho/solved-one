#!/usr/bin/env python3
"""Rewrite the README problem table from each problems/<slug>/best/record.json."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
START, END = "<!-- problems:start -->", "<!-- problems:end -->"


def natural(text):
    return [int(part) if part.isdigit() else part.lower() for part in re.split(r"(\d+)", text)]


def records():
    files = sorted((ROOT / "problems").glob("*/best/record.json"))
    return {file.parents[1].name: json.loads(file.read_text()) for file in files}


def holder_text(record):
    holder = record["holder"]
    status = record.get("status")
    return f"{holder} ({status})" if status else holder


def table(problem_records):
    rows = []
    for slug, record in problem_records.items():
        cells = [record["name"], record["value"], holder_text(record), f"[Problem](problems/{slug}/PROBLEM.md)"]
        rows.append([cell.replace("|", "\\|") for cell in cells])
    rows.sort(key=lambda row: natural(row[0]))
    lines = ["| Problem | Current best | Holder | Link |", "| --- | --- | --- | --- |"]
    lines += ["| " + " | ".join(row) + " |" for row in rows]
    return "\n".join(lines), len(rows)


def main():
    readme = ROOT / "README.md"
    text = readme.read_text()
    body, count = table(records())
    head, rest = text.split(START, 1)
    _, tail = rest.split(END, 1)
    new = f"{head}{START}\n{body}\n{END}{tail}"
    if "--check" in sys.argv:
        if new != text:
            sys.exit("README problem table is stale: run python3 tools/readme_table.py")
        return
    readme.write_text(new)
    print(f"{count} problems")


if __name__ == "__main__":
    main()
