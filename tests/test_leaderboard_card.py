"""Exercise the PNG renderer in the Pages Pillow environment."""
from pathlib import Path
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from leaderboard import Origin, standings
from leaderboard_card import render


def test_social_card_draws_only_top_five_with_latest_credit_and_record_date(tmp_path, monkeypatch):
    Image = pytest.importorskip("PIL.Image", reason="PNG build uses site/requirements.txt")
    from PIL import ImageDraw

    drawn = []
    original = ImageDraw.ImageDraw.text

    def capture(draw, xy, text, *args, **kwargs):
        drawn.append(text)
        return original(draw, xy, text, *args, **kwargs)

    monkeypatch.setattr(ImageDraw.ImageDraw, "text", capture)
    index = {str(i): {"holder": f"@user{i}", "agent": "Agent", "model": "Model",
                      "agent_model_self_reported": True} for i in range(6)}
    index["0"].update(agent="A" * 60, model="M" * 60)
    index["paper"] = {"holder": "Published source"}
    index["open"] = {"holder": "Open (source)"}
    origins = {slug: Origin("a" * 40, i * 86400) for i, slug in enumerate(index)}
    out = tmp_path / "card.png"
    render(out, index, origins, standings(index, origins))
    with Image.open(out) as image:
        image.load()
        assert (image.format, image.size) == ("PNG", (1200, 675))
    assert "Solved One" in drawn and "8 problems   ·   7 records" in drawn
    assert "Agent · Model" in drawn and "Last record   1970-01-07" in drawn
    assert any(s.startswith("AAAA") for s in drawn) and any(s.startswith("MMMM") for s in drawn)
    assert {s for s in drawn if s.startswith("@")} == {f"@user{i}" for i in range(5)}
