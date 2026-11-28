from pathlib import Path
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import ci

FIXTURES = Path(__file__).parent / "fixtures/json"
PROBLEM = ci.ROOT / "problems/erdos-142"


@pytest.mark.parametrize(("name", "reason"), [
    ("nan.json", "JSON number must be finite"),
    ("infinity.json", "JSON number must be finite"),
    ("negative-infinity.json", "JSON number must be finite"),
    ("overflow.json", "JSON number must be finite"),
    ("hex.json", "malformed JSON"),
    ("underscore.json", "malformed JSON"),
    ("unicode-digit.json", "malformed JSON"),
    ("duplicate-key.json", "duplicate JSON key"),
    ("nested.json", "JSON nesting exceeds 64"),
    ("integer-limit.json", "JSON integer exceeds 4300 digits"),
])
def test_submission_rejected_with_reason(name, reason):
    with pytest.raises(ci.Refused, match=reason):
        ci.check_submission(PROBLEM, "submissions/erdos-142/example-1.json",
                            (FIXTURES / name).read_bytes())


def test_shared_byte_limit():
    with pytest.raises(ci.Refused, match="exceeds 2 MB"):
        ci.validate_content(b" " * (ci.MAX_BYTES + 1))


def test_zero_and_string_contents():
    # The problem schema decides where strings and zero coordinates are valid.
    ci.validate_json(b'[-0,0,-0.0,"[ \\" { NaN ]",{"integer":"123"}]')


def test_depth_boundary():
    ci.validate_json(b"[" * 64 + b"0" + b"]" * 64)


def test_integer_digit_boundary(monkeypatch):
    monkeypatch.setattr(ci, "MAX_INTEGER_DIGITS", 4)
    ci.validate_json(b"[-9999,9999]")
    for data in (b"[-10000]", b"[10000]"):
        with pytest.raises(ci.Refused, match="JSON integer exceeds 4 digits"):
            ci.validate_json(data)
