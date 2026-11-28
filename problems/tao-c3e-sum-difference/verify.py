"""Certify a lower bound for Tao's unnormalized sum-difference exponent."""
import argparse
from decimal import Context, Decimal, ROUND_CEILING, ROUND_FLOOR, ROUND_HALF_EVEN
from fractions import Fraction
import json
from math import factorial
from pathlib import Path

ROOT = Path(__file__).resolve().parent
LOW = Context(prec=65, rounding=ROUND_FLOOR)
HIGH = Context(prec=65, rounding=ROUND_CEILING)
NEAREST = Context(prec=65, rounding=ROUND_HALF_EVEN)
SCORE_STEP = Decimal("0.00000000000001")


def unique_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON key")
        result[key] = value
    return result


def read(path):
    if not path.is_file() or path.stat().st_size > 2_000_000:
        raise ValueError("expected a JSON file of at most 2 MB")
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_keys)


def log_bounds(value):
    """Bound log of a positive rational by monotonicity and correct rounding."""
    value = Fraction(value)
    if value == 1:
        return Decimal(0), Decimal(0)
    numerator = Decimal(value.numerator)
    denominator = Decimal(value.denominator)
    left = NEAREST.ln(LOW.divide(numerator, denominator))
    right = NEAREST.ln(HIGH.divide(numerator, denominator))
    return LOW.next_minus(left), HIGH.next_plus(right)


def atan_bounds(denominator):
    total = Fraction()
    for k in range(32):
        total += Fraction((-1)**k, (2 * k + 1) * denominator**(2 * k + 1))
    # The first omitted term is positive. The alternating error lies below it.
    return total, total + Fraction(1, 65 * denominator**65)


def log_sqrt_two_pi():
    # Machin's formula pi = 16 atan(1/5) - 4 atan(1/239).
    a_low, a_high = atan_bounds(5)
    b_low, b_high = atan_bounds(239)
    log_low, _ = log_bounds(2 * (16 * a_low - 4 * b_high))
    _, log_high = log_bounds(2 * (16 * a_high - 4 * b_low))
    return LOW.divide(log_low, 2), HIGH.divide(log_high, 2)


LOG_FACTOR = log_sqrt_two_pi()


def log_factorial(n):
    if n <= 1_000:
        return log_bounds(factorial(n))
    # Robbins' strict lower/upper Stirling corrections are 1/(12n+1), 1/(12n).
    log_low, log_high = log_bounds(n)
    half_integer = Decimal(f"{n}.5")
    base_low = LOW.subtract(LOW.multiply(half_integer, log_low), n)
    base_high = HIGH.subtract(HIGH.multiply(half_integer, log_high), n)
    low = LOW.add(LOW.add(base_low, LOG_FACTOR[0]), LOW.divide(1, 12 * n + 1))
    high = HIGH.add(HIGH.add(base_high, LOG_FACTOR[1]), HIGH.divide(1, 12 * n))
    return low, high


def count_bound(certificate):
    alphabet = certificate["alphabet"]
    if (type(alphabet) is not list or not 2 <= len(alphabet) <= 513
            or any(type(digit) is not int or not 0 <= digit <= 512 for digit in alphabet)
            or len(set(alphabet)) != len(alphabet) or 0 not in alphabet):
        raise ValueError("alphabet must have distinct digits in [0,512] and include 0")
    length = certificate["length"]
    if type(length) is not int or not 2 <= length <= 10**24:
        raise ValueError("length must be an integer in [2,10^24]")
    counts = certificate["positive_counts"]
    if (type(counts) is not list or len(counts) != max(alphabet)
            or any(type(n) is not int or n < 0 or n > length for n in counts)):
        raise ValueError("expected one bounded count per positive difference")
    zero_count = length - 2 * sum(counts)
    if zero_count < 0 or zero_count == length:
        raise ValueError("symmetric multiplicities must fit the word length and include a nonzero digit")
    packed_tilt = certificate["sum_tilt"]
    if (type(packed_tilt) is not list or len(packed_tilt) != 2
            or any(type(n) is not int or not 1 <= n <= 10**9 for n in packed_tilt)
            or packed_tilt[0] >= packed_tilt[1]):
        raise ValueError("sum tilt must be a rational strictly between zero and one")
    tilt = Fraction(*packed_tilt)

    max_cost = 2 * max(alphabet) + 1
    minimum_cost = {}
    sum_support = set()
    for a in alphabet:
        for b in alphabet:
            total = a + b
            sum_support.add(total)
            if a > b and total < minimum_cost.get(a - b, max_cost):
                minimum_cost[a - b] = total
    budget = 0
    for difference, count in enumerate(counts, 1):
        if count:
            if difference not in minimum_cost:
                raise ValueError("a selected difference has no digit representation")
            budget += count * minimum_cost[difference]

    numerator, _ = log_factorial(length)
    _, upper_zero = log_factorial(zero_count)
    numerator = LOW.subtract(numerator, upper_zero)
    for count in counts:
        if count:
            _, upper_count = log_factorial(count)
            numerator = LOW.subtract(numerator, HIGH.multiply(2, upper_count))

    polynomial = Fraction()
    for s in range(max(sum_support), -1, -1):
        polynomial = polynomial * tilt + (s in sum_support)
    _, upper_log_polynomial = log_bounds(polynomial)
    lower_log_tilt, _ = log_bounds(tilt)
    denominator = HIGH.subtract(
        HIGH.multiply(length, upper_log_polynomial),
        LOW.multiply(2 * budget, lower_log_tilt),
    )
    return LOW.divide(max(numerator, Decimal(0)), denominator)


def explicit_bound(values):
    if (type(values) is not list or not 2 <= len(values) <= 1_000
            or any(type(n) is not int or abs(n) > 10**100 for n in values)
            or len(set(values)) != len(values)):
        raise ValueError("set must have 2 to 1000 distinct bounded integers")
    sums = {a + b for i, a in enumerate(values) for b in values[i:]}
    differences = {abs(a - b) for i, a in enumerate(values) for b in values[i + 1:]}
    numerator, _ = log_bounds(1 + 2 * len(differences))
    _, denominator = log_bounds(len(sums))
    return LOW.divide(numerator, denominator)


def score(certificate):
    if type(certificate) is not dict:
        raise ValueError("expected a certificate object")
    if certificate.keys() == {"set"}:
        lower = explicit_bound(certificate["set"])
    elif certificate.keys() == {"alphabet", "length", "positive_counts", "sum_tilt"}:
        lower = count_bound(certificate)
    else:
        raise ValueError("expected a set or a carry-free digit certificate")
    return LOW.quantize(lower, SCORE_STEP)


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
            if candidate <= incumbent:
                print("No improvement: the certified exponent did not increase")
                return 1
        print(json.dumps({"value": f"C3e ≥ {candidate:f}"}, ensure_ascii=False))
        return 0
    except (ValueError, OSError, ArithmeticError, RecursionError) as exc:
        print(f"Invalid certificate: {exc}")
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
