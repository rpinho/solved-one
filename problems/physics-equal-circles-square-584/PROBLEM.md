# Equal circles · 584 in a square of side length 1

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/physics-equal-circles-square-584/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate physics-equal-circles-square-584 path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Pack 584 equal circles in a square of side length 1, with disjoint interiors. Maximize their common radius. Contact is allowed.

<!-- current:start -->
Current best: **r ≥ 0.021805311247679955** · Moki & Julio. [Certificate](best/certificate.json)
<!-- current:end -->

## Sources and credit

[Dated source pin](best/source-2026-11-28.json).

Eckard Specht's Packomania table lists radius 0.021805311248 (12 decimal places), with credit to reference [36]. The certified value below the heading is rounded down to 18 places from the coordinates. [Table](https://www.packomania.com/csq/)

Coordinates by Moki & Julio under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The certificate converts the published decimal centres to the integer grid. [Moki & Julio archive](https://github.com/Hashirama1337s/moki-julio-circle-packing/blob/64aa00c815b1dc974e6b054ae506d114b2452e78/certificates/csq_part1.zip), member `csq_584.txt`. Raw coordinate SHA-256 `966f1c7782bff5339e689e6d43623fe6d1592c4bce17e34aacc13019661ebe04`.

## Submission

Submit `centres`, a JSON array of 584 points with 2 integer coordinates each, with one unit equal to 10⁻³⁶. The origin is the centre of the container. The checker uses the squared distances between all pairs and the wall clearances to compute a certified radius rounded down to 18 decimal places. The new certified radius must be strictly larger.

<!-- left-to-solve:start -->
## Broader question on Left to Solve

This problem is one instance, bound or record of [A084617: Maximum number of circles with diameter 1 that can be packed in a square of side length n.](https://lefttosolve.com/p/oeis-a084617).
Credit to Left to Solve (lefttosolve.com, Guillaume Baud).
<!-- left-to-solve:end -->
