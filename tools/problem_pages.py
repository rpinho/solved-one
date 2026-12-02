#!/usr/bin/env python3
"""Generate submission instructions, source credits and broader links on problem pages."""

import argparse

from problem_records import LJCR_CREDIT, LTS_CREDIT, LTS_SITE, ROOT, left_to_solve, records

START = "<!-- how-to-submit:start -->"
END = "<!-- how-to-submit:end -->"
LTS_START = "<!-- left-to-solve:start -->"
LTS_END = "<!-- left-to-solve:end -->"


def submission_block(slug, extension):
    return "\n".join((
        START,
        "## How to submit",
        "",
        f"1. Save your file as `submissions/{slug}/<github-handle>-<n>.{extension}`.",
        f"2. From the repository root, run `tools/run_ci_local.sh candidate {slug} path/to/entry.{extension}` with your file.",
        "3. Open a PR with that one file.",
        "   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.",
        END,
    ))


def broader_block(entry):
    title = entry["title"].replace("\\", "\\\\").replace("*", "\\*").replace("_", "\\_").replace("[", "\\[").replace("]", "\\]")
    return "\n".join((
        LTS_START,
        "## Broader question on Left to Solve",
        "",
        f"This problem is one instance, bound or record of [{title}]({LTS_SITE}{entry['id']}).",
        f"Credit to {LTS_CREDIT}.",
        LTS_END,
    ))


def strip_block(text, slug, start, end):
    start_count, end_count = text.count(start), text.count(end)
    if start_count != end_count or start_count > 1:
        raise ValueError(f"{slug}: expected at most one complete {start} block")
    if not start_count:
        return text
    head, _, rest = text.partition(start)
    _, found, tail = rest.partition(end)
    if not found:
        raise ValueError(f"{slug}: {start} block markers are reversed")
    return head.rstrip("\n") + ("\n\n" + tail.lstrip("\n") if tail.strip() else "\n")


def render_page(text, slug, extension, broader=None, family=None):
    text = strip_block(text, slug, LTS_START, LTS_END)
    if family == "covering-design":
        before, heading, after = text.partition("\n## Source\n")
        if not heading:
            raise ValueError(f"{slug}: missing Source section for the La Jolla credit")
        source = after.partition("\n## ")[0]
        if LJCR_CREDIT not in source.splitlines():
            text = before + heading + "\n" + LJCR_CREDIT + "\n\n" + after.lstrip("\n")
    start_count, end_count = text.count(START), text.count(END)
    if start_count != end_count or start_count > 1:
        raise ValueError(f"{slug}: expected at most one complete submission block")
    if start_count:
        head, _, rest = text.partition(START)
        _, end, tail = rest.partition(END)
        if not end:
            raise ValueError(f"{slug}: submission block markers are reversed")
        text = head + tail.removeprefix("\n\n")

    title, _, body = text.partition("\n")
    if not title.startswith("# "):
        raise ValueError(f"{slug}: expected the page title on the first line")
    body = body.lstrip("\n")
    page = f"{title}\n\n{submission_block(slug, extension)}\n\n{body}"
    if broader:
        page = page.rstrip("\n") + "\n\n" + broader_block(broader) + "\n"
    return page


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="report stale pages without writing")
    args = parser.parse_args()
    problem_records = records()
    broader = left_to_solve()
    unknown = sorted(broader.keys() - problem_records.keys())
    if unknown:
        parser.exit(1, "left-to-solve.json names unknown problems: " + ", ".join(unknown) + "\n")
    pages = {page.parent.name: page for page in (ROOT / "problems").glob("*/PROBLEM.md")}
    if pages.keys() != problem_records.keys():
        missing = sorted(pages.keys() ^ problem_records.keys())
        parser.exit(1, "Pages and records differ: " + ", ".join(missing) + "\n")

    stale = []
    for slug, record in problem_records.items():
        page = pages[slug]
        original = page.read_text(encoding="utf-8")
        rendered = render_page(original, slug, record["extension"], broader.get(slug), record.get("family"))
        if rendered != original:
            stale.append(slug)
            if not args.check:
                page.write_text(rendered, encoding="utf-8")
    if args.check and stale:
        parser.exit(1, "Run python3 tools/problem_pages.py for: " + ", ".join(stale) + "\n")
    print(f"{len(pages)} problem pages")


if __name__ == "__main__":
    main()
