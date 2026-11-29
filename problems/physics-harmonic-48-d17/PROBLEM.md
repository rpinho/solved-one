# Harmonic energy · 48 points in dimension 17

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/physics-harmonic-48-d17/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate physics-harmonic-48-d17 path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Place 48 points on the unit sphere in 17-dimensional Euclidean space. Minimize the sum of d^(-15) over unordered pairs, where d is straight-line distance. This is the harmonic Riesz energy, the analogue of the Coulomb energy in this dimension.

<!-- current:start -->
Current best: **E ≤ 9.2213500385990608942023588862** · Benjamin Meadows. [Certificate](best/certificate.json)
<!-- current:end -->

## Sources and credit

Henry Cohn maintains the table. The earlier 2021 configuration has energy about 9.2524846770. The archive does not identify an individual seed author for this cell. The November 13 mirror lists Meadows at 9.2213500386. I use the archived coordinates and enclose the energy after exact unit normalization. The archived file reports approximately 9.2213500385990608942023588249705414571335. [Coordinates](https://github.com/TheBenMeadows/packing-records/blob/46ff715485e325fb92413a5eb4458fd54587a1fb/cohn-harmonic/48-17.txt) · [Dated record and search credit](https://github.com/TheBenMeadows/packing-records/blob/46ff715485e325fb92413a5eb4458fd54587a1fb/cells.csv) · [Physical context](https://github.com/TheBenMeadows/packing-records/blob/46ff715485e325fb92413a5eb4458fd54587a1fb/tables/cohn_harmonic_2026-11-13.tsv)

## Submission

Submit a JSON object with `directions` containing 48 vectors of 17 integers each. Each vector must be nonzero and each integer must have absolute value below 10^50. The vectors are directions. The checker normalizes them mathematically and encloses all pair energies using integer square roots and outward rounding. Coincident directions and pairs too close to separate at the checker's 10^-28 precision are invalid. A candidate's upper endpoint must be below the incumbent's lower endpoint.

The coordinates are published by Meadows under [CC0 1.0](https://github.com/TheBenMeadows/packing-records/blob/46ff715485e325fb92413a5eb4458fd54587a1fb/LICENSE).
