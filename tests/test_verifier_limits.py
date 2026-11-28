import json
from pathlib import Path
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import ci


def run_fixture(tmp_path, program):
    (tmp_path / "verify.py").write_text(program)
    certificate = tmp_path / "candidate.json"
    certificate.write_text("{}")
    return ci.check_file(tmp_path, certificate, record={})


@pytest.mark.skipif(sys.platform != "linux", reason="hosted Linux address-space limit")
def test_math_child_observes_address_space_limit(tmp_path):
    code, out, err = run_fixture(tmp_path, """
import json, resource
print(json.dumps(resource.getrlimit(resource.RLIMIT_AS)))
""")
    assert code == 0, err
    soft, hard = json.loads(out)
    assert 0 < soft <= hard <= ci.MATH_ADDRESS_SPACE


def test_allocation_failure_refuses_certificate(tmp_path):
    result = run_fixture(tmp_path, "raise MemoryError\n")
    assert result == (2, "Invalid or unchecked certificate: verifier ran out of memory", "")
    with pytest.raises(ci.Refused, match="verifier ran out of memory"):
        ci.accepted(result)
