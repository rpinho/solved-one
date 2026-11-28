"""Check both forbidden cliques using integer bit sets."""


def contains_clique(graph, target, transitive=False):
    # Greedy proper colouring gives an upper bound on clique size in each prefix.
    def search(candidates, need):
        if need == 1:
            return bool(candidates)
        if candidates.bit_count() < need:
            return False
        order = []
        remaining = candidates
        colour = 0
        while remaining:
            colour += 1
            colour_class = remaining
            while colour_class:
                bit = colour_class & -colour_class
                vertex = bit.bit_length() - 1
                order.append((vertex, bit, colour))
                remaining ^= bit
                colour_class &= ~(graph[vertex] | bit)
        for vertex, bit, bound in reversed(order):
            if bound < need:
                return False
            candidates ^= bit
            if search(candidates & graph[vertex], need - 1):
                return True
        return False

    if transitive:
        # A cyclic shift takes any specified vertex of a clique to vertex 0.
        return search(graph[0], target - 1)
    return search((1 << len(graph)) - 1, target)


def verify(params, certificate):
    if type(certificate) is not dict or certificate.keys() not in (
            {"vertices", "red_distances"}, {"vertices", "red_rows_hex"}):
        raise ValueError("expected vertices and exactly one red graph representation")
    n = certificate["vertices"]
    if type(n) is not int or not 2 <= n <= 4096:
        raise ValueError("invalid graph order")
    all_vertices = (1 << n) - 1
    transitive = "red_distances" in certificate
    if transitive:
        distances = certificate["red_distances"]
        if (type(distances) is not list
                or any(type(d) is not int or not 1 <= d <= n // 2 for d in distances)
                or len(set(distances)) != len(distances)):
            raise ValueError("invalid cyclic distances")
        first = sum(1 << i for i in {step for d in distances for step in (d, n - d)})
        red = [((first << i) | (first >> (n - i))) & all_vertices for i in range(n)]
    else:
        rows = certificate["red_rows_hex"]
        if type(rows) is not list or len(rows) != n:
            raise ValueError("wrong number of rows")
        if any(type(row) is not str or not row or any(ch not in "0123456789abcdef" for ch in row)
               for row in rows):
            raise ValueError("invalid hex adjacency")
        red = [int(row, 16) for row in rows]
        for vertex, row in enumerate(red):
            if row > all_vertices or row & (1 << vertex):
                raise ValueError("loop or out-of-range vertex")
            if any(((row >> j) ^ (red[j] >> vertex)) & 1 for j in range(vertex)):
                raise ValueError("asymmetric adjacency")
    blue = [all_vertices ^ row ^ (1 << i) for i, row in enumerate(red)]
    if contains_clique(blue, params["s"], transitive):
        raise ValueError("forbidden blue clique")
    if contains_clique(red, params["t"], transitive):
        raise ValueError("forbidden red clique")
    return n + 1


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
