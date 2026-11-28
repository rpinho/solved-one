"""The shipped negative controls must also be refused by optimized Python."""
from pathlib import Path
import subprocess
import sys

import pytest


@pytest.mark.parametrize(("slug", "case", "code", "reason"), [
    ("tao-c30-lower", "invalid-2.json", 2, "growth claim outside reciprocal bound"),
    ("tetrahedron-cylinder-cover", "invalid-1.json", 1, "Exact checks require Python without -O or -OO"),
])
def test_proof_conditions_survive_optimization(slug, case, code, reason):
    root = Path(__file__).resolve().parents[1] / "problems" / slug
    result = subprocess.run([sys.executable, "-I", "-B", "-O", str(root / "verify.py"),
                             str(root / "controls" / case)], text=True, capture_output=True,
                            timeout=60)
    assert result.returncode == code
    assert reason in result.stdout + result.stderr
