"""Judge one benchmark patch with the repository's shared speed verifier."""
import hashlib
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

PROBLEM = Path(__file__).resolve().parent
sys.path.insert(0, str(PROBLEM.parents[1] / "tools"))

import patch_check

patch_check.RUNNER = PROBLEM / "suite.py"


def prepare_dependencies(timeout):
    # Keep the judge image contract and install problem dependencies only
    # while building the image. Build and measurement containers stay offline.
    tools = PROBLEM.parents[1] / "tools"
    package_file = PROBLEM / "requirements.txt"
    with tempfile.TemporaryDirectory(prefix="checker-image-", dir=patch_check.WORK) as temp:
        context = Path(temp)
        shutil.copyfile(tools / "Dockerfile", context / "Dockerfile")
        requirements = {}
        for config in (tools / "software-requirements.txt", package_file):
            for line in config.read_text().splitlines():
                if line.strip() and not line.startswith("#"):
                    name = re.sub(r"[-_.]+", "-", line.partition("==")[0].lower())
                    requirements[name] = line
        combined = "\n".join(requirements.values()) + "\n"
        (context / "software-requirements.txt").write_text(combined)
        data = (context / "Dockerfile").read_bytes() + combined.encode()
        image = "solved-one-checker:" + hashlib.sha256(data).hexdigest()[:16]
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
