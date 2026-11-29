# Lennard-Jones cluster · 38 atoms

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/physics-lennard-jones-38/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate physics-lennard-jones-38 path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Place 38 identical atoms at distinct points in three-dimensional Euclidean space. Minimize the total reduced energy `E = 4 Σᵢ<ⱼ (rᵢⱼ⁻¹² − rᵢⱼ⁻⁶)`, where `rᵢⱼ` is their straight-line separation in units of σ. The energy unit is the pair well depth ε. This is a free cluster with every unordered pair included, no periodic boundaries, no distance cutoff, and no division by atom count.

<!-- current:start -->
Current best: **E ≤ -173.928426** · S. Gómez and D. Romero, J. Pillardy and L. Piela, J. P. K. Doye, D. J. Wales and R. S. Berry. [Source](https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/LJ/tables.150.html). The incumbent certificate is withheld.
<!-- current:end -->

## Sources and credit

The [Cambridge Cluster Database main minima table](https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/LJ/tables.150.html) lists LJ38 at **-173.928427** and credits Gómez and Romero, Pillardy and Piela, and Doye, Wales and Berry. The linked [coordinate file](https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/LJ/points/38) yields that value to the nearest sixth decimal. Rounding its energy upward gives **-173.928426** at the same precision. The points file has no confirmed redistribution licence. [Original work](https://www-wales.ch.cam.ac.uk/pdf/JCP.103.4234.1995.pdf) · [Wales and Doye, reduced-unit energy, equation (1)](https://arxiv.org/abs/cond-mat/9803344).

## Submission

Submit a JSON object with `scale`, an integer from 1 through 10^36, and `positions`, an array of 38 triples of integers with absolute value below 10^50. Each Cartesian coordinate is its numerator divided by `scale`. The checker encloses the pair energies with integer arithmetic and rounds the total upper bound upward to six decimal places. An improvement must have a strictly smaller certified value.
