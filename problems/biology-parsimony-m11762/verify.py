"""Check a candidate tree for this TreeBASE benchmark."""

from pathlib import Path
import sys

PROBLEM = Path(__file__).resolve().parent
sys.path.insert(0, str(PROBLEM.parents[1] / "tools"))
from tree_parsimony import main

if __name__ == "__main__":
    raise SystemExit(main(PROBLEM))
