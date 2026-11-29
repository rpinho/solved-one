import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))

import readme_table  # noqa: E402
from problem_records import records  # noqa: E402


def test_start_here_slugs_exist_and_are_main_index_problems():
    index = records()
    for slug, _ in readme_table.START_HERE:
        assert slug in index
        assert not readme_table.long_tail(slug, index[slug])


def test_long_tail_rows_leave_the_main_table():
    index = records()
    main, _ = readme_table.table(index)
    tail = readme_table.tail_table(index)
    tail_links = [line.rsplit("|", 2)[1].strip() for line in tail.splitlines()[2:]]
    assert len(tail_links) == 17
    for link in tail_links:
        assert link not in main


def test_badges_only_in_header_and_start_here():
    from problem_records import ROOT
    text = (ROOT / "README.md").read_text()
    header, rest = text.split("<!-- badges:end -->")
    start, rest = rest.split("<!-- start:end -->")
    endpoint = f"https://img.shields.io/endpoint?url={readme_table.SITE}badges/"
    assert header.count(endpoint) == 3
    assert endpoint + "players.json" in header
    assert set(slug for slug, _ in readme_table.START_HERE) == {
        part.split(".json)", 1)[0] for part in start.split(endpoint)[1:]}
    assert endpoint not in rest
