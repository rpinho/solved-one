#!/usr/bin/env bash
# While submissions are paused, replay the incumbent that controls would skip.
set -euo pipefail
cd "$(dirname "$0")/.."
status=0
python3 -B - <<'PY' || status=1
import json
import sys

sys.path.insert(0, "tools")
from ci import PAUSED, ROOT, WORK, accepted, check_file

problem = ROOT / "problems/perceval-probabilities"
if problem.name in PAUSED:
    WORK.mkdir(exist_ok=True)
    record = json.loads((problem / "best/record.json").read_text())
    patch = problem / "best" / record["active"]
    result = check_file(problem, patch, baseline=True, trusted_control=True)
    print("Paused incumbent replay ·", result[1], flush=True)
    accepted(result)
PY
python3 -B tools/ci.py controls --problem perceval-probabilities || status=1
exit "$status"
