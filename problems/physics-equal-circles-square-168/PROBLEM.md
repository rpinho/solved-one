# Equal circles · 168 in a square of side length 1

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/physics-equal-circles-square-168/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate physics-equal-circles-square-168 path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Pack 168 equal circles in a square of side length 1, with disjoint interiors. Maximize their common radius. Contact is allowed.

<!-- current:start -->
Current best: **r ≥ 0.040102400733939113** · Wenqi Huang, Tao Ye / David W. Cantrell. [Certificate](best/certificate.json)
<!-- current:end -->

## Sources and credit

Packomania gives radius 0.040102400734 to 12 decimal places and credits Wenqi Huang, Tao Ye / David W. Cantrell ([25,24]). [Table row](https://www.packomania.com/csq/#csq168) · [Original coordinates](https://www.packomania.com/csq/txt/csq168.txt).

## Submission

Submit `centres`, a JSON array of 168 points with 2 integer coordinates each on the 10⁻³⁶ grid. The origin is the centre of the container. The checker uses integer wall and pairwise distance tests to compute a radius rounded down to 18 decimal places. An improvement must have a strictly larger certified radius.

<!-- left-to-solve:start -->
## Broader question on Left to Solve

This problem is one instance, bound or record of [A084617: Maximum number of circles with diameter 1 that can be packed in a square of side length n.](https://lefttosolve.com/p/oeis-a084617).
Credit to Left to Solve (lefttosolve.com, Guillaume Baud).
<!-- left-to-solve:end -->
