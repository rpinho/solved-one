# Hard 4-balls · 65 in a unit 4-ball

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/physics-hard-balls-4d-65/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate physics-hard-balls-4d-65 path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Pack 65 identical hard 4-balls in the four-dimensional ball of radius one centred at the origin. Maximize the common radius. Contact is allowed.

<!-- current:start -->
Current best: **r ≥ 0.265313011311256702855906** · Benjamin Meadows. [Certificate](best/certificate.json)
<!-- current:end -->

## Sources and credit

Eckard Specht maintains the Packomania table. The archive records an older value of 0.265294765188 and does not name its holder. Meadows found this improvement from a random start. The November 10 table snapshot prints the improved radius as 0.265313011311. [Published snapshot](https://github.com/TheBenMeadows/packing-records/blob/46ff715485e325fb92413a5eb4458fd54587a1fb/tables/packomania_hsp4_radius_2026-11-10.txt) I use Meadows's explicit coordinates. The starting bound is rounded down on the checker grid. [Coordinates](https://github.com/TheBenMeadows/packing-records/blob/46ff715485e325fb92413a5eb4458fd54587a1fb/packomania-hsp4/hsp4-65.txt) · [Dated table and search credit](https://github.com/TheBenMeadows/packing-records/blob/46ff715485e325fb92413a5eb4458fd54587a1fb/cells.csv)

## Submission

Submit a JSON object with `centres`, a list of 65 points of dimension 4. Encode coordinates as integers in units of 10^-24. The enclosing ball uses the origin as centre. The checker computes the limiting wall distance and half the minimum pair distance using exact integer arithmetic. It rounds the certified radius down to a multiple of 10^-24. The new certified radius must be strictly larger.

The coordinates are published by Meadows under [CC0 1.0](https://github.com/TheBenMeadows/packing-records/blob/46ff715485e325fb92413a5eb4458fd54587a1fb/LICENSE).

<!-- left-to-solve:start -->
## Broader question on Left to Solve

This problem is one instance, bound or record of [Densest sphere packings in dimensions other than 1, 2, 3, 8 and 24](https://lefttosolve.com/p/wp-sphere-packing).
Credit to Left to Solve (lefttosolve.com, Guillaume Baud).
<!-- left-to-solve:end -->
