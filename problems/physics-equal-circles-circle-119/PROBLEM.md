# Equal circles · 119 in a disk of radius 1

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/physics-equal-circles-circle-119/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate physics-equal-circles-circle-119 path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Pack 119 equal circles in a disk of radius 1, with disjoint interiors. Maximize their common radius. Contact is allowed.

<!-- current:start -->
Current best: **r ≥ 0.083040377648613926** · Wenqi Huang, Tao Ye. [Source](https://www.packomania.com/cci/#cci119). The incumbent certificate is withheld.
<!-- current:end -->

## Sources and credit

Packomania gives radius 0.083040377649 to 12 decimal places and credits Wenqi Huang, Tao Ye ([14]). [Table row](https://www.packomania.com/cci/#cci119) · [Original coordinates](https://www.packomania.com/cci/txt/cci119.txt).

## Submission

Submit `centres`, a JSON array of 119 points with 2 integer coordinates each on the 10⁻³⁶ grid. The origin is the centre of the container. The checker uses integer wall and pairwise distance tests to compute a radius rounded down to 18 decimal places. An improvement must have a strictly larger certified radius.
