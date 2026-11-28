"""Verify an explicit finite colouring with an exact bit-set AP scan."""


def verify(params, certificate):
    colors = certificate["colors"]
    r, k = params["r"], params["k"]
    if type(colors) is not str or not colors or any(c not in "0123456789abcdefghijklmnopqrstuvwxyz"[:r] for c in colors):
        raise ValueError("invalid colour string")
    n = len(colors)
    for colour in "0123456789abcdefghijklmnopqrstuvwxyz"[:r]:
        # Positions increase from the least significant bit.
        data = bytearray((n + 7) // 8)
        for index, current in enumerate(colors):
            if current == colour:
                data[index // 8] |= 1 << (index % 8)
        positions = int.from_bytes(data, "little")
        for step in range(1, (n - 1) // (k - 1) + 1):
            starts = positions
            for offset in range(step, k * step, step):
                starts &= positions >> offset
                if not starts:
                    break
            if starts:
                raise ValueError("monochromatic arithmetic progression")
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
