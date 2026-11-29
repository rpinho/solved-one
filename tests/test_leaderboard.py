"""Current holders, exact recording commits and the public static output."""
import json
from pathlib import Path
import subprocess
import sys

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "site"))

import build
import details
from leaderboard import Event, Origin, ranked, record_origins, standings


def test_current_holders_rank_ties_and_credit_latest_held_problem():
    records = {
        "a": {"holder": "@Alice", "agent": "old", "agent_model_self_reported": True},
        "b": {"holder": "@alice", "model": "M.2", "agent_model_self_reported": True},
        "c": {"holder": "@Bob", "model": "undocumented"},
        "d": {"holder": "Published with @Alice"},
        "e": {"holder": "Open (paper)"},
        "f": {"holder": "@Carl"},
    }
    origins = {s: Origin("abc", i) for i, s in enumerate(records)}
    board = list(ranked(standings(records, origins)))
    assert [(rank, row.holder, row.held, row.latest, row.credit) for rank, row in board] == [
        (1, "@alice", 2, "b", "M.2"), (2, "@Bob", 1, "c", ""), (2, "@Carl", 1, "f", "")
    ]


def test_record_provenance_survives_metadata_edits_and_tracks_replacements(tmp_path):
    def git(*args):
        return subprocess.check_output(["git", "-c", "user.name=Test", "-c",
                                        "user.email=test@example.org", *args],
                                       cwd=tmp_path, text=True).strip()

    def save(record, message, body=None):
        path.write_text(json.dumps(record, indent=2))
        git("add", ".")
        git("commit", "-qm", message, *(["-m", body] if body else []))
        return git("rev-parse", "HEAD")

    git("init", "-q")
    path = tmp_path / "problems/demo/best/record.json"
    path.parent.mkdir(parents=True)
    record = {"value": "3", "holder": "Paper", "active": "seed.json"}
    initial = save(record, "Initial record")
    save(dict(record, status="published"), "Document the source")
    assert record_origins(tmp_path)["demo"].commit == initial
    record.update(holder="@A", active="A-1.json", value="5")
    accepted = save(record, "Record verified submission from PR #27", "Verification-run: 12345")
    save(dict(record, source="additional citation"), "Update bibliographic details")
    origin = record_origins(tmp_path)["demo"]
    assert (origin.commit, origin.run_id, origin.pr) == (accepted, "12345", "27")
    assert "/actions/runs/12345" in build.check_link(origin, {})
    seed = Origin(initial, 0)
    assert f"/commit/{initial}" in build.check_link(seed, {})
    assert "/actions/runs/42" in build.check_link(seed, {initial: ("42", "failure")})
    assert "failure" in build.check_link(seed, {initial: ("42", "failure")})


@pytest.mark.parametrize("slug,ext,family", [
    ("physics-thomson-436", "json", "physics"),
    ("biology-hp-lattice", "json", "biology"),
    ("celleval-centroids", "patch", "software"),
    ("code-gf2-100-11", "json", "math"),
])
def test_problem_table_has_unfiltered_links_dates_families_and_escaped_text(slug, ext, family):
    record = dict(name="A & B", extension=ext, holder="A < B", value="v >= 3")
    html = build.problems({slug: record}, {slug: Origin("f" * 40, 0)}, {}, [slug])
    assert f'id="{slug}" data-family="{family}"' in html
    assert f"/{slug}/PROBLEM.md" in html and "A &amp; B" in html and "A &lt; B" in html
    assert 'datetime="1970-01-01"' in html and "v &gt;= 3" in html
    assert "<tr hidden" not in html


def test_badges_and_stats_cover_open_published_and_held_records(tmp_path, monkeypatch):
    index = {
        "paper": dict(name="Published", value="47/50", holder="Published source", extension="json"),
        "held": dict(name="Personal", value="48/50", holder="@A", extension="json"),
        "open": dict(name="Open", value="Unknown", holder="Open (A)", extension="json"),
    }
    origins = {slug: Origin("a" * 40, 0) for slug in index}
    monkeypatch.setattr(build, "records", lambda: index)
    history = [Event(slug, origins[slug], None, record, "New record") for slug, record in index.items()]
    monkeypatch.setattr(build, "record_history", lambda: history)
    monkeypatch.setattr(details, "ROOT", tmp_path)
    for slug in index:
        folder = tmp_path / "problems" / slug
        folder.mkdir(parents=True)
        (folder / "PROBLEM.md").write_text("# Statement\n\nA test problem.")
    monkeypatch.setattr(build, "problem_card", lambda *args: None)
    monkeypatch.setattr(build, "profile_card", lambda *args: None)
    rendered = []
    monkeypatch.setattr(build, "render_card", lambda path, index, origins, board: rendered.append((path, board)))
    build.build(tmp_path, {})
    assert [r.holder for r in rendered[0][1]] == ["@A"]
    assert rendered[0][0] == tmp_path / "card.png"
    badges = {p.stem: json.loads(p.read_text()) for p in (tmp_path / "badges").glob("*.json")}
    assert set(badges) == set(index) | {"checked", "records-held", "players"}
    assert badges["players"]["message"] == "1"
    assert {s: badges[s]["message"] for s in index} == {s: r["value"] for s, r in index.items()}
    assert badges["records-held"]["message"] == "1" and badges["checked"]["message"] == "checked by CI"
    assert all(b["schemaVersion"] == 1 and b["color"] and b["label"] for b in badges.values())
    html = (tmp_path / "index.html").read_text()
    assert "<dt>Published records</dt><dd>1</dd>" in html
    assert "<dt>Open</dt><dd>1</dd>" in html
    assert html.count('content="https://rpinho.github.io/solved-one/card.png"') == 2
