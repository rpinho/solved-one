import json
from pathlib import Path
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from implementation_identity import same_implementation
import patch_check


BASE = b"""import json
import pathlib

def size(records):
    count = records.count()
    return count
"""

COSMETICS = [
    pytest.param(lambda source: b"# A comment\n" + source, id="comment"),
    pytest.param(lambda source: source.replace(b"count = ", b"count   =   "), id="whitespace"),
    pytest.param(lambda source: source.replace(b"count =", b"total =").replace(b"return count", b"return total"),
                 id="local-name"),
    pytest.param(lambda source: source.replace(b"import json\nimport pathlib", b"import pathlib\nimport json"),
                 id="reordered-imports"),
    pytest.param(lambda source: source.replace(b"    return", b"    if False:\n        print('unused')\n    return"),
                 id="dead-code"),
    pytest.param(lambda source: b'"""New module docs."""\n' + source.replace(
        b"    count =", b'    """New function docs."""\n    count =',
    ), id="docstrings"),
    pytest.param(lambda source: source + b"    print('after return')\n", id="after-return"),
]


@pytest.mark.parametrize("change", COSMETICS)
def test_software_refuses_cosmetic_variants_before_any_timing(change, tmp_path, monkeypatch, capsys):
    problem = patch_check.ROOT / "problems" / "pybedtools-bam-count"
    spec = json.loads((problem / "source.json").read_text())
    record = json.loads((problem / "best/record.json").read_text())
    best = problem / "best" / record["active"]
    patch = tmp_path / "candidate.patch"
    patch.write_text("candidate")
    monkeypatch.setattr(patch_check, "WORK", tmp_path)
    monkeypatch.setattr(patch_check, "upstream", lambda *_: tmp_path)
    monkeypatch.setattr(patch_check, "patched_files", lambda _, file, *args: {
        spec["paths"][0]: BASE if file == best else change(BASE),
    })
    monkeypatch.setattr(patch_check, "ensure_image", lambda *_: pytest.fail("duplicate reached image startup"))
    assert patch_check.verify(problem, patch, old_best=False, native=False) == 1
    assert capsys.readouterr().out.strip() == "No improvement: same implementation as the current best"


@pytest.mark.parametrize(("before", "after"), [
    (BASE, BASE.replace(b"records.count()", b"len(records)")),
    (BASE, BASE.replace(b"size(records)", b"size(entries)").replace(b"records.count()", b"entries.count()")),
    (BASE, BASE.replace(b"import json", b"import math")),
    (b"from pkg import x\nfrom other import x\n", b"from other import x\nfrom pkg import x\n"),
    (b"def f():\n    return x\n", b"def f():\n    return x\n    x = 1\n"),
    (b"def f():\n    return x\n", b"def f():\n    if False:\n        x = 1\n    return x\n"),
    (b"def f():\n    return 1\n", b"def f():\n    if False:\n        yield 0\n    return 1\n"),
    (b"def f():\n    x = 1\n    return locals()\n", b"def f():\n    y = 1\n    return locals()\n"),
    (b"def f():\n    x = 1\n    return lambda: x\n", b"def f():\n    y = 1\n    return lambda: y\n"),
])
def test_preserves_potentially_observable_changes(before, after):
    assert not same_implementation({"code.py": before}, {"code.py": after})


@pytest.mark.parametrize(("path", "before", "after", "same"), [
    ("code.c", b'int f(void){return 1;}', b'int f(void) { /*inert*/ return 1; } // hi', True),
    ("code.c", b'int/**/f(void){}', b'int f(void) {}', True),
    ("code.c", b'int/**/f(void){}', b'intf(void) {}', False),
    ("code.c", b'#define F(x) x\n', b'#define F (x) x\n', False),
    ("code.cc", b'v = a+ +b;', b'v = a++b;', False),
    ("code.cpp", b's = "a // b";', b's = "a //  b";', False),
    ("code.cpp", b's = R"delim(a /* b)delim";', b's = R"delim(a /*  b)delim";', False),
    ("code.pyx", b'cdef int f(int x):\n return x+1\n', b'cdef int f(int x):\n    return x + 1 # comment\n', True),
    ("code.pyx", b'cdef int f(int x):\n if x:\n  return 1\n return 2\n',
     b'cdef int f(int x):\n if x:\n  return 1\n  return 2\n', False),
])
def test_native_trivia(path, before, after, same):
    assert same_implementation({path: before}, {path: after}) is same
