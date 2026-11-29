# 3D Ising spin glass · 678 spins, realization 1

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/physics-ising-spin-glass-678/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate physics-ising-spin-glass-678 path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Minimize the total zero-field Ising Hamiltonian `E = Σᵢ<ⱼ Jᵢⱼ sᵢ sⱼ` for this published 3D spin-glass instance. Each spin is −1 or +1. Include each of the 4455 nonzero couplings once, with the sign and strength given in the release. All other couplings are zero. The release fixes the interaction graph, including its boundaries. Energies are dimensionless in the paper's `J = 1` units and are summed over the whole system.

<!-- current:start -->
Current best: **E ≤ -2335258939581790609/2251799813685248** · Hao Zhang and Alex Kamenev. [Certificate](best/certificate.json)
<!-- current:end -->

## Sources and credit

Hao Zhang and Alex Kamenev published realization 1 in their [3D Ising Spin Glass Solutions archive](https://doi.org/10.5281/zenodo.16547191) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The objective is equation (1) of their [paper](https://doi.org/10.1103/3bkn-v5rd). The archive reports energy -1037.0632972741685. The rational value above is the exact sum from the archived couplings and assignments (approximately -1037.0632972741726). The archive provides a best-found assignment. [Couplings](best/couplings.json) · [Attribution](best/ATTRIBUTION.md).

## Submission

Submit a JSON object with `spins`, an array of 678 integers each equal to −1 or +1. Order the spins by `source_spin_ids` in `best/couplings.json`. In that file, each edge `[i, j, w]` uses zero-based positions in the array, with `Jᵢⱼ = w / scale`. Those ratios exactly preserve the source binary64 values. The checker computes the energy as an integer sum divided by `scale`. An improvement must have strictly lower exact energy.
