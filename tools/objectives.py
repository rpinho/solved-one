"""Compare certified bounds with the exact scores recorded in the index."""

from fractions import Fraction
import re

NUMBER = r"[+-]?(?:[0-9]+(?:/[0-9]+|\.[0-9]*)?|\.[0-9]+)"
BOUND = re.compile(rf"(?:(?P<label>[^<>≥≤\r\n]+) (?P<relation>[≥≤]) )?(?P<number>{NUMBER})(?P<annotation>\*| \(rounded down\))?")


def exact_number(text):
    if not isinstance(text, str) or not re.fullmatch(NUMBER, text):
        raise ValueError("expected an exact integer, decimal or fraction")
    try:
        return Fraction(text)
    except ZeroDivisionError as exc:
        raise ValueError("zero denominator in exact score") from exc


def certificate_rational(value):
    """Exact scalar fields allow JSON integers or decimal/fraction strings."""
    if type(value) is int:
        return Fraction(value)
    return exact_number(value)


def parse_bound(text, sense):
    match = BOUND.fullmatch(text) if isinstance(text, str) else None
    if sense not in ("min", "max"):
        raise ValueError("objective sense must be min or max")
    if match is None:
        raise ValueError("expected a numeric certified bound")
    label, relation, number, annotation = match.groups()
    if relation is not None and relation != {"max": "≥", "min": "≤"}[sense]:
        raise ValueError("certified bound has the wrong direction")
    if sense == "min" and annotation == " (rounded down)":
        raise ValueError("rounding down does not certify an upper bound")
    return label, number


def bound_text(text, sense):
    return parse_bound(text, sense)[1]


def compare_bound(record, value):
    """Return positive for improvement, zero for a tie and negative for worse."""
    try:
        sense = record["objective"]["sense"]
        threshold = exact_number(record["objective"]["threshold"])
        old_label, old_number = parse_bound(record["value"], sense)
        new_label, new_number = parse_bound(value, sense)
        if old_label is not None and new_label is not None and old_label != new_label:
            raise ValueError("certified bound names a different objective")
        if threshold != exact_number(old_number):
            raise ValueError("objective threshold disagrees with the record value")
        candidate = exact_number(new_number)
    except (KeyError, TypeError) as exc:
        raise ValueError("missing or malformed record objective") from exc
    if candidate == threshold:
        return 0
    better = candidate > threshold if sense == "max" else candidate < threshold
    return 1 if better else -1
