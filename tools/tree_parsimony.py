"""Score an unrooted binary phylogeny by exact uniform-cost Fitch parsimony."""

import argparse
import json
from pathlib import Path
import re

from objectives import compare_bound

DNA = {
    "A": 1, "C": 2, "G": 4, "T": 8,
    "M": 3, "R": 5, "W": 9, "S": 6, "Y": 10, "K": 12,
    "V": 7, "H": 11, "D": 13, "B": 14, "N": 15, "?": 15, "-": 15,
}
PROTEIN = {a: 1 << i for i, a in enumerate("ACDEFGHIKLMNPQRSTVWY")}
PROTEIN.update(dict.fromkeys("?-X", (1 << 20) - 1))
ALPHABETS = {"DNA": DNA, "protein": PROTEIN}
LABEL = re.compile(r"[A-Za-z0-9_.+-]+")
LENGTH = re.compile(r"[+-]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)(?:[Ee][+-]?[0-9]+)?")
TOKENS = re.compile(r"\s+|[(),:;]|[A-Za-z0-9_.+-]+|.")
MAX_BYTES = 2_000_000


def read_alignment(path, params):
    alphabet = ALPHABETS[params["alphabet"]]
    alignment = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        alias, _, sequence = line.split("\t")
        if alias in alignment or len(sequence) != params["sites"]:
            raise ValueError("invalid benchmark dimensions or taxon alias")
        alignment[alias] = [alphabet[symbol] for symbol in sequence]
    if len(alignment) != params["taxa"]:
        raise ValueError("invalid benchmark taxon count")
    return alignment


class Newick:
    def __init__(self, text, taxa):
        if not isinstance(text, str):
            raise ValueError("expected a JSON string containing one Newick tree")
        self.tokens = iter(m[0] for m in TOKENS.finditer(text) if not m[0].isspace())
        self.token = next(self.tokens, None)
        self.taxa = taxa
        self.seen = set()

    def take(self, expected=None):
        token = self.token
        if token is None or (expected is not None and token != expected):
            raise ValueError(f"expected {expected or 'a Newick token'}")
        self.token = next(self.tokens, None)
        return token

    def subtree(self, root=False):
        if self.token == "(":
            self.take("(")
            left = self.subtree()
            self.take(",")
            right = self.subtree()
            node = (left, right)
            if root and self.token == ",":
                self.take(",")
                node = (node, self.subtree())
            if self.token == ",":
                raise ValueError("tree must be unrooted binary")
            self.take(")")
            if self.token is not None and LABEL.fullmatch(self.token):
                self.take()
        else:
            node = self.take()
            if not LABEL.fullmatch(node):
                raise ValueError("expected a Newick taxon alias")
            if node not in self.taxa:
                raise ValueError(f"unknown taxon alias {node}")
            if node in self.seen:
                raise ValueError(f"duplicate taxon alias {node}")
            self.seen.add(node)

        if self.token == ":":
            self.take(":")
            if not LENGTH.fullmatch(self.take()):
                raise ValueError("malformed Newick branch length")
        return node

    def tree(self):
        tree = self.subtree(root=True)
        self.take(";")
        if self.token is not None:
            raise ValueError("expected exactly one Newick tree")
        if self.seen != self.taxa:
            raise ValueError("tree must contain exactly the alignment taxa")
        return tree


def fitch(node, alignment):
    if isinstance(node, str):
        return alignment[node], 0
    left, left_cost = fitch(node[0], alignment)
    right, right_cost = fitch(node[1], alignment)
    states = []
    cost = left_cost + right_cost
    for a, b in zip(left, right, strict=True):
        intersection = a & b
        states.append(intersection or (a | b))
        cost += not intersection
    return states, cost


def main(problem):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--baseline", action="store_true")
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    try:
        record = json.loads((problem / "best" / "record.json").read_text(encoding="utf-8"))
        alignment = read_alignment(problem / "alignment.tsv", record["params"])
        with args.file.open("rb") as source:
            data = source.read(MAX_BYTES + 1)
        if len(data) > MAX_BYTES:
            raise ValueError("expected a JSON file of at most 2 MB")
        tree = Newick(json.loads(data.decode("utf-8")), alignment.keys()).tree()
        value = str(fitch(tree, alignment)[1])
        comparison = compare_bound(record, value)
        if args.baseline:
            if record.get("certificate") != "withheld" and comparison != 0:
                raise ValueError(f"baseline score {value} does not match record {record['value']}")
        elif comparison <= 0:
            print("No improvement: parsimony score is not strictly lower")
            return 1
    except (OSError, ValueError, KeyError, RecursionError) as exc:
        print(f"Invalid certificate: {exc}")
        return 2
    print(json.dumps({"value": value}))
    return 0
