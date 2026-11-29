# Electrostatics · Thomson problem with 436 charges

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/physics-thomson-436/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate physics-thomson-436 path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Place 436 unit charges on the unit sphere in three-dimensional Euclidean space. Minimize the sum of 1/d over unordered pairs, where d is straight-line distance through space.

<!-- current:start -->
Current best: **E ≤ 90020.6812680730118265144605028870** · Benjamin Meadows. [Certificate](best/certificate.json)
<!-- current:end -->

## Sources and credit

Wayne Deeter's earlier table gives 90020.7160856200. Benjamin Meadows started from Deeter's 437-charge arrangement with one charge removed, then relaxed to a different configuration. His archive lists the subsequent 436-charge entry as pending with the table keeper. I use the archived coordinates and enclose the energy after exact unit normalization. The archived file reports approximately 90020.6812680730118265144604783797152903713480. [Coordinates](https://github.com/TheBenMeadows/packing-records/blob/46ff715485e325fb92413a5eb4458fd54587a1fb/thomson/436.txt) · [Dated record and search credit](https://github.com/TheBenMeadows/packing-records/blob/46ff715485e325fb92413a5eb4458fd54587a1fb/cells.csv) · [Physical context](https://arxiv.org/abs/2611.17776v1)

## Submission

Submit a JSON object with `directions` containing 436 vectors of 3 integers each. Each vector must be nonzero and each integer must have absolute value below 10^50. The vectors are directions. The checker normalizes them mathematically and encloses all pair energies using integer square roots and outward rounding. Coincident directions and pairs too close to separate at the checker's 10^-28 precision are invalid. A candidate's upper endpoint must be below the incumbent's lower endpoint.

The coordinates are published by Meadows under [CC0 1.0](https://github.com/TheBenMeadows/packing-records/blob/46ff715485e325fb92413a5eb4458fd54587a1fb/LICENSE).

<!-- left-to-solve:start -->
## Broader question on Left to Solve

This problem is one instance, bound or record of [Thomson problem](https://lefttosolve.com/p/wp-thomson-problem).
Credit to Left to Solve (lefttosolve.com, Guillaume Baud).
<!-- left-to-solve:end -->
