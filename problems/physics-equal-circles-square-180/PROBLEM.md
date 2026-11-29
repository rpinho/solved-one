# Equal circles · 180 in a square of side length 1

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/physics-equal-circles-square-180/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate physics-equal-circles-square-180 path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Pack 180 equal circles in a square of side length 1, with disjoint interiors. Maximize their common radius. Contact is allowed.

<!-- current:start -->
Current best: **r ≥ 0.038620111852500999** · P.G. Szabó, E. Specht. [Source](https://www.packomania.com/csq/#csq180). The incumbent certificate is withheld.
<!-- current:end -->

## Sources and credit

Packomania gives radius 0.038620111853 to 12 decimal places and credits P.G. Szabó, E. Specht ([22]). [Table row](https://www.packomania.com/csq/#csq180) · [Original coordinates](https://www.packomania.com/csq/txt/csq180.txt).

The ASCII coordinates are rounded. This certificate repairs the rounding by at most 0.000000000000263383551403 in any coordinate. Its exact radius is in the published rounding interval.

## Submission

Submit `centres`, a JSON array of 180 points with 2 integer coordinates each on the 10⁻³⁶ grid. The origin is the centre of the container. The checker uses integer wall and pairwise distance tests to compute a radius rounded down to 18 decimal places. An improvement must have a strictly larger certified radius.

<!-- left-to-solve:start -->
## Broader question on Left to Solve

This problem is one instance, bound or record of [A084617: Maximum number of circles with diameter 1 that can be packed in a square of side length n.](https://lefttosolve.com/p/oeis-a084617).
Credit to Left to Solve (lefttosolve.com, Guillaume Baud).
<!-- left-to-solve:end -->
