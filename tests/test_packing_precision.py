"""Exercise adjacent input coordinates at exact wall and pair score boundaries."""
from pathlib import Path
import runpy

import pytest


ROOT = Path(__file__).resolve().parents[1] / "problems"

# Each tuple follows the coordinate convention in that instance's PROBLEM.md.
# Fields are the slug, point count, dimension, coordinate grid, scoring step,
# centre of the container, and right wall. Zero denotes the centred origin.
CASES = [
    ("physics-equal-circles-circle-109", 109, 2, 10**36, 10**18, 0, 10**36),
    ("physics-equal-circles-square-132", 132, 2, 10**36, 10**18, 0, 5*10**35),
    ("physics-hard-spheres-cube-70", 70, 3, 10**36, 10**18, 0, 5*10**35),
    ("physics-hard-balls-4d-65", 65, 4, 10**24, 1, 0, 10**24),
    ("physics-hard-spheres-cube-135", 135, 3, 10**24, 1, 5*10**23, 10**24),
]


@pytest.mark.parametrize("slug,count,dim,grid,step,centre,wall", CASES)
def test_neighbours_of_exact_contact(slug, count, dim, grid, step, centre, wall):
    score = runpy.run_path(str(ROOT / slug / "verify.py"))["score"]
    points = [[centre + i*(grid//(4*count)), *([centre]*(dim-1))] for i in range(count)]
    original_second = points[1][0]
    for offset, expected in [(-1, 2), (0, 3), (1, 3)]:
        points[1][0] = centre + 6*step + offset
        assert score({"centres": points}) == expected
    points[1][0] = original_second
    for offset, expected in [(-1, 3 if step > 1 else 4), (0, 3), (1, 2)]:
        points[-1][0] = wall - 3*step + offset
        assert score({"centres": points}) == expected
    if slug in {"physics-equal-circles-circle-109", "physics-hard-balls-4d-65"}:
        points[-1][:2] = [wall - 3*step, 1]
        assert score({"centres": points}) == 2
