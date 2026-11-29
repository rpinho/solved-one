from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "site"), str(ROOT / "tools")]

from leaderboard import Event, Origin, change_kind, current_origins, standings
from players import leader_change, player_stats


def test_transfers_retirements_shared_ranks_and_windows():
    events, index = [], {}

    def change(slug, holder, day, value=1, active="cert"):
        before = index.get(slug)
        after = dict(name=slug, holder=holder, value=str(value), active=active, extension="json") if holder else None
        events.append(Event(slug, Origin(str(day), day * 86400), before, after, change_kind(before, after)))
        if after:
            index[slug] = after
        else:
            del index[slug]

    change("a", "Paper", 1)
    change("a", "@Alice", 2)
    change("physics-b", "@Bob", 2)
    change("a", "@alice", 3, value=2)  # precision change, same witness
    change("retired", "@Former", 3)
    change("retired", None, 4)
    change("a", "@Bob", 5)
    change("a", "@Bob", 6, value=3, active="new")
    board = standings(index, current_origins(events))
    players, first, latest = player_stats(index, events, board)
    assert len(players["@bob"].events) == 3 and len(players["@bob"].held) == 2
    assert first["a"].setter == "@alice" and latest["a"].origin.day == "1970-01-07"
    assert "retired" not in latest and not players["@former"].held
    assert players["@alice"].rank is None and players["@bob"].rank == 1
    assert {m.label for m in players["@bob"].medals} == {
        "Pioneer", "Most families", "Most records held", "Most records set", "First record on a problem"}
    assert leader_change(events, 4 * 86400, 6 * 86400).commit == "5"
    assert leader_change(events, 5 * 86400, 6 * 86400) is None
    assert change_kind(index["a"], dict(index["a"], model="M")) is None


def test_credit_migration_uses_explicit_per_problem_mapping(tmp_path, monkeypatch):
    import json
    import subprocess
    import leaderboard

    def git(*args):
        return subprocess.check_output(["git", "-c", "user.name=Test", "-c", "user.email=test@example.com",
                                        *args], cwd=tmp_path, text=True).strip()

    def save(person, paper, message):
        for slug, holder in (("p", person), ("q", paper)):
            path = tmp_path / "problems" / slug / "best" / "record.json"
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(json.dumps(dict(holder=holder, value="1", active="cert", extension="json")))
        git("add", ".")
        git("commit", "-qm", message)
        return git("rev-parse", "HEAD")

    git("init", "-q")
    first = save("Researcher", "@Source", "Import")
    migration = save("@Researcher", "Published source", "Normalize credits")
    monkeypatch.setattr(leaderboard, "CREDIT_MIGRATION", migration)
    events = leaderboard.record_history(tmp_path)
    assert [(e.origin.commit, e.setter) for e in events] == [(first, "@researcher"), (first, None)]


def test_medal_tiers_and_pioneer_cutoff():
    events, index = [], {}
    for n in range(1, 12):
        handle = f"@player{n:02}"
        for i in range(12 - n):
            slug = f"series-{n}-{i}"
            index[slug] = dict(holder=handle, name=slug, value="1", extension="json")
            events.append(Event(slug, Origin(str(n), n), None, index[slug], "New record"))
    players, _, _ = player_stats(index, events, standings(index, current_origins(events)))
    for n, expected in ((1, "gold"), (2, "silver"), (3, "silver"), (4, "bronze"), (10, "bronze"), (11, None)):
        medals = {m.label: m.tier for m in players[f"@player{n:02}"].medals}
        assert medals.get("Most records held") == medals.get("Pioneer") == expected
    # All eleven represented one family and share first place for that medal.
    assert all(next(m for m in p.medals if m.label == "Most families").rank == 1 for p in players.values())
