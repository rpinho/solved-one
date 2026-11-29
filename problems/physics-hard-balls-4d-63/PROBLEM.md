# Equal 4-balls · 63 in a four-dimensional ball of radius 1

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/physics-hard-balls-4d-63/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate physics-hard-balls-4d-63 path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Pack 63 equal 4-balls in a four-dimensional ball of radius 1, with disjoint interiors. Maximize their common radius. Contact is allowed.

<!-- current:start -->
Current best: **r ≥ 0.268114872845504496** · Moki & Julio. [Certificate](best/certificate.json)
<!-- current:end -->

## Sources and credit

[Dated source pin](best/source-2026-11-28.json).

Eckard Specht's Packomania table lists radius 0.268114872846 (12 decimal places), with credit to reference [3]. The certified value below the heading is rounded down to 18 places from the coordinates. [Table](https://www.packomania.com/hsp4/)

Coordinates by Moki & Julio under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The certificate converts the published decimal centres to the integer grid. [Moki & Julio archive](https://github.com/Hashirama1337s/moki-julio-circle-packing/blob/64aa00c815b1dc974e6b054ae506d114b2452e78/certificates/hsp4.zip), member `hsp4_63.txt`. Raw coordinate SHA-256 `46a9b47d53f6aced83209e92924c80efe102178c0848fe7b0b9b39045d710719`.

## Submission

Submit `centres`, a JSON array of 63 points with 4 integer coordinates each, with one unit equal to 10⁻³⁶. The origin is the centre of the container. The checker uses the squared distances between all pairs and the wall clearances to compute a certified radius rounded down to 18 decimal places. The new certified radius must be strictly larger.

<!-- left-to-solve:start -->
## Broader question on Left to Solve

This problem is one instance, bound or record of [Densest sphere packings in dimensions other than 1, 2, 3, 8 and 24](https://lefttosolve.com/p/wp-sphere-packing).
Credit to Left to Solve (lefttosolve.com, Guillaume Baud).
<!-- left-to-solve:end -->
