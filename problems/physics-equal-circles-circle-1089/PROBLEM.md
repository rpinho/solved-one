# Equal circles · 1089 in a circular disk of radius 1

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/physics-equal-circles-circle-1089/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate physics-equal-circles-circle-1089 path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Pack 1089 equal circles in a circular disk of radius 1, with disjoint interiors. Maximize their common radius. Contact is allowed.

<!-- current:start -->
Current best: **r ≥ 0.028276592046964216** · Vidit Patankar. [Certificate](best/certificate.json)
<!-- current:end -->

## Sources and credit

[Dated source pin](best/source-2026-11-28.json).

Eckard Specht's Packomania table lists radius 0.028276592047 (12 decimal places), with credit to reference [26]. The certified value below the heading is rounded down to 18 places from the coordinates. [Table](https://www.packomania.com/cci/)

Coordinates by Vidit Patankar under the [MIT License](best/UPSTREAM-LICENSE.txt). The certificate converts the published decimal centres to the integer grid. [Patankar v1.0 archive](https://github.com/vidigoat/optimization-records/releases/download/v1.0/packings.zip), member `cci1089.pck`, [release source](https://github.com/vidigoat/optimization-records/tree/5762de06737c1d01aadf7f679ad7e6335d5981a8). Raw coordinate SHA-256 `eadd0456d15bbeb5702a38504a98d681025f8cf2cb86c28fae0a148ed5abc187`. Archive SHA-256 `ddfadbfe3353b70ce26e3f983d10a1550b15b583a4a47a45db3fcd03c15fbdfd`.

## Submission

Submit `centres`, a JSON array of 1089 points with 2 integer coordinates each, with one unit equal to 10⁻³⁶. The origin is the centre of the container. The checker uses the squared distances between all pairs and the wall clearances to compute a certified radius rounded down to 18 decimal places. The new certified radius must be strictly larger.

<!-- left-to-solve:start -->
## Broader question on Left to Solve

This problem is one instance, bound or record of [A023393: Maximal number of circles of radius 1 that can be packed in a circle of radius n.](https://lefttosolve.com/p/oeis-a023393).
Credit to Left to Solve (lefttosolve.com, Guillaume Baud).
<!-- left-to-solve:end -->
