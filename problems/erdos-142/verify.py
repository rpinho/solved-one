"""Check a finite AP-free set by enumerating its endpoint pairs."""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
# (last published exact N, value), as read from the OEIS b-files.
TABLE = {3: (211, 43), 4: (142, 58), 5: (115, 67), 6: (147, 95)}
PUBLISHED_LOWER = {3: ((215, 44), (227, 45))}


def witness(path):
    data = json.loads(path.read_text())
    if type(data) is not dict or set(data) != {"k", "n", "points"}:
        raise ValueError("expected k, n and points")
    k, n, points = data["k"], data["n"], data["points"]
    if type(k) is not int or k not in TABLE or type(n) is not int:
        raise ValueError("expected integer k=3..6 and integer n")
    last_n, last_value = TABLE[k]
    if not last_n < n <= 100_000:
        raise ValueError("n must be past the frozen table and at most 100,000")
    if type(points) is not list or not (1 <= len(points) <= 5_000):
        raise ValueError("expected 1 to 5,000 points")
    if any(type(p) is not int or not 1 <= p <= n for p in points):
        raise ValueError("point outside [1,n]")
    chosen = set(points)
    if len(chosen) != len(points):
        raise ValueError("duplicate point")
    if len(points) > last_value + n - last_n:
        raise ValueError("violates the upper bound from the table prefix")
    ordered = sorted(chosen)
    for i, start in enumerate(ordered):
        for end in ordered[i + 1:]:
            step, remainder = divmod(end - start, k - 1)
            if not remainder and all(p in chosen for p in range(start + step, end, step)):
                raise ValueError(f"forbidden progression from {start} to {end} by {step}")
    return k, n, len(chosen)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--baseline", action="store_true")
    args = parser.parse_args()
    try:
        k, n, size = witness(args.file)
        best = TABLE[k][1]
        for previous_n, count in PUBLISHED_LOWER.get(k, ()):
            if previous_n <= n:
                best = max(best, count)
        if not args.baseline:
            for incumbent in (ROOT / "best").glob("*.json"):
                if incumbent.name == "record.json":
                    continue
                old_k, old_n, old_size = witness(incumbent)
                if old_k == k and old_n <= n:
                    best = max(best, old_size)
            if size <= best:
                print(f"No improvement: r_{k}({n}) already has lower bound {best}")
                return 1
        print(json.dumps({"value": f"r_{k}({n}) ≥ {size}", "key": f"r{k}-{n}"}))
        return 0
    except (ValueError, OSError) as exc:
        print(f"Invalid witness: {exc}")
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
