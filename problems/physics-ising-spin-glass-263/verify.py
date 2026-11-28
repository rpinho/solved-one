"""Certify the energy of an assignment on a fixed zero-field Ising instance."""
import argparse
from fractions import Fraction
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
N = 263


def require(condition, message):
    if not condition:
        raise ValueError(message)


def unique_keys(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, "duplicate JSON key")
        result[key] = value
    return result


def read(path):
    require(path.is_file() and path.stat().st_size <= 2_000_000, "expected a file of at most 2 MB")
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_keys)


def score(doc, edges):
    require(type(doc) is dict and doc.keys() == {"spins"}, "expected only the spins field")
    spins = doc["spins"]
    require(type(spins) is list and len(spins) == N, f"expected {N} spins")
    require(all(type(s) is int and s in (-1, 1) for s in spins), "expected integer spins equal to -1 or 1")
    return sum(coupling * spins[i] * spins[j] for i, j, coupling in edges)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--baseline", action="store_true")
    args = parser.parse_args()
    try:
        graph = read(ROOT / "best" / "couplings.json")
        candidate = score(read(args.file), graph["edges"])
        if not args.baseline:
            record = read(ROOT / "best" / "record.json")
            incumbent = score(read(ROOT / "best" / record["active"]), graph["edges"])
            if candidate >= incumbent:
                print("No improvement: the energy is not strictly lower")
                return 1
        value = Fraction(candidate, graph["scale"])
        print(json.dumps({"value": f"E ≤ {value}"}, ensure_ascii=False))
        return 0
    except (OSError, ValueError, ArithmeticError, RecursionError) as exc:
        print(f"Invalid certificate: {exc}")
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
