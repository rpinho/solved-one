# Equal spheres · 85 in a cube of side length 1

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/physics-hard-spheres-cube-85/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate physics-hard-spheres-cube-85 path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Pack 85 equal spheres in a cube of side length 1, with disjoint interiors. Maximize their common radius. Contact is allowed.

<!-- current:start -->
Current best: **r ≥ 0.116283622527000000** · WenQi Huang, Liang Yu. [Certificate](best/certificate.json)
<!-- current:end -->

## Sources and credit

Packomania gives radius 0.116283622527 to 12 decimal places and credits WenQi Huang, Liang Yu ([27]). [Table row](https://www.packomania.com/scu/#scu85) · [Original coordinates](https://www.packomania.com/scu/txt/scu85.txt).

## Submission

Submit `centres`, a JSON array of 85 points with 3 integer coordinates each on the 10⁻³⁶ grid. The origin is the centre of the container. The checker uses integer wall and pairwise distance tests to compute a radius rounded down to 18 decimal places. An improvement must have a strictly larger certified radius.

<!-- left-to-solve:start -->
## Broader question on Left to Solve

This problem is one instance, bound or record of [A084824: Maximum number of spheres of diameter one that can be packed in a cube of volume n (i.e., with edge length n^(1/3)).](https://lefttosolve.com/p/oeis-a084824).
Credit to Left to Solve (lefttosolve.com, Guillaume Baud).
<!-- left-to-solve:end -->
