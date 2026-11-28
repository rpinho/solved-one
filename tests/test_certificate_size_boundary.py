"""The 2 MB boundary must preserve each verifier's substantive refusal."""
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from time import monotonic

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import ci


CASES = json.loads((Path(__file__).parent / "fixtures/resource-size-boundaries.json").read_text())


@pytest.mark.parametrize(("group", "slug", "file", "code", "reason"), CASES,
                         ids=[row[0] for row in CASES])
def test_size_boundary_preserves_reason(group, slug, file, code, reason, tmp_path, record_property):
    problem = ci.ROOT / "problems" / slug
    source = ci.ROOT / file
    ordinary = ci.check_file(problem, source)
    assert ordinary[0] == code and reason in ordinary[1], ordinary
    data = source.read_bytes()
    assert len(data) <= ci.MAX_BYTES
    with TemporaryDirectory(dir=tmp_path) as work:
        padded = Path(work) / source.name
        padded.write_bytes(data.ljust(ci.MAX_BYTES, b" "))
        assert padded.stat().st_size == ci.MAX_BYTES
        start = monotonic()
        observed = ci.check_file(problem, padded)
        elapsed = monotonic() - start
    record_property("group", group)
    record_property("source", str(source.relative_to(ci.ROOT)))
    record_property("input_bytes", ci.MAX_BYTES)
    record_property("seconds", round(elapsed, 6))
    record_property("exit", observed[0])
    record_property("stdout", observed[1])
    record_property("stderr", observed[2])
    assert observed == ordinary
