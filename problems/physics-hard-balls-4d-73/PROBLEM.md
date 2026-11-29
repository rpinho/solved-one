# Equal 4-balls · 73 in a four-dimensional ball of radius 1

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/physics-hard-balls-4d-73/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate physics-hard-balls-4d-73 path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Pack 73 equal 4-balls in a four-dimensional ball of radius 1, with disjoint interiors. Maximize their common radius. Contact is allowed.

<!-- current:start -->
Current best: **r ≥ 0.259382997415114656** · Benjamin Meadows. [Certificate](best/certificate.json)
<!-- current:end -->

## Sources and credit

Eckard Specht's Packomania table lists radius 0.259382997415 (12 decimal places), with credit to reference [4]. The certified value below the heading is rounded down to 18 places from the coordinates. [Table](https://www.packomania.com/hsp4/)

Coordinates by Benjamin Meadows under [CC0 1.0](https://github.com/TheBenMeadows/packing-records/blob/46ff715485e325fb92413a5eb4458fd54587a1fb/LICENSE). The certificate converts the published decimals to integer coordinates. [Meadows coordinate file](https://github.com/TheBenMeadows/packing-records/blob/46ff715485e325fb92413a5eb4458fd54587a1fb/packomania-hsp4/hsp4-73.txt). Raw coordinate SHA-256 `0cdaff826cb594717ea131e187753132da1f3f9dc5e9dc703a341499c93b8c26`.

## Submission

Submit `centres`, a JSON array of 73 points with 4 integer coordinates each, with one unit equal to 10⁻³⁶. The origin is the centre of the container. The checker uses the squared distances between all pairs and the wall clearances to compute a certified radius rounded down to 18 decimal places. The new certified radius must be strictly larger.

<!-- left-to-solve:start -->
## Broader question on Left to Solve

This problem is one instance, bound or record of [Densest sphere packings in dimensions other than 1, 2, 3, 8 and 24](https://lefttosolve.com/p/wp-sphere-packing).
Credit to Left to Solve (lefttosolve.com, Guillaume Baud).
<!-- left-to-solve:end -->
