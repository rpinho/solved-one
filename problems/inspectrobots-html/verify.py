"""Judge one benchmark patch with the repository's shared speed verifier."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

PROBLEM = Path(__file__).resolve().parent
sys.path.insert(0, str(PROBLEM.parents[1] / "tools"))

import patch_check

CONFIG = json.loads((PROBLEM / "source.json").read_text())
patch_check.RUNNER = PROBLEM / "suite.py"


def prepare_dependencies(timeout):
    # Keep the judge image contract and install problem dependencies only
    # while building the image. Build and measurement containers stay offline.
    tools = PROBLEM.parents[1] / "tools"
    package_file = PROBLEM / "requirements.txt"
    with tempfile.TemporaryDirectory(prefix="checker-image-", dir=patch_check.WORK) as temp:
        context = Path(temp)
        for name in ("Dockerfile", "software-requirements.txt"):
            shutil.copyfile(tools / name, context / name)
        shutil.copyfile(package_file, context / "problem-requirements.txt")
        dockerfile = context / "Dockerfile"
        with dockerfile.open("a") as stream:
            stream.write(
                "\nCOPY problem-requirements.txt /tmp/problem-requirements.txt\n"
                "RUN python -m pip install --no-cache-dir -r /tmp/problem-requirements.txt\n"
            )
        data = b"\0".join(
            (context / name).read_bytes() for name in
            ("Dockerfile", "software-requirements.txt", "problem-requirements.txt")
        )
        image = "solved-one-checker:" + patch_check.hashlib.sha256(data).hexdigest()[:16]
        inspect = subprocess.run(["docker", "image", "inspect", image],
                                 capture_output=True, timeout=min(10, timeout))
        if inspect.returncode:
            build = subprocess.run(["docker", "build", "-t", image, str(context)],
                                   capture_output=True, timeout=min(240, timeout))
            if build.returncode:
                detail = build.stderr.decode(errors="replace")[-3000:]
                raise patch_check.CheckError(f"could not build the test image: {detail}")
        return image


if (PROBLEM / "requirements.txt").is_file():
    patch_check.ensure_image = prepare_dependencies

if __name__ == "__main__":
    raise SystemExit(patch_check.main(PROBLEM))
