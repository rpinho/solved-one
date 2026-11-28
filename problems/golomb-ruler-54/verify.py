"""Check a normalized integer Golomb ruler by enumerating every distance."""
from itertools import combinations


def verify(params, certificate):
    marks = certificate["marks"]
    if type(marks) is not list or len(marks) != params["N"]:
        raise ValueError("wrong number of marks")
    if any(type(mark) is not int for mark in marks) or marks[0] != 0:
        raise ValueError("expected integer marks beginning at zero")
    if any(a >= b for a, b in zip(marks, marks[1:])):
        raise ValueError("marks must be strictly increasing")
    seen = set()
    for a, b in combinations(marks, 2):
        if b - a in seen:
            raise ValueError("repeated distance")
        seen.add(b - a)
    return marks[-1]


def improves(value, incumbent):
    return value < incumbent


def main():
    import argparse
    import json
    from pathlib import Path

    parser = argparse.ArgumentParser()
    parser.add_argument("--baseline", action="store_true")
    parser.add_argument("certificate", type=Path)
    args = parser.parse_args()
    try:
        if args.certificate.stat().st_size > 2_000_000:
            raise ValueError("certificate exceeds 2 MB")
        record = json.loads((Path(__file__).parent / "best" / "record.json").read_text())
        certificate = json.loads(args.certificate.read_text())
        value = verify(record["params"], certificate)
        incumbent = int(record["value"])
        if args.baseline and record.get("certificate") != "withheld" and value != incumbent:
            raise ValueError(f"baseline value is {value}, expected {incumbent}")
    except (OSError, ValueError, KeyError, TypeError) as error:
        print(f"Invalid certificate: {error}")
        return 2
    if not args.baseline and not improves(value, incumbent):
        print("No improvement")
        return 1
    print(json.dumps({"value": str(value)}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
