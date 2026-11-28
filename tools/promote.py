"""Record a verified merge and update the problem and leaderboard tables."""
import argparse
from collections import defaultdict
import json
from pathlib import Path
import sys

from ci import ROOT, Refused, accepted, check_file, git, problem_info, validate_file
from readme_table import problem_table


def records():
    files = sorted((ROOT / "problems").glob("*/best/record.json"))
    return {file.parents[1].name: json.loads(file.read_text()) for file in files}


def markdown_table(rows, header):
    return "\n".join([f"| {' | '.join(header)} |", "| " + " | ".join("---" for _ in header) + " |",
                      *(f"| {' | '.join(row)} |" for row in rows)])


def replace_block(text, block, replacement):
    first, marker, tail = text.partition(f"<!-- {block}:start -->")
    _, end, rest = tail.partition(f"<!-- {block}:end -->")
    if not (marker and end):
        raise Refused(f"missing generated {block} markers")
    return f"{first}{marker}\n{replacement}\n{end}{rest}"


def render_tables(text, rows):
    problems, _ = problem_table(rows)
    leaderboard = defaultdict(set)
    for slug, record in rows.items():
        for event in record["improvements"]:
            leaderboard[event["holder"]].add(slug)
    standings = [
        (holder, ", ".join(f"[{rows[slug]['name']}](problems/{slug}/PROBLEM.md)" for slug in sorted(slugs)))
        for holder, slugs in sorted(leaderboard.items(), key=lambda pair: (-len(pair[1]), pair[0].lower()))
    ]
    if not standings:
        standings = [("—", "No improvements merged here yet")]
    rating = markdown_table(standings, ("Handle", "Problems improved"))
    return replace_block(replace_block(text, "problems", problems), "leaderboard", rating)


def record_updates(path, value):
    problem, record = problem_info(path)
    file = Path(path)
    holder = "@" + file.stem.rsplit("-", 1)[0]
    dest = problem / "best" / file.name
    if dest.exists():
        raise Refused("that submission number has already been used")

    if "key" in value:
        record["rows"][value["key"]] = {"file": file.name, "holder": holder}
    for key in ("value", "port_counts", "settled"):
        if key in value:
            record[key] = value[key]
    record["holder"], record["active"] = holder, file.name
    record["improvements"].append({"file": file.name, "holder": holder, "value": value["value"]})

    index = records()
    index[problem.name] = record
    readme = ROOT / "README.md"
    new_readme = render_tables(readme.read_text(), index)
    statement = problem / "PROBLEM.md"
    active = f"Current best: **{record['value']}** · {holder}. [Certificate](best/{file.name})"
    new_statement = replace_block(statement.read_text(), "current", active)

    return dest, {
        problem / "best" / "record.json": json.dumps(record, ensure_ascii=False, indent=2) + "\n",
        readme: new_readme,
        statement: new_statement,
    }


def promote(path):
    if git(ROOT, "branch", "--show-current").decode().strip() != "main":
        raise Refused("use a checkout of main after the PR is merged")
    if git(ROOT, "status", "--porcelain"):
        raise Refused("start with a clean working tree")
    problem, _ = problem_info(path)
    file = ROOT / path
    validate_file(file)
    git(ROOT, "cat-file", "-e", f"HEAD:{path}")
    value = accepted(check_file(problem, file))
    dest, updates = record_updates(path, value)
    git(ROOT, "mv", "--", path, str(dest.relative_to(ROOT)))
    for target, text in updates.items():
        target.write_text(text)
    print(f"Recorded {value['value']} for @{file.stem.rsplit('-', 1)[0]}. Review and commit the local changes.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("submission", nargs="?")
    parser.add_argument("--check-tables", action="store_true")
    args = parser.parse_args()
    try:
        if args.check_tables:
            original = (ROOT / "README.md").read_text()
            if render_tables(original, records()) != original:
                raise Refused("README tables differ from the problem records")
        elif args.submission:
            promote(args.submission)
        else:
            parser.error("provide the merged submission path")
    except (Refused, OSError, ValueError) as exc:
        print(f"Promotion stopped: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
