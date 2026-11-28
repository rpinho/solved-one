"""Exact verifier for Rosenfeld square-free words from lists."""

BASELINE = '144 compatible square-free words versus 144 ternary words'


def square_free_count(lists):
    work = 0
    word = []

    def visit():
        nonlocal work
        i = len(word)
        if i == len(lists):
            return 1
        count = 0
        for symbol in lists[i]:
            word.append(symbol)
            length = i + 1
            work += length
            if work > 5_000_000:
                raise ValueError("word count exceeds the verification budget")
            if all(word[length - 2*k:length - k] != word[length - k:length]
                   for k in range(1, length//2 + 1)):
                count += visit()
            word.pop()
        return count

    return visit()


def evaluate(data):
    lists, = fields(data, "lists")
    if type(lists) is not list or not 1 <= len(lists) <= 24:
        raise ValueError("expected 1..24 lists")
    for row in lists:
        if type(row) is not list or len(row) != 3:
            raise ValueError("each list must contain exactly three symbols")
        symbols = {integer(c, 0, 10**9, "symbol") for c in row}
        if len(symbols) != 3:
            raise ValueError("each list must contain three distinct symbols")
    word_count = square_free_count(lists)
    baseline = square_free_count([(0, 1, 2)] * len(lists))
    summary = f"{word_count} compatible square-free words versus {baseline} ternary words"
    if word_count < baseline:
        return True, f"Counterexample with {len(lists)} lists: {summary}"
    return False, summary


import argparse
import json
from pathlib import Path


def unique_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON key")
        result[key] = value
    return result


def fields(data, *keys):
    if type(data) is not dict or set(data) != set(keys):
        raise ValueError("expected exactly these keys: " + ", ".join(keys))
    return [data[key] for key in keys]


def integer(value, lo, hi, label):
    if type(value) is not int or not lo <= value <= hi:
        raise ValueError(f"{label} must be an integer in {lo}..{hi}")
    return value


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--baseline", action="store_true")
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    best = Path(__file__).resolve().parent / "best"
    try:
        if args.file.stat().st_size > 2_000_000:
            raise ValueError("file exceeds 2 MB")
        data = json.loads(args.file.read_text(encoding="utf-8"), object_pairs_hook=unique_keys)
        record = json.loads((best / "record.json").read_text(encoding="utf-8"))
        settles, detail = evaluate(data)
        if args.baseline:
            active = json.loads((best / record["active"]).read_text(encoding="utf-8"))
            settled = record.get("settled", False)
            expected = record["value"] if settled else BASELINE
            if data != active or settles != settled or detail != expected:
                raise ValueError("current certificate disagrees with its checked result")
            print(json.dumps({"value": record["value"], "checked": detail}))
            return 0
        if not settles:
            print(f"No improvement: {detail}")
            return 1
        if record.get("settled", False):
            print("No improvement: a resolution is already recorded")
            return 1
        print(json.dumps({"value": detail, "settled": True}))
        return 0
    except (ValueError, OSError, RecursionError) as exc:
        print(f"Invalid certificate: {exc}")
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
