#!/usr/bin/env python3
"""Generate series pages from the family and params in problem records."""

import argparse
from collections import defaultdict
from dataclasses import dataclass

from problem_records import ROOT, holder_text, markdown_row, natural, records


@dataclass(frozen=True)
class Family:
    title: str
    statement: str
    source: str
    credit: str


FAMILIES = {
    "equal-circles-square": Family(
        "Equal circles in a square",
        "For each N, pack N congruent circles inside a square of side length 1, "
        "with disjoint interiors. Maximize their common radius.",
        "[Packomania](https://www.packomania.com/csq/)",
        "Eckard Specht maintains the table.",
    ),
    "equal-circles-circle": Family(
        "Equal circles in a disk",
        "For each N, pack N congruent circles inside a disk of radius 1, "
        "with disjoint interiors. Maximize their common radius.",
        "[Packomania](https://www.packomania.com/cci/)",
        "Eckard Specht maintains the table.",
    ),
    "hard-spheres-cube": Family(
        "Equal spheres in a cube",
        "For each N, pack N congruent spheres inside a cube of side length 1, "
        "with disjoint interiors. Maximize their common radius.",
        "[Packomania](https://www.packomania.com/scu/)",
        "Eckard Specht maintains the table.",
    ),
    "hard-balls-4d": Family(
        "Equal balls in a four-dimensional ball",
        "For each N, pack N congruent four-dimensional balls inside the unit "
        "four-dimensional ball, with disjoint interiors. Maximize their common radius.",
        "[Packomania](https://www.packomania.com/hsp4/)",
        "Eckard Specht maintains the table.",
    ),
    "spherical-code": Family(
        "Spherical codes",
        "For each D and N, place N points on the unit sphere in D-dimensional "
        "Euclidean space. Maximize their smallest mutual angle. Equivalently, "
        "minimize the largest cosine between distinct points.",
        "[Cohn's spherical codes](https://spherical-codes.org/) · "
        "[Sloane's archive](https://neilsloane.com/packings/)",
        "Henry Cohn maintains the current table. N. J. A. Sloane compiled the historical tables.",
    ),
}


def group_records(problem_records):
    groups = defaultdict(list)
    for slug, record in problem_records.items():
        if "family" in record:
            groups[record["family"]].append((slug, record))
    return groups


def page_path(family):
    return ROOT / "families" / f"{family}.md"


def sorted_params(record):
    return sorted(record["params"].items())


def render_page(family, instances):
    metadata = FAMILIES[family]
    lines = [
        f"# {metadata.title}",
        "",
        metadata.statement,
        "",
        f"{metadata.credit} The individual record holders are credited below. {metadata.source}",
        "",
        "| Parameters | Current best | Holder | Link |",
        "| --- | --- | --- | --- |",
    ]
    for slug, record in sorted(
        instances,
        key=lambda entry: [(key, natural(str(value))) for key, value in sorted_params(entry[1])],
    ):
        params = ", ".join(f"{key} = {value}" for key, value in sorted_params(record))
        lines.append(markdown_row((params, record["value"], holder_text(record),
                                   f"[Problem](../problems/{slug}/PROBLEM.md)")))
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="report missing or stale pages without writing")
    args = parser.parse_args()
    groups = group_records(records())
    stale = []
    for family, instances in sorted(groups.items()):
        path = page_path(family)
        rendered = render_page(family, instances)
        if path.is_file() and path.read_text(encoding="utf-8") == rendered:
            continue
        if args.check:
            stale.append(family)
        else:
            path.parent.mkdir(exist_ok=True)
            path.write_text(rendered, encoding="utf-8")
    if stale:
        parser.exit(1, "Run python3 tools/families.py for: " + ", ".join(stale) + "\n")
    print(f"{len(groups)} family pages")


if __name__ == "__main__":
    main()
