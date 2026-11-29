# Electrostatics · Thomson problem with 2502 charges

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/physics-thomson-2502/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate physics-thomson-2502 path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Place 2502 unit charges on the unit sphere in three-dimensional Euclidean space. Minimize the sum of 1/d over unordered pairs, where d is straight-line distance through space. Use unit Coulomb prefactor and no self-interaction.

<!-- current:start -->
Current best: **E ≤ 3060842.1789773579567038808765299964** · Tao Wang. [Certificate](best/certificate.json)
<!-- current:end -->

## Sources and credit

Tao Wang's [open dataset](https://doi.org/10.5281/zenodo.24028585) publishes a configuration at 3060842.1789774. Shao, Wang, Liu and Peng describe its search and certify a bound in [equations (1)–(2) and Table 2](https://arxiv.org/html/2611.17776v1#S5.T2). The [Cambridge Cluster Database, Riesz s = 1](https://www-wales.ch.cam.ac.uk/~wales/CCD/Thomson/site/s_1/) lists 3060842.1882866 as of 22 November 2026 and references [Paolo Amore and David J. Wales](https://doi.org/10.1063/5.0355867). The checker re-evaluates Wang's archived decimals after exact unit normalization. [Attribution](best/ATTRIBUTION.md).

## Submission

Submit a JSON object with `directions` containing 2502 vectors of three integers each. Each vector must be nonzero and each integer must have absolute value below 10^50. The checker normalizes each direction mathematically and encloses all pair energies using integer square roots and outward rounding. Coincident directions and pairs too close to separate at the checker's 10^-28 interval precision are invalid. A candidate's upper energy endpoint must be below the incumbent's lower endpoint.

<!-- left-to-solve:start -->
## Broader question on Left to Solve

This problem is one instance, bound or record of [Thomson problem](https://lefttosolve.com/p/wp-thomson-problem).
Credit to Left to Solve (lefttosolve.com, Guillaume Baud).
<!-- left-to-solve:end -->
