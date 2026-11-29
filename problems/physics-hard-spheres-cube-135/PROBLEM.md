# Hard spheres · 135 in a unit cube

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/physics-hard-spheres-cube-135/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate physics-hard-spheres-cube-135 path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Pack 135 identical hard spheres in the unit cube [0,1]^3. Maximize the common radius. Contact is allowed.

<!-- current:start -->
Current best: **r ≥ 0.100073715194405154397768** · Benjamin Meadows. [Certificate](best/certificate.json)
<!-- current:end -->

## Sources and credit

Eckard Specht maintains the Packomania table. Lu Peng held the earlier table entry, about 0.100072456661. Moki & Julio certified a separate refinement near 0.100072456679187018. Benjamin Meadows supplied the newer, larger starting configuration. [Moki & Julio archive](https://github.com/Hashirama1337s/moki-julio-circle-packing/blob/64aa00c815b1dc974e6b054ae506d114b2452e78/MANIFEST.csv) I use Meadows's explicit coordinates. The starting bound is rounded down on the checker grid. [Coordinates](https://github.com/TheBenMeadows/packing-records/blob/46ff715485e325fb92413a5eb4458fd54587a1fb/packomania-scu/scu135.txt) · [Dated table and search credit](https://github.com/TheBenMeadows/packing-records/blob/46ff715485e325fb92413a5eb4458fd54587a1fb/cells.csv)

## Submission

Submit a JSON object with `centres`, a list of 135 points of dimension 3. Encode coordinates as integers in units of 10^-24. The cube uses the corner at the origin. The checker computes the limiting wall distance and half the minimum pair distance using exact integer arithmetic. It rounds the certified radius down to a multiple of 10^-24. The new certified radius must be strictly larger.

The coordinates are published by Meadows under [CC0 1.0](https://github.com/TheBenMeadows/packing-records/blob/46ff715485e325fb92413a5eb4458fd54587a1fb/LICENSE).

<!-- left-to-solve:start -->
## Broader question on Left to Solve

This problem is one instance, bound or record of [A084824: Maximum number of spheres of diameter one that can be packed in a cube of volume n (i.e., with edge length n^(1/3)).](https://lefttosolve.com/p/oeis-a084824).
Credit to Left to Solve (lefttosolve.com, Guillaume Baud).
<!-- left-to-solve:end -->
