# Morse cluster · 80 atoms, ρ₀ = 6

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/physics-morse-80-rho6/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate physics-morse-80-rho6 path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Place 80 identical atoms in three-dimensional Euclidean space.
Minimize the total reduced energy `E = Σᵢ<ⱼ tᵢⱼ(tᵢⱼ − 2)`, with `tᵢⱼ = exp[ρ₀(1 − rᵢⱼ)]` and `ρ₀ = 6`. `rᵢⱼ` is the straight-line separation in units of the equilibrium pair distance. The energy unit is the pair well depth ε. Include every unordered pair
in a free cluster with no periodic boundaries, distance cutoff or division by atom count.

<!-- current:start -->
Current best: **E ≤ -378.333471** · J. P. K. Doye and D. J. Wales. [Source](https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/Morse/tables.html). The incumbent certificate is withheld.
<!-- current:end -->

## Sources and credit

The [Cambridge Cluster Database](https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/Morse/tables.html) lists structure 80B at **-378.333471** in the bold ρ₀ = 6 column. The potential and reduced units are from [Doye and Wales, Eq. (1)](https://www-wales.ch.cam.ac.uk/pdf/JCSFT.93.4233.1997.pdf). [Liuzzi et al., Table 4](https://www.iasi.cnr.it/~liuzzi/papers/2010_COAP_Liuzzi-etal.pdf) use the same reference energy.

The coordinate file starts with ρ₀ = 6. Its exact decimal coordinates reproduce the printed value to nearest rounding. The checker rounds the certified upper energy bound upward to
six decimal places, giving **-378.333471**. The [source points file](https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/Morse/points/80B)
has no confirmed redistribution licence.

## Submission

Submit a JSON object with `scale`, an integer from 1 through 10^36, and
`positions`, an array of 80 triples of integers with absolute values below
10^50. Each Cartesian coordinate is its numerator divided by `scale`.
The checker encloses the total energy and rounds its upper bound upward to
six decimal places. To improve the record, submit a strictly smaller certified value.
