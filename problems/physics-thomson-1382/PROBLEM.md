# Electrostatics · Thomson problem with 1382 charges

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/physics-thomson-1382/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate physics-thomson-1382 path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Place 1382 unit charges on the unit sphere in three-dimensional Euclidean space. Minimize the sum of 1/d over unordered pairs, where d is straight-line distance through space. Use unit Coulomb prefactor and no self-interaction.

<!-- current:start -->
Current best: **E ≤ 926576.0908469** · Cambridge Cluster Database. [Source](https://www-wales.ch.cam.ac.uk/~wales/CCD/Thomson/site/s_1/). The incumbent certificate is withheld.
<!-- current:end -->

## Sources and credit

The [Cambridge Cluster Database, Riesz s = 1](https://www-wales.ch.cam.ac.uk/~wales/CCD/Thomson/site/s_1/) reports 926576.0908469 as of 22 November 2026. The table references [Paolo Amore and David J. Wales](https://doi.org/10.1063/5.0355867) and gives [the coordinates](https://www-wales.ch.cam.ac.uk/~wales/CCD/Thomson/site/s_1/dat/points_1382_1.dat). It gives no separate finder credit for this row. The earlier published configuration by Tao Wang scores 926576.0920600. [Earlier paper, equations (1)–(2) and Table 2](https://arxiv.org/html/2611.17776v1#S5.T2) · [Earlier coordinates](https://doi.org/10.5281/zenodo.24028585). The CCD coordinate file has no confirmed redistribution licence.

## Submission

Submit a JSON object with `directions` containing 1382 vectors of three integers each. Each vector must be nonzero and each integer must have absolute value below 10^50. The checker normalizes each direction mathematically and encloses all pair energies using integer square roots and outward rounding. Coincident directions and pairs too close to separate at the checker's 10^-28 interval precision are invalid. The checker rounds the upper energy bound upward to seven decimal places. The certified value must be strictly below the current best at that precision.

<!-- left-to-solve:start -->
## Broader question on Left to Solve

This problem is one instance, bound or record of [Thomson problem](https://lefttosolve.com/p/wp-thomson-problem).
Credit to Left to Solve (lefttosolve.com, Guillaume Baud).
<!-- left-to-solve:end -->
