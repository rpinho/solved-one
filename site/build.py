#!/usr/bin/env python3
"""Build Solved One's static leaderboard, problem index, badges and social card."""
import argparse
from collections import defaultdict
from datetime import datetime, timezone
from html import escape
import json
from pathlib import Path
import shutil
import sys

ASSETS = Path(__file__).resolve().parent
sys.path.insert(0, str(ASSETS.parent / "tools"))

from leaderboard import current_origins, discipline, open_problem, ranked, record_history, standings
from leaderboard_card import render as render_card
from problem_records import ROOT, natural, records
from details import problem_page, profile, verification
from evidence import Replay, check_link, controls_runs
from players import leader_change, player_stats
from share_images import problem_card, profile_card
from views import REPO, columns, filters, page, stamp, time_tag, user_link, user_path


def leaderboard(index, origins, board, window_board, now, change, recent=False):
    held = sum(row.held for row in board)
    opened = sum(open_problem(record) for record in index.values())
    metrics = [("Problems", len(index)), ("Held by people", held),
               ("Published records", len(index) - opened - held), ("Open", opened)]
    stats = "".join(f"<div><dt>{label}</dt><dd>{count:,}</dd></div>" for label, count in metrics)
    rows = []
    active = window_board if recent else board
    for order, (rank, row) in enumerate(ranked(active)):
        slug = row.latest
        holder = escape(row.holder.lower())
        credit = escape(row.credit) or "Agent · model unreported"
        rows.append(f"""<tr data-handle="{holder}" data-order="{order}">
<td class="rank" data-sort="{rank}">{rank}</td><td class="handle" data-sort="{holder}">{user_link(row.holder)}
<small title="Self-reported agent and model on the latest held record">{credit}</small></td>
<td class="held" data-sort="{row.held}">{row.held}</td>
<td class="latest" data-sort="{origins[slug].timestamp}"><a href="p/{slug}/">{escape(index[slug]['name'])}</a>
{time_tag(origins[slug].day)}</td></tr>""")
    headers = []
    for label, kind, direction in (("Rank", "number", 1), ("Holder", "text", 1),
                                   ("Held", "number", -1), ("Latest record set", "number", -1)):
        sort = ' aria-sort="ascending"' if label == "Rank" else ""
        headers.append(f'<th scope="col"{sort}><button data-direction="{direction}" data-type="{kind}">'
                       f'{label}</button></th>')
    table = (f'<table class="holders"><thead><tr>{"".join(headers)}</tr></thead><tbody>{"".join(rows)}</tbody></table>'
             if rows else '<p>No current holdings were set in this window.</p>')
    note = (f'<p><a href="recent/">The lead changed on {stamp(change.timestamp)}.</a></p>' if change else "")
    windows = " ".join(f'<a href="{href}"' + (' aria-current="page"' if flag == recent else '') + f'>{label}</a>'
                       for href, flag, label in (("./", False, "All time"), ("last-24h.html", True, "Last 24 hours")))
    return page("Leaderboard", "Leaderboard", f"""
<h1>Leaderboard</h1><p class="intro">Current records across math, physics, biology and software.</p>
<dl class="metrics">{stats}</dl>{note}
<section><div class="section-title"><h2>Record holders</h2><a href="problems.html">Browse problems →</a></div>
<p>One point per currently held problem{' set in the last 24 hours' if recent else ''}. Equal totals share rank, then sort by handle A–Z.</p>
<div class="toolbar"><nav class="windows" aria-label="Time window">{windows}</nav>
<label class="search" id="handle-search" hidden>Find a handle<input type="search" id="handle-filter" placeholder="@handle"></label></div>
<p class="stamp"><span id="holder-count" role="status">{len(active)} holders</span> · As of {stamp(now)} · Built on each push to main</p>
{table}</section><script defer src="board.js"></script>""", description="Solved One standings by problems currently held.")


def problems(index, origins, runs, ordered):
    rows = []
    for slug in ordered:
        record, origin = index[slug], origins[slug]
        family = discipline(slug, record)
        base = f"{REPO}/blob/main/problems/{slug}"
        status = f'<small>{escape(record["status"])}</small>' if record.get("status") else ""
        rows.append(f"""<tr id="{slug}" data-family="{family}">
<td class="problem-name"><a href="p/{slug}/">{escape(record['name'])}</a><small><a href="{base}/PROBLEM.md">Statement</a></small></td>
<td class="family">{family.title()}</td><td class="value">{escape(str(record['value']))}</td>
<td class="source">{escape(record['holder'])}{status}</td><td class="date">{time_tag(origin.day)}</td>
<td class="evidence">{check_link(origin, runs)}</td></tr>""")
    head = columns(("Problem", "Family", "Current record", "Holder or source", "Recorded (UTC)", "Evidence"))
    return page("Problems", "Problems", f"""
<h1>Problems</h1><p class="intro">Browse each record, its source and the commit or CI run where it was recorded.</p>
{filters("problems")}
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


def feed(history, index):
    rows = []
    # Stable ordering within commits, newest first even if Git clocks disagree.
    for e in sorted(reversed(history), key=lambda e: e.origin.timestamp, reverse=True):
        record = e.record
        if e.slug in index:
            link = f"../p/{e.slug}/"
        elif e.after:
            link = f"{REPO}/blob/{e.origin.commit}/problems/{e.slug}/PROBLEM.md"
        else:
            link = f"{REPO}/commit/{e.origin.commit}"
        value = escape(str(record["value"]))
        holder = user_link(record["holder"], "../")
        if e.before and e.after:
            if e.before["value"] != e.after["value"]:
                value = escape(str(e.before["value"])) + " → " + value
            if e.before["holder"] != e.after["holder"]:
                holder = user_link(e.before["holder"], "../") + " → " + holder
        rows.append(f'<tr data-family="{discipline(e.slug, record)}" data-slug="{e.slug}">'
                    f'<td><a href="{link}">{escape(record["name"])}</a><small>{e.kind} · {discipline(e.slug, record).title()}</small></td>'
                    f'<td>{holder}<small>{value}</small></td><td><a href="{REPO}/commit/{e.origin.commit}">'
                    f'{stamp(e.origin.timestamp)}</a></td></tr>')
    return page("Recent changes", "Recent changes", f"""
<h1>Recent changes</h1><p class="intro">Record changes on main, newest first. Each date links to its commit.</p>
{filters("changes")}<p id="result-count" data-unit="change" role="status">{len(rows)} changes</p>
<table>{columns(("Problem", "Holder and record", "Recorded (UTC)"))}<tbody>{''.join(rows)}</tbody></table>
<script defer src="../filters.js"></script>""", root="../", description="Recent changes to Solved One records.")


def build(out, runs, replay=None, *, now=None):
    now = int(datetime.now(timezone.utc).timestamp()) if now is None else now
    replay = replay or Replay()
    index, history = records(), record_history()
    origins = current_origins(history)
    players, firsts, latest_set = player_stats(index, history, standings(index, origins))
    cutoff = now - 86400
    recent = {s: index[s] for s, e in latest_set.items() if s in index and cutoff < e.origin.timestamp <= now}
    set_origins = {s: e.origin for s, e in latest_set.items()}
    record_dates = origins | set_origins
    board = standings(index, record_dates)
    window_board = standings(recent, set_origins)
    change = leader_change(history, cutoff, now)
    ordered = sorted(index, key=lambda slug: natural(index[slug]["name"]))
    badges = out / "badges"
    badges.mkdir(parents=True, exist_ok=True)
    grouped = defaultdict(list)
    for event in history:
        grouped[event.slug].append(event)
    for slug, record in index.items():
        write_badge(badges, slug, slug, record["value"])
        dest = out / "p" / slug
        dest.mkdir(parents=True, exist_ok=True)
        html, brief, label = problem_page(slug, record, grouped[slug], firsts.get(slug), runs, replay,
                                          f"p/{slug}/card.png")
        (dest / "index.html").write_text(html, encoding="utf-8")
        (dest / "agent.txt").write_text(brief, encoding="utf-8")
        problem_card(dest / "card.png", record, origins[slug], label)
    for player in players.values():
        dest = out / user_path(player.handle)
        dest.mkdir(parents=True, exist_ok=True)
        (dest / "index.html").write_text(profile(player, index, origins), encoding="utf-8")
        profile_card(dest / "card.png", player)
    write_badge(badges, "records-held", "records held", sum(row.held for row in board))
    write_badge(badges, "players", "players", len(players))
    write_badge(badges, "checked", "submissions", "checked by CI")
    for name, html in [("index.html", leaderboard(index, record_dates, board, window_board, now, change)),
                       ("last-24h.html", leaderboard(index, set_origins, board, window_board, now, change, True)),
                       ("problems.html", problems(index, origins, runs, ordered)),
                       ("recent/index.html", feed(history, index)),
                       ("verify/index.html", verification(index, origins, runs, replay, ordered)),
                       ("attribution.html", attribution(ordered, index))]:
        path = out / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(html, encoding="utf-8")
    for name in ("style.css", "filters.js", "board.js", "copy.js"):
        shutil.copyfile(ASSETS / name, out / name)
    (out / ".nojekyll").touch()
    render_card(out / "card.png", index, record_dates, board)
    print(f"{len(index)} problems, {len(players)} players, {len(history)} changes, {len(index) + 3} badges")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT / "_site")
    build(parser.parse_args().out, *controls_runs())
