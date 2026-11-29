# Equal spheres · 134 in a cube of side length 1

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/physics-hard-spheres-cube-134/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate physics-hard-spheres-cube-134 path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Pack 134 equal spheres in a cube of side length 1, with disjoint interiors. Maximize their common radius. Contact is allowed.

<!-- current:start -->
Current best: **r ≥ 0.100317013179241763** · Moki & Julio. [Certificate](best/certificate.json)
<!-- current:end -->

## Sources and credit

Eckard Specht's Packomania table lists radius 0.100317013179 (12 decimal places), with credit to reference [35]. The certified value below the heading is rounded down to 18 places from the coordinates. [Table](https://www.packomania.com/scu/)

Coordinates by Moki & Julio under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The certificate converts the published decimal centres to the integer grid. [Moki & Julio archive](https://github.com/Hashirama1337s/moki-julio-circle-packing/blob/64aa00c815b1dc974e6b054ae506d114b2452e78/certificates/scu_part1.zip), member `scu_134.txt`. Raw coordinate SHA-256 `c1958d619c1835fa0ba539b08c8effccc5a04d2f60ced1f34ce8dc8c9dfc6152`.

## Submission

Submit `centres`, a JSON array of 134 points with 3 integer coordinates each, with one unit equal to 10⁻³⁶. The origin is the centre of the container. The checker uses the squared distances between all pairs and the wall clearances to compute a certified radius rounded down to 18 decimal places. The new certified radius must be strictly larger.

<!-- left-to-solve:start -->
## Broader question on Left to Solve

This problem is one instance, bound or record of [A084824: Maximum number of spheres of diameter one that can be packed in a cube of volume n (i.e., with edge length n^(1/3)).](https://lefttosolve.com/p/oeis-a084824).
Credit to Left to Solve (lefttosolve.com, Guillaume Baud).
<!-- left-to-solve:end -->
