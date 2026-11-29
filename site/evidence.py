"""Link each incumbent to its recording commit and the available hosted checks."""
from dataclasses import dataclass, field
from html import escape
import re
import subprocess
import sys

from leaderboard import REPO
from problem_records import ROOT


def api(endpoint, query):
    return subprocess.check_output(["gh", "api", "--paginate", f"repos/rpinho/solved-one/{endpoint}",
                                    "--jq", query], text=True, timeout=60).splitlines()


@dataclass
class Replay:
    sha: str = ""
    run: str = ""
    jobs: dict = field(default_factory=dict)
    ancestors: set = field(default_factory=set)


def controls_runs():
    runs = {}
    replay = Replay()
    try:
        lines = api("actions/workflows/controls.yml/runs?branch=main&event=push&per_page=100",
                    '.workflow_runs[] | [.head_sha, .id, (.conclusion // .status)] | @tsv')
        main = set(subprocess.check_output(["git", "rev-list", "--first-parent", "HEAD"], text=True,
                                            cwd=ROOT).splitlines())
        for line in lines:
            sha, run, status = line.split("\t")
            if sha not in main:
                continue
            runs.setdefault(sha, (run, status))
            if not replay.run and status in ("failure", "success"):
                replay.sha, replay.run = sha, run
        if replay.run:
            replay.ancestors = set(subprocess.check_output(
                ["git", "rev-list", "--first-parent", replay.sha], text=True,
                cwd=ROOT).splitlines())
            jobs = api(f"actions/runs/{replay.run}/jobs?per_page=100",
                       '.jobs[] | [.name,.id,(.conclusion // .status)] | @tsv')
            for line in jobs:
                name, job, status = line.split("\t")
                replay.jobs[name] = job, status
    except (OSError, subprocess.SubprocessError) as exc:
        print(f"CI run lookup incomplete ({type(exc).__name__}).", file=sys.stderr)
    return runs, replay


def check_link(origin, runs):
    commit = f"{REPO}/commit/{origin.commit}"
    if origin.run_id:
        return f'<a href="{REPO}/actions/runs/{origin.run_id}">Verification run</a>'
    if runs and origin.commit in runs:
        run, status = runs[origin.commit]
        return f'<a href="{REPO}/actions/runs/{int(run)}">CI run</a> <small>{escape(status)}</small>'
    return f'<a href="{commit}/checks">Checks</a> · <a href="{commit}">Commit</a>'


def replay_job(slug, record, origin, replay):
    key = f"software ({slug})" if record["extension"] == "patch" else "controls"
    if origin.commit in replay.ancestors:
        return replay.jobs.get(key)
    return None


def evidence(slug, record, origin, runs, replay, statement):
    items = [check_link(origin, runs)]
    job = replay_job(slug, record, origin, replay)
    if job:
        job_id, status = job
        items.append(f'<a href="{REPO}/actions/runs/{replay.run}/job/{job_id}">Control replay ({escape(status)})</a>')
    if origin.pr:
        items.append(f'<a href="{REPO}/pull/{origin.pr}">Submission PR #{origin.pr}</a>')
    for url in dict.fromkeys(re.findall(r'https://github\.com/[\w.-]+/[\w.-]+/pull/\d+', statement)):
        items.append(f'<a href="{url}">{url.split("/")[4]} PR #{url.rsplit("/", 1)[1]}</a>')
    return " · ".join(items)
