"""Run this problem's trusted fixture and pinned upstream tests offline.

The timing and process layout follow the Solved One software seeds.
"""
import hashlib
import os
from pathlib import Path
import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET


BUILD = 'extensions'
IMPORT_ROOT = '.'
TESTS = ('pybedtools/test/test_1.py::test_count_bed', 'pybedtools/test/test_1.py::test_bam_bedtool_creation', 'pybedtools/test/test_1.py::test_bam_iter')
TEST_OPTIONS = ()
TEST_DATA = ''


def install(source, destination, env):
    if BUILD == "pysam-extensions":
        import pysam

        libraries = Path(pysam.__file__).resolve().parent
        env = env | {"LDFLAGS": f"-Wl,-rpath,{libraries}"}
    subprocess.run(
        [sys.executable, "-P", "-m", "pip", "install", "--no-deps",
         "--no-build-isolation", "--no-compile", "--target", str(destination), "."],
        cwd=source, env=env, stdout=sys.stderr, stderr=sys.stderr, check=True,
    )


def prepare(source, installed, work, project, env):
    shutil.copytree(source, installed, dirs_exist_ok=True, symlinks=True,
                    ignore=shutil.ignore_patterns(".git"))
    if BUILD in ("extensions", "generated", "pysam-extensions"):
        build = work / "build"
        shutil.copytree(installed, build, symlinks=True)
        install(build, work / "wheel", env)
        wheel = work / "wheel"
        if BUILD == "generated":
            shutil.copy2(wheel / "paperqa" / "version.py", installed / "src" / "paperqa" / "version.py")
        else:
            for extension in wheel.rglob("*.so"):
                destination = installed / extension.relative_to(wheel)
                destination.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(extension, destination)


def digest(output):
    checksum = hashlib.sha256()
    if type(output) is bytes:
        checksum.update(output)
    elif isinstance(output, Path):
        with output.open("rb") as stream:
            return hashlib.file_digest(stream, "sha256").hexdigest()
    else:
        for array in output:
            header = repr((array.dtype.descr, array.shape))
            checksum.update(header.encode("ascii") + b"\0")
            checksum.update(array.tobytes(order="C"))
    return checksum.hexdigest()


def run_tests(installed, work, project, regression, env):
    suites = {"upstream": [str(installed / path) for path in TESTS]}
    if regression.is_file():
        suites["regression"] = [str(regression)]
    counts = {}
    for label, tests in suites.items():
        cwd = work
        if label == "upstream" and TEST_DATA:
            cwd = work / "test-data"
            shutil.copytree(installed / TEST_DATA, cwd)
        xml = work / f"{label}.xml"
        command = [sys.executable, "-P", "-B", "-m", "pytest", "-q", "-p", "no:cacheprovider",
                   "--import-mode=importlib", f"--junitxml={xml}"]
        if label == "upstream":
            command += TEST_OPTIONS
        status = subprocess.run(command + tests, cwd=cwd, env=env,
                                stdout=sys.stderr, stderr=sys.stderr).returncode
        entries = ET.parse(xml).findall(".//testcase") if xml.exists() else []
        counts[label] = {
            "exit": status, "count": len(entries),
            "skipped": sum(entry.find("skipped") is not None for entry in entries),
        }
    return counts


def environment(installed, work):
    return {
        "PATH": os.environ["PATH"], "HOME": str(work / "home"), "TMPDIR": str(work),
        "XDG_CACHE_HOME": str(work / "home"), "MPLCONFIGDIR": str(work / "mpl"),
        "PYTHONDONTWRITEBYTECODE": "1", "PIP_NO_INDEX": "1", "PIP_NO_CACHE_DIR": "1",
        "PYTEST_DISABLE_PLUGIN_AUTOLOAD": "1", "PYTHONHASHSEED": "0",
        "PQA_OFFLINE_TESTS": "true", "LITELLM_LOCAL_MODEL_COST_MAP": "true",
        "LITELLM_TELEMETRY": "false", "HF_HUB_OFFLINE": "1",
        "SETUPTOOLS_SCM_PRETEND_VERSION_FOR_SPGLIB": "2.7.0",
        "SETUPTOOLS_SCM_PRETEND_VERSION_FOR_PAPER_QA": "2026.8.12",
        "OPENBLAS_NUM_THREADS": "1", "OMP_NUM_THREADS": "1", "MKL_NUM_THREADS": "1",
        "VECLIB_MAXIMUM_THREADS": "1", "POLARS_MAX_THREADS": "1", "NUMBA_NUM_THREADS": "1", "DASK_NUM_WORKERS": "1",
        "CMAKE_BUILD_PARALLEL_LEVEL": "2", "MAKEFLAGS": "-j2", "MPLBACKEND": "Agg",
    }
