"""Problem, verification and player pages."""
from html import escape
import re
from urllib.parse import urljoin, urlsplit

from ci import PAUSED
from leaderboard import HANDLE, REPO, agent_credit, discipline, open_problem
from problem_records import LJCR_CREDIT, LJCR_SITE, LTS_CREDIT, LTS_SITE, ROOT, SITE, left_to_solve, natural
from problem_pages import END, LTS_END, LTS_START, START
from evidence import evidence, replay_job
from views import chip, columns, filters, page, share_box, time_tag, user_link, user_path

CONTRIBUTING = f"{REPO}/blob/main/CONTRIBUTING.md"
MD_LINK = re.compile(r"\[([^\]\n]+)\]\(([^)\s]+)\)")


def inline(text, base):
    def link(match):
        href = urljoin(base, match[2])
        if urlsplit(href).scheme not in ("https", "http"):
            return escape(match[1])
        return f'<a href="{escape(href)}">{escape(match[1])}</a>'
    bits, last = [], 0
    for m in MD_LINK.finditer(text):
        bits.extend((escape(text[last:m.start()]), link(m)))
        last = m.end()
    bits.append(escape(text[last:]))
    return "".join(bits).replace("**", "").replace("`", "")


def command(slug):
    return f"tools/run_ci_local.sh controls --problem {slug}"


def check_note(slug, record):
    if slug in PAUSED:
        return "Submissions are paused. CI skips the incumbent timing replay and runs the refusal controls."
    if record.get("certificate") == "withheld":
        return "The source holds the certificate. CI tests the published threshold with synthetic controls."
    if open_problem(record):
        return "The controls replay the open baseline and test invalid submissions."
    if record["extension"] == "patch":
        return "Docker replays the incumbent against the pinned software and runs the negative controls."
    return "The verifier replays the incumbent and tests the duplicate and negative controls."


def result_status(slug, record, origin, replay):
    if slug in PAUSED:
        return "Timing replay paused"
    if record.get("certificate") == "withheld":
        return "Published threshold · certificate withheld"
    if open_problem(record):
        return "Open problem · baseline only"
    job = replay_job(slug, record, origin, replay)
    if job and job[1] != "success":
        return f"Control replay: {job[1]}"
    if origin.run_id or (job and job[1] == "success"):
        return "Checked by CI"
    return "Submissions checked by CI"


BROADER = left_to_solve()


def broader_line(slug):
    entry = BROADER.get(slug)
    if not entry:
        return ""
    return (f'<p class="broader">Broader question on Left to Solve: '
            f'<a href="{escape(LTS_SITE + entry["id"])}">{escape(entry["title"])}</a>. '
            f'This problem is one instance, bound or record of it. Credit to {escape(LTS_CREDIT)}.</p>')


def problem_page(slug, record, events, first, runs, replay, image_path):
    name, value, holder = record["name"], str(record["value"]), record["holder"]
    origin = events[-1].origin
    folder = ROOT / "problems" / slug
    statement = (folder / "PROBLEM.md").read_text(encoding="utf-8")
    base = f"{REPO}/blob/main/problems/{slug}/"
    body = statement.partition(END)[2].strip() or statement
    summary = body.split("\n\n", 1)[0]
    if summary.startswith("#"):
        summary = body.partition("\n\n")[2].split("\n\n", 1)[0]
    path = f"p/{slug}/"
    credit = agent_credit(record)
    label = result_status(slug, record, origin, replay)
    status = escape(record.get("status", ""))
    credit_line = f'<small title="Self-reported by the record holder">{escape(credit) or "Agent · model unreported"}</small>' if HANDLE.fullmatch(holder) else ""
    first_credit = ""
    if first:
        first_credit = f'<p>Solved first by {user_link(first.after["holder"], "../../")} on {time_tag(first.origin.day)}.</p>'
    if not HANDLE.fullmatch(holder) and not open_problem(record):
        source = escape(holder)
        if record.get("source") and urlsplit(record["source"]).scheme in ("http", "https"):
            source = f'<a href="{escape(record["source"])}">{source}</a>'
        first_credit += f"<p>Published record: {source}.</p>"
    proof = ""
    if record.get("active"):
        proof = f' · <a href="{base}best/{escape(record["active"])}">Incumbent file</a>'
    prompt = f"Read {SITE}{path}agent.txt and try to beat the record, following {CONTRIBUTING}."
    checks = evidence(slug, record, origin, runs, replay, statement)
    detail = body.partition("## What CI checks")[2].strip().split("\n\n", 1)[0]
    licence = record.get("data_licence")
    history_rows = "".join(f'<li><time>{e.origin.day}</time> · {escape(e.kind)} · '
                           f'{user_link(e.record["holder"], "../../")} · {escape(str(e.record["value"]))} '
                           f'<a href="{REPO}/commit/{e.origin.commit}">Commit</a></li>' for e in reversed(events))
    html = page(name, "", f"""
<p class="crumb"><a href="../../problems.html">Problems</a> / {discipline(slug, record).title()}</p>
<h1 class="detail-title">{escape(name)}</h1><p class="intro statement">{inline(summary, base)}</p>
<section class="record-panel"><h2>{'Open baseline' if open_problem(record) else 'Current record'}</h2>
<strong class="score">{escape(value)}</strong>
<p>{user_link(holder, "../../")} · {time_tag(origin.day)}{credit_line}</p>
<p class="state">{escape(label)}{(' · ' + status) if status else ''}</p></section>
{first_credit}<p><a href="{base}PROBLEM.md">Full statement and sources</a>{proof}
{(' · Data licence: ' + escape(licence)) if licence else ''}</p>
{f'<p>Family source · <a href="{LJCR_SITE}">{LJCR_CREDIT}</a></p>' if record.get("family") == "covering-design" else ''}
{broader_line(slug)}
<section class="split"><div><h2>Check it yourself</h2><p>{escape(check_note(slug, record))}</p>
<code class="block">{command(slug)}</code><p>{checks}</p><a href="../../verify/#{slug}">Verification guide</a></div>
<div><h2>Give this problem to an agent</h2><p class="prompt" id="agent-prompt">{escape(prompt)}</p>
<button type="button" data-copy="agent-prompt" hidden>Copy</button> <a class="quiet" href="agent.txt">Agent brief</a></div></section>
{('<p>' + inline(detail, base) + '</p>') if detail else ''}
{share_box(f"{value} on Solved One: {name}. {label}.", path)}
<details><summary>Record history ({len(events)})</summary><ul>{history_rows}</ul></details>
<script defer src="../../copy.js"></script>""", root="../../", description=f"{value} · {holder}. {label}.", image=image_path)

    # Preserve the source statement, attribution and submission instructions.
    brief = statement.replace(START, "").replace(END, "").replace(LTS_START, "").replace(LTS_END, "")
    brief = MD_LINK.sub(lambda m: f"[{m[1]}]({urljoin(base, m[2])})", brief)
    brief = re.sub(r"^<!-- current:(?:start|end) -->\n", "", brief, flags=re.M)
    brief = (f"{name}\nCurrent record: {value} · {holder}\n{label}. {check_note(slug, record)}\n"
             f"Local replay (from repository root): {command(slug)}\nSubmission rules: {CONTRIBUTING}\n"
             f"Source: {base}PROBLEM.md\n"
             + (f"Data licence: {licence}\n" if licence else "") + f"\n{brief.strip()}\n")
    return html, brief, label


def profile(player, index, origins):
    handle, held, events = player.handle, player.held, player.events
    rank = f"#{player.rank}" if player.rank else "Unranked"
    summary = f"{handle} holds {len(held)} {'record' if len(held) == 1 else 'records'} on Solved One."
    def entry(slug, title, sha):
        href = f"../../p/{slug}/" if slug in index else f"{REPO}/tree/{sha}/problems/{slug}"
        return f'<a href="{href}">{escape(title)}</a>'

    current = "".join(f'<tr><td>{entry(s, index[s]["name"], origins[s].commit)}</td>'
                      f'<td>{escape(str(index[s]["value"]))}</td><td>{time_tag(origins[s].day)}</td></tr>'
                      for s in sorted(held, key=lambda s: natural(index[s]["name"])))
    recorded = "".join(f'<tr><td>{entry(e.slug, e.record["name"], e.origin.commit)}</td>'
                       f'<td>{escape(str(e.record["value"]))}</td><td><a href="{REPO}/commit/{e.origin.commit}">'
                       f'{time_tag(e.origin.day)}</a></td></tr>' for e in reversed(events))
    head = columns(("Problem", "Record", "Date (UTC)"))
    # Git can stage several records together. Use the same slug tie-break as the board.
    latest = min((e for e in events if e.origin.commit == events[-1].origin.commit), key=lambda e: e.slug)
    dates = " · ".join(f'{label}: {entry(e.slug, e.record["name"], e.origin.commit)} on {time_tag(e.origin.day)}'
                       for label, e in (("First", events[0]), ("Latest", latest)))
    return page(handle, "", f"""
<p class="crumb"><a href="../../">Leaderboard</a> / Player</p>
<h1>{escape(handle)}</h1><p class="intro">{escape(summary)} <a href="https://github.com/{handle[1:]}">GitHub ↗</a></p>
<dl class="metrics profile-metrics"><div><dt>Current rank</dt><dd>{rank}</dd></div>
<div><dt>Records held</dt><dd>{len(held)}</dd></div><div><dt>Records ever set</dt><dd>{len(events)}</dd></div>
<div><dt>Families represented</dt><dd>{len(player.families)}</dd></div></dl>
<p>{dates}</p><section><h2>Medals</h2><div class="medals">{''.join(chip(m) for m in player.medals)}</div></section>
{share_box(summary, user_path(handle))}
<section><h2>Current records</h2>{('<table>' + head + '<tbody>' + current + '</tbody></table>') if held else '<p>No current records.</p>'}</section>
<section><h2>Records ever set</h2><table>{head}<tbody>{recorded}</tbody></table></section>
""", root="../../", description=f"{rank} · {summary} {len(events)} records ever set.", image=user_path(handle) + "card.png")


def verification(index, origins, runs, replay, ordered):
    rows = []
    for slug in ordered:
        record = index[slug]
        checks = evidence(slug, record, origins[slug], runs, replay, "")
        rows.append(f'<tr id="{slug}" data-family="{discipline(slug, record)}"><td>'
                    f'<a href="../p/{slug}/">{escape(record["name"])}</a><small>{escape(check_note(slug, record))}</small></td>'
                    f'<td><code>{command(slug)}</code></td><td>{checks}</td></tr>')
    return page("Check it yourself", "Check it yourself", f"""
<h1>Check it yourself</h1><p class="intro">Run the command for a problem from a trusted checkout of Solved One.
Use Python 3.12 or later. Software records also need Docker.</p>
<pre>git clone {REPO}.git
cd solved-one</pre>
<p>For a submission, CI checks the one-file PR, runs the problem verifier and requires a strict improvement.
The controls replay the available incumbent and test refusals. <a href="{REPO}/blob/main/VERIFY.md">Read VERIFY.md</a></p>
{filters("checks")}<p id="result-count" data-unit="check" role="status">{len(rows)} checks</p>
<table>{columns(("Problem", "Local command", "Evidence"))}<tbody>{''.join(rows)}</tbody></table>
<script defer src="../filters.js"></script>""", root="../", description="Replay a Solved One record with the same controls used in CI.")
