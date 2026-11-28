"""Compare timings in independently shuffled blocks."""

from fractions import Fraction
from random import SystemRandom
from statistics import median

PAIRS = 11
WINS = 10
MARGIN_PERCENT = 25


class OutputMismatch(Exception):
    pass


def collect(labels, sample):
    rng = SystemRandom()
    samples = {label: [] for label in labels}
    orders = []
    reference_hashes = []
    for index in range(PAIRS + 1):
        seed = rng.randbytes(16)
        order = list(labels)
        rng.shuffle(order)
        orders.append(order)
        block = {label: sample(label, seed) for label in order}
        reference = block[labels[0]][1]
        reference_hashes.append(reference)
        for label, (duration, hashes) in block.items():
            different = sorted(key for key in reference.keys() | hashes.keys()
                               if reference.get(key) != hashes.get(key))
            if different:
                raise OutputMismatch(f"block {index}, {label} ({', '.join(different)})")
            if index:
                samples[label].append(duration)
    return samples, orders, reference_hashes


def timing_decision(samples, comparator):
    reference, candidate = samples[comparator], samples["submission"]
    if not len(reference) == len(candidate) == PAIRS:
        raise ValueError(f"expected {PAIRS} paired timings")
    wins = sum(old * 100 > new * (100 + MARGIN_PERCENT)
               for old, new in zip(reference, candidate, strict=True))
    return wins >= WINS, wins


def speedup_value(samples):
    ratios = [Fraction(old, new) for old, new in zip(samples["pinned"], samples["submission"], strict=True)]
    return f"{float(median(ratios)):.3f}× speedup over the pin"
