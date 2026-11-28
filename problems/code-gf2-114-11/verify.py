"""Compute exact minimum distance by exhaustive projective message enumeration."""


def bit_planes(rows):
    return [(sum((entry & 1) << i for i, entry in enumerate(row)),
             sum((entry >> 1) << i for i, entry in enumerate(row))) for row in rows]


def distance(rows, q, n, claimed):
    if q == 2:
        codes = [0]
        for low, _ in bit_planes(rows):
            codes += [word ^ low for word in codes]
        return min(word.bit_count() for word in codes[1:])

    # A DFS over projective messages needs only one branch per scalar orbit.
    # Packed field additions never carry across columns.
    if q == 3:
        mask = (1 << n) - 1
        planes = [(sum(1 << i for i, a in enumerate(row) if a == 1),
                   sum(1 << i for i, a in enumerate(row) if a == 2)) for row in rows]

        def add(word, row):
            a, b = word
            c, d = row
            zero_word, zero_row = mask ^ (a | b), mask ^ (c | d)
            return (a & zero_row) | (b & d) | (zero_word & c), (b & zero_row) | (a & c) | (zero_word & d)

        multiples = [((a, b), (b, a)) for a, b in planes]
    else:
        planes = bit_planes(rows)

        def add(word, row):
            return word[0] ^ row[0], word[1] ^ row[1]

        # In GF(4), w²=w+1. Multiply packed polynomial-basis pairs by w and w².
        multiples = [((a, b), (b, a ^ b), (a ^ b, a)) for a, b in planes]

    best = n + 1

    def enumerate_suffix(index, word):
        nonlocal best
        if index == len(rows):
            best = min(best, (word[0] | word[1]).bit_count())
            return
        enumerate_suffix(index + 1, word)
        for row in multiples[index]:
            enumerate_suffix(index + 1, add(word, row))

    for first, row in enumerate(planes):
        enumerate_suffix(first + 1, row)
        if best < claimed:
            return best
    return best


def verify(params, certificate):
    q, n, k = params["q"], params["n"], params["k"]
    rows = certificate["generator"]
    claimed = certificate["distance"]
    if type(claimed) is not int or not 1 <= claimed <= n:
        raise ValueError("invalid distance label")
    if (type(rows) is not list or len(rows) != k
            or any(type(row) is not list or len(row) != n for row in rows)
            or any(type(x) is not int or not 0 <= x < q for row in rows for x in row)):
        raise ValueError("invalid generator dimensions or field elements")
    actual = distance(rows, q, n, claimed)
    # A nonzero message yielding zero detects rank loss within the same enumeration.
    if actual != claimed:
        raise ValueError(f"claimed distance {claimed} contradicted by enumeration")
    return actual


def improves(value, incumbent):
    return value > incumbent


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
