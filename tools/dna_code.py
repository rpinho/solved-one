"""Verify constant-GC quaternary codes with reverse-complement constraints."""

import argparse
from itertools import combinations
import json
from pathlib import Path

from objectives import compare_bound

ALPHABET = frozenset("ACGT")
COMPLEMENT = str.maketrans("ACGT", "TGCA")
MAX_BYTES = 2_000_000


def hamming(left, right):
    return sum(a != b for a, b in zip(left, right, strict=True))


def code_size(words, n, d, w):
    if not isinstance(words, list) or not words:
        raise ValueError("expected a nonempty JSON array of codewords")
    # Puncturing d-1 columns is injective on the code and its reverse complements.
    if len(words) > 4 ** (n - d + 1) // 2:
        raise ValueError("too many codewords for the distance constraint")

    reverse_complements = {}
    for word in words:
        if not isinstance(word, str) or len(word) != n or set(word) - ALPHABET:
            raise ValueError(f"expected length-{n} codewords over A, C, G and T")
        if word.count("G") + word.count("C") != w:
            raise ValueError(f"expected exactly {w} G or C symbols per codeword")
        if word in reverse_complements:
            raise ValueError("duplicate codeword")
        rc = word.translate(COMPLEMENT)[::-1]
        if hamming(word, rc) < d:
            raise ValueError("self reverse-complement distance is too small")
        reverse_complements[word] = rc

    for left, right in combinations(words, 2):
        if hamming(left, right) < d:
            raise ValueError("pairwise Hamming distance is too small")
        # Reversal and complementation are isometries and their composition is
        # an involution, so H(left, RC(right)) equals H(right, RC(left)).
        if hamming(left, reverse_complements[right]) < d:
            raise ValueError("pairwise reverse-complement distance is too small")
    return len(words)


def main(problem):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--baseline", action="store_true")
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    try:
        record = json.loads((problem / "best" / "record.json").read_text(encoding="utf-8"))
        with args.file.open("rb") as source:
            data = source.read(MAX_BYTES + 1)
        if len(data) > MAX_BYTES:
            raise ValueError("expected a JSON file of at most 2 MB")
        params = record["params"]
        value = str(code_size(json.loads(data.decode("utf-8")), params["n"], params["d"], params["w"]))
        comparison = compare_bound(record, value)
        if args.baseline:
            if record.get("certificate") != "withheld" and comparison != 0:
                raise ValueError(f"baseline size {value} does not match record {record['value']}")
        elif comparison <= 0:
            print("No improvement: code size is not strictly larger")
            return 1
    except (OSError, ValueError, KeyError, RecursionError) as exc:
        print(f"Invalid certificate: {exc}")
        return 2
    print(json.dumps({"value": value}))
    return 0
