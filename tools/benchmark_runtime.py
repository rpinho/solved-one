"""Run one trusted suite operation in an offline worker."""

from contextlib import redirect_stdout
from importlib.util import module_from_spec, spec_from_file_location
import json
import os
from pathlib import Path
import runpy
from shutil import copyfileobj
import sys
from zipfile import ZipFile


def write_outputs(path, outputs, dtype_attribute):
    with ZipFile(path, "w") as archive:
        for name, output in outputs.items():
            with archive.open(name, "w") as payload:
                if type(output) is bytes:
                    payload.write(output)
                elif isinstance(output, Path):
                    with output.open("rb") as source:
                        copyfileobj(source, payload)
                else:
                    for array in output:
                        header = repr((getattr(array.dtype, dtype_attribute), array.shape))
                        payload.write(header.encode("ascii") + b"\0")
                        payload.write(array.tobytes(order="C"))


def run_sample(suite, benchmark, installed, work, seed, output_file):
    spec = spec_from_file_location("workload", benchmark)
    workload = module_from_spec(spec)
    with redirect_stdout(sys.stderr):
        spec.loader.exec_module(workload)
        call = workload.prepare(installed, work, seed)()
        del seed
        write_outputs(output_file, call(), suite.get("ARRAY_DTYPE", "descr"))


def read_seed():
    # The host times from releasing the seed. Reach this barrier before
    # loading the workload or any candidate modules.
    sys.stdout.buffer.write(b"\x01")
    sys.stdout.buffer.flush()
    seed = sys.stdin.buffer.read(16)
    if len(seed) != 16:
        raise ValueError("expected a 128-bit workload seed")
    return int.from_bytes(seed, "big")


def main():
    suite_path, mode, project, source, installed, work, compiled, *extra = sys.argv[1:]
    source, installed, work = map(Path, (source, installed, work))
    suite = runpy.run_path(suite_path)
    work.mkdir(parents=True, exist_ok=True)
    (work / "home").mkdir(exist_ok=True)
    env = suite["environment"](installed, work) | {"PYTHONHASHSEED": "0"}
    os.environ.clear()
    os.environ.update(env)
    if mode == "build":
        suite["prepare"](source, installed, work, project, env)
        return
    if mode == "compile":
        suite["compile_variant"](source, installed, work, env)
        return

    site = Path(compiled) if compiled else installed / suite.get("IMPORT_ROOT", ".")
    sys.path.insert(0, str(site))
    env["PYTHONPATH"] = os.pathsep.join((str(site), str(installed)))
    if mode == "sample":
        output_file, = extra
        run_sample(suite, source, installed, work, read_seed(), Path(output_file))
        return
    elif mode == "tests":
        result = {"tests": suite["run_tests"](installed, work, project, source.with_name("regression.py"), env)}
    else:
        raise ValueError(f"unknown benchmark operation: {mode}")
    print(json.dumps(result))


if __name__ == "__main__":
    main()
