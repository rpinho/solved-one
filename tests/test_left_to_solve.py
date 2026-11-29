import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "site"), str(ROOT / "tools")]
from details import problem_page
from evidence import Replay
from leaderboard import Event, Origin
from problem_pages import LTS_END, LTS_START, render_page
from problem_records import left_to_solve, records


def test_every_broader_link_names_a_live_problem():
    broader = left_to_solve()
    assert len(broader) == 605
    assert broader.keys() <= records().keys()
    for slug, entry in broader.items():
        page = (ROOT / "problems" / slug / "PROBLEM.md").read_text(encoding="utf-8")
        assert page.count(LTS_START) == 1 and page.rstrip().endswith(LTS_END)
        assert f"https://lefttosolve.com/p/{entry['id']}" in page


def test_broader_block_is_stable_and_removable():
    entry = {"id": "wp-thomson-problem", "title": "Thomson *problem*"}
    text = "# T\n\nBody.\n"
    once = render_page(text, "t", "json", entry)
    assert render_page(once, "t", "json", entry) == once
    assert "Thomson \\*problem\\*" in once
    assert LTS_START not in render_page(once, "t", "json")


def test_site_page_links_the_broader_question():
    slug = "physics-thomson-436"
    record = json.loads((ROOT / "problems" / slug / "best/record.json").read_text())
    ev = Event(slug, Origin("a" * 40, 0, "123", "9"), None, record, "New record")
    page, brief, _ = problem_page(slug, record, [ev], ev, {}, Replay(), f"p/{slug}/card.png")
    assert 'href="https://lefttosolve.com/p/wp-thomson-problem"' in page and "Guillaume Baud" in page
    assert LTS_START not in brief and "Broader question on Left to Solve" in brief
