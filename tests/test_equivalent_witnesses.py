"""Use equivalent representations of the distributed incumbent or synthetic worse witness."""
import json
from math import gcd
from pathlib import Path
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import ci

CASES = json.loads((Path(__file__).parent / "fixtures/equivalent-witnesses.json").read_text())


def transform(data, operation, params):
    if operation == "reverse blocks":
        return data[::-1]
    if operation == "reverse ellipse indices":
        if "ellipse" in data:
            data["ellipse"]["indices"].reverse()
        else:
            data["points"].reverse()
    elif operation.startswith("reverse "):
        data[operation.removeprefix("reverse ")].reverse()
    elif operation == "reflect marks":
        marks = data["marks"]
        data["marks"] = [marks[-1] - x for x in reversed(marks)]
    elif operation == "translate origins":
        data["origins"] = [[x+1, y-1] for x,y in data["origins"]]
    elif operation == "rescale directions":
        for i, direction in enumerate(data["directions"]):
            divisor = gcd(*direction)
            reduced = [x // divisor for x in direction]
            scale = 2 if max(map(abs, reduced)) <= 10**36 // 2 else 1
            data["directions"][i] = [scale*x for x in reversed(reduced)]
    elif operation == "relabel graph":
        n = data["vertices"]
        if "red_distances" in data:
            # A rotation of this circulant graph has the same explicit rows.
            distances = set(data.pop("red_distances"))
            rows = []
            for i in range(n):
                neighbours = [j for j in range(n) if min((i-j) % n, (j-i) % n) in distances]
                rows.append(format(sum(1 << j for j in neighbours), "x"))
        else:
            rows = []
            for row in reversed(data["red_rows_hex"]):
                bits = format(int(row, 16), f"0{n}b")
                rows.append(format(int(bits[::-1], 2), "x"))
        data["red_rows_hex"] = rows
    elif operation == "relabel colours":
        symbols = "0123456789abcdefghijklmnopqrstuvwxyz"[:params["r"]]
        data["colors"] = data["colors"].translate(str.maketrans(symbols,symbols[1:]+symbols[:1]))
    else:
        raise ValueError(operation)
    return data


@pytest.mark.parametrize("case", CASES, ids=lambda case:case["problem"])
def test_equivalent_witness_is_not_an_improvement(case,tmp_path):
    p = ci.ROOT / "problems" / case["problem"]
    record = json.loads((p / "best/record.json").read_text())
    seed = (p / "best" / record["active"] if record["active"] else
            p / "controls/synthetic-worse.json")
    original = json.loads(seed.read_text())
    changed = transform(json.loads(seed.read_text()), case["transform"], record["params"])
    assert original != changed
    candidate = tmp_path / "witness.json"
    candidate.write_text(json.dumps(changed))
    before = ci.accepted(ci.check_file(p,seed,baseline=True))
    after = ci.accepted(ci.check_file(p,candidate,baseline=True))
    assert before["value"] == after["value"]
    code, out, _ = ci.check_file(p,candidate)
    reason = case["reason"]
    if record["active"] and p.name.startswith(("golomb-ruler-", "code-gf")):
        reason = "No improvement"
    assert (code, out) == (1, reason)
