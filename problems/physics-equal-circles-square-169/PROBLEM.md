# Equal circles · 169 in a square of side length 1

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/physics-equal-circles-square-169/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate physics-equal-circles-square-169 path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Pack 169 equal circles in a square of side length 1, with disjoint interiors. Maximize their common radius. Contact is allowed.

<!-- current:start -->
Current best: **r ≥ 0.039805392979000000** · David W. Cantrell. [Source](https://www.packomania.com/csq/#csq169). The incumbent certificate is withheld.
<!-- current:end -->

## Sources and credit

Packomania gives radius 0.039805392979 to 12 decimal places and credits David W. Cantrell ([24]). [Table row](https://www.packomania.com/csq/#csq169) · [Original coordinates](https://www.packomania.com/csq/txt/csq169.txt).

## Submission

Submit `centres`, a JSON array of 169 points with 2 integer coordinates each on the 10⁻³⁶ grid. The origin is the centre of the container. The checker uses integer wall and pairwise distance tests to compute a radius rounded down to 18 decimal places. An improvement must have a strictly larger certified radius.
