"""Check a candidate constant-GC DNA code for this published table row."""

from pathlib import Path
import sys

PROBLEM = Path(__file__).resolve().parent
sys.path.insert(0, str(PROBLEM.parents[1] / "tools"))
from dna_code import main

if __name__ == "__main__":
    raise SystemExit(main(PROBLEM))
