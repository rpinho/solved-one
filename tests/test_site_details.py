import html
from html.parser import HTMLParser
from pathlib import Path
import sys
from urllib.parse import parse_qs, urlsplit

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "site"), str(ROOT / "tools")]
import build
from evidence import Replay, evidence
from leaderboard import Event, Origin, standings
from details import problem_page, result_status
from players import player_stats
from share_images import problem_card, profile_card
from views import chip


class Metadata(HTMLParser):
    def __init__(self, source):
        super().__init__()
        self.meta = {}
        self.links = []
        self.feed(source)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "meta":
            self.meta[attrs.get("name", attrs.get("property"))] = attrs.get("content")
        if tag == "a":
            self.links.append(attrs["href"])


def test_problem_metadata_preview_and_safe_agent_brief():
    import json
    slug = "erdos-142"
    record = json.loads((ROOT / "problems" / slug / "best/record.json").read_text())
    origin = Origin("a" * 40, 0, "123", "9")
    ev = Event(slug, origin, None, record, "New record")
    page, brief, status = problem_page(slug, record, [ev], ev, {}, Replay(), f"p/{slug}/card.png")
    meta = Metadata(page)
    assert meta.meta["og:image"].endswith("/p/erdos-142/card.png")
    assert meta.meta["og:title"] and meta.meta["og:description"]
    assert meta.meta["twitter:card"] == "summary_large_image" and meta.meta["og:image:height"] == "630"
    share = parse_qs(urlsplit(next(a for a in meta.links if a.startswith("https://x.com/intent/post?"))).query)
    assert share == {"text": ["r_5(117) ≥ 68 on Solved One: Erdős #142 – progression-free sets. Checked by CI."],
                     "url": ["https://rpinho.github.io/solved-one/p/erdos-142/"]}
    assert share["text"][0] in html.unescape(page)
    assert "Solved first by" in page and "/pull/9" in page and "/actions/runs/123" in page
    assert "Let `r_k(N)`" in brief and "candidate erdos-142" in brief and "controls --problem erdos-142" in brief
    assert "(best/" not in brief and "href=\"../../verify/#erdos-142\"" in page


def test_evidence_distinguishes_withheld_paused_pending_and_upstream_prs(monkeypatch):
    import details
    monkeypatch.setitem(details.PAUSED, "paused-example", "paused for the test")
    orig = Origin("abc", 0)
    replay = Replay("def", "12", {"controls": ("34", "failure")}, {"abc", "def"})
    rec = dict(holder="Author", extension="json")
    assert result_status("x", rec, orig, replay) == "Control replay: failure"
    assert "withheld" in result_status("x", dict(rec, certificate="withheld"), orig, replay)
    assert "paused" in result_status("paused-example", rec, orig, replay)
    assert "Submissions checked" in result_status("x", rec, orig, Replay())
    links = evidence("x", rec, orig, {}, replay, "[Upstream](https://github.com/source/math/pull/83)")
    assert "/runs/12/job/34" in links and "math PR #83" in links


def test_png_dimensions_and_full_long_value(tmp_path, monkeypatch):
    Image = pytest.importorskip("PIL.Image")
    from PIL import ImageDraw

    drawn, original = [], ImageDraw.ImageDraw.text

    def capture(draw, xy, text, *args, **kwargs):
        drawn.append(text)
        return original(draw, xy, text, *args, **kwargs)
    monkeypatch.setattr(ImageDraw.ImageDraw, "text", capture)
    value = "1" * 60 + "/" + "2" * 62
    rec = dict(name="Test", holder="@Player", extension="json", value=value, agent="A", model="B",
               agent_model_self_reported=True)
    origin = Origin("abc", 0)
    problem_card(tmp_path / "p.png", rec, origin, "Checked by CI")
    assert value in "".join(drawn) and any("A · B" in line for line in drawn)
    board = standings({"test": rec}, {"test": origin})
    event = Event("test", origin, None, rec, "New record")
    players, _, _ = player_stats({"test": rec}, [event], board)
    player = players["@player"]
    profile_card(tmp_path / "u.png", player)
    assert "Most records held: 1, #1 of 1" in chip(player.medals[0])
    assert all(Image.open(path).size == (1200, 630) for path in tmp_path.glob("*.png"))


def test_24h_window_is_open_at_lower_boundary(tmp_path, monkeypatch):
    import details
    now = 90000
    entries = {"outside": now - 86400, "inside": now - 86399, "future": now + 1}
    index = {k: dict(name=k, value="1", extension="json", holder="@" + k) for k in entries}
    events = [Event(k, Origin(k, t), None, index[k], "New record") for k, t in entries.items()]
    for k in entries:
        folder = tmp_path / "problems" / k
        folder.mkdir(parents=True)
        (folder / "PROBLEM.md").write_text("# Test\n\nTest statement.")
    monkeypatch.setattr(details, "ROOT", tmp_path)
    monkeypatch.setattr(build, "records", lambda: index)
    monkeypatch.setattr(build, "record_history", lambda: events)
    for name in ("render_card", "profile_card", "problem_card"):
        monkeypatch.setattr(build, name, lambda *args: None)
    build.build(tmp_path / "out", {}, now=now)
    recent = (tmp_path / "out/last-24h.html").read_text()
    assert 'data-handle="@inside"' in recent and '@outside' not in recent and '@future' not in recent
