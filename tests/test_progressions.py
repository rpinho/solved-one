from itertools import combinations
import json
from pathlib import Path
import runpy


PROBLEM = Path(__file__).resolve().parents[1] / "problems/erdos-142"


def test_incumbents_by_start_and_step():
    for row, expected in {"r4-150": 59, "r5-116": 68, "r5-117": 68, "r6-151": 96}.items():
        path = PROBLEM / "best" / f"{row}.json"
        data = json.loads(path.read_text())
        k, n = data["k"], data["n"]
        chosen = set(data["points"])
        assert len(chosen) == len(data["points"])
        assert chosen <= set(range(1, n + 1))
        for step in range(1, (n - 1) // (k - 1) + 1):
            assert not any(all(start + i * step in chosen for i in range(k))
                           for start in range(1, n - (k - 1) * step + 1))
        assert len(chosen) == expected


def test_translated_and_dilated_interval_bounds():
    interval_bound = runpy.run_path(str(PROBLEM / "verify.py"))["interval_bound"]
    normalized = [0, 1, 4, 5, 9]
    for width in range(1, 12):
        # Exhaust the subsets instead of using the verifier's moving window.
        expected = max(len(subset) for n in range(1, len(normalized) + 1)
                       for subset in combinations(normalized, n) if max(subset) - min(subset) < width)
        assert interval_bound([7 + 3 * x for x in normalized], width) == expected
    assert interval_bound([12], 1) == 1
