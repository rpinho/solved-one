# Equal circles · 516 in a square of side length 1

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/physics-equal-circles-square-516/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate physics-equal-circles-square-516 path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Pack 516 equal circles in a square of side length 1, with disjoint interiors. Maximize their common radius. Contact is allowed.

<!-- current:start -->
Current best: **r ≥ 0.023112888394749787** · Vidit Patankar. [Certificate](best/certificate.json)
<!-- current:end -->

## Sources and credit

Eckard Specht's Packomania table lists radius 0.023112888395 (12 decimal places), with credit to reference [38]. The certified value below the heading is rounded down to 18 places from the coordinates. [Table](https://www.packomania.com/csq/)

Coordinates by Vidit Patankar under the [MIT License](best/UPSTREAM-LICENSE.txt). The certificate converts the published decimal centres to the integer grid. [Patankar v1.0 archive](https://github.com/vidigoat/optimization-records/releases/download/v1.0/packings.zip), member `csq516.pck`, [release source](https://github.com/vidigoat/optimization-records/tree/5762de06737c1d01aadf7f679ad7e6335d5981a8). Raw coordinate SHA-256 `c25809b1a151fa6e7d2001a8601d735f7c4b862e53bc628c6970c063c216decf`. Archive SHA-256 `ddfadbfe3353b70ce26e3f983d10a1550b15b583a4a47a45db3fcd03c15fbdfd`.

## Submission

Submit `centres`, a JSON array of 516 points with 2 integer coordinates each, with one unit equal to 10⁻³⁶. The origin is the centre of the container. The checker uses the squared distances between all pairs and the wall clearances to compute a certified radius rounded down to 18 decimal places. The new certified radius must be strictly larger.

<!-- left-to-solve:start -->
## Broader question on Left to Solve

This problem is one instance, bound or record of [A084617: Maximum number of circles with diameter 1 that can be packed in a square of side length n.](https://lefttosolve.com/p/oeis-a084617).
Credit to Left to Solve (lefttosolve.com, Guillaume Baud).
<!-- left-to-solve:end -->
