#!/usr/bin/env python3
"""Build Solved One's static leaderboard, problem index, badges and social card."""
import argparse
from html import escape
import json
from pathlib import Path
import shutil
import subprocess
import sys

ASSETS = Path(__file__).resolve().parent
sys.path.insert(0, str(ASSETS.parent / "tools"))

from leaderboard import FAMILY_NAMES, REPO, discipline, open_problem, ranked, record_origins, standings
from leaderboard_card import render as render_card
from problem_records import ROOT, SITE, natural, records


def controls_runs():
    """Index public push CI by exact commit. A commit link also works offline."""
    endpoint = "repos/rpinho/solved-one/actions/workflows/controls.yml/runs?branch=main&event=push&per_page=100"
    try:
        output = subprocess.check_output([
            "gh", "api", "--paginate", endpoint, "--jq",
            '.workflow_runs[] | [.head_sha, .id, (.conclusion // .status)] | @tsv',
        ], text=True, timeout=90)
    except (OSError, subprocess.SubprocessError) as exc:
        print(f"CI run index unavailable; linking record commits ({type(exc).__name__}).", file=sys.stderr)
        return None
    runs = {}
    for line in output.splitlines():
        sha, run_id, status = line.split("\t")
        runs.setdefault(sha, (run_id, status))
    return runs


def page(title, current, body):
    nav = []
    for label, href in [("Leaderboard", "./"), ("Problems", "problems.html")]:
        active = ' aria-current="page"' if current == label else ""
        nav.append(f'<a href="{href}"{active}>{label}</a>')
    return f"""<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)} · Solved One</title>
<meta property="og:title" content="{escape(title)} · Solved One">
<meta property="og:image" content="{SITE}card.png"><meta property="og:image:width" content="1200">
<meta property="og:image:height" content="675"><meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{SITE}card.png">
<link rel="stylesheet" href="style.css"></head>
<body><header><div class="wrap masthead"><a class="brand" href="./">Solved One</a>
<nav aria-label="Main">{' '.join(nav)} <a href="{REPO}">GitHub ↗</a></nav></div></header>
<main class="wrap">{body}</main>
<footer><div class="wrap"><p>See <a href="{REPO}#how-i-prevent-cheating">how I prevent cheating</a>
and the <a href="{REPO}/blob/main/CHANGELOG.md">changelog</a> for the checks CI applies to each submission.</p>
<a href="attribution.html">Licences and attribution</a></div></footer></body></html>
"""


def columns(labels):
    return "<thead><tr>" + "".join(f'<th scope="col">{label}</th>' for label in labels) + "</tr></thead>"


def time_tag(day):
    return f'<time datetime="{day}">{day}</time>'


def leaderboard(index, origins, board):
    held = sum(row.held for row in board)
    opened = sum(open_problem(record) for record in index.values())
    metrics = [("Problems", len(index)), ("Held by people", held),
               ("Published records", len(index) - opened - held), ("Open", opened)]
    stats = "".join(f"<div><dt>{label}</dt><dd>{count:,}</dd></div>" for label, count in metrics)
    rows = []
    for rank, row in ranked(board):
        slug = row.latest
        rows.append(f"""<tr>
<td class="rank">{rank}</td><td class="handle"><a href="https://github.com/{row.holder[1:]}">{row.holder}</a></td>
<td class="credit">{escape(row.credit)}</td><td class="held">{row.held}</td>
<td class="latest"><a href="problems.html#{slug}">{escape(index[slug]['name'])}</a>
{time_tag(origins[slug].day)}</td></tr>""")
    head = columns(("Rank", "Holder", 'Agent · model <small>(self-reported, latest record)</small>', "Problems held", "Latest record"))
    table = (f'<table class="holders">{head}<tbody>{"".join(rows)}</tbody></table>' if rows
             else "<p>No records held by a GitHub handle yet.</p>")
    return page("Leaderboard", "Leaderboard", f"""
<h1>Leaderboard</h1><p class="intro">Ranked by problems currently held under a single GitHub handle.</p>
<dl class="metrics">{stats}</dl>
<section><div class="section-title"><h2>Record holders</h2><a href="problems.html">Browse problems →</a></div>
{table}</section>""")


def check_link(origin, runs):
    commit_url = f"{REPO}/commit/{origin.commit}"
    if origin.run_id:
        return f'<a href="{REPO}/actions/runs/{origin.run_id}">CI run</a>'
    if runs is None:
        return f'<a href="{commit_url}/checks">Checks</a> · <a href="{commit_url}">Commit</a>'
    if origin.commit in runs:
        run, status = runs[origin.commit]
        return f'<a href="{REPO}/actions/runs/{int(run)}">CI run</a><small>{escape(status)}</small>'
    return f'<a href="{commit_url}">Commit</a>'


def problems(index, origins, runs, ordered):
    rows = []
    for slug in ordered:
        record, origin = index[slug], origins[slug]
        family = discipline(slug, record)
        base = f"{REPO}/blob/main/problems/{slug}"
        status = f'<small>{escape(record["status"])}</small>' if record.get("status") else ""
        rows.append(f"""<tr id="{slug}" data-family="{family}">
<td class="problem-name"><a href="{base}/PROBLEM.md">{escape(record['name'])}</a></td>
<td class="family">{family.title()}</td><td class="value">{escape(str(record['value']))}</td>
<td class="source">{escape(record['holder'])}{status}</td><td class="date">{time_tag(origin.day)}</td>
<td class="evidence">{check_link(origin, runs)}</td></tr>""")
    buttons = "".join(f'<button type="button" data-filter="{value}" aria-pressed="{str(value == "all").lower()}">'
                      f'{value.title()}</button>' for value in ("all", *FAMILY_NAMES))
    head = columns(("Problem", "Family", "Current record", "Holder or source", "Recorded (UTC)", "Evidence"))
    return page("Problems", "Problems", f"""
<h1>Problems</h1><p class="intro">Browse each record, its source and the commit or CI run where it was recorded.</p>
<div id="filters" hidden><div class="buttons" role="group" aria-label="Filter by family">{buttons}</div>
<label class="search">Search problems<input id="search" type="search" placeholder="Name, holder or slug"></label></div>
<p id="result-count" role="status">{len(index):,} problems</p>
<table class="catalog">{head}<tbody>{''.join(rows)}</tbody></table>
<script defer src="filters.js"></script>""")


def attribution(ordered, index):
    links = []
    for slug in ordered:
        path = ROOT / "problems" / slug
        for note in sorted(path.glob("**/ATTRIBUTION.md")):
            url = f"{REPO}/blob/main/{note.relative_to(ROOT).as_posix()}"
            links.append(f'<li><a href="{url}">{escape(index[slug]["name"])}</a></li>')
    return page("Licences and attribution", "", f"""
<h1>Licences and attribution</h1>
<p class="intro">Each <a href="problems.html">problem statement</a> credits its sources.
These problems also include a separate attribution file.</p><ul class="notes">{''.join(links)}</ul>""")


def write_badge(directory, slug, label, message):
    payload = {"schemaVersion": 1, "label": label, "message": str(message), "color": "287367"}
    (directory / f"{slug}.json").write_text(json.dumps(payload, ensure_ascii=False) + "\n", encoding="utf-8")


def build(out, runs):
    index, origins = records(), record_origins()
    board = standings(index, origins)
    ordered = sorted(index, key=lambda slug: natural(index[slug]["name"]))
    badges = out / "badges"
    badges.mkdir(parents=True, exist_ok=True)
    for slug, record in index.items():
        write_badge(badges, slug, slug, record["value"])
    write_badge(badges, "records-held", "records held", sum(row.held for row in board))
    write_badge(badges, "checked", "submissions", "checked by CI")
    for name, html in [("index.html", leaderboard(index, origins, board)),
                       ("problems.html", problems(index, origins, runs, ordered)),
                       ("attribution.html", attribution(ordered, index))]:
        (out / name).write_text(html, encoding="utf-8")
    for name in ("style.css", "filters.js"):
        shutil.copyfile(ASSETS / name, out / name)
    (out / ".nojekyll").touch()
    render_card(out / "card.png", index, origins, board)
    print(f"{len(index)} problems, {len(board)} holders, {len(index) + 2} badges")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT / "_site")
    build(parser.parse_args().out, controls_runs())
