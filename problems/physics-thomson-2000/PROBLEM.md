# Electrostatics · Thomson problem with 2000 charges

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/physics-thomson-2000/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate physics-thomson-2000 path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Place 2,000 unit point charges on the unit sphere in three-dimensional
Euclidean space. Minimize the total Coulomb energy `E = Σᵢ<ⱼ 1 / ‖uᵢ − uⱼ‖`,
where `uᵢ` and `uⱼ` are unit vectors and the distance is the straight-line
chord. Count every unordered pair once. The sphere radius and the Coulomb
energy prefactor are both 1.

<!-- current:start -->
Current best: **E ≤ 1950575.5888846** · Paolo Amore and David J. Wales (Cambridge Cluster Database). [Source](https://www-wales.ch.cam.ac.uk/~wales/CCD/Thomson/site/s_1/). The incumbent certificate is withheld.
<!-- current:end -->

## Sources and credit

Paolo Amore and David J. Wales developed the search method and maintain
the [Cambridge Cluster Database Riesz s = 1 table](https://www-wales.ch.cam.ac.uk/~wales/CCD/Thomson/site/s_1/). Its N = 2000 row
lists **1950575.5888846**. The
[raw directions](https://www-wales.ch.cam.ac.uk/~wales/CCD/Thomson/site/s_1/dat/points_2000_1.dat) reproduce that value to nearest
rounding. Rounding the certified upper energy bound upward gives **1950575.5888846**.
The coordinate redistribution licence is unconfirmed.
[Amore and Wales (2026)](https://doi.org/10.1063/5.0355867) ·
[Shao et al., Eq. (1)](https://arxiv.org/html/2611.17776v1#S3.E1).

## Submission

Submit a JSON object with `directions`, an array of 2,000 triples of integers
with absolute values below 10^50. Each nonzero vector specifies a point by
positive radial normalization. The checker encloses the total Coulomb energy
with integer arithmetic and rounds the upper bound upward to seven decimal
places. A submission must give a strictly smaller certified value.

<!-- left-to-solve:start -->
## Broader question on Left to Solve

This problem is one instance, bound or record of [Thomson problem](https://lefttosolve.com/p/wp-thomson-problem).
Credit to Left to Solve (lefttosolve.com, Guillaume Baud).
<!-- left-to-solve:end -->
