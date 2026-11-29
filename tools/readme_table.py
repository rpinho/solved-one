#!/usr/bin/env python3
"""Rewrite the README's start-here list, problem index and long-tail index."""

import argparse

from families import FAMILIES, group_records
from problem_records import ROOT, SITE, holder_text, markdown_row, natural, records

START, END = "<!-- problems:start -->", "<!-- problems:end -->"

# Problems a stranger recognises and can move, in display order: (slug, what it is).
START_HERE = [
    ("erdos-142", "Largest subsets of 1..N with no k-term arithmetic progression"),
    ("erdos-36-upper", "Erdős minimum overlap problem, upper bound"),
    ("erdos-128-sparse-half", "Find a triangle-free graph with no sparse half"),
    ("erdos-112-k3-6", "Digraph Ramsey number: no independent 3-set, no transitive 6-tournament"),
    ("physics-thomson-436", "Lowest Coulomb energy of 436 charges on a sphere"),
    ("golomb-ruler-29", "Shortest Golomb ruler with 29 marks"),
    ("physics-equal-circles-square-121", "Largest radius for 121 equal circles in a unit square"),
    ("physics-equal-circles-circle-100", "Largest radius for 100 equal circles in a unit disk"),
    ("code-gf2-100-11", "Best minimum distance of a binary linear [100,11] code"),
    ("covering-design-11-6-5", "Fewest 6-sets covering every 5-subset of 11 points"),
]


def long_tail(slug, record):
    """Bulk existence sweeps and self-staged problems: kept, but listed below the main index."""
    return record.get("status") == "Sun sweep" or slug.startswith("biology-ppm-")


def rows_for(problem_records, keep):
    rows = [
        (record["name"], record["value"], holder_text(record), f"[Problem](problems/{slug}/PROBLEM.md)")
        for slug, record in problem_records.items()
        if "family" not in record and keep(slug, record)
    ]
    rows.sort(key=lambda row: natural(row[0]))
    return rows


def render(rows, header=("Problem or family", "Current best or instances", "Holder or source", "Link")):
    lines = ["| " + " | ".join(header) + " |", "| " + " | ".join("---" for _ in header) + " |"]
    lines.extend(markdown_row(row) for row in rows)
    return "\n".join(lines)


def table(problem_records):
    rows = rows_for(problem_records, lambda slug, record: not long_tail(slug, record))
    for family, instances in group_records(problem_records).items():
        metadata = FAMILIES[family]
        count = len(instances)
        label = f"{count} instance" if count == 1 else f"{count} instances"
        rows.append((metadata.title, label, metadata.source, f"[Family](families/{family}.md)"))
    rows.sort(key=lambda row: natural(row[0]))
    return render(rows), len(rows)


def badge(slug, alt, target):
    endpoint = f"https://img.shields.io/endpoint?url={SITE}badges/{slug}.json"
    return f"[![{alt}]({endpoint})]({target})"


def start_here(problem_records):
    rows = []
    for slug, what in START_HERE:
        record = problem_records[slug]
        rows.append((f"[{record['name']}](problems/{slug}/PROBLEM.md)", what,
                     badge(slug, record["value"], f"{SITE}problems.html#{slug}"),
                     f"`submissions/{slug}/<github-handle>-<n>.{record['extension']}`"))
    return render(rows, ("Problem", "What it is", "Current best", "File to send"))


def tail_table(problem_records):
    return render(rows_for(problem_records, long_tail))


def replace_block(text, block, replacement):
    first, marker, tail = text.partition(f"<!-- {block}:start -->")
    _, end, rest = tail.partition(f"<!-- {block}:end -->")
    if not (marker and end):
        raise ValueError(f"missing generated {block} markers")
    return f"{first}{marker}\n{replacement}\n{end}{rest}"


def render_readme(text, problem_records):
    badges = (badge("records-held", "Records held", SITE) + " "
              + badge("players", "Players", SITE) + " "
              + badge("checked", "Submissions checked by CI", "#how-i-prevent-cheating")
              + f" · [Leaderboard]({SITE})")
    text = replace_block(text, "badges", badges)
    text = replace_block(text, "start", start_here(problem_records))
    text = replace_block(text, "problems", table(problem_records)[0])
    return replace_block(text, "longtail", tail_table(problem_records))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="report a stale index without writing")
    args = parser.parse_args()
    readme = ROOT / "README.md"
    text = readme.read_text(encoding="utf-8")
    index = records()
    new = render_readme(text, index)
    if args.check:
        if new != text:
            parser.exit(1, "README problem table is stale: run python3 tools/readme_table.py\n")
    else:
        readme.write_text(new, encoding="utf-8")
    print(f"{table(index)[1]} index rows, {len(START_HERE)} start-here rows, "
          f"{len(rows_for(index, long_tail))} long-tail rows")


if __name__ == "__main__":
    main()
