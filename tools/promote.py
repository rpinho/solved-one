"""Record a verified merge and update the problem and leaderboard tables."""
import argparse
from collections import defaultdict
import json
from pathlib import Path
import re
import sys

from ci import ROOT, Refused, accepted, check_file, git, problem_info, validate_file
from families import group_records, page_path, render_page
from objectives import bound_text, compare_bound
from problem_records import holder_text, records
from readme_table import render_readme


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
    try:
        text = render_readme(text, rows)
    except ValueError as exc:
        raise Refused(str(exc)) from exc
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
    return replace_block(text, "leaderboard", rating)


def self_reported_fields(body):
    fields = {}
    for line in (body or "").replace("\r\n", "\n").split("\n"):
        match = re.fullmatch(r"(Agent|Model): ?([A-Za-z0-9 ./_()+-]{1,60})", line)
        if match and (value := match[2].strip(" ")):
            fields.setdefault(match[1].lower(), value)
    if fields:
        fields["agent_model_self_reported"] = True
    return fields


def record_updates(path, value, pr_body=None):
    problem, record = problem_info(path)
    file = Path(path)
    holder = "@" + file.stem.rsplit("-", 1)[0]
    dest = problem / "best" / file.name
    if dest.exists():
        raise Refused("that submission number has already been used")

    withheld = record.get("certificate") == "withheld"
    if withheld:
        if compare_bound(record, value["value"]) <= 0:
            raise Refused("No improvement: not strictly better")
    if "objective" in record:
        sense = record["objective"]["sense"]
        record["objective"]["threshold"] = bound_text(value["value"], sense)
    if withheld or "data_licence" in record:
        record["certificate"] = "submitted"
        record["data_licence"] = "own"

    if "key" in value:
        record["rows"][value["key"]] = {"file": file.name, "holder": holder}
    for key in ("value", "port_counts", "settled"):
        if key in value:
            record[key] = value[key]
    record["holder"], record["active"] = holder, file.name
    # Optional credit belongs only to the submission that set this record.
    for field in ("agent", "model", "agent_model_self_reported"):
        record.pop(field, None)
    record.update(self_reported_fields(pr_body))
    record.pop("status", None)
    record["improvements"].append({"file": file.name, "holder": holder, "value": value["value"]})

    index = records()
    index[problem.name] = record
    readme = ROOT / "README.md"
    new_readme = render_tables(readme.read_text(), index)
    statement = problem / "PROBLEM.md"
    active = f"Current best: **{record['value']}** · {holder_text(record)}. [Certificate](best/{file.name})"
    new_statement = replace_block(statement.read_text(), "current", active)

    updates = {
        problem / "best" / "record.json": json.dumps(record, ensure_ascii=False, indent=2) + "\n",
        readme: new_readme,
        statement: new_statement,
    }
    if "family" in record:
        family = record["family"]
        updates[page_path(family)] = render_page(family, group_records(index)[family])
    return dest, updates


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
            index = records()
            if render_tables(original, index) != original:
                raise Refused("README tables differ from the problem records")
            for family, instances in group_records(index).items():
                page = page_path(family)
                if not page.is_file() or page.read_text(encoding="utf-8") != render_page(family, instances):
                    raise Refused(f"family page differs from the problem records: {family}")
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
