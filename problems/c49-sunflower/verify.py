"""Verify a factored 54-point Sperner, three-sunflower-free family exactly."""
import argparse
from collections import defaultdict
from functools import cache
from itertools import combinations, combinations_with_replacement, product
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def subset(a, b):
    return a & b == a


def sunflower(a, b, c):
    return a & b == a & c == b & c


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def read_certificate(path):
    doc = json.loads(path.read_text())
    require(type(doc) is dict and set(doc) == {"factors", "products"}, "expected factors and products")
    factors, groups = doc["factors"], doc["products"]
    require(type(factors) is list and 1 <= len(factors) <= 40, "expected 1 to 40 factors")
    for masks in factors:
        require(type(masks) is list and 1 <= len(masks) <= 128, "expected 1 to 128 masks per factor")
        require(all(type(x) is int and 0 <= x < 1024 for x in masks), "invalid pendant mask")
    require(type(groups) is list and 1 <= len(groups) <= 600, "expected 1 to 600 products")
    for group in groups:
        require(type(group) is list and len(group) == 2, "expected two halves per product")
        for half in group:
            require(type(half) is list and 1 <= len(half) <= 128, "expected 1 to 128 boxes per half")
            for box in half:
                require(type(box) is list and len(box) == 3 and all(type(x) is int for x in box),
                        "box must contain a core mask and two factor indices")
                core, first, second = box
                require(0 <= core < 128 and 0 <= first < len(factors) and 0 <= second < len(factors),
                        "invalid core mask or factor index")
    return factors, [(tuple(map(tuple, left)), tuple(map(tuple, right))) for left, right in groups]


def check(path):
    factors, groups = read_certificate(path)
    for family in factors:
        require(all(not (subset(a, b) or subset(b, a)) for a, b in combinations(family, 2)),
                "a factor contains equal or comparable masks")
        require(not any(sunflower(*triple) for triple in combinations(family, 3)),
                "a factor contains a sunflower")

    ids = range(len(factors))
    contains = {
        (i, j): any(subset(a, b) for a, b in product(factors[i], factors[j]))
        for i, j in product(ids, repeat=2)
    }
    member_bits = [sum(1 << x for x in family) for family in factors]

    @cache
    def thirds(a, b):
        common = a & b
        free = 1023 ^ (a | b)
        result = 0
        remaining = free
        while True:
            result |= 1 << (common | remaining)
            if remaining == 0:
                return result
            remaining = (remaining - 1) & free

    flower = {}
    for i, j in combinations_with_replacement(ids, 2):
        possible = 0
        for a, b in product(factors[i], factors[j]):
            possible |= thirds(min(a, b), max(a, b))
        flower[i, j] = flower[j, i] = frozenset(
            k for k in ids if possible & member_bits[k]
        )
    thirds.cache_clear()

    def box_le(a, b):
        return subset(a[0], b[0]) and contains[a[1], b[1]] and contains[a[2], b[2]]

    @cache
    def half_le(a, b):
        return any(box_le(u, v) for u, v in product(a, b))

    left, right = zip(*groups)
    for half in set(left + right):
        for i, j in combinations(range(len(half)), 2):
            require(not (box_le(half[i], half[j]) or box_le(half[j], half[i])),
                    "boxes inside a half overlap or contain comparable sets")
        for i, j, k in combinations_with_replacement(range(len(half)), 3):
            if i == k:
                continue
            a, b, c = half[i], half[j], half[k]
            require(not (sunflower(a[0], b[0], c[0]) and c[1] in flower[a[1], b[1]]
                         and c[2] in flower[a[2], b[2]]), "sunflower inside a half")

    for i, j in combinations(range(len(groups)), 2):
        for a, b in ((i, j), (j, i)):
            require(not (half_le(left[a], left[b]) and half_le(right[a], right[b])),
                    f"products {a} and {b} overlap or contain comparable sets")

    def completion_table(halves):
        # Index boxes by their coordinates. Keep each box occurrence separate
        # until all three coordinate conditions are known to hold.
        singletons = len(halves)
        by_core, by_first, by_second = defaultdict(int), defaultdict(int), defaultdict(int)
        expanded = []
        for label, half in enumerate(halves):
            start = singletons if len(half) > 1 else label
            if len(half) > 1:
                expanded.append((1 << label, ((1 << len(half)) - 1) << start))
                singletons += len(half)
            for slot, (core, first, second) in enumerate(half, start):
                by_core[core] |= 1 << slot
                by_first[first] |= 1 << slot
                by_second[second] |= 1 << slot

        core_hits = {
            (a, b): sum(bits for c, bits in by_core.items() if sunflower(a, b, c))
            for a, b in product(by_core, repeat=2)
        }
        first_hits = {pair: sum(by_first[c] for c in hits) for pair, hits in flower.items()}
        second_hits = {pair: sum(by_second[c] for c in hits) for pair, hits in flower.items()}
        label_mask = (1 << len(halves)) - 1

        def complete(i, j):
            slots = 0
            for a, b in product(halves[i], halves[j]):
                slots |= core_hits[a[0], b[0]] & first_hits[a[1], b[1]] & second_hits[a[2], b[2]]
            labels = slots & label_mask
            for label, mask in expanded:
                if slots & mask:
                    labels |= label
            return labels

        return complete

    left_hits, right_hits = completion_table(left), completion_table(right)
    for i, j in combinations_with_replacement(range(len(groups)), 2):
        hits = left_hits(i, j) & right_hits(i, j)
        require(hits >> (j + (i == j)) == 0, f"sunflower across products {i}, {j}")

    def counts(half):
        total = [0, 0]
        for core, a, b in half:
            total[core & 1] += len(factors[a]) * len(factors[b])
        return total

    ports = [0, 0, 0, 0]
    for a, b in groups:
        first, second = counts(a), counts(b)
        for i, j in product(range(2), repeat=2):
            ports[2 * i + j] += first[i] * second[j]
    require(all(ports), "all four port classes must be nonempty")
    return ports


def root(ports):
    """The transfer Perron root is (trace + sqrt(discriminant))/2."""
    n00, n01, n10, n11 = ports
    return n01 + n10, (n01 - n10) ** 2 + 4 * n00 * n11


def sign(value):
    return (value > 0) - (value < 0)


def compare(a, b):
    t, d = a
    u, e = b
    if t < u:
        return -compare(b, a)
    if t == u:
        return sign(d - e)
    delta = t - u
    # Compare delta + sqrt(d) with sqrt(e), squaring positive sides.
    right = e - d - delta**2
    if right <= 0:
        return 1
    return sign(4 * delta**2 * d - right**2)


def lower_decimal(rate):
    trace, disc = rate
    scale = 10**15
    denominator = scale**52
    lo, hi = scale, 2 * scale
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        residual = 2 * mid**52 - trace * denominator
        if residual <= 0 or residual**2 <= disc * denominator**2:
            lo = mid
        else:
            hi = mid
    return f"{lo // scale}.{lo % scale:015d}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--baseline", action="store_true")
    args = parser.parse_args()
    try:
        candidate = check(args.file)
        rate = root(candidate)
        if not args.baseline:
            record = json.loads((ROOT / "best" / "record.json").read_text())
            best = ROOT / "best" / record["active"]
            incumbent = record["port_counts"]
            # The same checker validates the incumbent without trusting its displayed score.
            require(check(best) == incumbent, "incumbent port counts disagree with its record")
            if compare(rate, root(incumbent)) <= 0:
                print("No improvement: the exact Perron rate did not increase")
                return 1
        print(json.dumps({"value": f"C49 ≥ {lower_decimal(rate)}", "port_counts": candidate,
                          "members": sum(candidate)}))
        return 0
    except (ValueError, OSError) as exc:
        print(f"Invalid certificate: {exc}")
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
