"""Check a chromatic number of the plane certificate using exact arithmetic."""
import argparse
from fractions import Fraction
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MAX_BYTES = 2_000_000


def require(condition, message):
    if not condition:
        raise ValueError(message)


def fields(obj, *names):
    require(type(obj) is dict and set(obj) == set(names), "unexpected certificate fields")


def integer(value, lower, upper):
    require(type(value) is int and lower <= value <= upper, "integer out of range")
    return value


def rational(value):
    if type(value) is int:
        return Fraction(integer(value, -(10**80), 10**80))
    require(type(value) is str and 0 < len(value) <= 162, "expected a short integer or fraction")
    parts = value.split("/")
    require(len(parts) <= 2 and all(p.isascii() and p.removeprefix("-").isdigit() for p in parts),
            "expected an integer or fraction")
    return Fraction(value)


def no_duplicates(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, "duplicate JSON key")
        result[key] = value
    return result


def read(path):
    require(path.is_file() and path.stat().st_size <= MAX_BYTES, "expected a file of at most 2 MB")
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=no_duplicates)


def compare(a, b):
    return (a > b) - (a < b)


def display(value):
    return f"{SYMBOL} {INEQUALITY} {value}"

SYMBOL = 'C27a'
INEQUALITY = '≥'
DIRECTION = 1

from base64 import b85decode
from itertools import combinations
from lzma import LZMADecompressor, LZMAError


def squared_distance(p,q,radicands):
    """Multiply coordinates in the multiquadratic field by mask XOR."""
    size = 1 << len(radicands)
    shared = [1]*size
    for mask in range(size):
        for i,d in enumerate(radicands):
            if mask >> i & 1:
                shared[mask] *= d
    value = [0]*size
    for first,second in zip(p,q):
        a = [x-y for x,y in zip(first,second)]
        for i,x in enumerate(a):
            if x:
                for j,y in enumerate(a):
                    if y:
                        value[i^j] += x*y*shared[i&j]
    return value


class UnitPropagation:
    """Check RUP using two watched literals per active clause."""

    def __init__(self,variables):
        self.values = [0]*(2*variables+2)
        self.watch = [[] for _ in self.values]
        self.epoch = 0
        self.clauses = []
        self.keys = {}
        self.units = {}

    def add(self,key):
        if key in self.keys:
            return
        i = len(self.clauses)
        self.keys[key] = i
        self.clauses.append(list(key))
        if len(key) == 1:
            self.units[i] = key[0]
        else:
            self.watch[key[0]].append(i)
            self.watch[key[1]].append(i)

    def remove(self,key):
        i = self.keys.pop(key,None)
        if i is not None:
            self.clauses[i] = None
            self.units.pop(i,None)

    def contradiction(self, negated):
        self.epoch += 1
        epoch = self.epoch
        values,watch,clauses = self.values,self.watch,self.clauses
        queue = []
        for literals in (self.units.values(),negated):
            for lit in literals:
                if values[lit^1] == epoch:
                    return True
                if values[lit] != epoch:
                    values[lit] = epoch
                    queue.append(lit)
        for lit in queue:
            falsified = lit^1
            scanning = watch[falsified]
            i = 0
            while i < len(scanning):
                index = scanning[i]
                row = clauses[index]
                if row is None:
                    scanning[i] = scanning[-1]
                    scanning.pop()
                    continue
                if row[0] == falsified:
                    row[0],row[1] = row[1],row[0]
                keep = row[0]
                if values[keep] == epoch:
                    i += 1
                    continue
                moved = False
                for j in range(2,len(row)):
                    choice = row[j]
                    if values[choice^1] != epoch:
                        row[1],row[j] = choice,falsified
                        scanning[i] = scanning[-1]
                        scanning.pop()
                        watch[choice].append(index)
                        moved = True
                        break
                if moved:
                    continue
                if values[keep^1] == epoch:
                    return True
                values[keep] = epoch
                queue.append(keep)
                i += 1
        return False


def literal(n):
    return (abs(n)<<1) | (n<0)


def check_proof(text, cnf, variables):
    require(type(text) is str and 1 <= len(text) <= 1_850_000, "invalid proof encoding length")
    try:
        stream = LZMADecompressor(memlimit=128*1024*1024)
        raw = stream.decompress(b85decode(text),max_length=9_000_000)
    except (LZMAError, TypeError) as exc:
        raise ValueError("invalid compressed proof") from exc
    require(stream.eof and not stream.unused_data, "proof decompression exceeds limit")
    db = UnitPropagation(variables)
    for clause in cnf:
        db.add(tuple(sorted(map(literal,clause))))
    line_count = 0
    for line in raw.splitlines():
        parts = line.split()
        if not parts:
            continue
        line_count += 1
        require(line_count <= 110_000, "proof has too many steps")
        deletion = parts[0] == b"d"
        if deletion:
            parts = parts[1:]
        require(1 <= len(parts) <= 650 and parts[-1] == b"0", "invalid clause line")
        raw_clause = [int(p) for p in parts[:-1]]
        require(all(0 < abs(p) <= variables for p in raw_clause), "proof literal out of range")
        key = tuple(sorted(set(map(literal,raw_clause))))
        if deletion:
            db.remove(key)
            continue
        require(db.contradiction(x^1 for x in key), "clause is not reverse unit propagating")
        if not key:
            return
        db.add(key)
    raise ValueError("proof has no empty clause")


def score(doc):
    fields(doc,"radicands","denominator","vertices","edges","colors","clique","proof")
    radicands = doc["radicands"]
    require(type(radicands) is list and len(radicands) <= 4, "too many radicals")
    require(all(type(p) is int and p in (2,3,5,7,11,13,17,19,23,29,31)
                for p in radicands) and len(set(radicands)) == len(radicands), "radicands must be distinct small primes")
    den = integer(doc["denominator"],1,10**9)
    dimension = 1 << len(radicands)
    points = doc["vertices"]
    require(type(points) is list and 3 <= len(points) <= 1800, "vertex count out of range")
    parsed = []
    for point in points:
        require(type(point) is list and len(point) == 2 and
                all(type(a) is list and len(a) == dimension for a in point), "invalid coordinate shape")
        parsed.append(tuple(tuple(integer(x,-10**12,10**12) for x in a) for a in point))
    require(len(set(parsed)) == len(parsed), "duplicate vertex")
    n = len(parsed)
    pairs = doc["edges"]
    require(type(pairs) is list and 1 <= len(pairs) <= 14_000, "edge count out of range")
    edges = set()
    ordered = []
    for pair in pairs:
        require(type(pair) is list and len(pair) == 2, "invalid edge")
        a,b = sorted(integer(i,0,n-1) for i in pair)
        require(a != b and (a,b) not in edges, "loop or repeated edge")
        require(squared_distance(parsed[a],parsed[b],radicands) == [den**2]+[0]*(dimension-1),
                "edge does not have unit distance")
        edges.add((a,b))
        ordered.append((a,b))
    k = integer(doc["colors"],2,6)
    clique = doc["clique"]
    require(type(clique) is list and len(clique) <= k, "clique larger than color budget")
    clique = [integer(i,0,n-1) for i in clique]
    require(all(tuple(sorted(pair)) in edges for pair in combinations(clique,2)), "symmetry pins are not a clique")
    formula = [[v*k+c+1] for c,v in enumerate(clique)]
    formula.extend(list(range(v*k+1,(v+1)*k+1)) for v in range(n))
    formula.extend([-(a*k+c+1),-(b*k+c+1)] for a,b in ordered for c in range(k))
    check_proof(doc["proof"],formula,n*k)
    return k+1


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--baseline", action="store_true")
    args = parser.parse_args()
    try:
        candidate = score(read(args.file))
        if not args.baseline:
            record = read(ROOT / "best" / "record.json")
            incumbent = score(read(ROOT / "best" / record["active"]))
            if DIRECTION * compare(candidate, incumbent) <= 0:
                print("No improvement: the certified bound did not improve")
                return 1
        print(json.dumps({"value": display(candidate)}, ensure_ascii=False))
        return 0
    except (ValueError, OSError, ArithmeticError, RecursionError) as exc:
        print(f"Invalid certificate: {exc}")
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
