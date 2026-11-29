# Matchstick squares · N = 56

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/oeis-a294249-n56/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate oeis-a294249-n56 path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Minimize the number of unit matchsticks used by the union of the perimeters of one lattice square of each side length 1 through N. The edges are axis-parallel and coincident unit edges share a matchstick. Here N = 56.

<!-- current:start -->
Current best: **1217** · Benjamin Chaffin. [Certificate](best/certificate.json)
<!-- current:end -->

The seed is 1217, a published upper bound credited to Benjamin Chaffin. The [dated source archive](best/source.txt) pins [A294249 #37 Apr 11 2026 17:14:54](https://oeis.org/A294249/internal). [Witness or bound table](https://oeis.org/A294249/a294249.txt).

Data from The On-Line Encyclopedia of Integer Sequences and adapted witness data are licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

## Certificate format

Use {"origins":[[x1,y1],[x2,y2],...]} to give the integer lower left corner of each square in increasing order of side length.
A submission must strictly improve the current best score.
