"""Verify a patch against the pinned upstream package and regression."""
from pathlib import Path
import sys

PROBLEM = Path(__file__).resolve().parent
sys.path.insert(0, str(PROBLEM.parents[1] / "tools"))
from patch_check import main

if __name__ == "__main__":
    raise SystemExit(main(PROBLEM))
