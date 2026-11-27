"""Build a source tree offline, then run the trusted regression and upstream suite."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET


def run(command, cwd, env, log):
    with log.open("wb") as stream:
        return subprocess.run(command, cwd=cwd, env=env, stdout=stream, stderr=subprocess.STDOUT).returncode


def totals(path):
    tests = ET.parse(path).findall(".//testcase")
    return {
        "passed": sum(not any(t.find(tag) is not None for tag in ("error", "failure", "skipped")) for t in tests),
        "failed": sum(t.find("error") is not None or t.find("failure") is not None for t in tests),
        "skipped": sum(t.find("skipped") is not None for t in tests),
    }


def pytest_child():
    import pytest

    _, _, project, xml, *tests = sys.argv
    if project == "pybigwig":
        import pyBigWig

        original = pyBigWig.open
        fixture = str(Path.cwd() / "pyBigWigTest" / "test.bw")

        def open_local(name, *args, **kwargs):
            if name == "http://raw.githubusercontent.com/dpryan79/pyBigWig/master/pyBigWigTest/test.bw":
                name = fixture
            return original(name, *args, **kwargs)

        pyBigWig.open = open_local

    if project == "healpy":
        from astropy.utils import data
        data.conf.allow_internet = False
        fixtures = Path(os.environ["OPEN_PROBLEMS_HEALPY_DATA"])
        for local in fixtures.rglob("*.fits"):
            data.import_file_to_cache(
                "https://healpy.github.io/healpy-data/" + local.relative_to(fixtures).as_posix(), str(local)
            )

    return pytest.main(["-q", "-p", "no:cacheprovider", f"--junitxml={xml}", *tests])


def main():
    src, problem, scratch = (Path(arg) for arg in sys.argv[1:4])
    project = sys.argv[4]
    if src.is_relative_to("/input"):
        sandbox_src = scratch / "project"
        shutil.copytree(src, sandbox_src, symlinks=True)
        src = sandbox_src
    build, home = scratch / "installed", scratch / "home"
    home.mkdir(exist_ok=True)
    env = os.environ.copy()
    env.update(
        HOME=str(home), XDG_CACHE_HOME=str(home), MPLCONFIGDIR=str(home / "matplotlib"),
        PIP_NO_INDEX="1", PIP_NO_CACHE_DIR="1", PYTHONDONTWRITEBYTECODE="1",
        PYTHONPATH=str(build), PYTEST_ADDOPTS="", MAKEFLAGS="-j2",
        CMAKE_BUILD_PARALLEL_LEVEL="2", OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1",
        MKL_NUM_THREADS="1", MPLBACKEND="Agg", SETUPTOOLS_SCM_PRETEND_VERSION="1.0.0",
        CYVCF2_CYTHONIZE="ON",
        CYVCF2_HTSLIB_CONFIGURE_OPTIONS="--disable-libcurl --without-libdeflate",
        TMPDIR=str(scratch),
        OPEN_PROBLEMS_HEALPY_DATA=str(
            Path("/input/fixtures") if problem.is_relative_to("/input") else scratch / "fixtures"
        ),
    )
    python = sys.executable
    command = [python, "-P", "-m", "pip", "install", "--no-deps", "--no-build-isolation",
               "--target", str(build), "."]
    log = scratch / "build.log"
    if run(command, src, env, log):
        print(log.read_text(errors="replace")[-3000:], file=sys.stderr)
        return 2

    if project == "cyvcf2":
        # Upstream tests use package-relative imports and keep data next to
        # the tests. Place them beside the wheel's compiled extension.
        shutil.copytree(src / "cyvcf2" / "tests", build / "cyvcf2" / "tests")

    suite = {
        "dnaio": ["tests"],
        "pybigwig": ["pyBigWigTest/test.py"],
        "cyvcf2": ["--import-mode=importlib", str(build / "cyvcf2" / "tests")],
        "healpy": ["test/"],
    }[project]
    outcomes = {}
    runs = [("suite", suite), ("regression", [str(problem / "regression.py")])]
    if project == "healpy":
        runs.append(("doctests", ["--doctest-plus", "--doctest-cython", "--pyargs", "healpy"]))
    for label, tests in runs:
        xml = scratch / f"{label}.xml"
        log = scratch / f"{label}.log"
        status = run([python, "-P", str(Path(__file__).resolve()), "pytest", project, str(xml), *tests], src, env, log)
        if status not in (0, 1) or not xml.is_file():
            print(log.read_text(errors="replace")[-3000:], file=sys.stderr)
            return 2
        outcomes[label] = totals(xml)
        if os.environ.get("OPEN_PROBLEMS_NATIVE") == "1" and status == 1 and label != "regression":
            print(log.read_text(errors="replace")[-3000:], file=sys.stderr)
    if "doctests" in outcomes:
        for key, value in outcomes.pop("doctests").items():
            outcomes["suite"][key] += value
    print(json.dumps(outcomes))
    return 0


if __name__ == "__main__":
    raise SystemExit(pytest_child() if sys.argv[1] == "pytest" else main())
