# Lennard-Jones cluster · 102 atoms

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/physics-lennard-jones-102/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate physics-lennard-jones-102 path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Place 102 identical atoms at distinct points in three-dimensional Euclidean space.
Minimize the total reduced energy `E = 4 Σᵢ<ⱼ (rᵢⱼ⁻¹² − rᵢⱼ⁻⁶)`, where `rᵢⱼ` is their straight-line separation in units of σ. The energy unit is the pair well depth ε. Include every unordered pair
in a free cluster with no periodic boundaries, distance cutoff or division by atom count.

<!-- current:start -->
Current best: **E ≤ -569.363651** · J. P. K. Doye and D. J. Wales. [Source](https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/LJ/tables.150.html). The incumbent certificate is withheld.
<!-- current:end -->

## Sources and credit

The [Cambridge Cluster Database main minima table](https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/LJ/tables.150.html) lists LJ102 at **-569.363652** and credits J. P. K. Doye and D. J. Wales. [Original work](https://doye.chem.ox.ac.uk/abstracts/cpl95.html) · [Wales and Doye, Eq. (1)](https://arxiv.org/abs/cond-mat/9803344).

The exact decimal coordinates reproduce the printed value to nearest rounding. The checker rounds the certified upper energy bound upward to
six decimal places, giving **-569.363651**. The [source points file](https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/LJ/points/102)
has no confirmed redistribution licence.

## Submission

Submit a JSON object with `scale`, an integer from 1 through 10^36, and
`positions`, an array of 102 triples of integers with absolute values below
10^50. Each Cartesian coordinate is its numerator divided by `scale`.
The checker encloses the total energy and rounds its upper bound upward to
six decimal places. To improve the record, submit a strictly smaller certified value.
