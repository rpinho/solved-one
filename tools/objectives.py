"""Compare certified bounds with the exact scores recorded in the index."""

from fractions import Fraction
import re

NUMBER = r"[+-]?(?:[0-9]+(?:/[0-9]+|\.[0-9]*)?|\.[0-9]+)"
BOUND = re.compile(rf"(?:[^≥≤\r\n]+ ([≥≤]) )?({NUMBER})(?:\*| \(rounded down\))?")


def exact_number(text):
    if not isinstance(text, str) or not re.fullmatch(NUMBER, text):
        raise ValueError("expected an exact integer, decimal or fraction")
    try:
        return Fraction(text)
    except ZeroDivisionError as exc:
        raise ValueError("zero denominator in exact score") from exc


def bound_text(text, sense):
    match = BOUND.fullmatch(text) if isinstance(text, str) else None
    if sense not in ("min", "max"):
        raise ValueError("objective sense must be min or max")
    if match is None:
        raise ValueError("expected a numeric certified bound")
    relation, number = match.groups()
    if relation is not None and relation != {"max": "≥", "min": "≤"}[sense]:
        raise ValueError("certified bound has the wrong direction")
    return number


def compare_bound(record, value):
    """Return positive for improvement, zero for a tie and negative for worse."""
    try:
        sense = record["objective"]["sense"]
        threshold = exact_number(record["objective"]["threshold"])
        if threshold != exact_number(bound_text(record["value"], sense)):
            raise ValueError("objective threshold disagrees with the record value")
        candidate = exact_number(bound_text(value, sense))
    except (KeyError, TypeError) as exc:
        raise ValueError("missing or malformed record objective") from exc
    if candidate == threshold:
        return 0
    better = candidate > threshold if sense == "max" else candidate < threshold
    return 1 if better else -1
