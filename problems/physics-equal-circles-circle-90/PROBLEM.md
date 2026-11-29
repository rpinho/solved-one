# Equal circles · 90 in a disk of radius 1

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/physics-equal-circles-circle-90/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate physics-equal-circles-circle-90 path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Pack 90 equal circles in a disk of radius 1, with disjoint interiors. Maximize their common radius. Contact is allowed.

<!-- current:start -->
Current best: **r ≥ 0.094822059586500999** · B.D. Lubachevsky, R.L. Graham. [Source](https://www.packomania.com/cci/#cci90). The incumbent certificate is withheld.
<!-- current:end -->

## Sources and credit

Packomania gives radius 0.094822059587 to 12 decimal places and credits B.D. Lubachevsky, R.L. Graham ([7]). [Table row](https://www.packomania.com/cci/#cci90) · [Original coordinates](https://www.packomania.com/cci/txt/cci90.txt).

The ASCII coordinates are rounded. This certificate repairs the rounding by at most 0.000000000000317181122773 in any coordinate. Its exact radius is in the published rounding interval.

## Submission

Submit `centres`, a JSON array of 90 points with 2 integer coordinates each on the 10⁻³⁶ grid. The origin is the centre of the container. The checker uses integer wall and pairwise distance tests to compute a radius rounded down to 18 decimal places. An improvement must have a strictly larger certified radius.

<!-- left-to-solve:start -->
## Broader question on Left to Solve

This problem is one instance, bound or record of [A023393: Maximal number of circles of radius 1 that can be packed in a circle of radius n.](https://lefttosolve.com/p/oeis-a023393).
Credit to Left to Solve (lefttosolve.com, Guillaume Baud).
<!-- left-to-solve:end -->
