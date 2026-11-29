# Tammes problem · 60 points

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/physics-tammes-60/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate physics-tammes-60 path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Place 60 distinct points on the unit sphere in three-dimensional Euclidean
space. Maximize the smallest central angle among all unordered pairs.
Since arccos decreases strictly on [−1, 1], minimizing the largest pairwise
cosine gives the same ordering of configurations.

<!-- current:start -->
Current best: **max cosine ≤ 0.889473567590** · D. A. Kottwitz. [Source](https://spherical-codes.org/code/3/60). The incumbent certificate is withheld.
<!-- current:end -->

## Sources and credit

Henry Cohn's [spherical codes table](https://spherical-codes.org/code/3/60) lists
the D = 3, N = 60 construction of D. A. Kottwitz with largest cosine
**0.889473567590** rounded upward. The [raw directions](https://spherical-codes.org/coordinates/3/60)
certify the same bound after exact radial normalization. This certifies a
minimum angle of at least `arccos(0.889473567590)`. The coordinate redistribution
licence is unconfirmed. [Kottwitz's paper](https://doi.org/10.1107/S0108767390011370) ·
[Cohn's archival data citation](https://dspace.mit.edu/entities/product/b7c8737c-e580-44b5-bde4-447af09f79c3).

## Submission

Submit a JSON object with `directions`, an array of 60 triples of integers
with absolute values at most 10^36. Each nonzero vector specifies a point by
positive radial normalization. The checker compares dot products divided by
the product of vector norms using exact signed integer comparisons. It
rounds the largest cosine upward to twelve decimal places. A submission
must give a strictly smaller certified cosine.

<!-- left-to-solve:start -->
## Broader question on Left to Solve

This problem is one instance, bound or record of [Tammes problem for numbers of nodes greater than 14 (except 24).](https://lefttosolve.com/p/wp-tammes-problem-for-numbers-of-nodes-greater-than-14-except-24).
Credit to Left to Solve (lefttosolve.com, Guillaume Baud).
<!-- left-to-solve:end -->
