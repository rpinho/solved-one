# Adapted from the linked MIT-licensed math-certificates packet.
# MIT License
#
# Copyright (c) 2026 Ricardo Pinho
#
# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the "Software"), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to whom the Software is
# furnished to do so, subject to the following conditions:
#
# The above copyright notice and this permission notice shall be included in all
# copies or substantial portions of the Software.
#
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
# IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
# FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
# AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
# LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
# OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
# SOFTWARE.

RULE = (22, 6, 4, 3)
DIGITS = (0, 5, 5, 2)
"""Exact octal recurrence, with optional finite commutative-monoid proof."""
from functools import cache


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


FIRST, STEP, SECOND, BOTH = RULE


def options(size):
    for removed, code in enumerate(DIGITS[:size + 1]):
        left = size - removed
        if left == 0 and code & 1:
            yield ()
        if left and code & 2:
            yield (left,)
        if code & 4:
            for k in range(1, left // 2 + 1):
                yield k, left - k


def exact_prefix(limit):
    # A digit at bit 6*h holds the count of heaps of size h. No move
    # stays at the same total here, because these octal games have leading 0.
    powers = [1 << (6 * size) for size in range(limit + 1)]
    powers[0] = 0
    changes = [tuple(sum(powers[k] for k in move) - powers[size]
                     for move in options(size)) for size in range(limit + 1)]
    losing = set()
    sizes = []
    groups = []
    checked = 0
    branches = [0, 0]

    def partitions(left, maximum, key):
        nonlocal checked
        if left:
            for h in range(min(left, maximum), 0, -1):
                fresh = not sizes or sizes[-1] != h
                sizes.append(h)
                if fresh:
                    groups.append(changes[h])
                partitions(left - h, h, key + powers[h])
                if fresh:
                    groups.pop()
                sizes.pop()
            return
        # Store only P outcomes. After all lower totals have been visited,
        # every child absent from this set is an N-position.
        legal = False
        found = False
        for group in groups:
            for delta in group:
                legal = True
                if key + delta in losing:
                    found = True
                    break
            if found:
                break
        is_p = legal and not found
        if is_p:
            losing.add(key)
        a = sizes[0] if sizes else 0
        if a >= FIRST:
            b = sizes[1] if len(sizes) > 1 else 0
            branch = int(b >= SECOND)
            if branch:
                reduced = key - powers[a] - powers[b] + powers[a - BOTH] + powers[b - BOTH]
            else:
                reduced = key - powers[a] + powers[a - STEP]
            require(is_p == (reduced in losing), "counterexample inside the claimed prefix")
            checked += 1
            branches[branch] += 1

    for total in range(limit + 1):
        partitions(total, total, 0)
    return checked, branches


def position(row):
    require(type(row) is list and len(row) > 0 and all(type(h) is int and h > 0 for h in row)
            and sum(row) <= 76 and row == sorted(row, reverse=True),
            "expected descending positive heap sizes totaling at most 76")
    return tuple(row)


def outcome_pair(data):
    p, n = position(data["P"]), position(data["N"])

    def reduction(heaps):
        if heaps[0] < FIRST:
            return None
        if len(heaps) < 2 or heaps[1] < SECOND:
            return tuple(sorted((heaps[0] - STEP, *heaps[1:]), reverse=True))
        return tuple(sorted(filter(None, (heaps[0] - BOTH, heaps[1] - BOTH, *heaps[2:])), reverse=True))

    require(reduction(p) == n or reduction(n) == p,
            "positions are not linked by the specified reduction")

    @cache
    def is_p(heaps):
        legal = False
        for index, size in enumerate(heaps):
            if index and heaps[index - 1] == size:
                continue
            for replacement in options(size):
                legal = True
                child = tuple(sorted(heaps[:index] + heaps[index + 1:] + replacement, reverse=True))
                if is_p(child):
                    return False
        return legal

    require(is_p(p) and not is_p(n), "labels disagree with the exact misère recurrence")


def verify_monoid(data):
    table, losing = data["product"], data["P_classes"]
    head, cycle = data["heap_prefix"], data["heap_period"]
    m = len(table)
    require(1 <= m <= 32 and all(type(row) is list and len(row) == m for row in table),
            "expected a square monoid table")
    require(type(losing) is list and type(head) is list and type(cycle) is list
            and 0 <= len(head) <= 100 and 1 <= len(cycle) <= 30, "heap map size")
    require(all(type(x) is int and 0 <= x < m
                for x in [*losing, *head, *cycle, *(x for row in table for x in row)]),
            "monoid entry out of bounds")
    require(table[0] == list(range(m)) and all(table[a][b] == table[b][a]
            for a in range(m) for b in range(m)), "identity or commutativity")
    require(all(table[table[a][b]][c] == table[a][table[b][c]]
            for a in range(m) for b in range(m) for c in range(m)), "associativity")
    losing = set(losing)
    period = len(cycle)
    start = len(head) + 1

    def heap(h):
        if h == 0:
            return 0
        return head[h - 1] if h < start else cycle[(h - start) % period]

    def product(xs):
        result = 0
        for x in xs:
            result = table[result][x]
        return result

    # For split options above this bound, every pair of periodic heap
    # residues of the required sum occurs. Prefix/periodic pairs then depend
    # only on the residue of the source size. Whole-removal sizes are smaller.
    stable = 2 * (start + period) + len(DIGITS)
    generators = {(heap(h), frozenset(product(heap(k) for k in move) for move in options(h)))
                  for h in range(1, stable + period)}
    states = [(0, frozenset())]
    seen = set(states)
    for value, moves in states:
        require((value in losing) == (bool(moves) and moves.isdisjoint(losing)),
                "outcome recurrence fails on a position profile")
        for symbol, replies in generators:
            new = (table[value][symbol], frozenset(table[x][symbol] for x in moves)
                   | frozenset(table[value][x] for x in replies))
            if new not in seen:
                seen.add(new)
                states.append(new)
                require(len(states) <= 20_000, "profile closure too large")

    def contexts(maximum):
        symbols = {heap(h) for h in range(1, maximum + 1)}
        values = [0]
        for value in values:
            for symbol in symbols:
                x = table[value][symbol]
                if x not in values:
                    values.append(x)
        return values

    def agree(a, b, after_a, after_b, context):
        before = table[heap(a)][heap(b)]
        after = table[heap(after_a)][heap(after_b)]
        return all((table[before][x] in losing) == (table[after][x] in losing) for x in context)

    stable = max(FIRST, SECOND, start + max(STEP, BOTH) + period)
    # Above stable both the shifted and unshifted maps are periodic, and
    # all permissible context symbols already occur. Two periods cover
    # both orderings of the two residue classes when both heaps are large.
    for a in range(FIRST, stable + 2 * period):
        require(agree(a, 0, a - STEP, 0, contexts(SECOND - 1)),
                "first branch changes the outcome")
        for b in range(SECOND, a + 1):
            require(agree(a, b, a - BOTH, b - BOTH, contexts(b)),
                    "second branch changes the outcome")


def evaluate(data):
    kind = data["kind"]
    if kind == "prefix":
        limit = data["through"]
        require(type(limit) is int and limit == 56, "expected the frozen sweep cutoff")
        checked, branches = exact_prefix(limit)
        require(type(data["eligible"]) is int and data["eligible"] == checked
                and data["branches"] == branches, "eligible position counts disagree")
        return 0
    if kind == "pair":
        outcome_pair(data)
        return 1
    if kind == "monoid":
        verify_monoid(data)
        return 1
    raise ValueError("unknown certificate kind")


def better(score, current):
    return score > current


import argparse
import json
from pathlib import Path
import sys
from fractions import Fraction

def run():
    parser = argparse.ArgumentParser()
    parser.add_argument("--baseline", action="store_true")
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    root = Path(__file__).resolve().parent
    try:
        record = json.loads((root / "best" / "record.json").read_text())
        current = Fraction(record["value"])
        with args.file.open() as stream:
            proposal = json.load(stream, parse_float=lambda _: None)
        score = evaluate(proposal)
        if not isinstance(score, (int, Fraction)) or type(score) is bool:
            raise ValueError("expected an exact score")
        if args.baseline:
            if score != current:
                raise ValueError("baseline score disagrees with the record")
        elif not better(score, current):
            print("No improvement: not strictly better")
            return 1
    except (ArithmeticError, AssertionError, IndexError, KeyError, OSError,
            RecursionError, TypeError, ValueError) as error:
        print(f"Invalid certificate: {error}")
        return 2
    print(json.dumps({"value": str(score)}))
    return 0

if __name__ == "__main__":
    sys.exit(run())
