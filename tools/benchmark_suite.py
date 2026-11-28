"""Build a trusted pin, or run a single installed benchmark variant."""
import hashlib
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tarfile
import xml.etree.ElementTree as ET


def prepare(source, installed, work, project, env):
    if project == "deeptools-bigwig":
        # These commands use the pinned Python tree. The 4.1.0 distribution
        # installed in the environment supplies version metadata.
        shutil.copytree(source / "pydeeptools" / "deeptools", installed / "deeptools")
        return
    build = work / "build"
    shutil.copytree(source, build, ignore=shutil.ignore_patterns(".git"), symlinks=True)
    subprocess.run(
        [sys.executable, "-P", "-m", "pip", "install", "--no-deps", "--no-build-isolation",
         "--no-compile", "--target", str(installed), "."],
        cwd=build, env=env, stdout=sys.stderr, stderr=sys.stderr, check=True,
    )
    if project == "mdtraj-contacts":
        tests = installed / "mdtraj-tests"
        tests.mkdir()
        for name in ("test_contact.py", "conftest.py"):
            shutil.copyfile(source / "tests" / name, tests / name)
        with tarfile.open(source / "tests" / "data.tar.gz") as archive:
            names = ("4BFQ.pdb", "bpti.pdb", "contacts.dat", "cc_ca.dat", "cc_closest.dat",
                     "cc_closest-heavy.dat", "cc_sidechain.dat", "cc_sidechain-heavy.dat",
                     "1vii_sustiva_water.pdb", "1am7_protein.pdb")
            archive.extractall(tests, members=[archive.getmember(f"data/{name}") for name in names],
                               filter="data")


def digest(output):
    if type(output) is bytes:
        return hashlib.sha256(output).hexdigest()
    if isinstance(output, Path):
        with output.open("rb") as stream:
            return hashlib.file_digest(stream, "sha256").hexdigest()
    checksum = hashlib.sha256()
    for array in output:
        checksum.update(repr((array.dtype.str, array.shape)).encode("ascii") + b"\0")
        checksum.update(array.tobytes(order="C"))
    return checksum.hexdigest()


def run_tests(installed, work, project, regression, env):
    paths = {
        "skbio-msa": ("skbio/alignment/tests/test_tabular_msa.py",),
        "deeptools-bigwig": ("deeptools/test/test_bigwigCompare_and_multiBigwigSummary.py",
                             "deeptools/test/test_bigwigAverage.py"),
        "mdtraj-contacts": ("mdtraj-tests/test_contact.py",),
    }[project]
    passed = {}
    suites = {"upstream": [str(installed / path) for path in paths]}
    if regression.is_file():
        suites["regression"] = [str(regression)]
    for label, tests in suites.items():
        xml = work / f"{label}.xml"
        command = [sys.executable, "-P", "-B", "-m", "pytest", "-q", "-p", "no:cacheprovider",
                   "--import-mode=importlib", f"--junitxml={xml}"]
        status = subprocess.run(command + tests, cwd=work, env=env,
                                stdout=sys.stderr, stderr=sys.stderr).returncode
        passed[label] = {
            "exit": status,
            "count": len(ET.parse(xml).findall(".//testcase")) if xml.exists() else 0,
            "skipped": len(ET.parse(xml).findall(".//skipped")) if xml.exists() else 0,
        }
    return passed


def environment(installed, work):
    return {
        "PATH": os.environ["PATH"], "HOME": str(work / "home"), "TMPDIR": str(work),
        "XDG_CACHE_HOME": str(work / "home"), "MPLCONFIGDIR": str(work / "mpl"),
        "PYTHONPATH": str(installed), "PYTHONDONTWRITEBYTECODE": "1",
        "PIP_NO_INDEX": "1", "PIP_NO_CACHE_DIR": "1", "PYTEST_DISABLE_PLUGIN_AUTOLOAD": "1",
        "OPENBLAS_NUM_THREADS": "1", "OMP_NUM_THREADS": "1", "MKL_NUM_THREADS": "1",
        "VECLIB_MAXIMUM_THREADS": "1", "MAKEFLAGS": "-j2", "MPLBACKEND": "Agg",
    }
